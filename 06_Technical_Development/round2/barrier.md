# W2-001 · Can the leak tester hide the defect?

**Investigating · 2026-12-28 · AI-generated bench hypothesis.** Test the fixture itself. Reject general claims on calibrated leaks, pressure decay or detecting water with air. No acceptance of aircraft hardware. See [independent patent challenge](barrier-challenge.md) and [mechanical revision](reciprocal.md).

## W2-002 · Dreamliner evidence

[FAA AD 2025-09-12, 90 FR 20373–4](https://www.govinfo.gov/content/pkg/FR-2025-05-14/pdf/2025-08346.pdf) addresses certain 787-8, -9 and -10 airplanes. The initiating hazard included water reaching electronics equipment bays. The action is inspection for missing, damaged or deteriorated sealant, moisture barrier tape or tape dams at specified tracks, with applicable follow-up. It does not prescribe a pneumatic seam test.

In the response on factory corrective actions the FAA traces missing sealing instructions to drawing consolidation in 2018. Boeing restored them and added a checklist and training. A waterline detector (INV-0017) alone misses that layer. First compare each applicable joint to its barrier requirement and closeout evidence. A process engineer would need to demonstrate a residual failure involving an apparently present but ineffective barrier before pursuing this particular use. The public record does not establish such a current failure or that Boeing uses a clamping leak head. Do not apply the AD cost table to a speculative factory tool.

A more plausible early customer is a fixture supplier. A stationary restraint can close a real leak. [US12429397, background](https://patents.justia.com/patent/12429397) describes this problem outside aviation and an existing porous countermeasure. Test a porous spacer first. Another route is to eliminate local contact and use a whole chamber. Abandon the fixture if either provides adequate sensitivity at comparable effort.

## W2-003 · Single-path calibration coupon

An etched shallow slit capped by a thin elastic roof joins fixed gas ports. A rigid carrier supports the perimeter. A common external land transmits fixture force to a captive selector. In loaded state B the force reaches a dry boss over a defined portion of the slit. In reference state A an equalizer carries the force through two flanking spring supports outside the slit. Keep the tubing, external shoe position and total compressive reaction fixed. Limit travel, verify both reactions and inspect optical gap independently through the transparent base.

    station          −d          0         +d
    A · bypass       F/2         —         F/2
    B · challenge     —          F          —
    coupon           spring    slit roof   spring
    gas path         inlet  →  single slit  →  outlet

Measure conductance in A, B, A after settling, at common measured differential pressure. Hold on slip, low open flow, excessive return error, disagreement with independent travel or saturation. A positive result means the fixture can mask this artifact. A negative result says nothing about an unmodeled defect. Total force and first moment still leave a second-moment difference, motivating R2-001. One slit avoids comparing two different leaks. The load change can still distort the surrounding structure.

## W2-004 · Model and falsification

[Run the standard-library model](../../scripts/round2_barrier.py) with python3 scripts/round2_barrier.py. Ideal laminar slit flow is Q = w h³ Δp / (12 μ L). A hypothetical 1 mm wide, 50 μm tall, 10 mm long slit with air viscosity 18 μPa s at 100 Pa gives 0.347 mL/min. Fractions c of height lost over f of length give normalized conductance g(c,f) = 1 / [1 − f + f/(1−c)³] by adding series resistances. Half closure over one tenth of the length leaves 0.588 of open flow. Half closure over four tenths leaves 0.263. No slip, entrance, gas storage, extra leak, capillary or surface effects modeled. [NASA NTRS 20170007409](https://ntrs.nasa.gov/citations/20170007409) found even gas-to-gas conversions failed for the tested elastomer permeation case. [NASA 20110023745](https://ntrs.nasa.gov/citations/20110023745) already studied multiple fractions of seal closure. [Path length study](https://doi.org/10.5731/pdajpst.2026-000121.1) and [flow-law comparison](https://doi.org/10.5731/pdajpst.2025-000065.1) are abstract-level challenges to transferring an ideal flow law.

Enumerate 31 closure levels (0.05 through 0.65 by 0.02), f = 0.1, 0.4, 0.8, height multiplier 0.9, 1, 1.1, drift ±8%, ±3%, 0, residual reference closure 0%, 10%, 35% of c, and independent reseat gain error ±15% or zero. The same scenarios recur for methods insensitive to a parameter. These counts are not probabilities. The invented challenge is g < 0.60. Baselines include a known rigid opening insensitive to squeeze, a nominal flexible artifact without individual calibration, full unclamp using the same slit with a persistent reseat offset and ideal reopening.

For paired observations report r = 2B/(A1+A2). Linear drift cancels at the midpoint. Hold for disagreement greater than 10% of mean A or r above 1.10. Unbounded screens flag r below 0.60. A bounded screen also holds an intermediate band. If the bypass retains at most fraction a of closure and nothing else changes, convexity of the resistance 1/g gives r ≤ a + (1−a)g. Hence a = 0.35 gives a conservative negative threshold of 0.74. For the separate reclamp comparator use 0.60/0.85 from its assumed gain floor. These limits require independent verification.

|Method|Flag / missed / held among 6,885 challenges|Nuisance / negative / held among 5,670 others|
|---|---:|---:|
|Rigid opening only|0 / 6,885 / 0|0 / 5,670 / 0|
|Loaded vs nominal|6,300 / 585 / 0|945 / 3,780 / 945|
|Reclamp same slit|3,915 / 216 / 2,754|216 / 2,997 / 2,457|
|Local shunt|3,888 / 243 / 2,754|0 / 3,402 / 2,268|
|Reclamp bounded|3,915 / 0 / 2,970|216 / 2,403 / 3,051|
|Local shunt bounded|3,888 / 0 / 2,997|0 / 2,538 / 3,132|
|Ideal external unloading|4,131 / 0 / 2,754|0 / 3,402 / 2,268|

**Adverse result.** Without holds around the threshold, the local shunt missed more challenges than reclamping. With bounds, both avoid modeled misses but shunting produces 108 more holds in total and 216 fewer nuisance flags. The repeatability assumptions drive the comparison. A trapped actuator leaving both reference states as compressed as B yields r = 1 even for g = 0.26. A parallel leak defeats the bound even with repeatable actuation, as the independent review shows. Use direct open-flow measurement outside the fixture when boundary conditions are repeatable.

## W2-005 · Claim attacks

|Public document|What survives scrutiny|
|---|---|
|[US11860065](https://patents.justia.com/patent/11860065), claims 1–5 and [USPTO Figs 1A–B](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11860065)|An in-capsule known leak on the work is old. The figure adds reference device 30. Claim 2 includes flexibility. No case for claiming a flexible in-situ master generally.|
|[US9869627](https://patents.justia.com/patent/9869627), claim 1, description before [Fig 2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9869627)|Pressure film between gasket and receiver plus pressure testing already addresses fixture contact. The text contemplates adding weight. Film plus a calibrated compliant leak is a strong alternative.|
|[US10473549](https://patents.justia.com/patent/10473549), claims 1, 12 and [Fig 1](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10473549)|Reference and test metering with a commonly pressurized internal zone address environmental effects. The proposed isolation changes a mechanical force path.|
|[US11774315](https://patents.justia.com/patent/11774315), claims 1, 5, 12|Concentric compression features and sensing stress and inspect a flexible lid. Loading a compliant wall and reading displacement are weak distinctions.|
|[US10845292](https://patents.justia.com/patent/10845292), claim 1|Core permeability measurements correct enclosure leakage during pulse decay. Distinguish removing flow by closing a path from adding flow by leaking to ambient.|
|[US12823679](https://patents.justia.com/patent/12823679), claims 1, 4, 5|Changing channel configurations is known. A single unchanged fluid path with switching confined to load transmission is the proposed constraint.|

An examiner can combine a known on-work reference, adjustable loading and direct motion sensing. A competitor can use a clear base and independent optical reader. No international clearance. The three linked original drawing sheets were inspected. US11774315 and US10845292 PDF transfers were incomplete, so those comparisons use claim text.

## W2-006 · Disproof before any development

Use dummy dry inserts and independent reference flow and displacement instruments. Compare precharacterized open flow, identical full release, porous backing, a no-contact chamber and switched loading at equal elapsed time. Seed a plugged line, reference lockup, bypass leakage, distributed contact, warped plate and viscoelastic return. Reject if reference recovery cannot be independently bounded, a blinded fault is reported negative, or simple release is equivalent. Liquid breakthrough and wetting demand a separate sacrificial panel study. No wet test in an aircraft or near electronics.

At 200 fixture qualifications a year, 6 minutes genuinely displaced at $100/h saves at most $2,000 gross per year. A $6,000 trial takes at least three years to recover at those assumptions before maintenance. This is unattractive without verified high volume or avoided retesting.

## W2-007 · Record

Filtered [public title screen](../../data/round2-screen.txt) for seal, leak, reference, test, calibration, permeation and contact. Justia US classes 73/40, 49.8, 49.2, 49.3, 38, 52 plus Inficon and Boeing. Rows contain class or assignee, page, publication and title. Reviewed selected claims and citation leads. NASA search “leak test seal” and Europe PMC “container closure integrity” with leak. Google Patents returned 503, Crossref 429 and ASTM F2338 landing page 403. No normative claim based on those pages.
