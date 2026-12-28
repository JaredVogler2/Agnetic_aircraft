# GA3-001 · Does the stored edge survive withdrawal?

**Hold the hardware proposal.** A locked transfer rod, a second instrument reading after withdrawal, position monitoring around a freshly captured value, a proof test under changed loading and conditional release all have close precedents. The remaining engineering question is whether the gauge can detect its own error without pushing its marker back into place. I found no single reviewed claim requiring the full sequence below. That is a limited search result and provides no basis to assert patentability.

This challenges [C4-003 and C4-006](../round2/memory.md) and [CX4-005](../round2/memory-review.md). It addresses a synthetic overlap fixture. There is no inference that a 787 process uses such a locator or that Boeing needs this gauge.

## GA3-002 · Which variable must survive?

At first seating the follower sets a marker to the left endpoint L. Before releasing that follower, capture a separate reference to L and immobilize the marker. Require physical separation of follower and marker. Block the second reading unless the unloaded marker remains inside the captured band. Keep monitoring through right endpoint R contact and comparison of L − R against a limit. Erase both memories on abort. Three tests are distinct.

- A closed brake indicates actuator state.
- A caliper on the removed gauge measures its present length. Any earlier slip is already in that number.
- A reference preserved independently across unloading makes a change observable. A shared movement of reference and marker still defeats that test.

## GA3-003 · What the claims cover

Dates below are US publication or grant dates for the cited documents. Claim numbers refer to those versions. Descriptions and figure readings are identified separately.

|Public record|Relevant limitations|Consequence for the gauge|
|---|---|---|
|[Jones US20020166251A1](https://patents.justia.com/patent/20020166251), 2002, claims 1, 3, 4|A threaded extension opposes a spring rod. A perpendicular locking screw bears on it. Claim 3 specifies an externally controlled electric or pneumatic plunger. Claim 4 describes an LVDT alternative. **Description ¶0044** explicitly tightens the screw at contact, withdraws the bar and measures the retained span with calipers or a micrometer.|Strong direct starting point. Separate outside measurement is old. The transducer alternative does not require two simultaneous independent memories.|
|[US7984560](https://patents.justia.com/patent/7984560), 2011, claim 1|A C-clip holds an expandable bore gauge partly compressed. After clip removal and expansion, quick-setting adhesive bonds the parts. The operator withdraws the bar and measures the ends.|Even capture by immobilizing a replica before withdrawal has a concrete precedent. Later measurement assumes retention.|
|[Kosmek US11951581](https://patents.justia.com/patent/11951581), 2024, claims 1 and 3|Coil overlap with a magnetic output member varies with stroke. The controller stores an inductive position and “a clamp area indicating a variation range allowed for the position”, reports clamping, monitors during processing and signals excess deviation. Claim 3 adds logging.|Strongest attack on an adaptive tolerance band and continued surveillance. One transducer observes the clamp. Its signal need not prove the setting follower has separated.|
|[Kosmek US12076889](https://patents.justia.com/patent/12076889), 2024, claims 1, 3 and 4|Opposing magnetic mold plates use reversible and non-reversible magnets. The sequence includes “next separating the opposing plates, then conducting a test whether the mold peels”. After reduced-force testing the method warns or applies normal magnetization. Claim 3 stores test adhesion force for comparison on reuse. Claim 4 recites the controlled device.|Strong reason to challenge retention before normal use. Mold separation stresses adhesion. Testing whether a free marker stayed at its original coordinate requires a different observation.|
|[Castell US9796358](https://patents.justia.com/patent/9796358), 2017, claim 1|A coupling spur must actuate a secondary latch before it can move a primary release. Both motions condition key removal in a complementary rim and spur coupling.|The same input sequencing two interlock actions is weak ground. The two actions can be satisfied without sampling a continuous coordinate.|
|[US7497477](https://patents.justia.com/patent/7497477), 2009, claim 1|An annular upset spreads clip legs at full insertion. A pull then releases the clip. With incomplete insertion the pull member separates from the clip.|A pull can physically discriminate valid and invalid prior contact. Successful removal alone cannot report subsequent drift.|
|[Visteon US6810569](https://patents.justia.com/patent/6810569), 2004, claims 1–3|A detached coded tab is presented to a computer. Claim 1 requires an alert on unverified release request. Claim 2 adds tang deformation. Claim 3 expressly adds “failure to release the workpiece” as the alert.|Separate verification after removal controlling a later operation is established. A token can remain valid after connection state changes.|

## GA3-004 · Drawing check

I inspected the [USPTO grant drawings for US11951581](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11951581). Sheet 2, Figs. 2A–2D, shows two output arrangements, each with changed overlap L1 and L2 between output member 12 and coil 15 in hole 14. Sheet 3, Fig. 3A, sets the area at S1, determines the clamp point at S6 and memorizes at S7. Fig. 3B **starts processing at S8 before** the abnormality decision at S9 and emergency stop S10. Fig. 3C places range E2 around the work clamp point. This timing matters. Continuous monitoring is a strong precedent, yet the depicted flow does not require a distinct unloaded check before permitting processing.

The [USPTO drawings for US12076889](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12076889), sheet 3, Fig. 3A, show 80% magnetization at 21, opening at 22, a peel check at 23 and 100% at 24 on success. These percentages illustrate an embodiment. Claim 1 requires weaker magnetization without specifying 80%. Fig. 3B splits on prior history at 32. The first branch measures P0 at 34 **before** opening at 35. The reuse branch measures P1 at 39 and compares at 40. The two values thus span different operations. The drawing alone should not set the equality rule for a gauge. Its diamond says P1 > P0 while claim 3 specifies warning for a smaller measured force.

## GA3-005 · Strongest combination and simplest bypass

Start with Jones. A screw can shift the spring rod while tightening, and withdrawing a gauge can disturb the setting. Give the rod a position channel as suggested by Jones's direct-reading alternative, keeping the lock. Store the seated value and band as in US11951581. Require the release stroke to end and the channel to remain in band before accepting the next contact. Continue monitoring to readout. The reduced-load proof in US12076889 supplies a reason to move the initial check ahead of use. A captive key or a workstation inhibit supplies familiar enforcement. This is a proposed adaptation across fields. The mold test is a different load case and neither Kosmek system specifies this gauge.

The cheaper bypass is more damaging. If the frame can read the two endpoints directly, store the first reading with a cycle identifier, enforce release and fresh seating, and subtract the second reading. Marker slip disappears as a failure mode. The calculation still depends on stable registration, correct contact and valid pairing. Pursue a physical comparator only if it has a demonstrated practical advantage in that comparison.

## GA3-006 · Smallest remaining experiment

Test a passive mechanism in which the comparison tongue itself carries a thin witness vane. Independently clamp a reference fork around that vane **before jaw braking**, referenced to the fixed base. Leave clearance on both sides. The withdrawal cam operates the jaw brake and frees the follower. Only a separate follower-return stop can release the first block on a shutter. Either edge of the fork can trip a spring latch that holds a second block closed through readout, including after an excursion returns inside the gap. A reset covers the readout before releasing both clamps. Keep the force of the operator's key off the vane. Otherwise the test can simply center the marker. This is a proposed refinement to the existing fork sketch, with no novelty claim.

The potential distinction is the physical dependence on two different events, actual follower separation and preservation of the **working comparison edge** through unloading. Sensing brake pressure misses the second. Sensing a brake body misses bending of the tongue downstream. Monitor as close to its tip as practicable. Calibrate any residual vane-to-tip error with an independent reference.

A two-sided clearance test has a hard feasibility condition. Let g be the nominal trip clearance per side, e the bound on combined reference setting, trip threshold and elastic errors, v the largest valid marker motion and d the smallest hazardous motion. To avoid tripping valid motion and guarantee tripping hazardous motion, require

```text
v + e < g ≤ d − e
d − v > 2e
```

For an illustrative bench challenge in mm, g = 0.020, v = 0.005 and d = 0.030 require e ≤ 0.010. A 0.20 N trip load on a 20 N/mm effective support would itself consume 0.010 mm by F/k, leaving no allowance for setting error. Measure the effective stiffness and threshold in both directions. These are hypothetical loads and dimensions. No time response is implied by the static inequality.

Add the following challenges to the [existing mock trial](../round2/memory.md) as separately labeled follow-ups. Retain the original test arms and record each attempt.

1. Shift the marker while the brake closes, before withdrawal. A witness zeroed after braking can miss this completely.
2. Jam the follower in contact while completing the handle stroke. Then run a clean separation with a delayed shift and return before the second read. Record actual position versus time with a separate instrument. Report the shortest excursion reliably caught at each speed.
3. Flex the comparison tip with the brake body stationary. Then move both fork and marker together relative to the work. The latter requires independent registration or an explicit unresolved result.
4. Stop on any invalid clearance. Drop the mechanism if the paired direct readings provide equal detection at lower effort or if the trip itself can move the measured edge across the decision boundary.

## GA3-007 · Search boundary

Screened US patent titles through public Justia classification listings including [33/542](https://patents.justia.com/patents-by-us-classification/33/542), [33/783](https://patents.justia.com/patents-by-us-classification/33/783), [285/93](https://patents.justia.com/patents-by-us-classification/285/93) and [439/350](https://patents.justia.com/patents-by-us-classification/439/350), plus Kosmek and Castell assignee records. Followed the US7984560 references back to Jones. Also checked [US5873175 claim 1](https://patents.justia.com/patent/5873175) for pivoting transfer stops on marked telescoping sections and [US9074620 claim 1](https://patents.justia.com/patent/9074620) for a one-direction measuring-arm pawl. Neither checked claim requires proof of post-release retention. Search coverage is selective. Older gauge catalogs, non-US families, prosecution files, legal status and freedom to operate remain open.
