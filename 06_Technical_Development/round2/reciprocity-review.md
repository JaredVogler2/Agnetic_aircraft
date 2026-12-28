# R2X-0001 · Do five contacts establish that a slit stayed open?

**Rejected as a certification or patent proposition · 2026-12-28 · AI-generated independent critique**
Related work includes [ASM-0001](../assembly-review.md) and [A2-0002](assembly.md). This is analysis of an instrument calibration coupon only. No apparatus was built, no pressure or material limits are inferred and no aircraft test is proposed.

A constant-resultant transfer is mechanically credible. Its travel measures a projected compliance. **The same measured travel and conductance can accompany different slit motions, including local reseating.** Retain the load geometry as a laboratory comparator only. Neither signal certifies continuous local separation.

## R2X-0002 · Ideal load and displacement algebra

At equally spaced positions d times (−2,−1,0,1,2), assume parallel normal forces, small motions, massless rigid equalizers, frictionless pins and contact at every pad. Branch A splits its force 3:1 between the center and an equal outer pair. Branch B divides force equally over the inner pair.

- a = (1,0,6,0,1)/8 and b = (0,1,0,1,0)/2.
- F = P a + (T−P)b with 0 < P < T. Changing P at fixed T gives q = a−b = (1,−4,6,−4,1)/8. Total normal force and moment remain fixed.
- Virtual work gives Fᵀdu = T bᵀdu + P qᵀdu. The ideal differential travel is x = qᵀu, assuming unity input scaling. For tangent pad compliance C, dx/dP = qᵀCq. The carrier coordinate bᵀu can move even at constant total force.
- For j = −2,…,2, Σqⱼ jⁿ is zero for n = 0,1,2,3 and equals 3 for n = 4. A smooth field w contributes d⁴w⁽⁴⁾(0)/8 plus higher even terms for a sufficiently differentiable profile. Constant, tilt, quadratic and cubic fields cancel. Global motion with quartic shape survives. A real, broad slit response can be suppressed by exactly the same subtraction.

**The distinguishing geometry is mathematically forced.** A symmetric normalized transfer (r,−1/2,c,−1/2,r) has zero resultant when 2r+c=1. Rejecting quadratic curvature requires 8r=1. Thus r=1/8 and c=3/4. Once those two design goals and the equal spacing are specified, the 3:1 split follows directly. A numerical ratio alone is a weak patent distinction.

## R2X-0003 · A passive counterexample to reciprocity as an opening certificate

Even granting a fixed opposite wall and taking the central pad as the slit face, the desired response is e₀ᵀCq, where e₀ selects the center. Reciprocity makes this qᵀCe₀ for symmetric C. It does **not** make it qᵀCq. A real slit has two walls, generally requiring a distinct relative displacement coordinate and a force pair conjugate to it.

Let v be five ones. Define C₁ = I and C₂ = LLᵀ, with L = I − (48/35)vqᵀ, using a common positive compliance scale. Both are symmetric positive definite because qᵀv=0 makes L invertible. Such a compliance can be realized in a linear model by independent positive springs behind a lossless linkage with motion transform L. Positive incremental stiffness does not require every pad to move in the direction of its force increment.

| Quantity per unit change of P | C₁ | C₂ |
|---|---:|---:|
| qᵀCq, input slope | 35/32 | 35/32 |
| e₀ᵀCq, center motion | +3/4 | −3/4 |

Indeed C₂q = q − (3/2)v. Differential travel rejects the translation that changes the central clearance. Equal initial aperture and preload can be chosen by adjusting initial offsets, with an arbitrarily small excursion preserving all positive pad forces. This counterexample concerns the incremental reading. Independent knowledge of the absolute geometry and constitutive behavior would add information.

A check using only Python's standard library follows.

```python
from fractions import Fraction as F
q = [F(n, 8) for n in (1, -4, 6, -4, 1)]
def dot(x, y):
    return sum(a*b for a, b in zip(x, y))
assert [dot(q, [j**n for j in range(-2, 3)]) for n in range(5)] == [0, 0, 0, 0, 3]
for k in (F(0), F(-48, 35)):
    # L^T q = q, so C q = L q.
    y = [a + k*dot(q, q) for a in q]
    print(dot(q, y), y[2])
# 35/32 3/4
# 35/32 -3/4
```

**One flow path still has width.** Under the thin, shallow, laminar slit approximation, two equal-width lateral strips in the *same slit* running the length of the path have conductance proportional to h₁³+h₂³ at fixed viscosity. With negligible edge corrections, uniform heights (h,h) and (0,∛2 h) have equal conductance. The latter is seated over half the width. Moving continuously along h₂=(2h³−h₁³)^(1/3) preserves the signal through first local contact. Local internal deformation can vary between pad contacts and is not resolved by five external displacement samples. This is a second independent ambiguity, even with perfectly isolated plumbing. Positive steady conductance through a sole verified path rules out complete impermeable blockage at that instant under the stated model. It cannot rule out partial seating or a shorter interruption than the instrument response time.

**Joint counterexample in the quasi-static limit.** Couple the input to an ideal linear return spring in both fixtures. Take the slit walls as rigid segments guided by frictionless cam followers, with negligible fluid force at the zero-pressure limit used to define differential conductance. In one fixture both lanes stay at h. In the other, prescribe h₁=h(1−s) and h₂=h[2−(1−s)³]^(1/3) with normalized input travel s from 0 to 1. The followers do no work against an unloaded wall up to first contact. Both fixtures have the same spring law, input travel and limiting conductance at every s. Only the second reaches contact. Finite lip stiffness and measurement pressure change this idealization, so use an actual optical reference to bound the error. This construction tests observability, without asserting that a specific physical coupon behaves this way.

## R2X-0004 · Hardware failure budget

- **Ratio error.** If the actual center share is 0.75+ε and each outer share falls by ε/2, the net force and first moment still pass. A quadratic background βj² leaks −4εβ into the differential signal. For synthetic β = 50 μm and ε = 0.005 the false travel is −1 μm. A force-balance check alone misses it. Measure second moment as well as resultant.
- **Parasitic compliance.** For branch input compliances cA and cB, fixed T and a differential encoder ahead of those springs, the observed tangent is qᵀCq + cA + cB. A rigid dummy removes only repeatable fixture response. A preload-dependent deviation of 0.2 μm/N in the sum over a 5 N change creates 1 μm of apparent travel. These are illustrative numbers. Pivot stiction can create a loop despite reversible slit motion.
- **Geometric errors.** Pad station errors Δsⱼ leak a linear slope m as m ΣqⱼΔsⱼ. A single central station error of 0.1 mm with m = 0.01 produces 0.75 μm of false signal. Nonparallel pad normals also invalidate scalar moment cancellation. Positive branch force does not independently prove actual pad contact in a mechanism with travel stops.
- **Pressure coupling.** Varying pressure during the mechanical sweep changes both aperture and measured flow. Even perfect mechanical reciprocity at fixed pressure cannot separate this change. Hold or independently characterize the pressure boundary, temperature and dynamic transfer function. A single branch encoder cannot diagnose these effects.

## R2X-0005 · Does ordinary five-point bending already do this?

For a standard idealization, take a constant-EI continuous beam with supports at −2d, 0 and 2d and two downward forces 1/2 at ±d. Remove the center support temporarily. Midspan displacement under the two loads is 11d³/(12EI) by the simply supported beam solution. Compliance under a unit midspan force is 4d³/(3EI). Restoring zero displacement at the center requires an upward reaction of 11/16. Each outer reaction is 5/32. With upward positive the reaction and load vector is (5,−16,22,−16,5)/32. Its normalized second moment is 1/4, while the proposed transfer (4,−16,24,−16,4)/32 has zero second moment.

Thus ordinary rigid supports impose displacement constraints and the reaction distribution depends on the specimen. The proposed equalizer ideally prescribes incremental forces while maintaining positive same-side contact. That is a genuine mechanical distinction. It does not by itself establish a measurable advantage, a patentable combination or a reliable slit-state test. The example is an analytical comparator. Other published five-point tests can use different supports.

| Public comparison | What it establishes | What remains distinct in the reviewed passages |
|---|---|---|
| [Bradtmueller et al., 1998](https://doi.org/10.1520/jte11983j) | Five-point lumber testing, removable center support and deflection yoke for elastic properties. | No force-prescribed redistribution or slit measurement established by abstract. |
| [Robeson et al., 1998](https://doi.org/10.1177/073168449801700202) | Composite laminate five-point bending can generate transverse shear cracks and delaminations. | Relevance is damage risk. No safe coupon range or 787 applicability inferred. |
| [Li et al., 2013](https://doi.org/10.3141/2370-17) | Five-point bending of multilayer bridge surfacing. Layer thickness and membrane properties influence stress and strain. | No fixed spatial-null transfer established by abstract. |
| [US4941359](https://patents.justia.com/patent/4941359), claims 1 and 3 | Articulated three- and four-point ceramic test fixtures accommodate specimen twist through rotating supports. | Adaptation by rotation is old. The inspected claims use different loading layouts. |
| [US4589288](https://patents.justia.com/patent/4589288), claim 1 | Pivoting bearing and spaced supports for nondestructive wood-panel load and deflection testing. | No paired normalized five-station transfer identified in claim 1. |
| [US5892157](https://patents.justia.com/patent/5892157), claims 1–2 and [drawings](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5892157) | Perturbation superposed on existing web deflection and incremental force extraction. | Strong challenge to generic modulation. No five-station prescribed moment null identified. |
| [US8407906](https://patents.justia.com/patent/8407906), claim 1 | End-referenced portable intermediate deflection gauge. | A second spatial difference is a natural measurement building block. Cascading it gives the fourth difference up to scale. This last observation is an inference. |

**Search boundary.** Crossref title queries included “five point bending”, “five-point bending test”, “five-point flexure”, “whiffletree load distribution”, “rocker equalizer bending loads”, “multiple point bending test fixture” and “five probe straightness”. The last two failed or timed out. Articles above were checked at abstract level. Searched [Justia class 73/849](https://patents.justia.com/patents-by-us-classification/73/849) including later pages, adjacent 73/850, 851, 855–857 and 860, and the earlier A2 collection for bending, five-point, rocker, equalizer, flexure and point-loading language. No exhaustive family, legal status or non-US novelty search. No inference from missing hits.

## R2X-0006 · Cheapest falsifier

Before considering a specialty head, compare the intended output with an independent, spatially resolved aperture reference across a transparent mock slit. Deliberately vary lateral tilt, wall support and rocker friction. Include a known partially seated condition, an open control and a rigid reference. Blind the signal interpreter to ground truth. If the recorded signals coincide within uncertainty for different contact states, abandon the inference. Even if a particular specimen separates cleanly, restrict any reported result to that geometry, calibration, pressure and bandwidth. No claim draft recommended.
