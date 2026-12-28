# NP3-001 · A strip can leave the dispenser without reaching the joint

**Decision — compare opposed lighting with a second person's visual check before developing a camera fixture.** The proposed check detects the appearance of a raised strip at an independently specified location. A loose piece of backing with the same profile fools it. No claim of adhesive transfer, bond strength, correct material or fire protection is warranted.

[FAA AD 2026-20-01, 91 FR 61116, effective November 2, 2026](https://www.govinfo.gov/content/pkg/FR-2026-09-28/pdf/2026-19754.pdf), concerns potentially missing BMS 5–146 cargo liner joint sealing tape on certain 787-8, -9 and -10 airplanes. Paragraph (e) describes the risk of fire propagation. The FAA's responses to comments identify a production quality escape, say Boeing addressed the installation instruction issue and report no in-service loss from adhesion failure or other causes at that time. This supports checking physical presence before concealment. It does not establish an ongoing gap or authorize replacing the required inspection. The following work is confined to flat, uninstalled mockups.

## NP3-002 · Independent evidence at the receiving surface

Obtain the expected strip location and orientation from a separately reviewed physical interface map. If this comes only from the suspect work instruction, a missing instruction can erase both the task and the inspection. This check complements [C2](../round2/coverage.md). It does not evaluate splice overlap.

A fixed overhead camera looks at a flat coupon and a removable reference rail carried by the bench. The rail holds a bare control and a same-roll sacrificial sample applied to matching stock. Fixtures outside the coupon provide registration. Nothing is printed, embedded or added to the test material. Capture the bare scene and the unobstructed final scene after removing the applicator, carrier and loose remnants. Alternate light from opposite sides, at two known elevations per side. Keep the rail in every view.

1. Confirm registration and both controls. If the positive control cannot produce resolved shadows at both elevations or if the bare control shows a false edge, withhold the result.
2. At every visible cross-section require two **new** outward-facing edge shadows corresponding to the independently expected strip. Each reverses sides with illumination and shortens at the steeper elevation. Compare against the rail. Search the interior for additional edges suggesting two narrow remnants. Missing views, glare or pre-existing steps require manual review.
3. Retain the unprocessed views and the first discrepant section. A shape match still requires independent material and process controls. A sign-off image cannot detect removal after capture.

For an ideal opaque step of height h and light elevation α above a flat plane, shadow length is h/tan(α). At synthetic h = 0.1 mm, 10° and 20° give 0.567 and 0.275 mm. The approximately twofold change helps challenge a fixed dark line. The ratio is ordinary geometry. Actual tape thickness, optical properties and allowable tolerances were not obtained.

## NP3-003 · Closest patent and literature challenges

| Public record | Existing disclosure and effect |
|---|---|
| [Boeing US7889907](https://patents.justia.com/patent/7889907), claims 1 and 14 | Full-width tape imaging with generally opposed lamps on a moving delivery head already exists. Claim 1 addresses foreign objects. Claim 14 includes a mirror and mounting plate. Reject a broad opposing-light tape camera claim. |
| [Boeing US8840742](https://patents.justia.com/patent/8840742), claims 1 and 6 | Heating and infrared imaging identify a missing tow from exposed substrate between adjacent tows. Claim 1 also locates the missing ends relative to the laydown program. A completely absent solitary strip lacks those neighbors. |
| [Boeing US9027621](https://patents.justia.com/patent/9027621), claims 1–2 | Lateral stripe imaging identifies discontinuities, including with laser optics. A transverse profile scanner is a straightforward substitute. |
| [CATL US12731240](https://patents.justia.com/patent/12731240), claim 1 | Two-sided electrode images and directed distances between tape and coating boundaries address applied adhesive tape placement through contrast and geometry. |
| [Multi-Color US11208229](https://patents.justia.com/patent/11208229), claims 1–2 | Checks how much label remains on a carrier after removal. A discarded strip and a transferred strip can leave the same empty carrier. |
| [US8654349](https://patents.justia.com/patent/8654349), background and claim 1 | The background explicitly describes inferring topography from shallow-angle shadows. Claim 1 itself concerns a compressed printing specimen. |

[NASA's thermal inspection study](https://ntrs.nasa.gov/citations/20200002532) uses heat already present in automated fiber placement. Its abstract does not establish a thermal signature for room-temperature joint tape. The narrow remaining question is whether same-scene positive and negative controls plus before/after shadow changes materially improve detection of whole-strip omissions. Combining known lighting, references and change detection is a strong obviousness objection. An independent checklist with two lights and no software is a cheap design-around.

## NP3-004 · Synthetic disproof

Run [python3 scripts/round3_presence.py](../../scripts/round3_presence.py). A discrete ray model projects shadows along 100 rows of 140 pixels at 0.1 mm pitch. A separate coupon supplies the expected silhouette. The model requires exact shadow-mask agreement and at least two positive-control pixels per illumination. These idealized rules expose observability limits. They are unsuitable thresholds for an actual camera.

| Scene | Every 25th row | All rows |
|---|---|---|
| Intact raised analogue | Shape | Shape |
| Bare location | Review | Review |
| Flat printed likeness | Review | Review |
| Raised feature present before application | Review | Review |
| Two narrow remnants along the expected edges | Review | Review |
| Missing 1 mm segment between sampled rows | **Shape** | Review |
| Loose equal-height decoy | **Shape** | **Shape** |
| Intact 0.025 mm analogue | Review | Review |

The decoy and genuine shape have identical height inputs, so no extra illumination angle can identify attachment in this model. A person watching the loose backing being discarded could outperform the device. Real glare, translucency, imperfect registration, rounded edges, dust, wrinkles and nonplanar backgrounds were omitted. No accuracy rate or physical test is claimed.

## NP3-005 · Cheapest decision experiment

Use randomized flat mockups with the eight scene categories above and an additional correctly applied strip on the wrong side. Prepare four independent specimens per category on each of three finishes. Compare an independent location checklist and handheld oblique lighting against the fixture using different blinded readers. Include an omitted callout in the simulated work sheet while retaining the independent inspection map. Separately remove it from both maps to confirm the shared-source failure. Record missed omissions, unnecessary holds, intervention time and image reacquisition. Retire the fixture if the simple check matches it at equal time or positive controls repeatedly fail on relevant finishes.

The FAA estimated $85 per detailed inspection and up to $1,885 per on-condition installation, with unknown repair count and potential warranty coverage. These historical amounts are not prospective savings. A hypothetical $3,000 fixture over 1,000 checks plus 30 seconds extra labor at $90/hour costs $3.75 per check before false reviews. At an assumed $500 of genuinely avoidable late rework, it would need more than 7.5 additional prevented escapes per 1,000 checks. No such incidence was established.

AI-generated public research, 2026-12-28. Justia title screening included US 156/379, 350–353, 356/237.1, 430, 601–606, 382/141 and 348/125. Terms included tape inspection, missing tow, adhesive, edge, shadow, oblique and label inspection. NASA NTRS queries included automated tape and fiber placement inspection. Selected US claim texts and descriptions only. No exhaustive family, drawing, prosecution or legal-status review. No aircraft trial or deployment.
