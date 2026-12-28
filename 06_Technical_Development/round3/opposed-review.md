# GR3-001 · Can two opposed gauges verify a hidden edge?

**Keep the split gauge as the baseline. Defer the mechanical differential.** Independent threshold decisions can reject one arbitrarily high bad channel if the other stays accurate. Agreement adds diagnostic information about unequal errors. A force-transmitting differential can defeat the very independence that supports that argument. This is a synthetic bench analysis, without aircraft process data or hardware results.

## GR3-002 · What does the differential actually check?

Use one coordinate increasing from P toward Q. Subscripts 1 and 2 denote the separate seating events. A and B are stored lengths. The same first edge x and the same second edge y are sensed by both channels for now.

```text
A = x − P₁                    B = Q₁ − x
a = A − (y − P₂)             b = (Q₂ − y) − B
a = x − y + (P₂ − P₁)        b = x − y + (Q₂ − Q₁)
a − b = A + B − (Q₂ − P₂) = (Q₁ − P₁) − (Q₂ − P₂)
```

Thus a live agreement test **cannot see any shared y error**. The same check can be made by comparing stored total length against redocked span, even before touching y. With the same y and perfectly transmitted readings, a split gauge can recover b from a and that span residual. This numerical equivalence does not reproduce the fault isolation of a second physical measurement.

If tips sample different places, add (xₐ − xᵦ) − (yₐ − yᵦ) to the last expression. Agreement now also depends on edge shape and local deflection. A real taper can mimic a stop shift, or cancel one. Define whether both tips must sense the same section. Two samples cannot establish the minimum over an unobserved width.

**Indistinguishable trials in mm.** Let P = 0 and Q = 100. First sense x = 52 and then y = 48.92. The observed overlap is 3.08. Now use true x = 51.72 with a shared 0.28 spacer at the first contact. Every measured length and check is unchanged while actual overlap falls to 2.80. Both channels clear 3.06. Alternatively move both stops +0.28 between events relative to stationary edges, without the spacer. Both estimates again rise by 0.28. Rigid translation of stops and work together is harmless. The dangerous motion is relative.

## GR3-003 · One bad channel can move the good one

Let the true overlap be t. When at least one reading r satisfies |r − t| ≤ e, requiring both readings above m + e guarantees t > m. The agreement test is unnecessary for that implication. This e must cover the **entire** valid channel including both contacts, storage, redocking and gate actuation. Two separate per-reading errors of ±e could cost 2e in subtraction. For healthy channels independently bounded by e, their difference can reach 2e. An agreement band of 0.020 with e = 0.060 can therefore hold valid pairs unless a tighter differential bound is justified.

The following conditional counterexample applies when the thresholds sense loaded tongue positions. Give each tongue reflected spring stiffness k about its unloaded reading u or v. Bridge the readings with a differential that resists disagreement with effective stiffness K, referred to the same coordinates. Static equilibrium minimizes

```text
[k(a − u)² + k(b − v)² + K(a − b)²] / 2
(a + b)/2 = (u + v)/2
a − b = (u − v) k / (k + 2K)
```

For true 2.95 and one +0.30 fault, u = 3.25 and v = 2.95. At K = 8k, equilibrium gives a = 3.10882 and b = 3.09118. Both exceed 3.06 and their gap 0.01765 is inside 0.020. The original good channel would have blocked release. This example assumes compliant supports and finite coupling. A low-force displacement pickup or a comparator sensing force could behave differently.

**Design gate.** Latch two local pass decisions independently before bringing a check mechanism into contact. Keep each veto physically effective even if the comparator jams. A common reset must erase both on contact loss. A comparator reading already latched bits cannot detect numerical disagreement, so preserve separate coordinates for any subsequent comparison.

## GR3-004 · Public patent challenge

|Reference|Claim-level analogy and limit|
|---|---|
|[US8468706](https://patents.justia.com/patent/8468706), claim 1|A benchmark pin locates one hole, a movable test member locates another, and a perpendicular slider presents a receiving slot at the specified center distance. Slot half-width equals half the member width plus permissible error. Successful entry qualifies the distance. A physical clearance gate for a measured position is already explicit here. Its reference is a fixed specification.|
|[US6473987](https://patents.justia.com/patent/6473987), claims 1, 2 and 4|Vacuum chucks grip a wafer. A calculator differences measured chuck position from a standard. Claim 4 places sensors 180° apart to obtain paired thickness measurements compensating axial wobble. This combines opposed readings with a reference subtraction. The objective is compensation for tilt rather than a two-channel veto.|
|[US4941269](https://patents.justia.com/patent/4941269), claim 1|Opposed lever contacts on a C-block, unequal spring biases, arm-mounted measuring devices and a mechanism for opening the contacts. Direct mechanical comparator precedent with shared support and no redocking step in this claim.|
|[US6505414](https://patents.justia.com/patent/6505414), claim 1|Opposed spindle and anvil, biaser, release, indicator drive and seal. The description explains master substitution and warns of soft workpiece deformation under measuring force. It supplies a familiar component comparator without two retained stop lengths.|
|[US8531182](https://patents.justia.com/patent/8531182), claim 1|Three 120° magnetic sensors around a pivoting magnet give position and “generate a check value by summing” the signals or representatives, with a fail-safe signal past threshold. A geometric sum that removes the measured variable is a known redundancy strategy. Different magnetic geometry and electronics.|
|[US11733024](https://patents.justia.com/patent/11733024), claims 1 and 6–9|Subsidiary circuits derive angles from different sensor subsets. Claim 7 compares to identify a faulty sensor, claim 8 adds majority voting and claim 9 uses two comparator circuits. Two opposed tongues cannot vote out a fault. This is magnetic rotation sensing.|
|[US7353608](https://patents.justia.com/patent/7353608), claims 1 and 3|A common input gear drives multiple angular sensors. A jammed secondary path can break away to preserve the others. Claim 3 specifies a controlled-penetration laser weld. Mechanical fault isolation is already a recognized problem. Continued sensing after a jam has a different objective from retaining a veto.|

Starting with [Jones's transferable length](transfer-art.md), mirror two gauges onto opposite stops and use the summed-position check of US8531182 to identify a disturbed reference. The transverse slot of US8468706 supplies a direct mechanical way to test that residual by aligning a window on one output with a tab on the other. A chamfer or excessive insertion force could drag the tab inside. An engineer trying to detect slippage has a concrete reason to do so. The claims checked do not establish the exact passive two-stage layout. This selective US search included [33/706](https://patents.justia.com/patents-by-us-classification/33/706), [33/831](https://patents.justia.com/patents-by-us-classification/33/831) and [324/207.16](https://patents.justia.com/patents-by-us-classification/324/207.16). It supplies an engineering combination challenge only.

## GR3-005 · Decision experiment

Compare two ordinary independent transfer gauges with the same threshold and recorded difference against the proposed linked device. Repeat the one-channel fault above on both sides. Measure each tip before, during and after engaging the differential with an independent reference. Sweep preload, stroke reversal and one jam. Add the shared spacer, common stop drift and a tapered coupon. Keep the true work coordinates independent of both stops.

Reject any linkage that turns one veto into a clearance. If common faults are in scope, require a separately registered work witness or leave the result unresolved. A third reading of the same obstructed edge cannot resolve the spacer example. Only pursue hardware if it preserves vetoes and demonstrates fewer pairing errors or shorter recovery time than the split gauge at equal detection. No such advantage has been demonstrated.
