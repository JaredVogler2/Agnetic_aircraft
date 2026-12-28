# NS3-001 · Does a recorded load reproduce check-valve cycling?

**Decision — test the load replay assumption before building new equipment.** For the 787, public records establish a historical mismatch in flapper cycling. They do not identify acoustic feedback as its cause. A synthetic example shows how a pulse trace valid on one surrogate can miss contacts on another. A simple passive fixture might capture the same effect at lower cost. No disclosure or aircraft change recommended.

## NS3-002 · 787 evidence and limits

[FAA AD 2020-17-13, 85 FR 54885, effective October 8, 2020](https://www.govinfo.gov/content/pkg/FR-2020-09-03/pdf/2020-19387.pdf), applies to certain 787-8 and 787-9 airplanes. See “Request To Clarify Discussion,” paragraphs (c), (e) and (g), and the cost table.

- The FAA reported fatigue failures of aluminum cabin air compressor outlet check-valve flappers and excessive Y-duct temperature. Boeing clarified that open/close cycles exceeded design requirements. The FAA agreed with the clarification. The explanation connects a broken valve to reverse flow during single compressor operation and subsequent duct degradation.
- The directive required replacement of the inboard and outboard outlet check valves on both packs. The FAA estimated three work-hours at $85 per hour per valve and listed $0 parts cost, with a warranty caveat. This historical regulatory estimate does not establish market price or avoidable savings.
- No evidence here establishes a continuing issue with replacements, applicability to the 787-10, a deficient Boeing test method, a specific waveform or an installed resonant mode. The proposed application is generic supplier development testing for future pneumatic components.

[NASA NTRS 20100017134](https://ntrs.nasa.gov/citations/20100017134) describes interactions between fluid-system pressure disturbances and structural modes in propulsion systems. [NTRS 20070018857](https://ntrs.nasa.gov/citations/20070018857) discusses resonance, flow instabilities and valve dynamics. These abstracts establish reasons to test coupling. They do not supply aircraft parameters. A [2021 compressor reed study](https://doi.org/10.1088/1757-899X/1180/1/012020) reports varying air pulses and laser measurements of valve movement in a dedicated impact-fatigue system. The abstract explicitly says the reeds were not tested to failure. Reed and pivoting check valves differ mechanically.

## NS3-003 · Two routes

**A · Paired load-transfer fixture, selected for investigation.** A removable test head for a dry, transparent surrogate has a common optical travel reference and two interchangeable load paths. A passive side chamber couples to the moving flap through a compliant diaphragm. A matched dummy insert preserves the attachment geometry while a feedback actuator replays a recorded total load. Use the same optical reference, fixture and timing in both modes. Check that the reference coupon reproduces itself before testing a second coupon with a different return spring. Track contacts on each stop, incoming velocities and local strain. The question is whether changing the coupon changes its own applied load enough to invalidate reuse of the trace.

    forcing → surrogate flap ⇄ passive chamber
                    ↓ displacement and independent force reading
              stored load from reference coupon
                    ↓
    replay → second coupon, then compare with its own coupled run

**B · Replaceable mechanical contact witnesses.** Split a surrogate stop into flexure-mounted pads with mechanically isolated force records for the seat and opening stop. This separates impacts at opposite ends even if a remote sensor confuses them. Reject as first choice. Changing compliance changes rebound, and high-speed optical tracking can distinguish both stops without introducing a new contact surface. Revisit only if occlusion prevents optical observation and measured pad compliance is negligible.

The cheapest competing process is a fixed passive chamber, a swept source, high-speed video and a direct force record for every coupon. If that is feasible, retaining a dedicated replay head needs an independent benefit such as identifying a subset of transfer tests that can safely be omitted in later research.

## NS3-004 · Counterexample using a passive mechanical analogue

Run [python3 scripts/round3_systems.py](../../scripts/round3_systems.py) from the repository root. No external packages. All values are dimensionless. This is a lumped oscillator model of a possible feedback mechanism. It is neither a flow simulation nor a stress-life prediction.

Let x be flap travel limited to [0,1] and y a movable branch mass. Unit masses share a coupling spring. The source f drives the flap.

    f = 0.5 − 0.8 cos(ωt)
    x'' = f + 0.36(y − x) − kx − 0.15x'
    y'' = 0.36(x − y) − b²y − 0.12y'

With no drive or contacts, stored energy is half the sum of x'², y'², kx², b²y² and 0.36(x−y)². Its derivative is −0.15x'² − 0.12y'². The coupling is passive. At a stop the velocity reverses with restitution 0.25. Record kinetic loss 0.5(1−0.25²)v² on every collision. Count a new contact with the same stop only after retreat by 0.2. That threshold suppresses small bounces and is an assumption. Counts combine seat and open-stop contacts, not complete cycles.

Record f + 0.36(y−x) at k=1. In replay this trace replaces the combined force, removing feedback from the changed coupon. The script checks that replay on k=1 reproduces that coupon's contact count and loss exactly, a numerical consistency check. For new stiffness values compare replay against direct coupled runs starting at rest. The grid spans five drive frequencies, four branch frequencies and four changed stiffnesses over twelve drive periods. No random sampling.

| Step | Replay undercounts | Same count | Replay overcounts | Total coupled / replay contacts | Median absolute loss difference |
|---:|---:|---:|---:|---:|---:|
| 0.0100 | 6 | 73 | 1 | 1,851 / 1,848 | 0.1152 |
| 0.0050 | 6 | 73 | 1 | 1,851 / 1,848 | 0.1148 |
| 0.0025 | 6 | 73 | 1 | 1,850 / 1,848 | 0.1145 |

**Aggregate totals hide the direction of the error.** At ω=0.8, b=0.5, k=0.9 the coupled run counted 16 contacts and replay counted 22. With only k changed to 1.1 the same comparison gave 16 and 14. At ω=1, b=0.8, k=0.7 both counted 23 but kinetic losses were 3.8697 and 4.4241. All three count comparisons survived step refinement. The overall count changed by one, so the contact solver is not fully converged. Semi-implicit Euler with position clipping omits within-step impact timing. The model omits hinge friction, spatial flow, thermoelasticity, pressure-dependent sealing, multi-flap motion and material damage. The 80 cases provide counterexamples, not defect probabilities.

## NS3-005 · Prior-art attack

Working independent claim to challenge — a bench fixture with interchangeable coupled and trace-driven load paths registered to the same flap travel reference, an independent load sensor, and a controller that requires a successful same-coupon replay before reporting a second coupon's difference between its own coupled impact record and the first coupon's replay. Dependent limitation — maintain separate approach-speed distributions at opposing stops and suppress comparisons when insert changes move the static reference beyond calibration.

| Public US record | Existing mechanism | Effect on proposal |
|---|---|---|
| [Southwest Research Institute US7946382](https://patents.justia.com/patent/7946382), claims 1–2, publication 20070289653 | Compressor piping, filter bottle, tunable side branch and control based on pressure frequencies. A piston varies volume. | Strong overlap on branch tuning and instrumentation. Its suppression objective alone offers no useful distinction. No cross-coupon replay gate identified in these claims. |
| [US8591208](https://patents.justia.com/patent/8591208), claims 1–2, publication 20100329899 | Compressor valve-cap absorber with multiple chambers and choke tubes matched to different pulsations. | Reject a broad claim on switching chamber response at the valve. The claimed installation differs from a removable development rig. |
| [IHI Southwest US9557303](https://patents.justia.com/patent/9557303), claims 1–2, publication 20150096380 | Opposed phased-array probes compare in-use valve signals against standard waveforms. Description explicitly discusses flutter visualization. | Reference-waveform comparison and observing check-valve motion are already represented. The proposal changes the physical loading between tests. |
| [Hamilton Sundstrand US12055227](https://patents.justia.com/patent/12055227), claims 1–2, publication 20220341501 | Paired flappers, planar bumpers and a flat stop strip on posts. | Demonstrates design-specific stop contacts. A witness that replaces the surface can change the tested geometry. No inference of 787 fitment. |

A test engineer could combine the published reed rig, conventional controlled force replay and a passive chamber with a standard repeatability check. The narrower sequencing claim therefore faces substantial combination risk. A conventional two-rig comparison with separately calibrated sensors avoids the shared head. Search next in hybrid structural simulation, force replication, dynamic substructuring and industrial durability-test control before spending on IP.

## NS3-006 · Cheapest decision experiment and economics

Start with a guarded, low-energy mass-spring demonstrator using an independent displacement sensor, load cell, fixed passive branch and existing laboratory actuator. Use inert, uninstalled mock flaps only. Randomize direct and replay order across three spring lots, two branch settings, three drive frequencies and three repeats, giving 54 pairs. Hold out one lot. Include a disconnected branch, reference self-replay and a direct repeat after each insert swap. Blind the video reader to mode. Measure applied load mismatch, counts by stop, incoming speed, strain range, fixture shift and test time. Stop if reference replay cannot match direct repeats within measured uncertainty. Drop the fixture if between-mode differences vanish within repeatability, if a fixed-chamber sweep catches the same cases faster, or if kinetic loss does not track independent strain. Even a successful result would justify only further fatigue research.

Synthetic threshold only. A $24,000 incremental test head plus $60 operating cost per study must displace more than $300 of work per study over 100 studies to yield a positive return before qualification. At $120 per burdened hour this exceeds 2.5 hours per study. With 20 studies the threshold exceeds 10.5 hours. Running both modes adds time, so absent measured savings from avoiding later tests the current financial case is negative. Do not credit the FAA replacement costs.

AI study, 2026-12-28. Federal Register term searches included 787 and air conditioning or overheat. NASA NTRS searches included valve flow instability and compressor dynamics. Crossref title screening included compressor reed fatigue and check-valve dynamics. Justia US title screens included 73/577, 583, 592, 114.77, 137/527, 527.4, 417/540 and 181/250–255. Terms included flapper, valve testing, flutter, tunable, side branch, fatigue test and pulsation. Selected US claims and specification passages only. No exhaustive drawing, priority, international family, prosecution or legal-status review. No aircraft data, physical test or inferred service rates.
