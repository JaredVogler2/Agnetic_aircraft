# M4-001 · A stationary depth stop with two independent seating checks

**First experiment to fund, conditional on a real seating problem. No filing recommendation.** A small raised spot can lift one of three rigid lands under a depth stop without making the stop wobble. Before considering powered machinery, ask whether an unpowered depth-reference foot can reveal that lift on a curved coupon without a part-specific surface map. This is a cross-program manufacturing hypothesis. No public evidence establishes its incidence on the 787, the need for a particular threshold, or Boeing purchasing intent.

[Problem and comparator products](tooling.md) · [First patent attack](foot-art.md) · [Second patent attack](foot-review.md) · [Drawing](../../08_Engineering_Drawings/M4-sector.svg) · [Reproduction](../../scripts/round2_transfer.py)

![Kinematic concept showing two unloaded measuring forks and one load-bearing land](../../08_Engineering_Drawings/M4-sector.svg)

## M4-002 · The narrow mechanism

Build **one stationary sector** first. A rigid land transmits the stop load directly to the housing. Two nested, lightly biased fork rockers surround the land on independent translating flexures. Each has two opposing rounded tips on one tangent line. The land stays fixed in the frame. Relative to it, the inner pivot follows the average height A of the contacts at ±s, the outer pivot follows B at ±λs. Use a floating bar coupled by flexure hinges to the pivot carriages. The outer carriage drives one end. The inner drives an intermediate point one pitch p away. Read a free overhang another bp away against a mark fixed to the land. Allow lateral accommodation to prevent binding. A mechanical or optical magnifier outside the contact zone can read the motion.

The overhang position is (1+b)A−bB. Compare that point with the height C of the land. Set b = 1/(λ²−1). Preserve rocker rotations independently of translations, for example with equal-length pointers and local scales attached to the translating carriages. Compare angles, rather than raw tip differences, to cancel a common tilt. The angle mismatch is an **inconsistency alert**, not a measurement of land lift. The ideal model assumes small rotations, centered equal-arm pivots, no lost motion, point contacts and no load transferred from the measurement linkage into the rigid stop path beyond negligible sensing forces.

For λ = √2 both readout pitches are equal. Then H = C−2A+B. A rigid isolated center step of height t gives +t. If the same step also covers both near tips but neither far tip, H = −t. If it reaches just one near tip as well as the land, H = 0. The rotation difference can reveal that asymmetric case. A symmetric profile raising both near tips by t/2 hides in both outputs. A film lifting every contact is also invisible. Hold on either positive or negative departure, loss of reset, overload or a fouled feeler. Never clear a surface on this indication alone.

**Why choose this ratio?** For equal independent contact noise σ, the variance of H is σ²[1+((1+b)²+b²)/2]. The smaller absolute response across the two centered, sharp step classes is t min(1,b). The ratio of that smaller response to noise increases up to b=1 then decreases. This follows by differentiating its square b²/(1.5+b+b²) below one and 1/(1.5+b+b²) above one. Hence √2 is the best ratio for this deliberately restricted objective. It is *not* a universal optimum. At λ=2 the wider step contributes only −t/3 but noise amplification falls from 1.871 to 1.394. With independent 4 μm contact noise, the centered worst-case 30 μm signal rises from 1.79 to 4.01 standard deviations under the ideal model. Neither noise nor effect size has been measured.

## M4-003 · Competing designs and the first failure

[M3 single-sector comparison](../../scripts/round2_foot.py) calibrates each gate at the empirical 99th percentile of 4,000 separate clean cases. The synthetic tangent profile has tilt ±60 μm and quadratic coefficient ±40 μm at s = 2 mm. Independent normal contact noise has 4 μm standard deviation and coordinate errors have 0.005s standard deviation. A local map baseline knows the quadratic coefficient with independent 2 μm normal error. Each step is 30 μm. Counts are alerts among 4,000 further synthetic placements per row. They measure one sector under these assumptions only.

|Scenario|Single ±1 mm|Single ±2 mm|Mapped ±2 mm|Two spans ±2/4 mm|Two plus angle|
|---|---:|---:|---:|---:|---:|
|Clean|25|41|38|32|41|
|Center alone|3,702|1,270|3,994|3,984|3,977|
|Patch out to 1.2 mm|32|1,227|3,996|3,991|3,986|
|Patch out to 2.2 mm|28|54|51|751|640|
|Film|28|44|43|45|58|
|Speck at +4 mm only|38|51|38|159|1,499|

A known map is excellent for small localized contamination. A speck beneath a feeler can trigger an inspection even when the load land is clean. This is nuisance cost and should never be counted as a prevented bad hole.

[Span sweep](../../scripts/round2_span.py) varies λ from 1.25 to 2.5 with fixed inner reach. At √2, retaining the angle channel changes center-plus-one-neighbor alerts from 46 to 3,724 out of 4,000. Symmetric half-height neighbors reduce those to 34, near clean behavior. A larger stationary shoe could add a third rocker at 2s, reusing the √2 pair in a second equal-pitch bridge. [The seven-contact comparison](../../scripts/round2_ladder.py) gave 2,467 alerts on 3,000 large centered steps with both bridges and both angle channels, versus 2,627 with the outer bridge and its angle alone. Reject that extra hardware for now.

## M4-004 · Fixed-envelope transfer challenge

The first sweep allows different outer diameters and defines some artifacts by which tips they reach. A second [seeded study](../../scripts/round2_transfer.py) keeps the far tips at ±4 mm. Use 4,000 clean training draws and 4,000 fresh draws per test class. Synthetic 30 μm sharp plateaus have half-width uniform from 0.4 to 3.8 mm and center offset uniform over that half-width in either direction. Rounded profiles have centered Gaussian shape with the same range of half-height radii. At 4 mm the uniform tilt and quadratic coefficients are ±120 and ±160 μm. Shifted profiles add cubic and quartic terms of ±12 and ±16 μm and increase coordinate error from 10 to 40 μm standard deviation. The step is applied at nominal stations. The placement perturbation affects only the underlying smooth surface, so this omits edge-crossing errors.

The angular signal in length units is far right minus far left minus λ times the corresponding near difference. Rescale it by the ratio of ideal height to angle-channel noise, then threshold the larger absolute output. Freeze a separate training gate per ratio. Counts below include **every clean alert**. The same random inputs are used across ratios. Ratios were explored on this grid so no independent efficacy estimate follows.

|λ|Clean|Sharp|Rounded|Shifted clean|Shifted sharp|Shifted rounded|
|---|---:|---:|---:|---:|---:|---:|
|1.25|41|1,859|942|140|1,939|1,091|
|√2|34|2,765|1,510|146|2,771|1,555|
|1.65|36|3,108|1,654|166|3,133|1,740|
|1.80|37|3,129|1,617|160|3,139|1,709|
|2.00|41|3,098|1,537|153|3,086|1,627|
|3.00|34|2,662|1,058|81|2,716|1,175|

**Do not lock in √2.** At λ=1.8 the sharp step alert rate was 78.2%, just 31 alerts above λ=2 in 4,000 cases. More than half the rounded bumps escaped. With changed shape and placement error, the clean alert frequency rose to 4%. At three independent sectors a 4% sector rate implies 1−0.96³ ≈ 11.5% shoe alerts. Real correlations and the cost of rechecks are unknown. A ratio with equal worst-case sensitivity across two ideal widths is interesting only for discrete, characterized coverage classes.

## M4-005 · Hardware feasibility and bench gate

The smallest test is a *single unpowered oversized sector*, with a monolithic fixed land and captive, compliant rocker insert. Use a calibrated flat and removable stepped gauge blocks outside production. A 4 mm outer reach at √2 leaves 1.17 mm between adjacent tip centers in an ideal miniaturized design. Two 0.5 mm diameter tips leave only about 0.67 mm edge clearance. With s = 2.83 mm, a coefficient error Δb=0.01 at 160 μm outer quadratic sag gives about 0.8 μm height bias. A 10× readout maps 20 μm to 0.2 mm. Measure parasitic motion, wear, sticking, reading resolution, lost motion and probe force before attempting that scale. Contact width, surface roughness, lateral slip and lever compliance could overwhelm the model.

1. Make a projection-only surrogate with independent metrology. Fix kinematics before making the mechanical lever. Blind the operator to contamination. At equal time compare a clean and reseat, an independent mapped comparator, a commercial air-gap instrument on an isolated clean bench, and the proposed linkage. Include a synthetic blocked-port case only on the bench.
2. Use 3 radii × 3 independently fabricated replicas × 8 states × 3 operators × 2 randomized reseats = 432 placements per method. States are clean, center, symmetric intermediate, asymmetric, tapered, broad, feeler-only and no-return. Hold out one replica per radius. Analyze repeated placements as clustered observations. Record true center shift independently. Predefine the severity of a meaningful shift from a documented use case before unblinding. Do not use the simulated gates.
3. Stop on any shedding, marking, jam indistinguishable from agreement, or missed severe seeded shifts. Stop if the simplest comparator achieves equivalent detection at equal time and clean alert rate. A 30 μm shift of one land need not be a 30 μm center error. Any future work would need a multi-land force and deflection study and independent process approval.

The [M2 example](tooling.md) costs $0.125/check before false holds. With illustrative $5 reviews, 4% false holds and $50 net benefit per truly avoided event, break-even is (0.125+5×0.04)/50 = 0.65% additional avoided events per check. At 11.5% false holds the threshold becomes 1.4%. These are deliberately adverse examples. No plant data support them. A three-land design might cost more. Require a public or authorized nonconfidential event denominator before investing.

## M4-006 · Claim sketch for attempted invalidation only

An unpowered stationary depth-reference attachment comprising a housing with a fixed load land, two independently rocking and translating fork members each straddling that land at a different opposed contact spacing, a floating beam coupled to the translating pivot supports with a free overhang read relative to the fixed land, and a rotation comparator referenced to both fork members independently of translation, the primary stop reaction passing through the land separately from the measuring members.

Dependent alternative 1 uses equal pitches from outer linkage to inner linkage to readout, with outer-to-inner contact radius ratio √2. Alternative 2 captures both forks in one removable insert with a stop-limited unloaded indication outside the seated band and a mechanical witness for independent return of each pivot.

A profile filter plus an ordinary lever can plausibly produce this result. The position of each tip, flexure preload and link gains require manufacturing tolerances. No working prototype, validated novelty, human inventorship determination, claim clearance or application is represented. This is AI-generated engineering analysis dated 2026-12-28. Reconsider only with an advantage over independent electronic measurement or a standard seating check. See the [claim-level challenge](foot-art.md) and [linkage search](foot-review.md).
