# T2-001 · Directional inspection without a wired secondary

**Decision — reject development of TEC-001 and the three-load revision.** A direct-drive loss ratio is a substantially stronger comparator than the symmetric coil used in the [initial study](../technology-review.md). Even the direct comparator fails a coil-offset challenge. No measurement here establishes bonding, lightning performance or airworthiness. AI-generated research on 2026-12-28, no human technical contribution recorded.

## T2-002 · Evidence and proposed revision

The [FAA's 787-8 special conditions, p. 71347](https://www.govinfo.gov/content/pkg/FR-2010-11-23/pdf/2010-29409.pdf) document the difficulty of inspecting embedded conductive features after assembly. [FAA AD 2018-11-13](https://www.govinfo.gov/content/pkg/FR-2018-06-05/pdf/2018-11816.pdf) separately addresses possible degraded stringer-to-skin bond performance on certain 787-8 aircraft. Its discussion mentions copper foil in service information. **Detecting conductor asymmetry would not satisfy that AD.** A possible market is pre-layup inspection of roll goods at the supplier, where a reference and both sides are accessible. No evidence yet that visual inspection leaves an economically meaningful gap.

A narrower mechanism to challenge is a crossed pair of elongated passive loops with selectable known loads, interrogated by the same read winding at a fixed footprint. A switch connects only one loop at a time. Use two loads to reconstruct each loop's impedance without wiring the bridge to it. Predict the response at a third load before revealing the reading. Hold the directional result if prediction fails. This was intended to distinguish changing coupling from changing conductivity and expose unreliable switches.

```text
single read winding → open reference + X loop (a,b,c) + Y loop (a,b,c)
                      a,b → inferred impedance → predict c → veto if inconsistent
                      X and Y → directional difference → compare with sound coupon
```

## T2-003 · Reproducible physical counterexample

Run [python3 scripts/round2_technology.py](../../scripts/round2_technology.py) and [python3 -m unittest discover -s tests -p test_technology.py](../../tests/test_technology.py) from the repository root. No dependencies. This normalized equivalent circuit uses passive magnetic coupling to two independent target current modes. It is a sensitivity model, with no fit to a particular mesh or aircraft.

Let each mode have impedance r + i, each loop self reactance one, and the air impedance of an elongated loop 0.25 + i. Primary coupling vector p = (0.35, 0.35). Directional winding q = (0.45, 0.10) or the reverse. Define F(p,q) as the sum over modes of pⱼqⱼ exp(−2hⱼ)/(rⱼ+i), with h₁=h and h₂=h+tilt. Eliminating target currents gives the direct impedance Z = 0.25+i+F(q,q). Closing the passive loop with series resistance l changes primary impedance by D(l) = (0.55−iF(p,q))²/(Z+l). Readings are complex. The unused loop is ideal open.

For a=D(0), b=D(0.5), recover Z=0.5b/(a−b). Predict D(1.5)=aZ/(Z+1.5). Subtracting similar readings amplifies noise. A series resistance shared by all three load states is algebraically indistinguishable from a change in Z. No improvement in measurement precision can make the third reading expose this error.

For the direct comparator use −Re(V)/Im(V), V=Z−(0.25+i). With identical target resistance on both axes, this ratio equals r independently of stand-off asymmetry. It is undefined at zero coupling and loses validity with drifting air impedances or unequal reactive terms. A real implementation would require an independent reference and a minimum signal veto. Directional differences miss equal changes in both axes.

Each architecture has eight complex readings. Direct uses four per axis. TEC-001 uses two shared open references and three repeats per orientation, with the shared open term cancelling in the difference. The revision uses two shared open references and three distinct loads per orientation. This matches sample count, assuming equal noise and settling. Real switching delays, parasitic capacitance, temperature, cross-mode currents, other laminate layers, unequal drive power and speed are omitted. No physical validation.

## T2-004 · Stress results

Seed 787. Each noise setting uses 1,500 fresh sound draws to fix separate 99th-percentile contrast gates, then 1,500 draws per reported condition. Uniform h from 0.03 to 0.4, tilt −0.03 to 0.03, common resistance 0.08 to 0.12. One randomly chosen axis receives the stated increment. Independent Gaussian noise per real and imaginary component. Values are percentages flagged in a synthetic distribution, never measured detection rates. The table compares X–Y differences before any veto.

| Noise | Condition | Direct impedance | TEC-001 | Recovered impedance | Direct loss ratio | Recovered loss ratio |
|---:|---|---:|---:|---:|---:|---:|
| .0001 | Sound | 1.33 | 1.20 | 1.47 | 1.33 | 1.33 |
| .0001 | +.06 | 35.73 | 35.93 | 16.27 | 100 | 69.13 |
| .001 | Sound | 1.40 | 1.33 | .73 | 1.27 | 1.40 |
| .001 | +.06 | 31.27 | 15.93 | .87 | 100 | 1.40 |
| .001 | +.40 | 100 | 100 | 15.87 | 100 | 24.13 |
| .001 | Sound, X winding +.005 resistance | 5.33 | .93 | .73 | 99.93 | 1.13 |

At low noise adding .04 resistance only at the third X load triggered the prediction veto in all draws. Adding the same resistance to all three X load states triggered it in only 0.80% while 99.20% of sound cases retained a false recovered-impedance flag. At high noise the third-state-only challenge triggered only 4.13%. The favorable direct ratio result depends on exact reference subtraction. A 2% error relative to the assumed 0.25 winding resistance almost completely defeated it.

## T2-005 · Claims and design-around screen

Searched Justia classification pages 1–3 for US 324/237 and 324/239–243, 245, 236, 234, 232, 233, 229, plus Jentek Sensors and Eddyfi NDE. Also searched impedance metrology pages 1–2 for 324/601–603, 605–606, 615–616, 625, 635–636, 638, 650, 658, 664. Title filters included direction, rotation, compensation, composite, impedance calibration and switching. Additional Federal Register terms included 787, copper foil and lightning protection. Public US texts accessed 2026-12-28. This bounded screen supplements TEC-006.

| Claim evidence | A · direction selection | B · two-load reconstruction | C · veto from withheld load |
|---|---|---|---|
| [US6992482](https://patents.justia.com/patent/6992482), cl. 1, US20020158626 | Switched relative current directions change spatial period in simultaneously energized coils | Senses substrate response without specified load inversion | No such veto in cl. 1 |
| [US8519702](https://patents.justia.com/patent/8519702), cl. 1, US20120025816 | Coherent drivers on polygonal prism switch driver and receiver roles | Active drive differs from passive load states | No withheld response required |
| [US12313592](https://patents.justia.com/patent/12313592), cls. 1, 9, 17, US20230288373 | Noncontact induction coil matrix with central ultrasonic transducer and ply orientation analysis | Different hardware and scan objective | A separate ultrasonic channel offers independent context |
| [Boeing US12287272](https://patents.justia.com/patent/12287272), cls. 1, 9, 16, US20240151627 | Drive and resonant coil arrangement, including contact-core implementations | Induced voltage for porosity evaluation rather than reconstructing a loop through selected loads | Claim 16 includes voltage threshold alert, a different observable |
| [US10890642](https://patents.justia.com/patent/10890642), cl. 1 and Fig. 1 description | Low impedance instrument calibration | Short and two shunt standards with known resistances and unknown inductances directly threaten broad multi-load claims | A further independent check would be a predictable extension |
| [US8624612](https://patents.justia.com/patent/8624612), cl. 1, US20110304347 | Stationary waveguides across moving resistive film | Network analyzer and synchronized roll handling already target noncontact web inspection | Strong alternative if both sides accessible |

Candidate limitation for search only — sequentially load two passive directional loops at one footprint, recover secondary impedance through the primary and withhold a directional comparison upon failure to predict a third load state. The inversion follows standard two-port algebra. Combining familiar switched-field testing and calibrated impedance standards presents strong obviousness risk. Two directly driven windings dispense with the inference step. No affirmative novelty finding. US published numbers are counterpart leads only. Remaining work would include independent claims in other families, prosecution histories, registers, original drawing sheets and non-US literature. Those searches have low priority given the adverse model results.

## T2-006 · Decision and next condition

No disclosure recommended. Reopen only if a supplier demonstrates a specific constraint preventing direct drive or inexpensive imaging. Before the 48-coupon TEC-007 study, a cheaper gate is to compare matched coils on the same sound and deliberately anisotropic dry artifacts, blind to air-reference drift. Independently measure winding resistance and randomize remounts. Stop if the passive probe cannot match direct sensing at equal elapsed time and equal false-alarm rate or if the reference check misses common drift. No work on aircraft or energized systems.

At an illustrative $100/hour and 1,000 independent uses, every additional $10,000 of development requires six minutes of displaced work per use before consumables and false reviews. An additional inspection with no displaced work needs separately proven avoided rework. No current evidence supports that business case.
