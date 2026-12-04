"""Update public measurements without turning a failed lookup into a zero."""
import datetime as dt
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

PATH = Path(__file__).resolve().parents[1]/"physzip"/"fieldguide.json"
TODAY = dt.datetime.now(dt.timezone.utc).date().isoformat()
UA = "PhysZip-FieldGuide/1.0 (+https://physzip.com/fieldguide)"

def get(url):
    with urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":UA}),timeout=35) as res:
        return res.read()

def batches(items,n):
    for start in range(0,len(items),n):
        yield items[start:start+n]

def main():
    data = json.loads(PATH.read_text())
    entries = data["entries"]
    papers = {e["arxiv"]:e for e in entries if e.get("arxiv")}
    errors = []
    for group in batches(list(papers),40):
        try:
            feed = ET.fromstring(get("https://export.arxiv.org/api/query?"+urllib.parse.urlencode({"id_list":",".join(group),"max_results":len(group)})))
            for item in feed.findall("{http://www.w3.org/2005/Atom}entry"):
                key = re.sub(r"v\d+$","",item.findtext("{http://www.w3.org/2005/Atom}id").split("/abs/")[-1])
                if key not in papers: continue
                title = item.findtext("{http://www.w3.org/2005/Atom}title")
                if title: papers[key]["title"] = " ".join(title.split())
                papers[key]["published"] = item.findtext("{http://www.w3.org/2005/Atom}published")[:10]
                doi = item.findtext("{http://arxiv.org/schemas/atom}doi")
                if doi and doi.startswith("10."): papers[key]["journal_doi"] = doi
        except (OSError,ET.ParseError) as err:
            errors.append("arXiv metadata: "+str(err))
        time.sleep(3.2)
    doi_map = {}
    for e in papers.values():
        dois = ["10.48550/arxiv."+e["arxiv"]]
        if e.get("journal_doi"): dois.append(e["journal_doi"].lower())
        for doi in dois: doi_map.setdefault(doi.lower(),[]).append(e)
    works = {}
    for group in batches(list(doi_map),32):
        args = urllib.parse.urlencode({"filter":"doi:"+"|".join(group),"select":"id,doi,cited_by_count","per_page":100})
        try:
            response = json.loads(get("https://api.openalex.org/works?"+args))
            for row in response["results"]:
                doi = (row["doi"] or "").lower().removeprefix("https://doi.org/")
                count = row["cited_by_count"]
                if isinstance(count,int) and count>=0:
                    for e in doi_map.get(doi,[]):
                        prev = works.get(e["arxiv"])
                        if prev is None or count>prev[0]: works[e["arxiv"]] = (count,row["id"])
        except (OSError,ValueError,KeyError) as err:
            errors.append("OpenAlex: "+str(err))
        time.sleep(.25)
    for key,(count,work) in works.items():
        papers[key].update(citations=count,openalex=work,citations_checked=TODAY)
    use_gh = shutil.which("gh") and subprocess.run(["gh","auth","status"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL).returncode==0
    star_cache = {}
    for e in entries:
        repo = e.get("repo")
        if not repo: continue
        if not re.fullmatch(r"[\w.-]+/[\w.-]+",repo): raise ValueError("Invalid repository slug")
        if repo not in star_cache:
            try:
                if use_gh:
                    body = subprocess.check_output(["gh","api","repos/"+repo],stderr=subprocess.DEVNULL,timeout=30)
                else: body = get("https://api.github.com/repos/"+repo)
                result = json.loads(body)
                star_cache[repo] = result["stargazers_count"]
            except (OSError,ValueError,KeyError,subprocess.SubprocessError) as err:
                errors.append("GitHub "+repo+": "+str(err))
                star_cache[repo] = None
        if star_cache[repo] is not None: e.update(stars=star_cache[repo],stars_checked=TODAY)
    PATH.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")
    print("Updated",len(works),"citation records and",sum(v is not None for v in star_cache.values()),"repository counts.")
    for error in errors: print(error,file=sys.stderr)
    return bool(errors)

if __name__ == "__main__": sys.exit(main())
