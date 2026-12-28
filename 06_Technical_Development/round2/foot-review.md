# M4X-001 · Can the second flag rescue the stationary foot?

**Reject the general detection claim and defer a disclosure.** Independent AI-generated review, 2026-12-28. Builds on [M2-001](tooling.md) and [M3X-001](foot-art.md). All calculations describe a stationary hypothetical instrument, without aircraft test data or qualification evidence.

The second flag detects a specific cancellation on a quadratic surface with ideal, independent contacts. On a smooth cubic surface the five contact readings themselves can exactly mimic a clean quadratic surface. Even a perfect mechanical implementation cannot distinguish those cases. The best remaining argument is a compact passive implementation with a measured advantage over a simpler fixture. That advantage remains unverified.

## M4X-002 · Original Whitehouse drawing and claim equations recovered

The [official US4084324 PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4084324) resolved the drawing gap left by M3X-006. Inspected Fig. 9 on sheet 4 of 5, PDF page 5, and claims 18–21 in columns 14–15, PDF pages 13–14. Fig. 9 shows spaced sensors 27–30 carried on a common support. [Readable description](https://patents.justia.com/patent/4084324) discusses removal of offset, tilt and curvature while measuring bowing surfaces.

Claim 18 combines four amplified signals with weights (1,a,b,c) summing to zero. Claim 19 specifies parallel lines of action, with first two sensors on the opposite side of the midpoint from the last two. In unsigned distance notation its two further conditions are

    −l₁ − a l₂ + b l₃ + c l₄ = 0
     l₁² + a l₂² + b l₃² + c l₄² = 0.

Put the stations in order (−rs,−s,+s,+rs), r>1. The weights (1,−r,r,−1) satisfy all three conditions. For rocker tangent slopes θₙ and θ𝒻 formed by divided height differences, the resulting signal is exactly 2rs(θₙ−θ𝒻). This holds at **every** r, including √2. Claims 20–21 allocate weighting to gains or sensitivities. The algebra of the proposed blade mismatch is therefore particularly exposed. The earlier claim also requires a traverse, transducers and amplification. A stationary mechanical ratio is a different embodiment. The even, central-land channel uses five contacts and has a separate comparison below.

## M4X-003 · Closest mechanical teachings

| Source and passage | Technical overlap | Limitation or design-around |
|---|---|---|
| [US4541182](https://patents.justia.com/patent/4541182), claims 1, 3–7 | Rail-profile instrument with a guided bearing frame and pointed pivoted feelers. Claim 4 joins two arms by a contact bar. Claim 5 nests feelers on a common shaft with contacts aligned across the rail. Claims 6–7 interleave arms on opposing shafts. | This is direct evidence against generic nested forks. Each feeler follows a rail location. The paired-end rocker with translating midpoint and fixed central land remains a narrower arrangement. |
| [US4322887](https://patents.justia.com/patent/4322887), claims 1, 6, 9–12 and specification for Fig. 3 | Vane-area gauge positions against a datum, couples separate probe sets through averaging links and uses a proportional indicator. Fingers 68, links 86 and 82, crossbar 76 and pivot 74 form a tree of paired averages. The description expressly contemplates unequal weighting by changing the linkage. | Computing flow area from dimensions differs from signed extrapolation. Positive averaging is distinct from the negative input coefficient of an overhung beam. |
| [US3959886](https://patents.justia.com/patent/3959886), claims 1, 8, 12 and specification for Figs. 2–3 | Precision stops locate a vane cluster. Separate probe averages drive an indicator through push and pull links. Fixed references, clamping and mechanical aggregation already coexist in airfoil inspection. | Indicates a throat classification. It does not establish two outputs from the same nested rocker pair. |
| [US4024646](https://patents.justia.com/patent/4024646), claim 1 and description of rocker 60 | Spring lever 66 forms a fulcrum for two spherical contacts 62, 64. Gauging block 78 and pneumatic sensing monitor vane angle. | Claim 1 also calls for a motor and jaw used to change alignment. The transferable teaching is the angular pickoff of a two-contact rocker. |
| [US5067250](https://patents.justia.com/patent/5067250), claims 1, 3, 5 | Displacement probe with a pivoting application face and a separate orientation check. At least three switches and a visual indication of their simultaneous actuation appear in dependents. | A close warning against broad height-plus-tilt verification. It checks housing orientation relative to the base, not nested chord slopes. |
| [US5048195](https://patents.justia.com/patent/5048195), claims 1–2, Figs. 2–3 description | Semiconductor alignment fixture combines support legs, multiple depth gauges, an inclined plate and leveling means. Dial indicators appear in claim 2. | Separate absolute angle reference can replace an integrated visual differential in a fixture with known geometry. |
| [US5269070](https://patents.justia.com/patent/5269070), claims 1–3 | Two hinged sliding plates detect relative angle through opposite changes in optical detector amplitudes. | Adjacent spans, optical detector and continuous sliding. Suggests independent comparison of blade tips without a load-bearing flag linkage. |
| [US7194819](https://patents.justia.com/patent/7194819), claim 1 | Opposed rocking ends in a U-shaped lever detector use thin notched flexure fulcrums. | Claim includes specific press-forming and densification limitations. A broad flexure pivot is weak territory. |
| [US4776102](https://patents.justia.com/patent/4776102), claim 1 | A material buildup gauge compares probe displacement with a preset level and actuates an indicator through contacts. | A known reference plane and electrical threshold can substitute for complex passive compensation on controlled coupons. |

[Fan et al., 2021](https://doi.org/10.1051/meca/2021003) analyze a symmetric differential lever with flexure hinges and displacement losses. [Hou et al., 2024](https://doi.org/10.1177/09544062241242666) address coupled lever and bridge amplification. Both are actuator literature, reviewed at abstract level. Neither proves the exact equal-pitch overhang gauge. [US4611408](https://patents.justia.com/patent/4611408), claims 1 and 5, offers a distinct sliding-element approach to averaging displacement in an airfoil gauge. Its backward citations led to the vane linkage references above.

**Combination attack.** A designer seeking passive multi-span metrology has an existing nested-contact layout, paired averaging trees, a two-contact angle rocker, and separate height and orientation indicators. Whitehouse supplies the exact odd-weight conditions. The even weights follow from quadratic extrapolation. These references do not establish anticipation of the exact assembly by a single claim. The strongest remaining distinction would need to be physical, such as demonstrably low reaction error while both outputs are taken from a floating linkage inside a fixed land. No evidence yet establishes such performance.

**Independent drawing checks.** [US4541182, Fig. 6, sheet 3](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4541182) shows the nested arms arranged from opposing shafts 21 and 21a around a common measurement line. [US4322887, Fig. 3, sheet 2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4322887) shows four contact pairs feeding two intermediate links and a central output. These original drawings confirm the nested geometry and paired averaging precedents independently of their titles.

## M4X-004 · What the √2 optimization actually establishes

Let N and F be averages at ±s and ±rs, with measured land height Z. To reject a constant and a quadratic term take

    H = Z − (1+x)N + xF,    x = 1/(r²−1).

At r=√2 this is Z−2N+F. An equal-pitch floating beam extrapolates a line through F then N to 2N−F. The reading must reference that extrapolation to the load-bearing land. An unconstrained rocker angle alone cannot deliver H.

For narrow and intermediate centered rectangular steps of height t covering respectively only the land and the land plus both near tips, H/t equals +1 and −x. A step reaching all five contacts disappears. Point contacts, exact centering and no pad straddling are essential. With independent equal additive errors of standard deviation σ on each height, H has standard uncertainty σ√(3/2+x+x²). The worst standardized signal apart from t/σ is

    min(1,x) / √(3/2+x+x²).

It increases for x≤1 and decreases for x≥1, giving a unique maximum at x=1. The balanced standardized factor is about 0.535. This is a useful mathematical choice under the stated error model. For raw amplitude alone every 1<r≤√2 ties. For fixed output noise alone the same plateau remains. The calculation does not establish performance for finite debris widths, correlated errors, asymmetric steps, different allowable station spacing or a mechanical flag dominated by lost motion. A centered step can also yield zero angular mismatch simply by symmetry.

## M4X-005 · Exact mixed-contamination failure

Define the mismatch D = [z(s)−z(−s)]/(2s) − [z(rs)−z(−rs)]/(2rs). For small rotations of two equal-length blades read laterally, relative movement is approximately blade length times D. On a flat surface a land rise t and the same rise under only the positive near tip give H=0 and D=t/(2s) at r=√2. The flag can therefore rescue that specific miss.

**A cubic background defeats both outputs simultaneously.** Write u as lateral position divided by s. Start with a surface z/t=u³/2. Add a lift t to the land and to the positive near tip. All five heights match the clean quadratic z/t=1+u−u²/2 exactly.

| u | −√2 | −1 | 0 | 1 | √2 |
|---|---:|---:|---:|---:|---:|
| Cubic plus two lifts, in units of t | −√2 | −1/2 | 1 | 3/2 | √2 |
| Clean quadratic, in units of t | −√2 | −1/2 | 1 | 3/2 | √2 |

Both give N=t/2, F=0, H=0 and D=0. All contact heights are identical, so any mechanism seeing only those five scalar heights has the same ambiguity. This is a kinematic counterexample. It does not establish the frequency or allowable size of the cubic term on real parts.

Even on a clean flat background, positive lifts of (1−1/√2)t at the center, t at the positive near tip and √2t at the positive far tip give H=D=0. This second cancellation requires three affected stations. No mathematical redesign of the two readout scales can disambiguate it.

Reproduce these ideal cases with standard Python.

```python
from math import sqrt
r = sqrt(2)
u = [-r, -1, 0, 1, r]
def outputs(z):
    a, b, c, d, e = z
    return c-b-d+(a+e)/2, (d-b)/2-(e-a)/(2*r)
mixed = [x**3/2 + (x in (0, 1)) for x in u]
clean = [1+x-x*x/2 for x in u]
assert max(abs(a-b) for a,b in zip(mixed, clean)) < 1e-12
for z in [mixed, clean, [0,0,1-1/r,1,r]]:
    assert max(map(abs, outputs(z))) < 1e-12
assert outputs([0,0,1,1,0]) == (0, 0.5)
```

**A conditional sensitivity bound.** If an independent profile survey limits absolute third derivative to M over the footprint, the background contributes at most M(r²−1)s²/6 to |D|. This is the third divided-difference mean value theorem applied to the four auxiliary heights. With an additional bounded mismatch error E and trip threshold τ, a single positive near lift t is guaranteed to trip in this ideal model only under a sufficient margin such as t/(2s)>τ+E+M(r²−1)s²/6. A guaranteed clean pass also needs τ≥E+M(r²−1)s²/6. Obtain M independently. Inferring it from the same readings would be circular.

## M4X-006 · Reaction errors and decision gate

1. **Negative reaction.** An output spring resisting y=2N−F by force R reflects reaction magnitudes 2R and R in opposite directions at the two midpoints by virtual work. One fork can unload. A guide that relies on compressive point contact at both couplings may separate unless independently biased or captured. Excess preload can mark a soft surface or compress the very debris being sensed. Verify each actual pad reaction throughout both travel directions. Fixed-land loading alone does not isolate readout force.
2. **Lever and span tolerances.** A gain error ε changing 2N−F to (2+ε)N−(1+ε)F leaks εq into H on a quadratic rising q at the near tips. A relative far spacing error δ leaks approximately 4δq with fixed ideal gains. Both signs can imitate debris. Calibrate effective loaded tip centers on multiple known curvatures.
3. **Blade translation.** Equal blade lengths suffice only if the fixed viewing axis isolates the intended lateral angular component. Differential pivot translation, parasitic lateral movement, unequal magnification, out-of-plane twist or parallax can mix the channels. Check pure midpoint motion with parallel rockers and then rotation at fixed midpoints. Reverse the comparator and record deadband under the same preload.
4. **Red-team benchmark.** Blind a stationary noncutting coupon comparison against a keyed contour shoe, cleaning and repeat seating, and four independent displacement pickups relative to the land. Include the exact clean/dirty pair above, flat triples, broad films and finite-radius edge contacts. Measure false holds at a fixed independently labelled miss target, reaction forces, reset drift and cycle time. The five-height electronic comparator shares the mathematical blind spot. A second offset measurement or independently surveyed guide profile is needed to test that ambiguity.

**Decision.** Do not advance a claim that a contaminated near tip cannot mask land lift. Preserve the fixed land, physically separated indicator forces and signed dual outputs as a falsifiable engineering option only if the relevant shape and contaminant populations can be bounded. No filing recommendation, cost projection or safety credit.

## M4X-007 · Search limitations

The two additional Justia title screens retrieved 1,856 distinct US publication or grant identifiers, not 1,856 claim reviews. Returned pages included [33/533](https://patents.justia.com/patents-by-us-classification/33/533?page=6) pages 6–7, 33/545, 549, 555–560, 772, 783, 832, 501, 501.05, DIG18, 74/469 and 177/256. Screened for averaging, lever, profile, pivot, flush, tilt, differential, depth, comparator, straightness, curvature and related terms. Followed citations from US4611408 and US5048195. Checked original USPTO drawing sheets for US4084324, US4541182 and US4322887. Other comparisons use the linked US texts. Crossref queries covered differential lever mechanisms, mechanical comparator gauges and multi-probe angle measurements. The multi-chord rail query timed out and several mechanical averaging or differential angle queries returned unusable responses. No full German or Japanese mechanical gauge search, abandoned-file review, legal-status verification or complete family analysis. A lack of direct results does not imply novelty.
