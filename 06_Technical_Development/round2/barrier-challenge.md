# W2X-001 · Can the test head hide its own reference leak?

**2026-12-28 · Awaiting Evidence.** Independent challenge to [W2](barrier.md) and [its synthetic model](../../scripts/round2_barrier.py). Reject broad claims to discovering that a fixture closes a defect, or comparing an artificial leak with and without support. Both are in the public record. The remaining question is whether switching where the same reaction goes, without disturbing the sealing perimeter, isolates local slit closure better than simpler contact relief.

## W2X-002 · The most damaging disclosure

[US10895514, claim 1, Example 1 and Table 3](https://patents.justia.com/patent/10895514) describes vacuum-driven wall contact compressing a vial closure and corrupting the measured helium leak rate. Positioning features separate from the chamber seal prevent contact. The specification compares artificial leaks made with 10 μm wire in 50 mL vials. It reports mean readings of 7.76 × 10⁻⁶ without positioning and 1.00 × 10⁻⁵ mbar·L/s with positioning. In row 6, 5.90 × 10⁻⁶ versus 1.50 × 10⁻⁵ crossed the authors’ decision threshold. **Rows 3, 5 and 10 move the other way.** Row 1 is censored in the available rendering. Treat the averages as patent-reported observations. Do not transfer their threshold, gas, effect size or direction to aircraft seams.

An examiner can start here with a known artificial fault, a fixture-induced false negative, a separate support and comparative leakage data. A flat coupon and a third reading for drift rejection may be ordinary test engineering. Claim 1 specifies a chamber, fluid outlet and positioning means preventing closure contact. International lead PCT/EP2018/074731 has earliest listed priority September 14, 2017.

## W2X-003 · Claim and specification challenges

| Public disclosure | Feature supplied | Implication for a stationary slit coupon |
|---|---|---|
| [US12429397](https://patents.justia.com/patent/12429397), background and claims 1–3, PCT/US2018/053109 | Rigid restraining plates can seal defects in flexible material. The background identifies porous interlayers as a remedy. Claim 1 tests vacuum decay with a reference tank and channeled inner walls. | Run a porous pad and a clearance recess as controls. If either preserves leakage and adequate restraint, a selector may add little. |
| [US11860065](https://patents.justia.com/patent/11860065), claims 1–2 | Single known pinhole, peripheral mounting around a larger opening, thin annular adhesive seal and optionally flexible base | A known leak on flexible stock is already available. Characterize the mechanically responsive slit over load and time. |
| [US7892496](https://patents.justia.com/patent/7892496), claim 1 | A protruding compression member driven by a thermal bend actuator pinches a membrane against an opposing microchannel wall | Selectively closing a compliant roof is familiar. Verify the selector alone does not pinch or lift the roof. |
| [US12416542](https://patents.justia.com/patent/12416542), claims 1 and 4 | A membrane abutment is removed after a dwell. The membrane profile can be measured while container deformation continues. | Local release under maintained global deformation is known. Global deformation does not establish a matched support reaction or fixed plumbing. |
| [US4649740](https://patents.justia.com/patent/4649740), claim 1 | Corresponding loads at corresponding positions and directions, two thickness readings and a leakage comparison | Repeated matched load comparisons are weak differentiators. The measured variable here is package thickness. |
| [EP2434264A1](https://data.epo.org/publication-server/rest/v1.2/publication-dates/20120328/patents/EP2434264NWA1/document.pdf), claim 1 and Fig. 1, p. 13, and [US9146149](https://patents.justia.com/patent/9146149), claims 1–3 | The German EP application shows weight 123, lever 120 and parallel-guided coupling 124. The US grant uses a load-receiving fulcrum and describes two flexure pivots in claim 3. | Calibration loads can be coupled into a measuring mechanism and disengaged in place. These separate references supply mechanical building blocks. Neither reviewed claim specifies matched spatial moments across leak-test states. |

The strongest combination is the vial positioning comparison plus controlled local release, a compliant pinch element and a calibration coupling. A competitor can support the head independently and withdraw a central pin. Performance against that simpler arrangement is decisive. No single-document anticipation finding or freedom-to-operate conclusion follows.

## W2X-004 · Two false negatives despite a repeatable return

For closure c and loaded length fraction f, the model uses resistance R(c) = 1 − f + f/(1 − c)³ and normalized conductance G = 1/R. If the shunt leaves at most a fraction a of the loaded closure, convexity yields R(ac) ≤ 1 − a + aR(c). Thus G(c)/G(ac) ≤ (1 − a)G(c) + a. For a = 0.35, any pure-slit result with G(c) below 0.60 must have ratio below 0.74. This requires nonnegative closure, a fixed affected length and no other flow path.

The following arithmetic uses the script's conductance and classification functions with identical before and after shunt values. A background term adds conductance to both measured states. These are counterexamples beyond the original grid, with synthetic thresholds only.

| c | f | a | Background | Slit loaded | Slit shunted | Measured ratio | Bounded rule |
|---|---|---|---|---|---|---|---|
| .28 | .40 | .35 | 0 | .598203 | .873320 | .684975 | Hold |
| .28 | .40 | .35 | .20 | .598203 | .873320 | .743676 | Miss |
| .40 | .40 | .80 | 0 | .407855 | .534149 | .7636 | Miss |

In the second case the residual closure assumption holds. A constant parallel leak still erases the warning. In the third, two repeatable shunt readings share the same residual compression. Agreement cannot verify unloading.

Measure parasitic flow in each state with a separately occluded inlet to the **slit branch only** while preserving guard pressure, clamp and perimeter. If measured loaded and shunted conductances are L and S, a conservative lower ratio is (L − maximum loaded background)/(S − minimum shunted background). Require strictly positive corrected intervals and include measurement error. If blocking changes the leakage network, or the worst-case lower ratio does not clear the bound, withhold a negative result. Instrument roof displacement independently to test the residual limit.

## W2X-005 · A design change worth challenging

A centered force F and two forces F/2 at ±d have the same resultant and centroid. Their second spatial moments about the slit differ by Fd². A bending-sensitive platen or sealing land can therefore change the reading even when load cells report exactly the same total. A candidate selector uses **five captive contact lands beneath one stationary platen**.

| State | −2d | −d | Slit roof | +d | +2d |
|---|---|---|---|---|---|
| Shunt | 0 | F/2 | 0 | F/2 | 0 |
| Load | F/8 | 0 | 3F/4 | 0 | F/8 |

A linked equalizer divides the loaded reaction 3:1 between the roof and an outer rocker. A selector transfers the entire shunted load to the inner rocker. Keep all motion on the dry side. Both states have resultant F, zero first moment and second moment Fd². For an unwanted cross-response describable by a smooth quadratic influence function across the five lands, the weighted background cancels. The intended local roof response must remain spatially distinct. The fourth moments differ by 3Fd⁴. Edge bending, unequal contact widths, hysteresis and friction can dominate. The loaded roof receives only 75% of F. Calibrate actual roof force and challenge transfer to the real fixture pressure distribution.

**Narrow question for counsel.** Does a stationary leak-reference selector with independently verified, equal low-order reaction moments suppress a false flow signature from the sealing land while preserving a calibrated local collapse? Matching moments is standard mechanics. A benefit that disappears against an ordinary relief groove or independently sprung pin would defeat the commercial case.

## W2X-006 · First experiment and kill conditions

Use a rigid-roof twin with identical land geometry as a sham, a compliant coupon and a slit-branch-blocked control. Randomize simple two-support and five-land selectors at matched measured roof load across two backing stiffnesses and centered versus offset seating. Measure individual land reactions, perimeter flow, roof travel, pressure on both sides and settled through-flow. Include direct independent unloading, a porous interlayer and a fixed clearance groove. Reverse the order of the three-state cycle to expose creep. Check switching with zero externally applied pad load for actuator-induced motion.

Stop if the sham changes enough to move the decision across a threshold, the residual fraction cannot be bounded, or the extra lands fail to reduce sham response beyond measurement uncertainty. Reject the fixture as a proxy if coupon compliance does not bracket representative mock barriers. No aircraft disposition follows.

**W2X-007 · Scope.** AI-generated critique and arithmetic only. Public Justia title screening included US classes 73/52, 73/49.1–49.3, 73/40, 251/4, 251/7, 251/9 and weighing instrument assignees. Searched package compression, leak masking, reference defects, calibration weight coupling and pinch valves. Followed the US9146149 citation to the official EP publication and inspected the drawing. Priority chains, current claim status, other languages, industrial tooling manuals and calibrated force-diversion standards remain open. [Independent EPDM seal modeling](https://doi.org/10.3390/polym15143073), reviewed at abstract level, identifies roughness and prestress effects. It does not validate a thin-slit model of a barrier seam.
