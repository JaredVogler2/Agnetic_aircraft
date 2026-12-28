# G3-001 · Two independent ways to remember a hidden edge

**Keep separate readings. Reject a rigid agreement linkage.** A hidden edge could be recorded before the next piece obscures it. When one stored reading slips, an independent reading from the other side can block false clearance. A stiff comparator can pull a bad reading and a good one toward each other. The gauge then creates its own apparent agreement.

[Prior gauge](../round2/memory.md) · [Independent mechanical review](opposed-review.md) · [Patent screen](patentability.md) · [Model](../../scripts/round3_gauge.py) · [Schematic](../../08_Engineering_Drawings/G3-opposed.svg)

## G3-002 · What is physically different?

Two removable transfer bars have separate seats at stops P and Q on an inert flat mockup. At the first event each follower contacts the same edge x from a different reference. Store A = x − P and B = Q − x on the two bars by separate brakes. Confirm each driving follower returns clear. Remove the original setting carriage. When the second edge y is presented, dock each bar back onto its own stop. A local tongue at each bar compares the new position with its frozen reference. The two overlap estimates are a = A − (y − P) and b = (Q − y) − B. A displacement of the removed carriage is immaterial if the stops stay fixed to the work.

![Two independent gauges at the first and second seating](../../08_Engineering_Drawings/G3-opposed.svg)

In the preferred mock comparison, each tongue independently latches a local veto before the outputs interact. Two captive flags in separate planes cover different parts of a common display. Each must withdraw fully on its own local result for the entire indication to be visible. No force from one flag should travel through the other tongue. A return stroke must cover the display before clearing the results. Each failure to re-seat, identify the original stop, establish the edge, check separation or preserve the trial ID invalidates the pair. Use separate readouts and a recorded log as the cheaper baseline. Neither an aircraft design nor a proposed production release method.

**What it cannot tell.** If a strip is absent or an operator touches the same wrong surface twice, two consistent readings can be worthless. The [787 cargo liner record](presence.md) concerns possible missing tape. There is no public evidence in that record of a short splice, shared pin, particular overlap requirement or need for this instrument. Only investigate the gauge if an actual sequential measurement problem is documented.

## G3-003 · One bad channel

Let m be the required minimum and e the largest absolute error in a healthy *complete* overlap estimate. If at least one channel remains healthy, requiring **both readings > m + e** implies that the true overlap exceeds m. Averaging loses that protection. Checking agreement may expose a fault, although a reading at the wrong edge can affect both channels equally.

Run `python3 scripts/round3_gauge.py`. The first grid uses m = 3.00 and e = 0.03 in synthetic mm, with both channels independently taking errors from −0.03 to +0.03 by 0.01. True values are 2.80, 2.95, 3.00, 3.05 and 3.20. Each of seven scenarios has 245 combinations. Each cell below counts false clearances among the 98 strictly short cases. Values exactly at the limit are excluded from both error counts. These are constructed challenges. There are no measured incidence rates.

|Injected measurement bias|Rail alone|Rail plus prior fork|One redocked bar A|Average of bars|Both must clear|Both plus agreement|
|---|---:|---:|---:|---:|---:|---:|
|None|0|0|0|0|0|0|
|A slips +0.28|98|0|98|49|0|0|
|B slips +0.28|0|0|0|49|0|0|
|Old carrier moves +0.28|98|98|0|0|0|0|
|Shared edge bias +0.28|98|98|98|98|98|98|
|A +0.28 and B −0.28|98|0|98|0|0|0|
|A +0.28 and B +0.25|98|0|98|98|84|77|

Each row injects the listed bias in addition to the two bounded errors. The rail observes path A and follows its carrier. Its ideal fork always catches relative A slip exceeding 0.02 and moves with the rail. It cannot see an erroneous contact. The opposed bars ignore the carrier. The last column requires the readings to differ by at most 2e. In the clean row, among 98 strictly sufficient cases, the rail and single bar each held 14, averaging held six and the two-channel rule held 24. Requiring agreement did not change that clean count. Demand evidence that an additional channel pays for both the extra setup and these possible holds.

## G3-004 · How an agreement check creates false passes

The [independent review](opposed-review.md) models two readings u and v before linkage contact. Each tongue has local stiffness k. A linkage of stiffness K opposes their disagreement. Set r = K/k. After coupling, a and b have the same mean and a − b = (u − v)/(1 + 2r). With a true overlap of 2.95, one channel biased by +0.30 and the other exact, r = 8 changes 3.25 and 2.95 to approximately 3.109 and 3.091. Even the tighter 0.020 agreement check in the review accepts them.

**Derived bound.** If the linkage permits a final difference of d, the displacement of either tongue caused by the linkage is at most r × d. This follows from balancing k(a − u) against K(b − a). In this static model both outputs must exceed m + e + r × d for the original guarantee to follow. This assumes a known upper bound on r, no independent load on the linkage, no friction, no backlash, and readings taken at equilibrium. With exact r the smaller free reading is the smaller loaded one minus r times the observed absolute difference. Recovering it requires resolving a difference that shrinks as stiffness grows. At r = 8, a 0.01 error in the difference alone changes the correction by 0.08.

The second grid sets d = 0.06 and e = 0.03. At each stiffness ratio, combine four true overlaps (2.80, 2.95, 3.05, 3.20), seven healthy errors and 50 positive offsets from +0.01 to +0.50 on the other reading. For 700 short and 700 sufficient cases per ratio, each pair of counts is **false clearances / holds of sufficient overlaps**. The unlinked rule retains independent vetoes without a separate agreement limit. The linked rules both require agreement.

|K/k|Linked|Linked with extra margin|Independent vetoes|
|---:|---:|---:|---:|
|0|0 / 623|0 / 623|0 / 100|
|0.25|0 / 577|0 / 589|0 / 100|
|1|3 / 448|0 / 529|0 / 100|
|2|72 / 280|0 / 451|0 / 100|
|4|230 / 0|0 / 447|0 / 100|
|8|248 / 0|0 / 700|0 / 100|

Even when r = 0 the linked decision checks agreement, explaining extra holds. The guarded design can appear perfect by withholding every reading. A decision is useful only if both error directions and recovery effort are acceptable. No reason to prefer the linkage survived this comparison.

## G3-005 · Cheapest decision experiment

Use two ordinary transfer gauges, a separate fixed optical scale in the work plane and a pair of synchronized position records. First show that a single measured channel actually shifts after release. In blind trials compare an event log, two separately recorded readings and the isolated flags. Repeat the flag trial with one deliberately loaded flag, a shared obstruction, a shifted stop pair and different workpiece slopes. Measure each tongue before and during readout. Require proof of independent registration or report a hold. A single invalid sequence displaying sufficient overlap eliminates that design. A simple log matching detection and time eliminates the proposed hardware. The [earlier economic hurdle](../round2/business.md) must be recalculated for two seats and two setups. No measured incremental benefit exists.

AI investigation dated 2026-12-28. Distinct prior-art risks for the physical stop, redundant sensors, slotted limit check and conditional output appear in the linked reviews. For another application, consider training fixtures for sequential gasket placement before a cover hides the first edge. Verify a real task and access constraint first.
