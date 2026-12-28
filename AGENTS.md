# Continuing the aircraft research library

Read Goal.md, RESEARCH_STATUS.md, the 787 brief, journal, rejected records and queue before choosing work. Identify the cheapest test likely to reverse a decision. Avoid repeating closed work without a new source, contradictory result or changed constraint. Continue independently through public evidence, hypotheses and synthetic tests. Log incomplete searches.

Use only public evidence and synthetic data. No real aircraft instructions, employer information, contact, public deployment or filing. This repository was public during the initial campaign. Owner consent covered publication of that campaign only. Recheck visibility and keep future sensitive work local until private storage or specific authorization. Attribute humans and AI separately. Commit with descriptive messages in a safe working copy.

## Data contract

Numbered folders follow Goal.md. Canonical UTF-8 tables in data use one record per line, pipe separators and no header. Preserve row order. IDs are permanent, append only. Never delete or reorder retired rows. Preserve a superseded record and decision. A schema migration must keep old IDs resolvable.

- portfolio.psv has problem, cause, transfer field, principle, four title and mechanism pairs separated internally by a colon and space. Problem j starts INV-(4j−3). First option is the lead. Add the same row position in engineering, scores and the tags list in scripts/build.py.
- engineering.psv records comparator, limitation, model, build, falsification, failure control, bypass, market and hypothetical study cost in thousands USD. scores.psv contains four eight-digit profiles. See scripts/build.py for criteria, ordinal anchors and weights. Cite actual evidence separately from low-confidence judgment. Re-evaluate rankings after additions.
- sources.psv gives year, label, URL, evidence boundary and space-separated problem numbers. patents.json keys are US numbers with metadata, claim text, optional claim number, caption, related publication and citation. Record source, access date, search method, claim version and uncertainty. art.psv joins patents in order, A/B/C features, three comparisons, challenge and terms. review.psv starts with problem number, eight objections and a revision. challenges.psv records the per-feature attacks, adverse case and next search terms for the first ten comparisons. drawings.psv gives six functional labels per numbered drawing. Supplemental reviews live in 06_Technical_Development.
- Research routes group distinct alternatives around one problem. Split new substantive work into its own ID. Status vocabulary in Goal.md. Document failures, counterevidence and reopen criteria. Avoid inventing unavailable demand or pricing.

## Research and validation

Search by function and mechanism, adjacent industry, assignee, CPC and citation chains. Compare every independent limitation, selected dependents, specification, drawings, earlier applications and current registers. Distinguish anticipation, combination risk and infringement. Check expiry and abandonment independently. Record unsuccessful requests and do not infer patentability. Review official FAA material and applicable standard editions. Price assumptions need a denominator, displaced work and adverse case. Never count simulated accuracy as validation.

Edit source records then run python3 scripts/build.py and python3 -m unittest discover -s tests. See 19_Validation for browser checks. Generated Markdown, graph and dashboard data are outputs. Graph edges are symmetrized at build. Use new tags for real shared variables, review each suggested cross-link before promotion. Add new types to dashboard/app.js sections. Update journal, roadmap, status and changelog after each investigation.
