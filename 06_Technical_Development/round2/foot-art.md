# M3X-001 · Challenge to the two-span countersink foot

**Decision — reject broad claims to curvature cancellation, multiple feelers, a mismatch indicator or seating detection.** An integrated mechanism deserves a bench comparison only if a simpler reference cannot meet the same need. This AI-generated review extends [M2-001](tooling.md). Public sources accessed 2026-12-28. No physical tests or operating instructions.

## M3X-002 · A particularly close disclosure

Following the citations of [Boeing US5051933](https://patents.justia.com/patent/5051933) led to David Whitehouse's [US4084324, Measuring instrument](https://patents.justia.com/patent/4084324), issued in 1978. See [official drawing and text](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4084324), Fig. 9, transducers 27–30 and claims 18–21. **The description expressly proposes removing instantaneous offset, tilt and curvature from measurements of surfaces that bow.**

- Claim 18 places four transducers on a common support, traversing substantially the same path. It combines their amplified outputs with zero-sum weights to suppress datum imperfections.
- Claim 19 places two on each side of the midpoint with substantially parallel lines of action. The HTML transcription omits equations. Claims 20 and 21 distribute the weighting between amplifier gains and sensor sensitivities.
- The proposed device is stationary, with a central load-bearing contact and four auxiliary contacts. In the proposed even output the four auxiliary weights alone do **not** sum to zero. The central land supplies the fifth term. This is an important difference from claim 18, although using the load point as a fifth mechanical reference may be an ordinary adaptation.
- For symmetric stations at −2s, −s, +s and +2s, weights proportional to [−1, 2, −2, 1] cancel constant, linear and quadratic components. This independently derived four-point result is the proposed tilt-compensated comparison of rocker rotations. It is especially exposed to Whitehouse's teaching. The weights are an analytical comparison, not a quotation of claim 19.

No single reviewed document was shown to disclose all proposed mechanical limitations together. That observation has limited value given the combination evidence below.

## M3X-003 · What the mechanism actually computes

Let A₁ and A₂ be the means of the two readings at ±s and ±2s, respectively. Let rᵢ = z₀ − Aᵢ, where z₀ is the loaded land height. Then

    C = (4r₁ − r₂)/3
      = [z(−2s) − 4z(−s) + 6z₀ − 4z(+s) + z(+2s)]/6.

This is a fourth finite difference divided by six. Equivalently, apply [Richardson extrapolation](https://mathworld.wolfram.com/RichardsonExtrapolation.html) with scale factor two and second-order error to two chord readings. [Finite differences](https://mathworld.wolfram.com/FiniteDifference.html), example 7, illustrates why even a cubic disappears. The 4 to −1 ratio follows directly from selecting the span ratio. For a different outer span λs the weights become λ² and −1, normalized by λ²−1. Changing the span is a cheap numerical design-around.

**A raw midpoint veto cannot identify the contaminant.** For center lift h and a quadratic surface rise q at ±s, the residual pair is (h−q, h−4q). A particle t under only one far feeler on a flat produces (0, −t/2). Exactly the same pair occurs with h=q=t/6 and no particle at any feeler. Any flag driven solely by those two averages must treat these cases alike. A conservative hold may be useful. It cannot diagnose the cause.

If the separate veto observes the two raw **rotations**, check

    V = [z(+2s) − z(−2s)] − 2[z(+s) − z(−s)].

A single far particle gives |V|=t. A pure quadratic with a center lift gives V=0. However, a cubic term bx³ yields V=12bs³. Equal particles on both far contacts give V=0 while C=t/3. Uniform contamination of all five points disappears from both channels. Preserve two independent readings through the linkage. A single differential pointer cannot recover that lost information.

## M3X-004 · Other claim attacks and substitutes

| Source | Specific overlap | Limit of comparison |
|---|---|---|
| [Boeing US5051933](https://patents.justia.com/patent/5051933), claim 1(c) | Determines whether an aerodynamic surface point is above the line through its neighbors. A single chord comparison already exists in the intended industry. | Stored profile and convex point processing, with no stationary loaded stop required. |
| [US4592149](https://patents.justia.com/patent/4592149), claim 1 and [USPTO sheet 1](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4592149) | Multiple biased probes embedded in a fixed curved member check deformation as a separate frame lifts the workpiece. Fig. 1 shows distributed sensors 24 and central 24a. Fig. 4 sections one sensor through member 11. | Uses a matched curvature and lifting frame. No specified two-span differential. |
| [US5822877](https://patents.justia.com/patent/5822877), claims 1–2 | A shared carrier interrogates multiple locations in one coordinate measuring cycle with individual signals. | Moving coordinate machine and multidirectional probes. The reference land and gain geometry are different. |
| [US4718173](https://patents.justia.com/patent/4718173), claim 1 | Predetermined support spacing, pivot freedom and three annular contact sectors on each measuring foot. | Measuring ruler with adjustable feet, no local differential result. |
| [US5540082](https://patents.justia.com/patent/5540082), claim 1 | A workpiece reference table carries a perpendicular nozzle. Back pressure is compared against a restricted reference passage. | Direct alternative for checking seat contact through air flow. Does not identify what causes stand-off. |
| [US6674029](https://patents.justia.com/patent/6674029), claim 1 | Multiple nozzle-based pressure switches and comparison passages serve several positions. | Specific connected switch hardware. No mechanical bridges. |
| [US9404779](https://patents.justia.com/patent/9404779), claim 1, publication 20140083203 | Workpiece back-pressure sensing with detachable internal nozzle and sensor passage. Cites the previous two grants. | No weighted spatial comparison required. |
| [US20110157576](https://patents.justia.com/patent/20110157576), claims 1–2 | Fluid gauge with a measurement conduit plus two reference conduits. | Reference gaps in an instrument differ from sampling two spans of the same surface. |

The [SMC ISA3 digital gap sensor](https://www.smcusa.com/products/isa3-digital-gap-sensor-2-screen-3-color-ip67~161491) explicitly addresses workpiece seating before machining and triggering the next assembly operation. Its listed ranges include 0.01–0.03 mm, 0.02–0.15 mm and 0.05–0.30 mm. These are range options, not guarantees of precision or ability to detect particles. No aircraft compatibility verified.

[Scanning multi-probe straightness measurement, 2005](https://doi.org/10.4028/www.scientific.net/KEM.295-296.253) describes two sets of three probes and differential output. [Six-probe guide rail measurement, 2012](https://doi.org/10.4028/www.scientific.net/AMM.217-219.2669) uses rotation and a second scan to estimate zero differences. [Zero difference elimination, 2009](https://www.jstage.jst.go.jp/article/jjspe/75/5/75_5_657/_article/-char/en) explicitly requires stable reference spacing and reproducible offsets. Abstracts support the challenge to multi-probe subtraction and calibration. They do not establish this linkage.

## M3X-005 · Design-around and funding gate

**Strongest shop substitute.** Put isolated sensing ports beside each rigid seat of a stationary fixture. Compare individual back-pressure states after a no-contact reference check, with a known sound master matching the coupon geometry. This removes the compound flexure, averaging forks and exact lever ratio. It needs air, controls and cleaning. A blocked port can falsely imitate contact, and a particle between sensing regions can evade it. A no-contact reading checks only some blockage modes. Avoid air-driven debris dispersal in the test design.

**Strongest passive substitute.** For a family with controlled curvature, a keyed interchangeable contour shoe and one ordinary short-span comparator can remove the known geometric offset. Keep the original plain clean-and-reseat check as the low-cost baseline. Both avoid the second rocker and its additional dirt traps. An electronic five-point bridge would also reproduce the numerical result while omitting a claim restricted to mechanical force transfer.

A remaining narrow hypothesis is **a stationary fixed land that carries the primary load, two mechanically nested forks that independently preserve midpoint translation and angular motion, and separate visible outputs for the weighted translation and angular inconsistency without loading the feelers through the stop**. A competitor can replace angular sensing with individual travel limits. A common fixture, known weighted cancellation, and a standard lever readout together make an obviousness challenge credible. No disclosure recommendation yet.

Challenge all approaches on the same blinded plate set at equal inspection time. Include a lone far particle, the indistinguishable center-lift-plus-curvature pair, matched far particles, broad films, cubic profile changes, a clogged port, and stiff or jammed pivots. Record independent true center movement, misses, false holds, time and return-to-zero after cycling. Stop if an ordinary cleaned shoe or commercial gap check gives equivalent protection, if a veto adds no measurable advantage at matched false holds, or if inspection introduces surface marking or loose fragments. No aircraft operation proposed.

## M3X-006 · Search boundaries

Screened Justia classification listings pages 1–4 under US 73/105, 73/37.5, 33/521, 533, 535, 536, 544, 557, 269/21, 22, 309, 900, 279/3 and 4.04 plus SMC and Kosmek assignee variants. Screen terms included curvature, flatness, waviness, multi-probe, straightness, seating, position, pressure sensor and surface profile. Followed backward citations from US5051933, US4592149, US5822877 and US9404779. Checked SMC's product catalog, Crossref records, J-STAGE and mathematical references. Scientific.net article pages returned 403, so the two linked conference abstracts came through Crossref. Some additional Crossref term searches timed out or returned 429. Google Patents returned 503.

A bounded US screen is insufficient to establish novelty or clearance. No complete international family, prosecution, equivalents, expiration, abandonment or legal-status review. Next priority would be Japanese and German metrology, mechanical profile filters, clockwork differential linkages, machine-tool pneumatic seating checks and prior art on multi-chord track geometry. Historical disclosures can undermine novelty regardless of enforceability.

Official sheet inspection succeeded for US4592149, figures 1 and 4. Attempts to retrieve USPTO drawings for US4084324, US5051933, US5822877 and US9404779 timed out or returned incomplete streams. Figure 9 of US4084324 is described here from its specification. Verify the original figure and equations in the official file before relying on any particular gain formula.
