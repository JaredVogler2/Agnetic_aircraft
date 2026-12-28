# 787 titanium inspection — Keep the same piece captive through rack transfer

**NA3-001 — Decision.** First try one-piece flow with a serialized pouch. Consider the fixture only if an inspection cell must transfer indistinguishable pieces into individual rack slots without packaging, and observations show an actual gap between inspection and storage. The proposed device preserves continuity of possession over that interval. It cannot identify an alloy, recover missing certifications or qualify a part.

## Two distinct public signals

* [FAA AD 2025-11-05, June 3, 2025](https://www.govinfo.gov/content/pkg/FR-2025-06-03/pdf/2025-10061.pdf), specifically “Request for Clarification of Root Cause,” the incorporated material discussion and paragraph (e), describes multiple supplier notices concerning possible incorrect titanium alloy in seat track splice fittings on certain 787-8/-9/-10 aircraft. The cited bulletin describes X-ray fluorescence or high-frequency eddy current inspection. The FAA explicitly said the cause remained under investigation at publication.
* [FAA-2026-8784, August 20, 2026 NPRM](https://www.govinfo.gov/content/pkg/FR-2026-08-20/pdf/2026-17056.pdf), Background and Costs of Compliance, concerns particular 787-8 large forward cargo door split frames. A sub-tier supplier lacked records demonstrating use of the specified Ti-6Al-4V. The proposal describes batch-number checks and conditional replacement. Missing provenance alone is enough to stop the proposed handoff even with a favorable instrument result. This is a proposal as published. Verify subsequent docket action separately.

Neither source identifies a rack exchange or links the two events. This is a hypothetical preventive control for a supplier laboratory. It does not change the cited actions. Neither part geometry nor permission to contact a finished bore has been established.

## NA3-002 — Transfer the restraint while the part stays still

Use inert flat plastic surrogates with one closed eye and a separate mock probe land. Assume a single thickness family. No modified aircraft components, energized inspection equipment or mounting on an aircraft.

1. A fork holds one coupon between padded cheeks. A hollow donor sleeve passes through its eye and locks in the opposite cheek. A thickness gate excludes doubles. Only full engagement uncovers a guided dummy probe aperture over the captured coupon. In a real evaluation, fixture proximity could bias the instrument. Test that independently before considering any integration.
2. The inspection station simulates a fresh measurement with the probe seated. Independent records and destination checks permit a captive slide to arm for one transfer. The slide stays in the fork. Opening the sleeve outside the dock mechanically trips the slide to hold, including after reclosing. An incomplete cycle or power interruption requires reconciliation.
3. The matching empty rack slot closes its own retaining cheeks **before** the fork opens. A smaller solid rack pin travels inside the sleeve through the same eye. Its tip moves a plunger beyond the far face of the coupon. A pawl locks the pin at its base. The plunger and pawl must both permit movement of a transverse bar before the donor sleeve can retract over the locked pin. Interleaved open-sided cheek slots allow fork removal around the rack pin. Rack cheeks retain the part axially. A supporting nest carries the weight.
4. That bar stroke consumes the inspection permission and traps a visible occupied flag at the slot. The carrier returns empty and unarmed. A jam holds the assembly for controlled recovery. Once the slot is opened for the next operation this protection ends.

The narrow candidate is the coupling of the probe shutter, expiring slide and far-side proof of a second restraint through the same eye. A closed eye and controlled axial clearance are essential. A slotted eye, unsecured cheeks or two nested thin pieces can defeat continuity. A simpler alternative is to park the entire locked fork in the rack and eliminate the exchange. Prefer that if spare forks and space cost less.

## NA3-003 — Prior disclosures that weaken the case

| Public claim or product | Consequence |
|---|---|
| [US5251765 claim 1](https://patents.justia.com/patent/5251765) and [ABB US8912459 claims 1, 11, 13](https://patents.justia.com/patent/8912459) | A thermoelectric rod sorter physically offsets off-spec rods. ABB even integrates testing into a gripper and sorts the held battery. Retaining a tested object while routing it is established. |
| [US6402213 claim 1](https://patents.justia.com/patent/6402213) and [US6619711 claim 1](https://patents.justia.com/patent/6619711) | Strong mechanical challenge. Bobbin transfer uses coupled coaxial mandrels of substantially equal outside diameter, including a bobbin-actuated lever in the former and a movable abutment and shoulder in the latter. Here the object stays stationary as unequal restraints telescope and the donor withdraws. That change alone may be routine. |
| [Sentric trapped-key exchange](https://www.sentricsafetygroup.com/trapped-key-interlocking/) and [US9855191 claim 1](https://patents.justia.com/patent/9855191) | Sequenced physical permissions are commercial practice. A port shield already prevents effective relocking through a frangible element. Assume broad sequence and tamper claims are crowded. |
| Boeing applications [US20260385929A1](https://patents.justia.com/patent/20260385929) and [US20260388718A1](https://patents.justia.com/patent/20260388718), claims 1 and 11 | Composition-based source estimation using trained models, including handheld XRF in the former, addresses a different decision. A correctly classified source can still be associated with the wrong physical item. These publications indicate relevant research, without establishing purchasing demand. |
| [US7198545 claim 1](https://patents.justia.com/patent/7198545) and [US8008913 claim 1](https://patents.justia.com/patent/8008913) | Multiple reference wafers under changed conditions and gradient-based lift-off compensation respectively weaken a pivot to generic probe calibration. Omit that feature. |

A designer could combine a test gripper, mandrel exchange and trapped keys. Search workholding pallet changers and transfer locks internationally before spending on claims. This preliminary screen establishes no freedom to operate.

## NA3-004 — Falsify the handoff

Run `python3 scripts/round3_alloy.py` ([source](../../scripts/round3_alloy.py)). Synthetic receiver stroke is 10 mm, far plane 8 mm and required protrusion 0.5 mm. Shortfall up to 1.5 mm meets that condition. At 1.6 mm the model holds. Across 31 shortfalls and binary record, latch and slot states, 16 of 248 combinations permit release. This merely checks the specified logic. It assumes perfect observation. A stuck common bar falsely indicating capture allows premature release. A wrong part loaded initially travels perfectly through the system. Counts are neither probabilities nor evidence of reliability.

Compare the fork, parked carrier and one-piece flow with immediate serialized sealing, matched destination scans and a segregated hold bin. Randomize 30 ordinary and 30 challenged transfers per operator per method across three operators. Blind the assessor using concealed surrogate IDs. Challenge interruptions, doubled pieces, wrong destinations, premature removal, incomplete pin travel and sticking. Record misroutes, surface marks, recovery time and false holds. Stop on any undetected transfer error, damaged surface or reset that reuses permission. Even zero misses in 90 independent challenged transfers per method would leave a one-sided 95% upper bound around 3.3% under identical trial conditions. Repeated operator effects weaken that inference.

## NA3-005 — Purchasing hurdle

The final rule estimates $1,360 per airplane to inspect 37 US airplanes and up to $5,840 per replacement location. The separate proposal estimates $106,820 for a five-frame replacement kit including labor. Neither is a saving attributable to this fixture.

Assume 5,000 transfers per year, $2,000 first-year tooling, 12 additional seconds per transfer at $60/hour and $0.40 packaging avoided per transfer. Incremental cost is $2,000 + $1,000 − $2,000 = $1,000. At $250 net per avoided internal repeat inspection, four avoided repeats break even. Without packaging savings the hurdle rises to twelve. These are invented scenarios excluding qualification and maintenance. Measure baseline repeat frequency and verify a need for unpackaged handoffs before prototyping.
