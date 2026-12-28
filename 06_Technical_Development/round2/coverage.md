# C2-001 · Preserve sealing instructions when drawings merge

**Investigating · 2026-12-28 · AI-generated proposal.** Check the revised manufacturing definition before release. A fixture can test a seam that someone made. It cannot restore a missing instruction. This route precedes [W2-002](barrier.md) and operates independently of leak testing.

## C2-002 · What was lost

In [FAA AD 2025-09-12, 90 FR 20373–20374](https://www.govinfo.gov/content/pkg/FR-2025-05-14/pdf/2025-08346.pdf), under “Request for an Explanation of the Cause and Corrective Actions Taken in the Factory,” the FAA says sealing instructions were inadvertently omitted from Boeing floor panel drawings in 2018 when build requirements were consolidated into one document. Boeing reinstated instructions, introduced a design review checklist and provided training. The directive concerns certain 787-8, -9 and -10 aircraft. Paragraph (e) describes the hazard of water reaching electronics equipment bays. The FAA does not identify the software involved or establish an ongoing control deficiency. Benchmark against the revised checklist.

## C2-003 · Carry the joint across the revision

For each applicable configuration, take an independently reviewed baseline of physical interfaces and required operations. Give each interface a direction using stable assembly datums, an ordered pair of mating surfaces and a protected side. Map parent and successor panel edges into distance along this interface. Track material, layer, required extent, terminations, splice constraints and responsible work step separately. Never derive the baseline solely from the new document. Require explicit engineering disposition for a retired obligation or alternate material.

Overlay all old and new interval endpoints. On each resulting span check coverage by an applicable successor instruction of the right type and side. Return a minimal failed span, the source callout and the responsible successor document. Ambiguous correspondence, a newly exposed interface without a baseline or an unresolved text reference requires review. A continuous operation may legitimately cross a document split. A split **physical application** can introduce a new splice even when the drawing geometry remains identical.

For two distinct pieces, model the left stop and right start as coordinates tied to their locating datums. Bound the overlap under their **relative** placement uncertainty. A shared translation cancels. Independent shifts can separate identical nominal instructions. This test should only apply where a design authority has specified a splice rule.

## C2-004 · Runnable counterexample

Run this block in Python 3. All coordinates, layer requirements and uncertainty limits are synthetic. One mock joint needs sealant and tape over the same 100 units. One continuous tape piece needs no splice. Two pieces require at least three units of guaranteed overlap. Each independent datum shifts by up to one unit. Assume fixed outside ends.

```python
def check(layers, ends=None):
    if not {"sealant", "tape"} <= set(layers):
        return "missing operation"
    if ends is None:
        return "continuous"
    stop, start, shared = ends
    if start > stop:
        return "uncovered span"
    worst = stop - start - (0 if shared else 2)
    return "review splice" if worst < 3 else "overlap sufficient"

both = ["sealant", "tape"]
assert check(["sealant", "sealant"]) == "missing operation"
assert check(both) == "continuous"
assert check(both, (52, 48, True)) == "overlap sufficient"
assert check(both, (52, 48, False)) == "review splice"
assert check(both, (48, 52, True)) == "uncovered span"
```

The duplication preserves operation count and projected length while dropping tape. The two 52/48 cases have the same nominal union and nominal four-unit overlap, yet opposing shifts reduce one overlap to two. A line-union comparison misses that distinction. This example assumes unit translation only. Rotation, stretch, curvature and uncertain associations require additional modeling.

## C2-005 · What competitors already provide

| Source | Challenge |
|---|---|
| [Open CASCADE OCAF, topological naming](https://dev.opencascade.org/doc/overview/html/occt_user_guides__ocaf.html) and [US12783743, claims 1 and 4](https://patents.justia.com/patent/12783743) | Tracking modified faces and mapping product manufacturing information onto model topology, including remapping after refinement, are established approaches. |
| [US11847381, claim 1](https://patents.justia.com/patent/11847381) and [NIST STEP File Analyzer](https://www.nist.gov/services-resources/software/step-file-analyzer-and-viewer) | Semantic annotation preservation during CAD translation and conformance analysis are available starting points. Conforming annotations can still omit a required operation. |
| [ArcGIS Pro polyline topology rules](https://pro.arcgis.com/en/pro-app/latest/help/editing/geodatabase-topology-rules-for-polyline-features.htm) and [KLayout layer checks](https://www.klayout.de/doc-qt5/about/drc_ref_layer.html) | Class-specific line coverage, endpoint matching, enclosure and overlap checks undermine a broad geometric coverage claim. |
| [US12450412, claim 1](https://patents.justia.com/patent/12450412) | Comparing transformed manual requirements and executable design checks directly attacks a broad rule-equivalence claim. |

A CAD vendor could combine these capabilities with ordinary worst-case tolerance analysis. **Reject a broad software disclosure.** The narrower question is whether a physical handoff can expose a changed datum dependency that the files fail to encode.

## C2-006 · Conditional physical alternative

On a flat training mockup, key two transparent sliding leaves independently to the two locating features. Each carries only the edge limit generated from its own successor work instruction. A third, independently prepared baseline strip has separate windows for each required layer. Moving the leaves through their allowed relative travel exposes missing marks or insufficient shared coverage. A common carriage constrains shared-datum motion. A false common-carriage selection reproduces the dangerous error, so require the mock locating hardware to determine the coupling mechanically.

Compare the checklist, a conventional CAD ruleset and the sliding template on blinded revisions with omissions, duplicates, reversed sides, document-only splits and changed locating references. Record escaped defects, unnecessary reviews and setup time. Drop the template if a two-column datum check catches the same cases, or if common source errors defeat both. No inspection credit or production use. Public US claim and tooling screen only. Gauge, stencil and tolerance-stack patent searches remain open.

## C3-001 · Executable comparison across work steps

[Source](../../scripts/round2_coverage.py) · [Synthetic input](../../data/coverage.json) · [Regression tests](../../tests/test_coverage.py) · [Physical gauge challenge](coverage-art.md)

Run `python3 scripts/round2_coverage.py` or pass the path to a JSON file in the example format. The program returns issues for engineering disposition. An empty list means only that no modeled issue was found. This is a prototype for normalized records, with no ability to interpret a drawing or validate the mapping. It has no authority to release work.

Use integer ticks. A required item defines a continuous directed interval for a joint, protected side, layer and variant. Each piece is a distinct physical application in increasing order. Merge document-only splits of one continuous piece first. Each endpoint has a nominal coordinate and coefficients for bounded shifts, one per named physical source. Each source may vary independently from −1 to +1. Reuse a name only when the physical dependency is established. A piece with unverified correspondence must be marked unmapped. Duplicate or unordered IDs within the chain, possible reordering, missing layers, nominal holes and vulnerable ends require review.

For left stop L and right start R, the lowest overlap is L₀−R₀−Σ|Lᵢ−Rᵢ|. Every term can reach its adverse extreme independently. With fixed outside ends, the sample has nominal overlap 4 and required minimum 3. Independent locators give [2,6] and flag D-1/D-2. Identical weights on the same locator give [4,4]. Two ends moving in opposite directions from the same locator still give [2,6]. The identity of a support alone does not justify cancellation.

With a shared translation and additional independent play of ±0.6 per end, the worst overlap falls to 2.8. Reset the locator freely between applications and it falls to 0.8. The regression tests use tenths of a tick to represent these examples exactly. Assign independent variable names to the two seatings unless their relation is verified. See the [sequential comparison](memory.md) for a bounded reset.

The regression suite enumerates 625 assignments of four coefficients in −2…2 for two sources and two endpoints. All intervals agree with all four box corners. A nominal-only check would call all 625 sufficient. Of these constructed cases, 520 have a worst case below 3 and 105 meet it. The grid tests arithmetic only. It contains no factory observations. The same formulas are ordinary tolerance analysis. There is no claim on the computation.

## C3-002 · What the physical comparator must add

If both the baseline and the successor omit the same sealing layer, the code cannot discover the omission. Require a separately authored interface review. A locator captured in the wrong slot or a sign reversed in a drawing export can defeat an otherwise exact calculation. A bench fixture might independently expose this error by carrying the end marks on the actual mock locating bodies. Constrain motion using physical keyed followers, not a software setting that can repeat the erroneous datum label. Index opposed travel stops from independently measured play. Test common motion, separate motion and a reversed linkage. A hard stop that never visits the required adverse motion invalidates the reading.

Use a synthetic benchmark of 12 mock document sets, 3 locator types and 2 review teams, with planted omissions and correct controls. Compare against the same checklist plus an independently filled datum table. Separate time spent preparing the baseline, resolving uncertain references, and evaluating known cases. Abandon the extra fixture if the table catches every planted physical dependency or if a wrong baseline produces a silent pass. Even 15 minutes displaced on each of 100 annual revisions at $100/hour yields just $2,500 per year before setup and support. That illustrative labor case favors a low-cost digital review unless the physical check uniquely exposes material escapes.
