"""Collect arXiv candidates and the publisher's Physics & Prompts RSS, for editorial review."""
import argparse
import datetime as dt
import email.utils
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

PHYSICS = '(cat:physics.* OR cat:astro-ph.* OR cat:hep-* OR cat:quant-ph OR cat:gr-qc OR cat:cond-mat.* OR cat:nucl-* OR cat:math-ph OR cat:nlin.*)'
AGENTS = '(abs:"language model" OR abs:"multimodal model" OR abs:"LLM" OR abs:"foundation model")'
TOPIC = '(abs:physics OR abs:astrophysics OR abs:astronomy OR abs:cosmology OR abs:"particle physics" OR abs:"quantum physics" OR abs:"condensed matter")'
QUERIES = {
    "physics-agent-workflows": PHYSICS+' AND '+AGENTS+' AND (abs:agent OR abs:agents OR abs:agentic OR abs:"tool use" OR abs:"tool calling")',
    "physics-benchmarks": '(ti:physics OR ti:astronomy OR ti:astrophysics OR ti:quantum OR ti:collider OR ti:cosmology) AND '+AGENTS+' AND (ti:benchmark OR ti:benchmarks OR ti:bench OR abs:"benchmark suite")',
    "physics-retrieval": PHYSICS+' AND (abs:"retrieval augmented" OR abs:"retrieval-augmented" OR abs:"literature agent" OR abs:"literature assistant")',
    "cross-listed-agents": '(ti:agentic OR ti:agent OR ti:agents OR ti:copilot OR ti:assistant) AND '+TOPIC+' AND '+AGENTS,
    "scholarly-tools": '(ti:"literature review" OR ti:"paper search" OR ti:"literature search" OR ti:"scientific literature" OR ti:"academic search") AND (abs:agent OR abs:agentic OR abs:"language model")',
    "scientific-agent-benchmarks": '(ti:"scientific discovery" OR ti:scientist OR ti:"scientific research") AND (abs:agent OR abs:agentic) AND (abs:benchmark OR abs:"open source" OR abs:code)'
}
ATOM = {"a":"http://www.w3.org/2005/Atom", "o":"http://a9.com/-/spec/opensearch/1.1/"}
UA = "PhysZip-FieldGuide/1.0 (+https://physzip.com/fieldguide)"

def read_feed(url):
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent":UA, "Accept":"application/atom+xml, application/rss+xml, application/xml, */*"})
            with urllib.request.urlopen(req, timeout=60) as res:
                return ET.fromstring(res.read())
        except (OSError, ET.ParseError) as error:
            if attempt == 3: raise
            retry = getattr(error, "headers", {}) or {}
            delay = retry.get("Retry-After","")
            time.sleep(max(4 * (attempt + 1), int(delay) if delay.isdigit() else 0))

def clean(value):
    return " ".join((value or "").split())

def search(query, since):
    records = {}
    start = 0
    total = None
    while total is None or start < total:
        args = urllib.parse.urlencode({"search_query":query, "start":start, "max_results":150, "sortBy":"lastUpdatedDate", "sortOrder":"descending"})
        xml = read_feed("https://export.arxiv.org/api/query?"+args)
        time.sleep(3.2)
        total = int(xml.findtext("o:totalResults", namespaces=ATOM))
        entries = xml.findall("a:entry", ATOM)
        if not entries and start < total: raise ValueError("arXiv pagination ended early")
        for e in entries:
            stamp = e.findtext("a:updated", namespaces=ATOM)
            if since and stamp[:10] < since: return total,records
            url = e.findtext("a:id", namespaces=ATOM).replace("http://","https://")
            if "/abs/" not in url: raise ValueError("arXiv returned an error entry")
            key = url.split("/abs/")[1].rsplit("v",1)[0]
            records[key] = {"id":key,"updated":stamp,"title":clean(e.findtext("a:title",namespaces=ATOM)),
                            "abstract":clean(e.findtext("a:summary",namespaces=ATOM)),"categories":[c.get("term") for c in e.findall("a:category",ATOM)]}
        start += len(entries)
    return total,records

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--since",help="Include revisions on or after this UTC date. Omit for the entire available history.")
    parser.add_argument("--output",type=Path,required=True)
    args = parser.parse_args()
    if args.since: dt.date.fromisoformat(args.since)
    out = {"checked":dt.datetime.now(dt.timezone.utc).date().isoformat(),"since":args.since,"queries":{},"papers":{},"community":[],"errors":{}}
    for name,query in QUERIES.items():
        try:
            total, records = search(query,args.since)
            out["queries"][name]={"query":query,"total":total,"inWindow":len(records)}
            out["papers"].update(records)
            print(name,len(records),flush=True)
        except Exception as exc:
            out["errors"][name]=str(exc)
    try:
        feed = read_feed("https://physicsandprompts.com/rss/")
        for item in feed.findall("./channel/item"):
            date = email.utils.parsedate_to_datetime(item.findtext("pubDate")).date().isoformat()
            if not args.since or date >= args.since:
                out["community"].append({"title":clean(item.findtext("title")),"url":item.findtext("link"),"date":date})
    except Exception as exc:
        out["errors"]["Physics & Prompts RSS"]=str(exc)
    args.output.write_text(json.dumps(out,ensure_ascii=False),encoding="utf-8")
    print("Unique arXiv candidates",len(out["papers"]),"RSS articles",len(out["community"]),"errors",out["errors"])
    return bool(out["errors"])

if __name__ == "__main__":
    sys.exit(main())
