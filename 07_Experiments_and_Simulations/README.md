# Synthetic stress tests

Run python3 scripts/build.py to reproduce. Cartesian cases are equally counted counterexamples, never event probabilities. Flags mean hold for review. No connection to aircraft or approved limits.

## SIM-0006 • witness bridge

Rule | Cases | Missed challenges | Unnecessary holds
---|---:|---:|---:
loop | 24 | 6 | 0
dual | 24 | 4 | 2

## SIM-0011 • reserve bookkeeping

Rule | Cases | Missed challenges | Unnecessary holds
---|---:|---:|---:
timer | 48 | 0 | 12
logged | 48 | 16 | 0
guard | 48 | 6 | 14

Gap grid uses an unloaded target of 300 μm, offsets 0/55 μm, slope 0/20/60 μm per force unit, slip 0/35 μm, independently known fixture drift 0/15 μm. A challenge means first reading off target by >30 μm or slip >25 μm. Loop flags corrected return difference >25 μm. Dual also flags a drop >25 μm from force 1 to 2. Ideal drift subtraction favors both rules. A constant bias remains invisible. Real joints may require a loaded target instead.

Ledger grid uses 8/24/48 h, recorded demand 0.02/0.12 A, hidden demand 0/0.08 A, complete/half intervals and available budget 2/4 Ah. Timer flags at 24 h. Logged flags at 4 Ah. Guard also flags known gaps. Challenge means actual demand reaches available budget. Unknown extra loads and weak cells still evade review. No modeling of battery chemistry or voltage.

## SIM-0001 • cure rate envelope

Assume an isothermal single activated step. No exotherm, diffusion, adhesion or vitrification. Rate relative to 298 K and hypothetical time for a 3 h baseline.

K | Rate ratio | Hours
---|---:|---:
293 | 0.709 | 4.230
298 | 1.000 | 3.000
301 | 1.222 | 2.455
308 | 1.923 | 1.560
313 | 2.625 | 1.143


## Round three

[Eight-site layout sheet](NX3-layout.csv) · [Design notes](../06_Technical_Development/round3/sparse.md) · [Gauge comparison](../06_Technical_Development/round3/opposed.md) · [All new models](../00_Executive_Summary/round3.md)
