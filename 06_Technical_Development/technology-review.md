# TEC-001 · Can a removable probe distinguish hidden conductor directions?

**787 relevance · Investigating · 2026-12-28 · AI-generated bench hypothesis.** No installed aircraft changes. Related work includes INV-0021 for clamp history, INV-0037 for cap handling and INV-0097 for spatial sampling. No inspection credit, physical validation, patentability finding or claim about current fleet defects.

## TEC-002 · Documented problem

The FAA's [787-8 special conditions, 75 FR 71347](https://www.govinfo.gov/content/pkg/FR-2010-11-23/pdf/2010-29409.pdf) discuss hidden electrical bonding features that can be difficult to inspect after assembly without damage. Examples include embedded foil or mesh, clamping force and faying-surface bonds. This is unusually direct evidence of an inspection problem. It establishes neither a particular current stack nor a defect rate. [14 CFR 25.581](https://www.law.cornell.edu/cfr/text/14/25.581) provides lightning protection context. A local electromagnetic measurement cannot qualify lightning performance, adhesion, actual fastener preload or fuel system safety.

A plausible Boeing use would be screening dry composite production test panels for spatial changes in their conductive layer before expensive follow-up characterization. A related supplier use would be comparing roll orientation and splice consistency between lots. First establish whether ordinary imaging before layup already addresses the problem more cheaply.

## TEC-003 · Fixed footprint with switchable magnetic coupling

A reusable inspection head carries one symmetric impedance coil over two independently switchable, orthogonally elongated passive loops on a removable dielectric face. The loops are in the probe. No tag, wire or magnetic film remains in the structure. Rather than moving or rotating the probe between readings, close one loop at a time to change the spatial distribution of induced current. Measure the complex impedance at the same coil throughout. A rigid test fixture and independent optical distance gauge check position and tilt.

```text
 impedance bridge ── single coil ── open / X / Y / Y / X / open
                          ⇅
               crossed switchable loops     ⇐ probe face
                 controlled standoff
             ───── coating surrogate ─────
                mesh on dry coupon          ⇐ test object
             ───── laminate backing ──────
```

Pair symmetric time samples to suppress linear drift. Check the open-state repeat, each loop's air response and a reference coupon before and after a pass. Compare the complex X–Y difference and the open response separately with a matched sound panel. If lift, orientation or reference behavior falls outside calibration, report indeterminate. The revised objective is to detect directional deviations that a symmetric coil misses. Normal variation in carbon-fiber orientation is an obvious confounder. Retain conventional inspection throughout.

## TEC-004 · Physics that could kill the idea

In a low-frequency lumped model with one target current mode, let b and c be the drive-to-target and passive-loop-to-target mutual reactances, k the drive-to-loop mutual reactance, Z the target impedance and L the closed loop impedance. Elimination of the two induced currents gives open target contribution B = b²/Z and an extra closed-loop contribution (k − i bc/Z)²/(L + c²/Z). If c/b is fixed, the second measurement is completely determined by B and known constants. **Reject the original idea that a single switched loop inherently separates lift-off from conductivity.** Only spatially distinct couplings to multiple modes could add useful direction information.

The following synthetic calculation uses mutually uncoupled X and Y target modes, unit self reactances, normalized impedances and assumed exponential attenuation. It ignores switch parasitics, real mesh geometry, discrete strands, coil losses, anisotropic background and noise. The scalar tilt term is a coupling asymmetry, not an angle. Python 3 reproduces all rows.

```python
from math import exp
def test(rx,ry,h=0,tilt=0):
    a=[exp(-h),exp(-h-tilt)]
    z=[rx+1j,ry+1j]
    b=[.35*i for i in a]
    def inner(v,w):
        return sum(x*y/t for x,y,t in zip(v,w,z))
    def d(u,v):
        c=[a[0]*u,a[1]*v]
        return (.55-1j*inner(b,c))**2/(.25+1j+inner(c,c))
    return inner(b,b),d(.45,.10)-d(.10,.45)
for args in [(.1,.1),(.5,.1),(.1,.5),(.5,.5),(.1,.1,0,.1),(.5,.1,.5)]:
    raw,diff=test(*args)
    print(args,round(abs(raw),5),round(abs(diff),5),round(diff.real,5),round(diff.imag,5))
```

| TEC-005 synthetic case (rx, ry, h, tilt) | Open magnitude | Difference magnitude | Real difference | Imaginary difference |
|---|---:|---:|---:|---:|
| 0.1, 0.1, 0, 0 | .24378 | 0 | 0 | 0 |
| 0.5, 0.1, 0, 0 | .22765 | .02566 | −.02002 | −.01605 |
| 0.1, 0.5, 0, 0 | .22765 | .02566 | .02002 | .01605 |
| 0.5, 0.5, 0, 0 | .21913 | 0 | 0 | 0 |
| 0.1, 0.1, 0, 0.1 | .22169 | .01314 | −.00305 | .01278 |
| 0.5, 0.1, 0.5, 0 | .08375 | .01007 | −.00799 | −.00613 |

Swapping the directions preserves the open signal but reverses the signed difference. Equal changes in both directions disappear from that difference. A sound asymmetric setup produces a larger difference magnitude than the last changed case. No universal magnitude threshold separates even this small set. A conventional pair of directional coils could provide the same information with less switching complexity.

## TEC-006 · Prior-art attacks

Screened Justia US classes 324/261, 324/239 and 324/228, Jentek Sensors and Boeing listings, NASA NTRS queries “lightning protection composites” and “eddy current carbon fiber,” and Federal Register “787 lightning mesh.” Crossref returned 429. US comparisons below are selected claim 1 and specification screens. Check all independent claims and continuations, including foreign claims, before any investment. Neither legal status nor priority coverage independently established.

| Public record | Already taught | Remaining question |
|---|---|---|
| [NASA SansEC, 20150001257](https://ntrs.nasa.gov/citations/20150001257) abstract | Conductive spirals coupled to composite surfaces reveal impedance changes while serving a lightning protection role. | Could a removable interrogator with switched loads be a routine relocation of these resonators? |
| [NASA linear-drive MWM arrays, 20130000611](https://ntrs.nasa.gov/citations/20130000611) abstract | Fiber direction affects eddy-current sensing and models relate measured signals to material properties. | Direct threat to any broad directional sensing claim. Compare two linear drives directly. |
| [US 11802851](https://patents.justia.com/patent/11802851), publication 20230095662 | Claim 1 uses differently spaced sensing elements for metal powder over processed material. Description discusses multiple lift-offs and segmented fields. | Changing field geometry is old. Check whether switched passive loading is disclosed elsewhere in the family, including serial 16/445,166. |
| [US 10775346](https://patents.justia.com/patent/10775346), publication 20180217099 | Claim 1 vector-combines responses from adjacent eddy-current sensors into a virtual channel for detection. | Here the same read coil is measured across sequential physical states. A two-sensor implementation reduces that distinction. |
| [US 12625110](https://patents.justia.com/patent/12625110), publication 20220412918 | Claim 1 includes an encoded array and multichannel defect library with correlation. Description considers orientation-dependent libraries. | A local reference difference avoids needing a signature library. The strongest substitute is an existing encoded array. |
| [US 12753314](https://patents.justia.com/patent/12753314), publication 20240026164 | Boeing claim 1 specifies a co-curable layered UV/visible-resistant lightning protection assembly. | Relevant material context only. No inference of 787 use. |

Preliminary independent claim to challenge — a removable probe having one impedance read winding and two independently closable passive loops with different directional sensitivities, and a controller measuring that winding in both closure states at a common footprint and retaining signed differential and open-state responses. Dependent limitation — mirror the sampling sequence around a common time, vetoing a result when the opening and closing reference readings disagree beyond calibration.

The strongest combination attack joins segmented eddy-current fields, ordinary transformer load modulation, differential referencing and mirrored drift cancellation. A cheaper design-around uses two driven orthogonal coils. Search next for “switched shorted turn,” “load modulated inductive probe,” “reconfigurable eddy-current coil” and “expanded foil conductivity mapping” across instrumentation, semiconductor inspection and inductive position sensors. No indication yet that the combination produces an unexpected benefit.

## TEC-007 · Stop/go bench experiment

Use clean, dry, uninstalled coupons only. Compare a single coil, orthogonal direct drives, and the switched head with identical measurement time. Make six independent specimens in each of four states (intact, altered X, altered Y, altered both) and two backing orientations, for 48 coupons. Characterize the conductor optically and by four-terminal measurements before covering. Randomize three stand-offs and two fixture tilts for 288 paired conditions per method. Keep two entire specimens per cell hidden until all rules are fixed. Analyze by specimen, never count the six positions as independent coupons.

Report direction confusion, sound false alarms, missed bilateral changes, indeterminate fraction, cycle time, switch heating and drift. Stop on undetected bilateral changes in the combined channel, sensitivity to remounting comparable to defect contrast, or no improvement over direct orthogonal drives in either error at matched time or time at matched error. Even a clean pilot would require independent larger probability-of-detection work, environmental and geometry transfer, electromagnetic compatibility and formal process approval. Exclude energized aircraft and fuel environments.

## TEC-008 · Conditional economics and decision

Synthetic example for screening only. Assume $30,000 initial rig and study cost, $3 per inspection consumables, a $100/hour burdened resource, 12 minutes of truly displaced work, and 5% additional reviews at $80 each. Contribution = $20 − $3 − $4 = $13 per use. Break-even = 2,308 uses before qualification, maintenance and financing. At four minutes displaced, contribution becomes negative. If all current checks remain, the additional screen must instead demonstrate measurable avoided rework. No Boeing cost or volume used.

**Awaiting evidence.** Keep this as a cross-program research option. Start with the matched direct-drive comparison and competing patents. Reject broad claims to sensing lightning protection or identifying bond strength. No disclosure recommendation until both the physics and prior-art challenges are resolved.
