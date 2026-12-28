# S2-001 · Side illumination for clear fastener seal caps

**2026-12-28 · Awaiting Evidence · Off-aircraft research only.** Related work includes PRB-0001, RTE-0001, INV-0001, [SEA-001](../sealant-review.md) and REJ-0003. The first test should determine whether a simple fixed side lamp works equally well. The more elaborate concept merits a small optics experiment only if clear, light-responsive material and side access are both realistic. No disclosure recommendation.

## S2-002 · Program need and commercial baseline

[FAA AD 2026-22-05, paragraphs (c), (e) and (g)](https://www.govinfo.gov/content/pkg/FR-2026-11-02/pdf/2026-22318.pdf) documents missed sealant inspections on certain 787-8, -9 and -10 aircraft. Preserve visual and adhesion inspection access. The rule establishes neither a cap-specific failure nor a cure delay. The [Boeing promoter patent, Example 7](https://patents.justia.com/patent/12686755) documents interest in shortening surface handling time. Neither source identifies a 787 station using optically clear caps.

[PPG PRC Seal Caps](https://www.ppg.com/en-US/aerospace/products/sealants/prc-seal-caps) already use a preformed flexible shell and added sealant. Its [technical sheet](https://assets-eu-01.kc-usercontent.com/cce44467-0106-013b-6c0b-26132a361492/1af4651c-135a-46d1-b1a2-d0c9fd12ac67/customized_Sealant_solutionsTDS.pdf) describes polysulfide and polythioether options, including filled frozen caps with a 15–30 minute thaw. The sheet provides no basis to assume those options transmit curing light. Include preparation and inspection time when comparing a conventional cap, a direct flood lamp on a clear research cap, and the proposed fixture. No existing product substitution is established.

## S2-003 · Candidate mechanism

A removable split collar indexes around an opaque surrogate stud on a flat bench panel. Use narrow opposing optical ports at two different offsets from the center. One path crosses only the outer shell. The second passes through shell and fill, just clear of the stud. Measure straight-through transmission at the actinic wavelength before the main exposure, with the measurement exposure included in the energy budget. Repeat at indexed angles. If calibrated paths disagree with the concentric model, flag the specimen for investigation. Direct the treatment light **radially inward** through the short side wall. Leave the top separately illuminated and the collar removable for inspection.

```text
Plan view of one horizontal slice, straight rays assumed

 outer probe    A ───── shell only ───── A′
 inner probe    B ── shell · fill · shell ── B′
                              ↑
 radial lamp → shell → fill → ● opaque stud
```

The sketch shows path membership, not physical scale. A flat optical interface and a known radial profile are essential assumptions. The geometry cannot observe the entire dome or the interface under an overhang.

**Claim sketch for challenge.** A detachable indexed fixture with two port pairs at unequal impact radii selected to isolate a shell and intersect its fill around an opaque central feature, and an independently directed radial emitter controlled by the two measured path losses. A dependent limitation would physically mask the intended ray during a background check and inhibit estimation when residual light exceeds the calibrated allowance. Neither claim is ready for filing. A simpler bypass would pre-characterize each shell lot and use one fixed radial exposure.

## S2-004 · Prior-art attacks

| Source and features checked | Implication |
|---|---|
| [US9533798](https://patents.justia.com/patent/9533798), PRC-DeSoto, published application 20160304251, claims 1, 2, 15–16, 20–22 | Clear shell and fill with specified polythioether, divinyl ether and filler, UV transmissivity, filler selection and UV exposure over a fastener. Reject a generic clear cap and UV cycle. Claim 22 concerns surface smoothing. Using the fixture would not by itself avoid a composition or method claim. |
| [EP1236444A1, claim 1 and Fig. 1 on sheet p. 7](https://data.epo.org/publication-server/rest/v1.2/publication-dates/20020904/patents/EP1236444NWA1/document.pdf), Sirona, DE 10107099 priority | German published application. Drawing shows outgoing guide 5, return guide 7, detector 8 and timer 15. Claim 1 uses reflected pilot light with an amplifier threshold to enable curing at a defined distance. Optical prechecks and gated curing were already disclosed. The proposed ports read transmission through different layers. |
| [US12102498](https://patents.justia.com/patent/12102498), claims 1 and 6, publication 20230102501 | Multiple image angles yield distance and desired irradiance. Claim 6 uses a dichroic multiplanar mirror. Geometry-based feedback is weak differentiation. Neither reviewed claim requires decomposition of layer transmission. |
| [US12449299](https://patents.justia.com/patent/12449299), claims 1, 3, 8, 10, 12 and 14, publication 20240019299 | Thermal compensation, signal validation and exposure control are credible off-the-shelf functions. They do not alone identify which layer attenuates a beam. |
| [PyAbel comparison, Dasch onion peeling](https://pyabel.readthedocs.io/en/latest/transform_methods/comparison.html) | Recovering concentric layers from projected paths is established inverse mathematics. The strongest attack combines this technique with commercial caps, known UV sealing and optical feedback. The narrow tool arrangement needs a measurable practical advantage. |

Independent evidence cuts both ways. [A 2024 composite study](https://doi.org/10.1186/s12903-024-04647-2) found thickness, shade and position affected irradiance and hardness. [A 2022 study](https://doi.org/10.1016/j.dental.2022.06.011) found different spatial hardness responses for two materials. [An additional side-exposure study](https://doi.org/10.3390/jfb17080383) reported improved microhardness but also a persistent depth gradient. These are dental materials, reviewed at abstract level. They motivate controls without predicting sealant performance.

## S2-SIM-01 · Why the first concept failed

Run [the Python model](../../scripts/round2_sealants.py) with `python3 scripts/round2_sealants.py`. [Tests](../../tests/test_sealants.py) cover inversion, invalid readings and counterexamples.

Start with an opposing pair on the same chord. If the beam traverses total optical depth D, the worst point under equal irradiation from both ends receives fraction exp(−D/2) of summed input. One-way exposure gives exp(−D) at the far end. Yet that comparison hides a shorter route. For synthetic concentric radii 3, 4 and 5 mm and extinction 0.3/mm throughout, the 3.1 mm offset chord needs 10.53 normalized units from one end or 3.24 combined. A direct 2 mm radial path needs only 1.82. **Reject paired chord illumination as the main treatment.** The radial path wins all nine modeled cases for the same unit minimum on the respective rays. Equal ray minima do not guarantee equal area coverage.

For the revised diagnostic, take negative log transmission on lines offset 3.1 and 4.1 mm. Within each layer, optical depth equals extinction times chord length. Solve the outer layer first, subtract it from the inner reading and predict radial attenuation. Nine synthetic pairs use independent extinctions 0.1, 0.3 and 0.5/mm. No measurements or aircraft dimensions enter the model.

| Strategy | Delivered fraction of unit radial target | Below target |
|---|---:|---:|
| One chord, uniform material assumed | 0.891–1.122 | 3/9 |
| Two chords, exact concentric model | 1.000 | 0/9 |
| Two chords, additive stray transmission of 0.01 | 0.911–0.994 | 9/9 |
| Two chords, missed local defect halving transmission | 0.500 | 9/9 |

The ideal inversion succeeds by construction. Mean input 1.871 versus fixed worst-case 2.718 implies a theoretical 31% input reduction under equal weighting. At fixed irradiance this buys at most 31 seconds per 100 seconds of that particular exposure before setup, probes, rotation or inspection. A lamp count, beam area or chemistry change breaks this comparison. No cycle saving is predicted. Refraction, scattering, eccentricity, photobleaching and shadowing can invalidate the estimate. Reciprocal stray light can fool both directions. Optical exposure cannot certify conversion, adhesion or lightning protection.

## S2-EXP-01 · Cheapest falsification and stop rules

1. Machine a nonreactive transparent surrogate with separable shell and fill analogues. Use an instrumented opaque core with independent calibrated detectors at the side and foot. First block each optical path independently, then inject a known optical bypass and an off-axis dark patch. Reject exposure control if any hidden underexposure obtains a passing prediction. A blind region is grounds to retain the device only as a characterization tool.
2. If the geometry survives, randomize fixed flood, fixed radial, single-chord and dual-chord approaches across two shell thicknesses, two fill attenuations and three eccentricities with three independent builds each, 144 units. Hold one eccentricity out of calibration. Record worst mapped exposure, temperature, invalidations, setup and total elapsed time. Retire the dual-path device if the fixed lamp matches coverage without excess heating or added task time.
3. Only after those gates, evaluate clear research coupons in enclosed laboratory equipment. Include a conventional cap baseline. Blind destructive sectioning, residual conversion, adhesion after fluid and thermal aging, leakage and inspectability. Stop at the first premature completion prediction or loss of required performance. No installed-aircraft or fuel-tank trials, release decisions or maintenance changes.

**S2-LOG-01.** AI-generated hypothesis, simulation and interpretation. Public sources accessed 2026-12-28. Screened Justia classes 433/29, 433/215, 250/492.1 and suppliers including Dymax, followed US11523889 to the official EP publication server. Queried Europe PMC for curing beam profiles and additional exposure. Google Patents returned 503, anonymous EPO OPS 403. Legal status, international equivalents, amendment histories and unpublished work remain unresolved. Next search optical attenuation tomography, annular adhesive applicators, side-emitting guides, opaque package bonding and in-line optical process control. A clean search cannot establish patentability.
