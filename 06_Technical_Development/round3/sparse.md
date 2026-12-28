# NX3-001 · Eight bond specimens instead of sixteen

**First new experiment to try, using loose coupons.** The [787 glazing review](materials.md) proposes a 16-site laboratory array to test whether two process changes interact. This alternative uses eight sites per pressing and still cancels an additive spatial bias that is any polynomial of total degree up to three. It sacrifices replication and the precision of the interaction estimate. No flight-window properties are predicted. The [FAA record](https://www.govinfo.gov/content/pkg/FR-2025-02-04/pdf/2025-02143.pdf) identifies a witness elimination and process changes. It gives no evidence that this particular interaction occurred or that these tests would have prevented it.

[Reproduction script](../../scripts/round3_sparse.py) · [Regression tests](../../tests/test_round3.py) · [Layout sheet](../../07_Experiments_and_Simulations/NX3-layout.csv)

## NX3-002 · Empty the corners and center

For a benchtop experiment, let each coordinate take one of −3, −1, +1, +3 in arbitrary pitch units. Keep only cells with unequal absolute coordinates. Use preparation A1 on rows x > 0 and A0 on rows x < 0. Use B1 on columns y = −3 and +1 and B0 on the other two. Each occupied cell tests one independent joint between the indicated preparations. Keep the labels with the two grip shoes. A run with a dropped or transposed specimen requires investigation. In a second pressing swap the A assignments only, using fresh specimens. The layout sheet records both runs.

|Row x / column y|−3|−1|+1|+3|
|---|---|---|---|---|
|−3|·|00|01|·|
|−1|01|·|·|00|
|+1|11|·|·|10|
|+3|·|10|11|·|

The original outer-versus-inner assignments cannot simply be thinned. An exhaustive search of all 256 four-site, 1,296 eight-site and 256 twelve-site equal-replication subsets of that fixed design found zero that cancel every polynomial term through degree three. This is a result for nested subsets with equal within-group weights only. Reassigning the preparations makes an eight-site solution possible. No minimum-size or uniqueness claim.

## NX3-003 · Why the change works

Use the difference of cell means D = mean(11) − mean(10) − mean(01) + mean(00). This estimates the interaction on the chosen response scale. A positive sign means matching bits. The four positive sites form a square centered on the origin. The four negative sites form its mirror. Each square has equal count and the same second moments, and each contains diametrically opposite pairs. Thus constant, linear, quadratic and cubic spatial terms cancel separately in D. Each row and column also contains one sign of each kind, so any sum of a pure row and a pure column effect cancels. The main effects do not share all these protections.

The [script](../../scripts/round3_sparse.py) checks all ten monomials exactly. For degree four the bias coefficients for y⁴, xy³, x²y², x³y and x⁴ are respectively 0, −48, 0, +48 and 0. A field x³y/8 alone produces a false +6 interaction. The 16-site arrangement cancels that particular term, but its x²y² term can fail where the sparse layout succeeds. With a perfectly repeatable additive field, swapping A alone inverts the sign of the bias and averaging the two D values removes it. A changing field, nonlinearity such as a response ceiling, or an interaction between position and treatment can defeat the result.

**Important cheaper control.** Two mirrored four-site runs also remove a perfectly stable additive field. The eight-site version earns its extra specimens only when within-run rejection of a changing low-order gradient or duplicate observations matter. Compare all three. Maintain equivalent platen loading with separately identified inert spacers if fixture mechanics demand it. Check that empty cells or spacers do not change local boundary conditions. Equalize time to press and randomize handling. A treatment effect confounded with the row sequence remains possible.

## NX3-004 · Precision, money and the kill test

For independent errors of variance σ² per coupon, D has variance 4σ²/n for n observations per treatment pair. At two versus four per pair this is 2σ² versus σ² per pressing. The standard error therefore grows by √2. Two independent reversed pressings halve each variance. Shared carrier or batch effects invalidate these simple numbers. Repeating enough sparse runs to recover equal independent precision can consume the entire coupon saving.

At an illustrative $25 per specimen, 16 instead of 32 across two reversed pressings saves at most $400 per investigation, before rework, spacers and setup. Ten such investigations produce at most $4,000 of specimen savings over the full design. Two mirrored four-site runs cost $200 less than the eight-site design at that price. There is no evidence of Boeing's costs, volumes or interest in purchasing a carrier.

First blind the analysis to prepared position fields on inert coupons. Compare the three patterns at equal total specimen budget, then at equal press cycles. Include changing saddle bias, switched fourth-order bias, saturation, a swapped identity and independently prepared lots. Report interval width, invalid runs, total cost and time as well as error against the separately known injected effect. Terminate dedicated tooling if ordinary indexed loose specimens give equal recovery and traceability. No change to required witnesses or qualification procedures.

## NX3-005 · Ownership question

The physical version could use a removable mask admitting only the eight shoes, two alternative keyed row combs, and a captive bridge released only after both machine grips seat. Earlier [Boeing US8043449](https://patents.justia.com/patent/8043449) already teaches alignment of overlapping specimens in fixture cavities. The [coupon review](materials.md) compares its claims and other gripping and witness references. A printed map and serialized loose pairs are practical design-arounds. The placement calculation is readily separated from any apparatus.

Searches on Crossref for common-centroid layout, nonlinear gradients and trend-free row-column factorial designs found [layout symmetries](https://doi.org/10.1109/tcad.2016.2561970) and [trend-free factorial experiments](https://doi.org/10.1007/bf02613518) by title, plus a [row-column design abstract](https://doi.org/10.1111/rssb.12305) explicitly addressing main effects and interactions. A second higher-order query was rate limited. These leads support searching adjacent design fields. They do not establish this exact pattern or an original mathematical discovery. No broad ownership claim. This AI-generated research is dated 2026-12-28.
