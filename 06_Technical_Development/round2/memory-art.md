# CX3-001 · One locating pin, two seating events

**Decision — test the timing failure on a mockup. Reject a broad mechanical memory claim.** A shared pin cancels translation only to the extent that its position relative to the work remains the same. Two retained readings can expose lost overlap after a reset. They cannot establish a worst case unless the two adverse positions are reachable in that sequence. This extends [CX2-003](coverage-art.md) and [C2-006](coverage.md).

## CX3-002 · A counterexample with no change in pin identity

Let the left operation end at 52 + x₁ + e₁ and the later right operation start at 48 + x₂ + e₂. Both use the same slide. In synthetic units each seating error e is independently bounded by ±0.2 and each slide position x by ±0.6. Required overlap is 3. If the largest feasible forward change x₂ − x₁ is D and can coincide with adverse seating, minimum overlap is 4 − 0.4 − D.

| Physical sequence | D | Minimum overlap |
|---|---:|---:|
| Slide remains locked throughout | 0 | 3.6 |
| Release with a physical travel limiter | 0.5 | 3.1 |
| Full independent reseating | 1.2 | 2.4 |

A simultaneous comparison falsely clears the last case. Independent extreme readings from unrelated cycles falsely reject the middle case. A reset that returns to a repeatable stop may have negligible D. Record measured motion relative to the work, not just the occurrence of a reset.

## CX3-003 · What to retain

On a flat demonstrator attach a captive two-track scale to a stable work reference that survives both operations. Use the first leaf's actual seated edge to move a minimum marker only during the first valid seating. Its withdrawal freezes the marker before the slide can reset. The second keyed leaf drives a separate maximum marker only after its own contact witness seats. The two retained edges expose the remaining overlap against an independent width reference. Blank the result until both captures complete. Clear both together between trials. Keep the slide free to perform its normal release sequence. Do not let the recording mechanism itself prevent the shift being measured.

The narrower question is whether a **release-linked handoff** can isolate the first marker before the locator moves, exclude the locator's intermediate travel from the second reading, and expose loss of the work reference. A common min/max pointer left active throughout can record a harmless parking excursion. Two operation-specific readings still share any error from work movement against the scale. If the work reference is broken, require re-registration or invalidate the pair.

## CX3-004 · Closest attacks

| Public source | Existing mechanism and limit |
|---|---|
| [US6234106, claim 1 and Fig. 1 description](https://patents.justia.com/patent/6234106) | A live pointer drives separate flanking trailing pointers in opposite directions to retain the range reached. Strong objection to two retained extremes. It tracks a motor-drive display without identifying which seating event was valid. |
| [US4196690, claim 1](https://patents.justia.com/patent/4196690) | A resilient latch moves an auxiliary maximum needle on advance and allows reverse passage without disturbing it. A mirrored one-way recording element is an obvious substitute to challenge. |
| [US5070621, claim 1](https://patents.justia.com/patent/5070621) | A push-pull rod reverses the applied force. An indicator separately senses hub-to-spindle displacement. Opposed loading and an independent measurement path are established. |
| [US5609058, claims 1 and 4](https://patents.justia.com/patent/5609058) | Gear backlash is measured by recording both directions and comparing the same angular stations. Claim 4 includes extrema of filtered differences. This directly challenges comparing two registered states. |
| [US8552314, claim 1](https://patents.justia.com/patent/8552314) | A portable scale distinguishes full, empty and partial states. The partial reading persists after unloading. State-specific retained comparison reaches beyond simple peak hold. |

Combine these with [Farris's registered overlay, claim 11](https://patents.justia.com/patent/4846058) and the reason to retain a reading across removal is straightforward. No reviewed claim established the complete release-linked arrangement. That leaves a search question, not a positive patentability assessment.

## CX3-005 · Cheapest disproof

Compare against two hand-recorded indicator readings on the same work reference and one continuous min/max trace. Blind the reader to the three sequences above, a harmless large excursion between seats, a missing first capture and a shifted reference. Independently survey each seated endpoint. Record missed losses, false holds, marker creep after release, change in slide travel caused by marker drag, and elapsed time. Suppress a pass if combined uncertainty consumes the 0.1 margin in the limited-travel case. Drop the mechanism if manual paired readings plus an event log are equally reliable and fast. An operation-triggered encoder is the direct design-around.

AI review, 2026-12-28. Justia title screens included US 116/293 and 296, 73/162 and 709, 33/501.7, 517, 545 and 556. Terms included backlash, axial play, end play, pointer, maximum, memory, retained reading and peak. Selected US claims and descriptions reviewed. Mitutoyo product pages returned 403. No original drawing-sheet, international family, legal-status or comprehensive sequential master-transfer review. No hardware, production validation or evidence of a 787 reset incident.
