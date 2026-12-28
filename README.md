# Airframe research library

**Public research record • pre-experimental • no release authority.** The owner explicitly authorized publication of this campaign despite the patent disclosure risk. Treat all published material as public. Future unpublished inventions remain subject to the confidentiality instructions in Goal.md.

Start with [decisions](00_Executive_Summary/README.md), [catalog](MASTER_INDEX.md), [status](RESEARCH_STATUS.md) and [continuation instructions](AGENTS.md). The original brief is [Goal.md](Goal.md).

Open dashboard/index.html directly, or serve only on loopback with `python3 -m http.server 8080 --bind 127.0.0.1 --directory dashboard`. The app has no network dependencies. External references open only on request. Use Python 3.10+ to run `python3 scripts/build.py` and `python3 -m unittest discover -s tests`. Treat exports and browser history as sensitive.
