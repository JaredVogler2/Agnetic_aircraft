# M2-001 · A countersink foot that checks its own support points

**Awaiting experimentation · 2026-12-28 · AI concept.** Cross-program bench tooling. A machine-shop or supplier pilot could use inexpensive unpowered mock hardware. No evidence of a particular 787 production defect or an approved change to an aircraft process. Related to INV-0013, but this measures seating of the tool's depth reference independently of chip capture.

## M2-002 · Problem and mechanism

A depth-stop foot can sit on a trapped particle or a raised surface feature. Three contact lands still define a plane, so a tool can appear stable while its reference has shifted. A check that the foot is square to its own spindle cannot exclude that case. [Boeing US5848859](https://patents.justia.com/patent/5848859) describes workpiece deflection and local normality in aircraft drilling. [US5161922](https://patents.justia.com/patent/5161922) discusses chip interference with a different depth-sensing arrangement. These support the general metrology problem. Neither establishes how often a particle under a foot creates costly rework. Cleaning and visual inspection remain the first competitors.

**Proposal.** Put three fixed load-bearing lands around a nonrotating test foot. At each land a small two-ended rocking bridge straddles the land tangentially. Its central opening clears the fixed land, which alone carries the intended stop load. The two lightly sprung feeler tips contact the workpiece at equal distances either side. A flexural pivot lets the bridge follow local slope. A second flexure translates its midpoint relative to the fixed land. A lever on that translating support moves a contrast mark past a stationary window. The lever reads translation, not rocking angle. A contaminant lifting the land moves the mark one way. A contaminant lifting either feeler moves it the other way. An unloaded mark outside the central band provides a reset check.

```text
Local tangential section, one of three repeated sectors

           nonrotating load frame ───────── fixed window
                     │                ↑       ↑
                     │          flexure ─── lever mark
                     │                ↕
        rocker ──────┼────────────── pivot (offset in depth)
            ↓    fixed land     ↓
          feeler     ↓        feeler
    ────────●────────■──────────●───────── coupon
           −s        0         +s

The bridge forks around the land. There is no sliding pin through it.
```

Use one continuous flexure insert with three independent sectors, a rigid load frame and a transparent captive cover. No springs, balls or loose pins in the work zone. Three moving bridge regions in one insert still entail fatigue, cleanability and potential fragment hazards. Begin at enlarged scale with an unpowered dummy cylinder on an instrumented flat plate. Require an independent capture feature, force limits, full return to the unloaded mark and checks against a flat master. Miniaturization and a sight line to every window are unresolved. The concept does not control the spindle, distinguish debris from real geometry, measure cut depth or certify seating.

## M2-003 · Why the geometry matters

Let z(x) be height under the three contact points in a tangential section. Ideal signed output before amplification is

    e = z(0) − [z(−s) + z(+s)] / 2

A constant height and linear slope cancel. A centered hard particle of thickness t gives e=t. A single particle of the same thickness under a feeler gives e=−t/2. A wide uniform film covering all three points gives zero. A smooth curvature of radius R contributes approximately ±s²/(2R). In a mock equilateral three-land support, raising only one land by t shifts the plane at its center by t/3. This is purely geometric and does not predict finished hole quality.

| Synthetic example | e at s = 2 mm | Implication |
|---|---:|---|
| Flat plate, slope 0.03 alone | 0 μm | Common inclination cancels |
| One fixed land raised 60 μm | +60 μm | 20 μm ideal center shift across the three lands |
| One feeler raised 60 μm | −30 μm | Reference may be fine despite alert |
| Smooth radius 500 mm | about ±4 μm | Possible nuisance contribution |
| Smooth radius 50 mm | about ±40 μm | Geometry alone can dominate |
| Film under all three local contacts | 0 μm | Unobservable by this mechanism |

A 10× ideal lever maps 30 μm to 0.3 mm, demanding a close readable window. With 0.2 mm total arm-length mismatch and slope 0.03, the simple unweighted midpoint model incurs 3 μm residual. For illustrative independent 5 μm uncertainty at each contact, the combined standard uncertainty is 6.1 μm. At three standard deviations, plus 4 μm curvature and 3 μm bias, a 30 μm effect has less than 5 μm margin. Neither 5 μm repeatability nor this gain has been demonstrated. A true centered pivot must be modeled using actual contact distances. Uneven loading may bend the coupon enough to reverse the indication.

## M2-004 · Direct competitors and claims

The [Cleaveland CT360](https://www.cleavelandtool.com/shop/ct360-micro-stop-countersink-cage-with-nylon-foot-155) and [CT365](https://www.cleavelandtool.com/shop/ct365-micro-stop-countersink-cage-with-needle-bearings-and-nylon-foot-154) list threaded nylon feet and approximately 1.01-inch outside bottom diameters. Listed prices on collection were $43 and $55, both pages also stated unavailable. These provide size and cost pressure only. They do not establish OEM suitability or enough clearance for an insert.

| Record | Existing mechanism | Threat to this concept |
|---|---|---|
| [Boeing US5848859 cl. 1](https://patents.justia.com/patent/5848859) | Swiveling pressure foot, orientation gauges and repositioning via controller | Measuring a foot relative to a tool is old. Here each fixed land is compared locally to two neighboring contacts. |
| [Airbus US8025467 cl. 1](https://patents.justia.com/patent/8025467), publication 20080247833 | Ball-and-socket front surface follows curved surfaces while setting depth | Whole-foot compliance could solve a different cause of false seating more simply. It does not require three independent local signed readings. |
| [McDonnell Douglas US5947654 cl. 1](https://patents.justia.com/patent/5947654) | Telescoping sleeve with projecting finger and combination drill/countersink | Projections in a nosepiece are old. Probe contacts alone provide little differentiation. |
| [Boeing US5051933 cl. 1](https://patents.justia.com/patent/5051933) | Compares a sampled aerodynamic surface point with the line through its neighbors | Strong direct attack on the mathematics. Reject any broad three-height comparison claim. |
| [GM US7275331 cl. 1](https://patents.justia.com/patent/7275331) | Pivoted lever with feeler indicates relative flushness of vehicle panels | Mechanical indication of relative height is conventional. |
| [US5161922 cl. 1](https://patents.justia.com/patent/5161922) | Electronic disk-position sensing and feed control on a microstop | A shaft travel monitor can still inherit an incorrectly seated base. |

**Narrow claim to investigate.** A nonrotating depth-reference foot comprising plural rigid lands and, at each land, a rocking fork with opposed feelers straddling that land, the fork having a translating pivot coupled to a signed indicator referenced to the land, with the principal stop load bypassing the fork. A subordinate limitation could place three independently returning forks in a single captured flexure insert with unloaded-state witness windows.

The strongest combination joins the known nosepiece, neighboring-point comparator and flushness lever. A standard three-point curvature gauge or a close prior flexure design could collapse the remaining distinction. An ordinary hard blank used with an independent surrounding dial comparator is a direct design-around. A simpler substitute is to clean, reseat and repeat. A credible non-obviousness argument would need an unexpected reduction in observer errors, contamination sensitivity or size at comparable repeatability. No such evidence exists.

Search log — Justia US classes 408/241S, 241G, 112–116, 13, 14, 10 and 72R pages 1–3 and 33/533–546 pages 1–2. Filtered titles for countersink, normality, squaring, alignment, curvature, flatness, waviness and flushness. Reviewed selected US claim texts, specification passages and supplier pages. Remaining searches include mechanical skidded profilometers, differential bridge gauges, flexure pivots, chip detection at machine-tool seating faces and contact-sensing fixtures. Legal status, other claims, international families and drawings unresolved.

## M2-005 · Cheapest disproof and economics

1. Instrument one oversized, stationary sector. On a reference flat, independently place certified thickness shims beneath the fixed land, either feeler and all contacts. Sweep tilt and repeat after reversal. Blind the reader to placement. Terminate if the sign changes under reversal, the mark sticks or the three-sigma noise plus geometric bias exceeds the target effect.
2. Only after that gate, compare a full three-sector mock with a plain cleaned and reseated foot and a separate dial comparator. Use three operators, three geometries (flat, gentle, tight), four support states (clean, one lifted land, one lifted feeler, broad film) and five randomized repeats. This yields 180 placements per method. Capture independent center shift, false holds, missed shifts, time, marking and fragment retention. Analyze film separately as a known blind spot. No live cutter or aircraft.
3. Reject if a plain reseat performs as well at equal time, if any insert sheds or mars the surface, or if actual needed surfaces require curvature correction beyond the local mechanism. Never treat an unflagged reading as clearance to proceed.

Synthetic break-even example — assume a $100 incremental insert used 2,000 times and three added seconds per use at $90/hour. Added cost is $0.125 per check before maintenance. With $50 avoidable cost per true event, at least one additional prevented event per 400 checks is needed to break even, assuming no false holds. At one $5 false hold per 50 checks, the threshold rises to 0.45% of checks. No event rate or cost verified. Pricing an entire $5,000 bench project over the same 2,000 checks would add $2.50 per use. Defer tooling investment until a repeatable seating error and a realistic denominator are documented.
