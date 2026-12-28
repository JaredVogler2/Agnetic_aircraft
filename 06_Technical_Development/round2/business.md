# CB2-001 · Does a physical handoff check earn its keep?

**Decision · 2026-12-28 · Awaiting Evidence.** Start with the [independent interface review](coverage.md) and a two-column datum table that records release and reseating. Defer bespoke tooling. A physical trial has value where an independently observed reset can contradict the documented locator behavior. The historical 787 omission supports checking requirements across revisions. It establishes no demand for a sequential gauge.

## CB2-002 · Where a handoff is documented

| Public record | Relevance and limits |
|---|---|
| [FAA and Boeing 787-8 Critical Systems Review, March 2014](https://www.faa.gov/sites/faa.gov/files/about/plans_reports/787_Report_Final.pdf), printed pp. 13, 17, A-16 and A-24–25 | Late changes contributed to incomplete assemblies arriving at Boeing for final assembly during the initial build phase. The report also records subsequent improvement. A revision removed an access-door interchangeability safeguard. The review calls for assigning verification responsibility across design boundaries and describes inconsistent fuel coupling instructions. These are separate historical examples. |
| [FAA AD 2025-09-12, 90 FR 20373–74](https://www.govinfo.gov/content/pkg/FR-2025-05-14/pdf/2025-08346.pdf), factory corrective actions and costs | Consolidation lost floor panel sealing instructions. Boeing restored them, added a checklist and trained staff. The FAA estimated 22 hours per affected US aircraft for inspection and 33 hours plus parts for conditional application. The 47-aircraft estimate describes regulatory exposure. It supplies no count of independent revisions or preventable shop events. |
| [FAA AD 2020-17-13](https://www.govinfo.gov/content/pkg/FR-2020-09-03/pdf/2020-19387.pdf), discussion of MOD DOT marking | An earlier 787 service bulletin referenced supplier information containing a marking step. A later issue made the task explicit. This maintenance example shows why reviewers should resolve incorporated instructions before declaring a missing operation. |
| [14 CFR §21.137(a)–(f)](https://www.law.cornell.edu/cfr/text/14/21.137) | Design changes, documents, suppliers and production processes are controlled. Equipment used to determine conformity requires control and calibration. Any such use would add costs beyond a bench demonstration. |

None of these sources establishes a 787 floor-tape splice being released and reindexed between operations, a residual failure rate after correction, or a buyer. No internal records were used.

## CB2-003 · Unit of exposure and cheaper alternative

Count one **distinct review decision** when a revision changes a physical operation pair, its applicable configuration, or its locating sequence. Group equivalent configurations cleared by one disposition. Count one decision if a single mapping fix clears multiple callouts. Repeats on one mockup, repeated aircraft builds and multiple observed resets do not create additional decisions. A separate per-installation case would require evidence of independently recurring setup faults and an approved inspection process.

Retain the existing checklist. One reviewer records the first edge and its fixture state. Another independently records the successor edge, locator, sign, play, allowed travel and whether the tool is released. Reconcile against the original requirement and incorporated references. Unverified movement bounds go to engineering review. Use a removable rule or indicator on a bench mockup and a numbered event sheet to pair observations through each release. Compare that low-cost method with the [physical proposal](coverage-art.md).

For the [ordered reset model](../../scripts/round2_memory.py), the table can calculate the lower overlap as nominal minus twice the end play minus the smaller of twice the locator reach and the reset bound. With synthetic inputs 40, 3, 10 and 5, respectively, the lower value is 29 against a required 30. A shared-position calculation gives 34. The script's 1,875 constructed runs include 809 with sufficient observed overlap but a possible shortfall under full reset. An accurate record of visited positions cannot certify unvisited positions. No simulated count enters the financial model.

## CB2-004 · Incremental first-year hurdle

All quantities below are **synthetic USD planning assumptions**. Compare the gauge *added to* independent review with independent review alone. Charge $2,400 for a bench build and $600 for first-year setup and upkeep. Assume incremental time of 12 minutes per decision at $100/hour plus $5 consumables, or $25 total. Include reset cycles, extra holds and reporting in actual timed comparisons. No labor saving credited.

Let N be annual distinct decisions, p the probability per decision that the tool alone prevents an otherwise incurred downstream correction, C the net cost avoided per such decision after early correction, and v incremental cost per decision.

**First-year net = N × (p × C − v) − $3,000. Break-even p = ($3,000 / N + v) / C.**

| Scenario | N | p | C | v | Break-even p | First-year net |
|---|---:|---:|---:|---:|---:|---:|
| Same catches as table | 100 | 0% | $5,000 | $25 | 1.10% | −$5,500 |
| One extra catch per hundred | 100 | 1% | $5,000 | $25 | 1.10% | −$500 |
| Higher reuse | 250 | 1% | $5,000 | $25 | 0.74% | +$3,250 |
| Slow setup, low reuse | 25 | 0.2% | $2,000 | $45 | 8.25% | −$4,025 |

At 100 decisions, two realized $5,000 corrections avoided would cover the $5,500 incremental outlay. The assumed $5,000 is equivalent to 50 net hours at the illustrative labor rate. It is unrelated to the AD cost schedule. Exclude warranty transfers, speculative safety valuations, revenue and duplicate delay credits. If p × C ≤ v, additional volume cannot repay the build.

## CB2-005 · Gate before spending

In randomized mock reviews, compare independent tables plus ordinary measurement against the same process with a captive sequence recorder. Include wrong reset labels, actual play beyond the paperwork, shared baseline omissions, reversed order, stuck witnesses and correct controls. Record unique confirmed additional catches, induced misses, preparation time, reruns and false holds. A blind seeded challenge tests discrimination only. It cannot supply p. Stop if incremental catches disappear after correcting the table or if the recorder silently accepts an invalid sequence. Reconsider funding only with independently supported volume, incremental correction probability, cost and qualification burden. This AI-generated screen grants no production or inspection authority.
