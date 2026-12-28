# Validation record · 2026-12-28

- Rebuild with Python 3.10+ using `python3 scripts/build.py`. From a clean checkout verify generated output with `git diff --exit-code`.
- Run `python3 -m unittest discover -s tests` for graph connectivity and symmetry, unique concept names, weighted scores, campaign thresholds, claim numbering, synthetic counterexamples, dashboard parity, index coverage, SVG parsing and local Markdown destinations.
- Optional `python3 tests/browser.py` needs Playwright for Python and Chromium on PATH. Uses an ephemeral loopback server. Checks every section, 787 reviews, search, compare, graph navigation, calculator, diagram controls and horizontal overflow at widths 390 and 1366. Chromium mobile viewport only. Native iOS Safari remains unverified. Managed browser blocked file URLs here, so use the loopback command in README.
- External references were reviewed to the extent described in the collection log. The tests do not validate external URLs, patent status, experimental outcomes or program requirements. Duplicate names are flagged automatically. Conceptual overlap still needs human review.
