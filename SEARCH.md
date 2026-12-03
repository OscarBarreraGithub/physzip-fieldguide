# Search coverage

The December 3, 2026 historical search includes 5,840 distinct arXiv identifiers from the two reproducible searches below. These are query matches. A match may be incidental, and relevant papers can use different language. Browse the [candidate index](research/arxiv-candidates.tsv) for titles and source links. The guide contains the editorial selections.

## Recurring search, run over the full available history

Each arXiv API query was paginated through its last result. The six sets contained 1922 distinct papers before the additional physics, benchmark, and literature searches.

- **physics-agent-workflows** · 634 hits · `(cat:physics.* OR cat:astro-ph.* OR cat:hep-* OR cat:quant-ph OR cat:gr-qc OR cat:cond-mat.* OR cat:nucl-* OR cat:math-ph OR cat:nlin.*) AND (abs:"language model" OR abs:"multimodal model" OR abs:"LLM" OR abs:"foundation model") AND (abs:agent OR abs:agents OR abs:agentic OR abs:"tool use" OR abs:"tool calling")`
- **physics-benchmarks** · 117 hits · `(ti:physics OR ti:astronomy OR ti:astrophysics OR ti:quantum OR ti:collider OR ti:cosmology) AND (abs:"language model" OR abs:"multimodal model" OR abs:"LLM" OR abs:"foundation model") AND (ti:benchmark OR ti:benchmarks OR ti:bench OR abs:"benchmark suite")`
- **physics-retrieval** · 112 hits · `(cat:physics.* OR cat:astro-ph.* OR cat:hep-* OR cat:quant-ph OR cat:gr-qc OR cat:cond-mat.* OR cat:nucl-* OR cat:math-ph OR cat:nlin.*) AND (abs:"retrieval augmented" OR abs:"retrieval-augmented" OR abs:"literature agent" OR abs:"literature assistant")`
- **cross-listed-agents** · 945 hits · `(ti:agentic OR ti:agent OR ti:agents OR ti:copilot OR ti:assistant) AND (abs:physics OR abs:astrophysics OR abs:astronomy OR abs:cosmology OR abs:"particle physics" OR abs:"quantum physics" OR abs:"condensed matter") AND (abs:"language model" OR abs:"multimodal model" OR abs:"LLM" OR abs:"foundation model")`
- **scholarly-tools** · 223 hits · `(ti:"literature review" OR ti:"paper search" OR ti:"literature search" OR ti:"scientific literature" OR ti:"academic search") AND (abs:agent OR abs:agentic OR abs:"language model")`
- **scientific-agent-benchmarks** · 127 hits · `(ti:"scientific discovery" OR ti:scientist OR ti:"scientific research") AND (abs:agent OR abs:agentic) AND (abs:benchmark OR abs:"open source" OR abs:code)`

## Additional physics search

- **domain** · `(ti:agentic OR ti:"LLM agent" OR ti:"language model agent" OR ti:"multi-agent" OR ti:"autonomous agent" OR ti:"scientific agent" OR ti:"AI agent" OR ti:"model context protocol") AND (cat:astro-ph.* OR cat:hep-ph OR cat:hep-th OR cat:hep-ex OR cat:quant-ph OR cat:physics.* OR cat:cond-mat.* OR cat:gr-qc OR cat:math-ph)`
- **astro** · `(abs:"language model" OR abs:agentic) AND (ti:astronomy OR ti:astronomical OR ti:astrophysics OR ti:cosmology) AND abs:agent`
- **quantum** · `(abs:"language model" OR abs:agentic) AND ti:quantum AND abs:agent`
- **simulation** · `(abs:"language model" OR abs:agentic) AND (ti:"computational physics" OR ti:fluid OR ti:microscopy OR ti:simulation OR ti:"materials science") AND abs:agent`
- **collider** · `(abs:"language model" OR abs:agentic) AND (ti:collider OR ti:"particle physics" OR ti:"high energy physics" OR ti:"theoretical physics") AND abs:agent`
- **domain:backfill** · `(ti:agentic OR ti:"LLM agent" OR ti:"language model agent" OR ti:"multi-agent" OR ti:"autonomous agent" OR ti:"scientific agent" OR ti:"AI agent" OR ti:"model context protocol") AND (cat:astro-ph.* OR cat:hep-ph OR cat:hep-th OR cat:hep-ex OR cat:quant-ph OR cat:physics.* OR cat:cond-mat.* OR cat:gr-qc OR cat:math-ph) AND submittedDate:[199101010000 TO 202612030705]`
- **astro:backfill** · `(abs:"language model" OR abs:agentic) AND (ti:astronomy OR ti:astronomical OR ti:astrophysics OR ti:cosmology) AND abs:agent AND submittedDate:[199101010000 TO 202612030705]`
- **quantum:backfill** · `(abs:"language model" OR abs:agentic) AND ti:quantum AND abs:agent AND submittedDate:[199101010000 TO 202612030705]`
- **simulation:backfill** · `(abs:"language model" OR abs:agentic) AND (ti:"computational physics" OR ti:fluid OR ti:microscopy OR ti:simulation OR ti:"materials science") AND abs:agent AND submittedDate:[199101010000 TO 202612030705]`
- **collider:backfill** · `(abs:"language model" OR abs:agentic) AND (ti:collider OR ti:"particle physics" OR ti:"high energy physics" OR ti:"theoretical physics") AND abs:agent AND submittedDate:[199101010000 TO 202612030705]`

## Benchmarks and literature search

Four historical benchmark queries returned 149 distinct candidates. Two additional paginated literature searches returned 247 candidates across their query results. Targeted author pages, references, named-tool searches and repository links complemented the searches. Totals across searches overlap.

## Community sources

Physics & Prompts provides an [article feed](https://physicsandprompts.com/rss/). The first check returned five articles. The [separate paper newsfeed](https://physicsandprompts.com/news/?kind=paper) supplied additional manual leads, including PHYRD and QFT-Bench. The daily reader uses the advertised article feed.

## Inclusion

Include a reusable physics research workflow, tool, benchmark, or practitioner note with a verifiable primary source. Link a public repository only when it belongs to the work. Summaries describe what was actually demonstrated. Where an author withdraws a paper, review the withdrawal and revise or remove the listing. Citation counts refer to matched OpenAlex records and can lag publication. Unavailable metrics are left blank.

A further pass over 370 candidate titles in the 1,922-record recurring search identified 56 more tools. See the [screening notes](research/additional-screening.md).
