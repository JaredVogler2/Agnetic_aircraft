# Airframe research library

**Latest results · [Third-round 787 review](00_Executive_Summary/round3.md).** The [locator gauge patent screen](06_Technical_Development/round3/patentability.md) found substantial prior art. Test the [opposed gauge](06_Technical_Development/round3/opposed.md) and [eight-site window study](06_Technical_Development/round3/sparse.md) in the [offline dashboard](dashboard/Airframe.html). Other leads include cargo liner tape presence, valve fatigue testing and material custody.

**[Second-round 787 decisions](00_Executive_Summary/round2.md).** The initial three-pad priority was overturned. Try the [drawing checker](06_Technical_Development/round2/coverage.md), [sequential locator study](06_Technical_Development/round2/memory.md) or [stationary gauge](06_Technical_Development/round2/foot.md). The [standalone dashboard](dashboard/Airframe.html) includes interactive examples of the overlap, tooling and specimen checks. All findings are pre-experimental.

**Public research record • pre-experimental • no release authority.** The owner explicitly authorized publication of this campaign despite the patent disclosure risk. Treat all published material as public. Future unpublished inventions remain subject to the confidentiality instructions in Goal.md.

Start with [decisions](00_Executive_Summary/README.md), [catalog](MASTER_INDEX.md), [status](RESEARCH_STATUS.md) and [continuation instructions](AGENTS.md). The original brief is [Goal.md](Goal.md).

Download [Airframe.html](dashboard/Airframe.html) using GitHub’s Download raw file control and open the saved file in a browser that allows local scripts. Alternatively serve the dashboard on loopback with `python3 -m http.server 8080 --bind 127.0.0.1 --directory dashboard`. The app has no network dependencies. External references open only on request. Use Python 3.10+ to run `python3 scripts/build.py` and `python3 -m unittest discover -s tests`. The HTML bundle and research are public. No hosting is required.

## Browse directly on GitHub

[787 assessment](00_Executive_Summary/787.md) · [Gap fixture](06_Technical_Development/assembly-review.md) · [Fast sealant study](06_Technical_Development/sealant-review.md) · [Hidden conductors](06_Technical_Development/technology-review.md)

[Problems](01_Problem_Registry/index.md) · [Routes](02_Research_Directions/index.md) · [Principles](03_Scientific_Discoveries/index.md) · [100 concepts](04_Invention_Concepts/index.md) · [Claim texts](05_Prior_Art/index.md) · [25 studies](06_Technical_Development/index.md) · [Synthetic tests](07_Experiments_and_Simulations/README.md) · [Drawings](08_Engineering_Drawings/README.md) · [Rankings](09_Financial_Analysis/README.md)

[Feature comparisons](10_Patent_Candidates/index.md) · [Disclosure decisions](11_Invention_Disclosures/README.md) · [Rejected approaches](12_Rejected_Concepts/index.md) · [Open opportunities](13_Unexplored_Opportunities/index.md) · [Transfers](14_Cross_Disciplinary_Connections/index.md) · [Log](15_Research_Journal/README.md) · [Queue](16_Research_Queue/index.md) · [Graph](17_Knowledge_Graph/README.md) · [Evidence](18_References/index.md) · [Checks](19_Validation/README.md)

The per-record hash links in generated indexes work in a local checkout. GitHub displays HTML source. To open an ID in the downloaded dashboard, append a fragment such as `#INV-0021` or use search.
