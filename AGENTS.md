# Continuing the aircraft research library

Read Goal.md, RESEARCH_STATUS.md, the 787 brief, journal, rejected records and queue before choosing work. Identify the cheapest test likely to reverse a decision. Avoid repeating closed work without a new source, contradictory result or changed constraint. Continue independently through public evidence, hypotheses and synthetic tests. Log incomplete searches.

Use only public evidence and synthetic data. No real aircraft instructions, employer information, contact, public deployment or filing. This repository was public during the initial campaign. The owner authorized publication of the first three campaigns. Recheck visibility and keep future sensitive work local until private storage or specific authorization. Attribute humans and AI separately. Commit with descriptive messages in a safe working copy.

## Data contract

Numbered folders follow Goal.md. Canonical UTF-8 tables in data use one record per line, pipe separators and no header. Preserve row order. IDs are permanent, append only. Never delete or reorder retired rows. Preserve a superseded record and decision. A schema migration must keep old IDs resolvable.

- portfolio.psv has problem, cause, transfer field, principle, four title and mechanism pairs separated internally by a colon and space. Problem j starts INV-(4j−3). First option is the lead. Add the same row position in engineering, scores and the tags list in scripts/build.py.
- engineering.psv records comparator, limitation, model, build, falsification, failure control, bypass, market and hypothetical study cost in thousands USD. scores.psv contains four eight-digit profiles. See scripts/build.py for criteria, ordinal anchors and weights. Cite actual evidence separately from low-confidence judgment. Re-evaluate rankings after additions.
- sources.psv gives year, label, URL, evidence boundary and space-separated problem numbers. patents.json keys are US numbers with metadata, claim text, optional claim number, caption, related publication and citation. Record source, access date, search method, claim version and uncertainty. art.psv joins patents in order, A/B/C features, three comparisons, challenge and terms. review.psv starts with problem number, eight objections and a revision. challenges.psv records the per-feature attacks, adverse case and next search terms for the first ten comparisons. drawings.psv gives six functional labels per numbered drawing. Supplemental reviews live in 06_Technical_Development.
- Research routes group distinct alternatives around one problem. Split new substantive work into its own ID. Status vocabulary in Goal.md. Document failures, counterevidence and reopen criteria. Avoid inventing unavailable demand or pricing.

## Research and validation

Search by function and mechanism, adjacent industry, assignee, CPC and citation chains. Compare every independent limitation, selected dependents, specification, drawings, earlier applications and current registers. Distinguish anticipation, combination risk and infringement. Check expiry and abandonment independently. Record unsuccessful requests and do not infer patentability. Review official FAA material and applicable standard editions. Price assumptions need a denominator, displaced work and adverse case. Never count simulated accuracy as validation.

Edit source records then run python3 scripts/build.py and python3 -m unittest discover -s tests. See 19_Validation for browser checks. Generated Markdown, graph and dashboard data are outputs. Graph edges are symmetrized at build. Use new tags for real shared variables, review each suggested cross-link before promotion. Add new types to dashboard/app.js sections. Update journal, roadmap, status and changelog after each investigation.

## Round-two extension

Read 00_Executive_Summary/round2.md before using an initial ranking. The owner explicitly requested a second public push. Future new work still needs a visibility and disclosure check. IDs LAB-* in data/round2.psv bind each report to a filename, status, related IDs and decision. The reports are canonical under 06_Technical_Development/round2. Register every report and keep stable tags. In scripts/campaign.py new Justia targets use PAT-US identifiers and other linked evidence receives a stable CIT- ID from its URL. Claim excerpts in data/patents.json cover the first 66 records. Later patent records link to comparisons in the reports. Counts refer to documents, not distinct families, independent claims or clearances.

Run python3 scripts/round2_coverage.py for the synthetic handoff, plus scripts/round2_assembly.py, round2_sealants.py, round2_technology.py, round2_barrier.py, round2_foot.py, round2_span.py, round2_ladder.py, round2_transfer.py and round2_memory.py from scripts. Use round2_trial.py with a new empty directory to reproduce the blank mock comparison sheets. Preserve each scenario's gate calibration, baseline and failure examples. No scored rank should override a later rejection.

## Third campaign

Start with 00_Executive_Summary/round3.md. Register each new R3-* report using data/round3.psv and 06_Technical_Development/round3. Preserve earlier decisions. Run round3_gauge.py, round3_materials.py, round3_sparse.py, round3_presence.py, round3_alloy.py and round3_systems.py from the scripts folder or include the full path. Test the independent readings and common failures separately. The layout sheet uses row x, column y. No production performance or rights finding is established by a synthetic pass.
