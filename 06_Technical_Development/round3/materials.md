# 787 No. 1 glazing — A removable coupon array for paired process changes

**Decision — try loose coupons first.** A laboratory fixture may help engineers distinguish a bad combination of two process changes from a spatial bias in the press. Its commercial case rests on whether it preserves sample identity and reduces repeat investigations enough to outperform equally well designed loose specimens. No buyer interest, validated performance or patentability is established.

## NM3-001 — What the FAA actually found

[FAA AD 2025-01-09, unsafe condition, required actions and cost tables](https://www.govinfo.gov/content/pkg/FR-2025-02-04/pdf/2025-02143.pdf) identifies elimination of a witness test specimen and process changes affecting main bondline strength. Certain No. 1 flight compartment windows risk failing bird impact resistance requirements, with spalling hazardous to the crew. The AD covers 787-8, -9 and -10 airplanes and identifies affected windows by part and serial number. Its replacement and installation restrictions stand regardless of any laboratory result.

The public account does not identify the changed operations, disclose the bond system or establish that two surface treatments interacted. [FAA AC 25.775-1, §§5–6](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_25_775-1.pdf) gives general background on glazing plies and interlayer coupling. The first feasibility question is whether two upstream conditions can actually be varied separately with traceable baseline materials. Drop this application if they cannot. A retained conventional witness and independent signoff for any change to witness requirements address the documented problem more directly. This additional diagnostic would only investigate proposed changes before release.

## NM3-002 — Physical mechanism

On an inert polymer mockup, prepare one family of coupon halves on four row carriers and the mating family on four column carriers. For each family use candidate preparation at the outer two positions and reference preparation at the inner two. Each carrier holds four individual halves by their free ends. At each of 16 intersections one pair forms a mechanically separate overlap. No strip spans adjacent joints. Control thickness, material batch, elapsed time and press cycle. Measure individual destructive responses and record failure locations.

Each intersection has a detachable shuttle with two opposed grip shoes, one delivered by each carrier. A captive sliding bridge joins the shoes for transport. Each shoe depresses a separate blocking pin so the bridge can latch only when both shoes are seated. The bridge captures both indexed preparation tags and the station number. The tester grips both shoes before retracting the bridge, keeping removal force off the bond and the bridge out of the measurement load path. Check parasitic forces with unbonded blanks. A seated shoe cannot establish correct preparation or even adhesive presence.

For a second independent pressing, a keyed alternate comb exchanges inner and outer **row assignments only**, keeping column assignments and platen coordinates fixed. Rotating the original pattern 180° would leave it unchanged. The narrow engineering question is whether this physical exchange plus paired transfer prevents transposition and handling damage through both runs. The array measures an interaction in destructive response. Unlike a surface droplet or cure indicator, it requires both mating halves.

## NM3-003 — Existing work that could defeat the idea

| Source | Threat and remaining distinction |
|---|---|
| [Boeing US8043449, claims 1, 3–4, 15, 21](https://patents.justia.com/patent/8043449) | Two fixture members locate overlapping halves in cavities with alignment and separation features. Adjacent pockets, a shim and pin are already described. A new layout could still use those features. Focus any further search on the two-shoe handoff and reindexing mechanism. |
| [Airbus España US7497115, claim 1](https://patents.justia.com/patent/7497115) | A representative bonded witness uses a frangible neck and partial release film. A detached laboratory array may reproduce actual production conditions less faithfully. |
| [US4393700, claims 1–4](https://patents.justia.com/patent/4393700) | Staggered fractures in opposing glass sheets enable interlayer detachment measurements. Measuring glazing adhesion is established. |
| [US7426856, claims 1 and 10](https://patents.justia.com/patent/7426856) | Opposed magnetic grips and force measurement for bonded optical elements weaken a general removable-grip claim. |

[NIST factorial designs](https://www.itl.nist.gov/div898/handbook/pri/section3/pri3331.htm), [blocking](https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm), [parallel adhesion measurements](https://doi.org/10.1021/acscentsci.1c00414) and [common-centroid circuit layouts](https://doi.org/10.1109/TCAD.2012.2226457) make sophisticated positioning an obvious engineering avenue to investigate. No broad claim to factorial testing or a symmetric array is warranted. This US claim and literature screen leaves foreign families, other transfer fixtures and legal status unresolved.

## NM3-004 — Cheaper alternatives

Use independently marked loose coupon pairs in the identical pattern, with a second person verifying assignments before pressing. Also test randomized complete blocks at equal specimen count. For a different mechanism, screen each surface before joining using optical measurements. [NASA's pre-bond study](https://ntrs.nasa.gov/citations/20190001860) concerns composites and supplies no glazing thresholds. Optical screening could isolate a single bad surface economically but miss incompatibility revealed only after mating.

## NM3-005 — Reproducible falsification

Run `python3 scripts/round3_materials.py` from the repository root ([source](../../scripts/round3_materials.py)). All values are synthetic. For binary routes A and B and arbitrary response units use

    Y = 100 − 4A − 4B + I·A·B + P(x,y)
    D = mean(Y11) − mean(Y10) − mean(Y01) + mean(Y00)

At coordinates −3, −1, 1, 3 the signed weights +1, −1, −1, +1 have zero sum and first moment. Thus the interaction contrast cancels an additive spatial monomial if either exponent is zero or one. The script checks all ten terms through total degree three. Individual main effects lack this protection.

| Synthetic challenge | Observed D |
|---|---|
| Saddle −2xy, no interaction | Simple 2×2 at ±1 gives −8. Balanced 4×4 gives 0. |
| Same saddle, I = −6 | Balanced 4×4 gives −6. |
| Stable −x²y²/8, I = 0 | Forward −8, exchanged +8, paired mean 0. |
| Bias changes sign as rows exchange, I = 0 | Paired mean −8. Reindexing fails. |
| Response ceiling 96, no spatial bias, I = 0 | False interaction −4. |

A missing site suppresses calculation. Examine each result before averaging. A weak joint, clipping, changed failure mode or disagreement across runs needs separate investigation. Zero interaction can coexist with two harmful main effects. The model proves no relationship to impact performance.

## NM3-006 — Pilot and purchasing hurdle

Blind three independent material lots and two operators per lot to coded mock conditions. Each operator runs two 16-site pressings per lot per method, yielding 192 joints per method. Randomize method order. Include single-factor changes, paired changes, blanks and deliberate tag challenges in separate documented trials. Record mix-ups, handling damage, repeat studies, elapsed labor and anomalous results. Treat lots and press cycles as replication units. Stop on undetected swaps, systematic fixture bias or no incremental advantage over loose pairs.

The FAA estimated $21.25 per airplane for identification across 152 US airplanes and $105,420 per affected window including $104,060 parts. Replacement quantity was unknown. Neither amount is an attainable saving from this proposal.

Illustrative first-year budget for ten change investigations assumes $3,000 tooling, 28 additional coupons per investigation versus four at $25 each, and $100 extra setup per investigation. Total increment is $11,000. At $4,000 net per avoided repeat, three of ten investigations must avoid a repeat to break even. Against 32 loose coupons with equal setup, only tooling remains, requiring $300 per investigation in measured incremental benefit. One avoided $4,000 repeat would cover that annual hurdle. At zero avoided repeats and equal labor the fixture loses $3,000. Obtain actual change frequency and repeat costs before fabrication.
