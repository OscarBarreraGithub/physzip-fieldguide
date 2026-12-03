# Physics-agent literature search

The initial backfill queried arXiv metadata from January 1991 through December 3, 2026 at 07:05 UTC. Five paginated searches yielded 4,781 results before overlap. The union of these searches and a preliminary relevance-ranked pass contained 4,452 distinct arXiv IDs. These are discovery candidates and include off-topic results where “agent” has another meaning. They are not a count of eligible papers.

| Query | Results returned | Discovery strategy |
| --- | ---: | --- |
| Physics categories | 1,494 | Agent terms in the title, including agentic, LLM agent, language model agent, multi-agent, autonomous agent, scientific agent, AI agent and model context protocol. Categories included astro-ph.*, hep-ph, hep-th, hep-ex, quant-ph, physics.*, cond-mat.*, gr-qc and math-ph. |
| Astronomy | 51 | Astronomy, astronomical, astrophysics or cosmology in the title, with agent and either language model or agentic in the abstract. |
| Quantum | 799 | Quantum in the title, with the same abstract terms. |
| Simulation | 2,389 | Computational physics, fluid, microscopy, simulation or materials science in the title, with the same abstract terms. |
| Collider and theory | 48 | Collider, particle physics, high energy physics or theoretical physics in the title, with the same abstract terms. |

Keyword matches were screened for named systems, identifiable research workflows and concrete demonstrations. Searches of author-linked papers and repositories supplemented the metadata queries, including works indexed in computer-science categories that omit a physics term from the title. Every selected item was checked against its paper abstract or full text. GitHub repositories were matched to the author's paper or project and checked for public availability. Paper datasets are labeled separately. A withdrawn paper whose authors reported an error in its methodology was omitted. General agent theory, computational modeling without a research agent, and behavioral simulations of agents were outside this physics tools section.

This is a curated first backfill, not an exhaustive census. Relevant work may describe a tool without calling it an agent, appear only in proceedings, lack an arXiv deposit, or be present in the candidate pool but still await individual review. Revisions and late cross-listings may be rediscovered later. The full query strings and metadata for this pass are available in the historical candidate index in this repository.

[arXiv API documentation](https://info.arxiv.org/help/api/user-manual.html)
