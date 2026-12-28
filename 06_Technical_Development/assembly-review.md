# 787 assembly • a falsification study for the gap bridge

**ASM-0001 · Investigating · 2026-12-28 · AI-generated engineering hypothesis**  
Linked to [INV-0021 and SIM-0006](../00_Executive_Summary/787.md), INV-0013 and INV-0085. Nonflight mockups only. No proprietary data, physical measurements, production instructions or finding of novelty.

## Decision

Try a three-pad fixture that *redistributes* load while holding its net force and moment constant. It asks whether two seemingly identical loaded profiles hide very different local support conditions. A positive indication prompts independent measurement. A negative indication cannot establish fit. Drop the idea if an ordinary loaded scan plus a fixed spacer check proves equally informative.

Boeing's [2022 Form 10-K, Commercial Airplanes](https://www.sec.gov/Archives/edgar/data/12927/000001292723000007/ba-20221231.htm) documents 787 inspections and rework. The [2024 Senate witness account](https://www.hsgac.senate.gov/subcommittees/investigations/hearings/examining-boeings-broken-safety-culture-firsthand-accounts/salehpour-testimony-24-04-17/) motivates a question about fit-up force. Neither establishes demand for this fixture, a fleet defect rate, or actual methods in use today. Thin curved panel surrogates are a reasonable starting point for a Boeing-oriented study. Applicability to a specific Dreamliner joint requires evidence of access, sensitivity, baseline process capability and controlled load state.

## ASM-0002 · Hidden compliance under a smooth profile

A common increase in all clamp loads excites only one deformation pattern. An elastic structure can return to exactly the same reading on unloading. Even adding a second force level can leave local bending invisible. Use the original bridge to detect hysteresis, then compare it against a self-reacting three-pad head on a curved lap coupon.

```text
                 retained carrier load
                         │
             flexure equalizer + trim
                ┌────────┴────────┐
station        −p        0       +p
load change    +δ       −2δ      +δ      reverse for second reading
                ↓        ↓        ↓      all absolute loads compressive
coupon         ═════════════════════
support        ──────┘     └────────     interchangeable central support
readout         L        M        R      independent reference frame
```

Use a captive central plunger reacting against an equal-arm outer rocker. A trim actuator transfers force between them in both directions from a preloaded state. Independently measure each contact force and the relative displacement of the two coupon faces at the three stations. A separate known step establishes absolute scale. Keep all targets and hardware on the rig. Neither hole insertion nor a film left in the joint is required.

For equally spaced stations with parallel forces, the increment vector q = (1, −2, 1) has zero sum and first moment. Acquire displacement vectors z+ and z− at opposite trim directions. Compute K = qᵀ(z+ − z−)/(12δ). In the linear model z = C F + b, K = qᵀCq/6, a projected **compliance** with units of displacement per force. Fixed offsets cancel. Uniform translation and linear tilt cancel even if they change between readings. This cancellation also hides genuine rigid offsets. Independently verify absolute gap. Reject the measurement on pad lift, force imbalance, excessive drift or a shifted datum.

Curved panels can invalidate the parallel-force assumption. In the first coupon rig, guide all pads parallel and measure side loads. If normal loads must follow surface curvature, solve force and moment balance in three dimensions and check that a nonzero redistribution exists. With only three independent contact magnitudes it may not. Stop or add redundant actuators instead of assuming the planar cancellation survives.

## ASM-0003 · Reproducible counterexample

Two synthetic compliance matrices A = 2I and B = 2I + qqᵀ/2 in μm/N are both positive definite. For every common-mode force F = t(1,1,1), both produce identical displacements. Any number of common-mode ramps will miss the difference. Redistribution gives K = 2 versus 5 μm/N. These illustrative values do not correspond to aircraft data.

```python
q = (1, -2, 1)
dot = lambda a, b: sum(x*y for x, y in zip(a, b))
for extra in (0, 0.5):
    def move(f):
        return [2*x + extra*y*dot(q, f) for x, y in zip(f, q)]
    def read(d):
        return move([3 + d*x for x in q])
    assert read(0) == [6, 6, 6]
    print(dot(q, [a-b for a, b in zip(read(1), read(-1))])/12)
# 2.0 and 5.0
```

For independent displacement errors of standard deviation σ per channel and reading, standard uncertainty in K is σ/(√12 |δ|), ignoring load uncertainty. At σ = 1 μm and δ = 1 N this is 0.289 μm/N. Fixture flexure in the same bending mode is indistinguishable from coupon compliance. Use a stiff control artifact and cross-check with an independent optical field measurement. A support defect orthogonal to q can still escape. The scalar cannot identify whether the response arose from geometry, resin, trapped material, panel thickness or friction.

## ASM-0004 · Claim-level challenge

Screened public US claims and selected specification text via Justia, including citations from US12693110. Feature A is a self-reacting load exchange preserving resultant and first moment. Feature B is a displacement projection using the same load pattern. Feature C is a separate absolute reference with an inhibit on imbalance. A dash means the feature was not identified in the cited passages. It says nothing about unreviewed claims.

| Public reference | Direct overlap | A | B | C |
|---|---|---|---|---|
| [Boeing US12693110](https://patents.justia.com/patent/12693110), publication US20230271281, claims 1, 6, 9, 15 | Robotic pilot-hole measurement with sheath, shim sizing, verification and fastening. Fiber probe wall profile. Specification describes clamp-up force and Fig. 11A discusses sealant and debris. | Clamp only | Optical profile | Reverification after drilling |
| [US4837615](https://patents.justia.com/patent/4837615), claim 1, 1989 | Optical gap probe with biased self-centering guide through a fastener hole | Spring guide only | — | — |
| [US8336222](https://patents.justia.com/patent/8336222), claim 1 | Expandable flange traverses a hole and movement measures restricted space | — | Single motion | — |
| [Boeing US12775264](https://patents.justia.com/patent/12775264), claim 1 | Surface data alignment, virtual split and double-contoured shim fabrication | — | Surface modeling | — |
| [Boeing US12837981](https://patents.justia.com/patent/12837981), claim 1 | Laser scanners registered against frame artifact and common direction | — | Coordinate transform | Artifact only |

[Bi et al.](https://doi.org/10.1177/0954405414564808) describe optimizing measurement locations for flexible fuselage deformation. [Gao et al.](https://doi.org/10.1177/0954410017740919) report different composite joint behavior with different fillers. [GM's clamp shimming work](https://doi.org/10.4271/2005-01-0824) already models flexible assembly under clamping. These are abstract-level comparisons. Crossref title queries included “aircraft assembly shimming gap prediction” and “aircraft fuselage gap measurement assembly force.” A reciprocity search returned no usable response. Family, prosecution and non-US scope remain open.

**Examiner's strongest attack.** Standard bending fixtures, equalizers, differential curvature measurement and influence-coefficient testing make the combination plausible. Measuring displacement in the excitation direction is elementary mechanics. Search three-point deflectometers, self-equilibrated proof loads, modal stiffness tests, machine-tool compliance calibration and force-controlled panel alignment before drafting anything broader. A competitor could move one central pad against fixed supports and infer compliance with an optical camera. Do not pursue a broad claim on optical gap measurement, shimming from a scan or force cycling.

**Narrow working claim for challenge.** A coupon inspection apparatus comprising a carrier having three preloaded pads, a transfer actuator reacting a center pad against a rocker coupling the two outer pads, individual pad force sensors, and a displacement reader configured to project opposing trim-state differences onto the measured redistribution pattern and inhibit recorded fit estimates upon loss of force or moment balance. Dependent variant adds a captive independently observed step and a pre/post reference drift check. A claim would require evidence that the hardware combination yields a useful benefit beyond an ordinary bend test.

## ASM-0005 · Decision experiment

Extend the existing 72-setup pilot with matched supported and recessed centers, yielding 144 configurations. On each, randomize the order of one-load imaging, the common-load bridge and the redistribution test. Blind assessors to support state. Keep one curvature for evaluation after fixing the decision threshold. Survey actual relative geometry independently and use a separate calibrated loading frame for stiffness truth. Record surface marking, pad lift, force residual, temperature, reset time and uncertainty. Include rigid offsets and sham compliant supports that produce a large K despite acceptable fit.

Reject if the actual gap-error prediction on held-out geometry fails to beat the simpler bridge at the same review burden, if marking occurs or if extra setup exceeds avoided remeasurement time. A difference in K alone is not success. At 1,000 hypothetical uses per year and two extra minutes each, the method consumes 33.3 hours annually before calibration. At 20 minutes avoided per repeat measurement, it must prevent more than 100 repeats per year to save labor. No Boeing volume or cost assumed.

A second route, **ASM-0006**, would use two opposing optical views of an external calibrated step and coupon edges, swapping the viewing directions to estimate instrument bias. It is cheaper where both edges are visible but cannot see interior support. Keep as a comparator only given the alignment-artifact prior art. No disclosure recommendation.
