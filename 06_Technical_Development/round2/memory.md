# C4-001 · Can a gauge remember a locator reset?

**Decision.** Add the seating event to the [drawing check](coverage.md). Defer hardware. The bench hypothesis is a passive interlock that prevents two placements from different trials from being compared. This is an AI-generated design exercise for synthetic fixtures. The FAA record establishes a past omission during consolidation. It gives no evidence that a pin reset, tape splice, or short overlap occurred on a 787.

[Patent challenge](memory-art.md) · [Independent mechanical review](memory-review.md) · [Economics](business.md) · [Simulation](../../scripts/round2_memory.py) · [Tests](../../tests/test_memory.py)

## C4-002 · The same pin can represent different coordinates

Suppose a first mock placement ends at 52 and a second starts at 48. Both reference the same sliding pin. Let x and y denote pin position at the two events. Each lies between −D and D. A stop limits their difference in magnitude to J. Each piece can also shift independently by up to p. Both adverse shifts are assumed attainable together. The minimum overlap is **4 − 2p − min(2D,J)**. No motion can cost more than the entire stroke or the reset limit. Starting at −D and moving by the lesser amount attains the bound. This is elementary tolerance analysis.

|Admissible events at D = 1|p|J|Least overlap|Compared with 3|
|---|---:|---:|---:|---|
|Pin locked throughout|0|0|4|Sufficient in model|
|Pin locked, independent end play|0.6|0|2.8|Short|
|Pin reset with travel stop|0.3|0.4|3|Exactly at boundary|
|Pin fully reset|0.6|2|0.8|Short|

The [shared-pin critique](coverage-art.md) motivated this distinction. Record the physical reference, seating event, direction and verified relative motion limit. If the reference is released between applications, matching part numbers do not prove matching coordinates. The affine checker models locked or independent motion by reusing or splitting variable names. For a verified intermediate bound use the separate two-event calculation. A stale assumption can defeat either tool.

## C4-003 · Compare one valid pair at a time

A conventional maximum and minimum pointer can mix placements across cycles. In trial one, stop 51 and start 47 give four units of overlap. In trial two, 53 and 49 give four again. The pooled comparison uses 51 and 49 and reports two. That is a false hold **for these two observations**. It is a valid conservative warning if 51 and 49 could occur in one future trial. Conversely a gauge sampling both edges only at the final pin position can miss a 51 to 49 pairing that actually took place.

**Mechanism to challenge.** Mount one straight reference rail on a stable mock base. A first edge follower positions a sliding jaw. Only when that follower is seated can a transverse key enter a slot in the jaw brake. Begin withdrawing the locator. An initial cam surface clamps the jaw to the fixed rail before a second surface frees the first carrier. A captive gate, driven through the remainder of the withdrawal, blocks that carrier from reseating and enables the second carrier. Seating the second follower advances a minimum-length tongue toward the captured first edge. A separate contact witness uncovers the comparison window only at full seating. Releasing the second carrier covers the window before lifting the brake and returning the key. A manual abort is to erase the reading and require a fresh first stroke.

The specific question for a further search is whether the **same withdrawal stroke** can capture an edge before it frees the reference, then physically exclude a second first-edge capture until the paired comparison is completed or erased. Separate minimum and maximum pointers are insufficient to enforce that order. This is an engineering sketch with substantial combination risk from ordinary transfer gauges, fixture sequencing and latch mechanisms. A keyed sequence alone cannot guarantee completion, co-registration or a valid reading. Compare a marked rail and a hand clamp, two timestamped indicators, and a simple table recording each event. No evidence yet justifies a dedicated device.

## C4-004 · What survives the test

Run `python3 scripts/round2_memory.py`. The program enumerates all ordered sets of four locator positions from −1, −0.5, 0, 0.5 and 1, representing two trials per set. Each set is repeated at three play limits, 0, 0.3 and 0.6. Each trial visits both adverse end clearances. A shortfall means observed overlap below three in either trial. All arithmetic uses tenths. These 1,875 scenarios are a designed grid without physical frequencies.

|Rule|Result against the observations|
|---|---|
|Two direct subtractions from a correctly paired log|Exact by construction. This is the baseline.|
|Assume the pin never moves between placements|541 missed shortfalls and 100 unnecessary holds|
|Use the smallest stop and largest start across trials|166 unnecessary holds. Pooling can only lower the measured minimum.|
|Ideal ordered capture|Same result as the paired log. Invalid, partial or out-of-order event sequences return no reading.|

There were 1,066 observed shortfalls. **All 809 remaining sets can still experience a shortfall** if unobserved full-stroke resets are permitted. Event pairing is useful for diagnosis. It cannot certify a worst case from finite observations. The 825 additional tests enumerate the exact travel bound at 11 reaches, 25 reset limits and three clearances. That verifies the equation only. The simulation assumes an honest seating witness and perfect capture. It supplies no evidence for latch reliability.

## C4-005 · Kill test before detailed design

A bench comparison needs an independent two-channel trace including contact, release, carriage displacement and both edge positions. Include a stuck follower, incomplete withdrawal, a second first stroke, reversal, a drifting rail, a slipped brake and a deliberately stale comparison. Mask the true positions from the operator. A wrong pair with a readable window is a critical failure. If each measured edge can err by e and capture drift is bounded by b, reserve at least 2e+b of margin before treating any observed overlap as sufficient even for the mock test. Otherwise hold for a separate measurement. A failed setup requires clearing the stored position and checking against the trace.

Stop if the latch adds no measurable benefit over the simple log at matched labor, if resetting changes the reference irreproducibly or if field evidence cannot establish a repeated task. The value proposition requires an advantage in preventing pairing errors. The arithmetic costs almost nothing to reproduce.

## C4-006 · Narrower experiment after independent challenge

The [independent review](memory-review.md) exposes a second problem. When the gauge samples a line 50 mm away from a straight edge, opposing yaw of ±0.15° can make a true 2.8 mm overlap appear to be 3.062 mm. Both contacts can be seated. Check coordinates at the actual edge and characterize the complete measurement error. These are deliberately constructed dimensions.

**What may merit further investigation.** Capture a second, independently held window around the first edge. Use the release stroke to unload the driver before unlocking the next phase. Keep the window engaged through the second reading. If the memorized position leaves the window, latch the display closed. Requiring the slider to *remain* inside an independent window can expose a delayed movement after an initial check. Contact confirmation alone misses it. The window must sense displacement without constraining the slider or masking its movement. An ordinary second pointer or two photos may deliver the same result. A second memory can itself fail. The incremental feature needs a targeted search of trapped-key sequencing, proof of clamping, displacement comparators and retained-readout instruments.

The [fault script](../../scripts/round2_trial.py) uses a true 2.80, a provisional threshold above 3.06 and a ±0.02 window. A single 0.28 positive error is injected in three ways. The table reports whether a bad pair could display sufficient overlap. This test assumes perfect witnesses. The monitored window is evaluated at release and readout, with monotone drift between them. Transient departures require a real latch test.

|Fault|Ordinary marker|Window at release only|Window through second read|
|---|---|---|---|
|Rebound at disengagement|False pass|Held|Held|
|Creep after disengagement|False pass|False pass|Held|
|Window and marker move together relative to the work|False pass|False pass|False pass|

**Decision.** The retained window has one distinct function worth testing against a basic scale. It detects late relative movement under the assumed conditions. If the work datum shifts with the window, independent registration is still necessary. These counterexamples do not establish novelty, nonobviousness, reliability or purchasing intent.

### Ready-to-run mock comparison

Use the blank [observer sheet](../../07_Experiments_and_Simulations/C4-observer.csv) separately from the [setup key](../../07_Experiments_and_Simulations/C4-settings.csv). Copy both before recording anything. The three arms are a marked scale with an event log, a one-marker comparison, and the one-marker comparison with retention monitoring. This replaces the dual-slider arm in CX4-007 because a single trip implements the same fixed threshold after the left phase. The regression suite checks the equivalence on 2,401 sets of four readings. The comparison of the two memory architectures remains available if an actual numerical margin is required.

The sheets contain 420 planned trials. Each arm gets 120 accuracy trials and 20 fault challenges, including immediate rebound and delayed creep. Use the randomized order. Have a separate tester set the target positions, maintain the independent reference and assign dwell and reversal speeds before starting. The observer sees only ID, method and operator. Mark unobservable coordinates as such. Retain all failed attempts. Stop an arm on any invalid sequence displaying sufficient overlap. Match time including recovery, compare error against the independent reference and record additional faults detected over the cheaper method. These are blank templates for synthetic bench research. No aircraft installation, inspection or release decision is authorized.
