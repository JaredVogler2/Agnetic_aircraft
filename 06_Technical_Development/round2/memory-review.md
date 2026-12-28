# CX4-001 · Can a reset carriage remember an overlap reliably?

**Defer the dual-slider mechanism.** Independent AI review, 28 December 2026. [C3-001](coverage.md) supplies the arithmetic baseline. [CX2-003](coverage-art.md) supplies the opposed-play challenge. All dimensions below are synthetic millimetres for flat training fixtures. No aircraft tolerances, physical observations or production credit.

A locator that moves between applications can no longer be assumed to share a single translation. Preserving the earlier coordinate in the frame is useful. For a fixed minimum-overlap requirement and a known order of operations, one position plus a latched failure bit is sufficient. A second analogue memory earns its complexity only for a numerical report, arbitrary interleaving or a later change of threshold.

## CX4-002 · What can be inferred from two captures?

Let L denote the left piece's terminal coordinate, R the right piece's starting coordinate, both measured along one directed line. For independent placements the lower bound is min(L)−max(R). With nominal coordinates 52 and 48 and independent reset errors of ±0.6 the lower bound is 2.8. A minimum of 3 therefore requires review. If the same translation actually persists through both placements the true value is 4. Taking independent extrema in that case can produce an unnecessary hold.

A one-way slider records only the extrema **visited while engaged**. If the admissible independent extremes are 51.4 and 48.6, but the only recorded positions are 51.8 and 48.2, the retained 3.6 is correct for those observed positions. It is an unsafe bound on the unvisited 2.8 case. Two applications are sufficient to check that particular pair only if the captured positions correspond to the final edges and remain valid after release. They establish a tolerance envelope only if an independent characterization makes the stops actual adverse limits. Seating the carriage against a rail stop cannot establish leaf travel, edge curl or subsequent slip.

Treat the following as distinct events. A **carriage reset** invalidates live contact proof but must retain the completed left coordinate. A **new job reset** clears the stored position, phase and result together. Opening the frame or changing the baseline invalidates both phases. The readout stays covered until a valid sequence is complete.

## CX4-003 · Both shutters can pass while the overlap fails

Place the gauge's pickup line a perpendicular distance h from the operative splice line. For a rigid carriage yawed by θ, the coordinate error at the other line is h tan θ. A consistent yaw might cancel. Reversing the seating force can reverse the sign.

Take h = 50 and opposing yaw angles of ±0.15°. The true edge positions are L = 51.4 and R = 48.6. Both end contacts can be genuine. If the first readout overstates L and the second understates R, the retained result is

    51.4 − 48.6 + 2(50)tan(0.15°) = 3.06180.

The nominal 3.0 check silently clears a true 2.8. This is an Abbe offset error with a stationary frame. The example assumes the pickup and edge lines sample a rotated straight edge at different lateral coordinates. No slider slip is required. Another independent false pass occurs if both sliders lag the adverse extremes by 0.11 each. In that case 2.8 becomes 3.02 despite perfect end contact. A shutter triggered by the carriage alone cannot detect an uncoupled follower.

If a combined yaw allowance of 0.02 is assigned over both applications at this offset, the symmetric per-application yaw bound is arctan(0.02/100), about 0.0115°. Moving the pickup to h = 2 reduces the same ±0.15° reversal error to about 0.0105. A flexure, rocker or scale line can still introduce effective offset. Verify it against the actual edge path. A centerline measurement cannot establish the full overlap of a skewed splice. If the two edges are straight, measure both lateral ends and retain the smaller local result. Curved or stepped edges require an independent profile check.

## CX4-004 · Cheaper competing implementations

**One marker and a trip.** Use a captive marker on the fixed rail at the splice coordinate. On the left pass store the minimum confirmed L. A rigid tongue on that marker extends toward smaller coordinates by the required minimum m plus a justified positive error allowance U. Freeze the marker before allowing carriage reset. On the right pass the live probe compares R directly against the tongue end. Any R greater than Lmin−m−U trips a latched review flag. Equality is a boundary requiring unambiguous resolution. The comparison is a low-force side read so the tongue never prevents reaching the right stop. Require a valid right contact and complete stroke before displaying a result. Neither approach nor return travel should count as another application. A flag set during a valid measurement must survive until a new job reset.

For any finite nonempty set of right readings following completion of all left readings, “every R ≤ Lmin−m−U” is equivalent to “Lmin−Rmax ≥ m+U”. This bypass removes the right coordinate memory at the cost of losing the numerical margin. It fails if a later left reading can decrease Lmin without replaying the rights. Physically lock out that sequence. In the single-pair case a static clamp on the first mark replaces even the minimum selector.

**Simplest bench control.** Clamp a transparent frame-fixed scale next to the splice line. Record the two seated edge positions against the same scale using independent, timestamped images with the active datum witness in view. Compare against the existing arithmetic model. Use a perpendicular view and an in-plane scale to limit parallax. Image distortion, occlusion and reading errors must be characterized. This control is also a better forensic record when a contact shutter disagrees with an edge.

## CX4-005 · The only narrow interaction worth challenging

A proposed interlock would make **retention itself** a condition of the handoff. At confirmed first seating, an independent captive fork records a narrow window around the edge follower. Withdraw the driving dog through a short unloaded proof stroke. A key can move to the next phase only if the stored marker remains inside that window after disengagement and the live contact clears. The same key blocks recapture on the left and arms the right-side shutter. Failure leaves the screen closed. A job reset must retract the fork and return the marker to a visible out-of-range park before admitting another left pass.

This checks transfer and rebound, which a stop-only shutter misses. It does not check later creep, true datum identity or a common error shared by the follower and fork. A second independent pointer or stationary scale plus before/after photographs might do the same job. **No present evidence justifies claiming the interlock.** Consider ownership review only if the unloaded transfer check catches failures missed by both the one-marker control and ordinary witness marks at matched effort. Do not build the fork merely to preserve a second slider.

## CX4-006 · Earlier mechanisms and combination risk

| Public source | Relevant teaching | Scope limit |
|---|---|---|
| [US6234106](https://patents.justia.com/patent/6234106), claim 1 and description of pointers 6 and 7 | One live pointer moves opposed trailing pointers. The description retains highest and lowest positions by self-locking and allows manual reset. | A rotary motor-drive indicator with prescribed scales and gearing. No separate application identities or retained splice threshold. |
| [US4195589](https://patents.justia.com/patent/4195589), claim 1 | A torque pointer entrains a resilient indicating member in an arcuate groove. | A wrench mechanism. A drag marker alone is a weak distinction. |
| [US8800474](https://patents.justia.com/patent/8800474), claim 1 | At a maximum, an indicator disengages from its actuator and a spring action preserves the end state. | A rotary overload gauge. Supports the feasibility of a retained trip alternative. |
| [US4222390](https://patents.justia.com/patent/4222390), claim 1 | Two separately positionable range indicators share a pressure scale and can mark readings observed at separate times. | Manually set pressure references, without automatic proof of seating. |
| [US5067250](https://patents.justia.com/patent/5067250), claims 1, 3 and 5 | Displacement sensing with separate orientation verification. Multiple switches and simultaneous visual confirmation in dependent claims. | Does not establish that a stored marker survives reset. |

The strongest combination is a conventional trailing-marker pair plus independent contact indicators on a registered fixture. Translation instead of rotation and the use of an overlap scale are readily explained by the measurement task. Justia title screens included US classes 73/709 and 116/281, 284, 292–296 and 327. Followed the 116/293 and 116/296 classification links from peak-reading gauges. Terms included maximum, minimum, retained position, reset, peak, limit, drag pointer and displacement. Selected US texts only, with no comprehensive family, examination, status or original drawing review. These are earlier technical disclosures, not a legal conclusion.

## CX4-007 · Bench gate before funding

Compare two sliders, one marker plus trip, and the independent scale method on the same blind, nonflight artifact. Establish true edges using an independent calibrated stage or mapped artifact with reference uncertainty small relative to each challenge. The same readout cannot serve as both candidate and truth.

- **Accuracy.** Use true overlaps 2.80, 2.95, 3.00, 3.05 and 3.20. Include common and opposite reset motion, both yaw signs, two operators and three repetitions. This gives 120 cases per method. Randomize order. Include minimum and maximum intended dwell and reversal speeds. For a provisional U = 0.06 require an independently justified total error bound, including reference uncertainty, before applying the threshold 3.06. An observed sample maximum alone is insufficient. Treat unresolved boundary readings as review.
- **Integrity.** Separately inject missing left contact, missing right contact, a witness stuck closed, left recapture after reset, partial reset, marker creep after release, an uncoupled follower, a reversed insert and frame opening. Test both a vulnerable overlap and a comfortable overlap. Any invalid sequence displaying sufficient overlap kills that implementation, even when the actual overlap happens to be large. Stop at the first false clearance and preserve its sequence.
- **Usefulness.** Require every valid 2.80 and 2.95 challenge to flag, all valid 3.20 controls to clear and no unverified handoff. Report false holds separately near the threshold. Compare median and worst cycle time including reset and exception recovery. Drop the dual memory if it provides no unique detection or mandatory numerical record over the one-marker method. Drop the mechanical approach if the scale control achieves the same result at equal or lower effort. Zero misses in this designed set would support another test only.

The 0.06 allowance and dimensions are test hypotheses. No manufacturing requirement, measured capability or forecast of avoided rework is implied.
