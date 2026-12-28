# Validation record · 2026-12-28

- Rebuild with Python 3.10+ using `python3 scripts/build.py`. From a clean checkout verify generated output with `git diff --exit-code`.
- Run `python3 -m unittest discover -s tests` for graph connectivity and symmetry, unique concept names, weighted scores, campaign thresholds, claim numbering, synthetic counterexamples, dashboard parity, index coverage, SVG parsing and local Markdown destinations.
- Optional `python3 tests/browser.py` needs Playwright for Python and Chromium on PATH. Uses an ephemeral loopback server. Checks every section, 787 reviews, search, compare, graph navigation, calculator, diagram controls and horizontal overflow at widths 390 and 1366. Chromium mobile viewport only. Native iOS Safari remains unverified. Managed browser blocked file URLs here, so use the loopback command in README.
- External references were reviewed to the extent described in the collection log. The tests do not validate external URLs, patent status, experimental outcomes or program requirements. Duplicate names are flagged automatically. Conceptual overlap still needs human review.

## Second round

Run the same suite plus the scenario scripts listed in AGENTS.md. Added tests cover affine interval extrema against explicit corner enumeration, mixed locators, reset bounds against all reachable pairs, invalid orders, duplicate layers, missing and reversed coverage, rocker cancellations and alert counts, barrier leakage, optical attenuation, probe drift, gap response and links from all follow-up reports to the source graph. Browser checks include every follow-up page, the standalone build, angle versus height cancellation, and five locator cases, including clearance and reset. Run `python3 scripts/round2_trial.py` for the marker fault examples. Pass an empty directory as its only argument to regenerate the two blank CSV templates separately. The synthetic stress grids include deliberate faults. None are observations of a production or flight population.

## Third round

The standard suite checks the stiffness equations by exact reconstruction, independent vetoes, each stress grid, the CSV layout, cubic terms and fourth-order aliasing, eight-site subsets of the initial grid, a missed shadow, a stuck witness and the replay count. Run all six scripts listed in AGENTS.md for the complete sweeps. Browser tests include every R3 report, both new controls, standalone cross-round navigation and responsive width. The physical assumptions, safety implications, purchasing demand and patentability remain unverified.
