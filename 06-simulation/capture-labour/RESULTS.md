# capture-labour — RESULTS

## 1. The question
> From a sourced direct-air-capture or point-source capture study, what is r, the labour-hours (and energy) to remove one kg of CO2? Report a sourced range, and recompute #9327's per-household pledge line (750 x r - 0.81 h/yr) at both ends.
> (request `sr-20261019-from-a-sourced-direct-air-capture-or-point-s`)

## 2. Outcomes declared before running
| # | Kind | Declared outcome |
|---|---|---|
| L1 | **Level** | DAC r lies in 0.002–0.02 h/kg and point-source r in 0.0001–0.002 h/kg. If any central figure lands at or above 0.05, the illustrative digit stands. |
| L2 | **Level** | The sourced upper end is at least 3× below 0.05, so the pledge line at the upper end is under 36.7/3 = 12.2 h per household a year. |
| C1 | Change | The line crosses zero (no pledge needed) somewhere inside the sourced range. |
| X1 | Cross-check that can fail | Bottom-up (operating staff + energy) and cost-based central values for DAC agree within 10×. |

## 3. Numbers
Units: r in h/kg CO2. Pledge line = 750·r − 0.81 h per household a year (the 750 and 0.81 are inherited from #9327 and were not re-derived; at r = 0.05 they give 36.69, which matches #9327's 36.7).

| Case | r p5 | r p50 | r p95 | Line at p5 | Line at p50 | Line at p95 |
|---|--:|--:|--:|--:|--:|--:|
| Point source, $15–120/t | 0.00019 | 0.00064 | 0.00112 | −0.67 | −0.33 | +0.03 |
| DAC future, $100–400/t | 0.00109 | 0.00238 | 0.00380 | +0.01 | +0.98 | +2.04 |
| DAC today, $400–1,000/t | 0.00404 | 0.00668 | 0.00966 | +2.22 | +4.20 | +6.43 |
| Bottom-up DAC, corners | 0.00465 | | 0.01935 | +2.68 | | +13.70 |
| Bottom-up point source, corners | 0.00457 | | 0.01855 | +2.62 | | +13.10 |

**Sourced range, whole sweep: r = 0.0002 to 0.019 h/kg. Pledge line: 0 (a negative figure means no pledge is needed) to 13.7 h per household a year.** The illustrative r = 0.05 is 2.6× the top and 46× the break-even r = 0.00108 h/kg.

Energy per tonne CO2 (kWh, heat + electricity): thermodynamic floor ~130; point source ~700–1,100; DAC ~1,500–2,700. Labour embodied in a kWh taken as 1e-4 to 5e-4 h, so energy contributes 0.0001–0.0014 h/kg to r.

Outcome check: L1 DAC today passes (0.0067 in 0.002–0.02); DAC future p50 0.0024 passes; point source p50 0.00064 passes. L2 **fails** at the bottom-up high corner (13.7 h is above the 12.2 bar, a factor of 2.7 below 36.7, not 3) and passes on the cost-based ceiling (6.43 h). C1 passes (point source and cheap DAC cross zero). X1 passes: 0.0119 vs 0.0067, ratio 1.8×.

Input sources (all **UNVERIFIED**, typed from memory, no network tonight; check before citing):
- IEA, *Direct Air Capture 2022* — energy and cost ranges. https://www.iea.org/reports/direct-air-capture-2022
- Keith et al. 2018, *Joule* 2(8) — Carbon Engineering plant, ~$94–232/t, ~5.25 GJ gas + 366 kWh per t. https://doi.org/10.1016/j.joule.2018.05.006
- IPCC, *Special Report on CO2 Capture and Storage* (2005), ch. 3 — amine capture energy and cost. https://www.ipcc.ch/report/carbon-dioxide-capture-and-storage/
- Climeworks public price statements (about $600–1,000/t, 2023–24). No stable URL held.
- Output per labour hour (~$100): BEA GDP and BLS hours worked, rough.

## 4. What this does not show
1. **It is not a measured labour-hours figure.** r comes from converting cost to hours at the whole-economy average ($90–120 of output per hour). A capture plant's real labour share could differ by several times in either direction. The bottom-up route has two guessed inputs (10–40 staff, 4,000 t/yr plant), so it is a cross-check and not a measurement.
2. **It counts removal, not repair.** Foundations §2.2 defines a pollutant's debit as removal plus repair of the damage done while it was resident. §3.4 notes the repair half is larger and hard to measure. This r is the removal half only, so a full figure sits above these.
3. **All source figures are from memory and unchecked.** No network, so no URL was opened. Treat every input as a claim to verify.
4. **The 750 and 0.81 in the pledge line were not re-derived.** I could not find their derivation on disk. The line is only right if #9327's household count and staff share are right.
5. **Capture at scale is unmeasured.** Today's DAC plants are 4,000–36,000 t/yr. No plant has removed a gas plant's 1,000,000 t/yr, so scale effects on labour are unknown.
6. **A low r does not answer #9327's timing point.** The line shrinks, but the pledges still have to arrive before each fuel delivery.

## 5. Command and seed
```
python -I 06-simulation/capture-labour/capture_labour.py --seed 20261214 --selftest
```
Seed 20261214, n = 200,000 per case. Self-tests: 5 checks, each able to fail (pledge reproduces 36.69 at r = 0.05; break-even; monotonic; unit conversion; bottom-up vs cost within 10×; energy floor below DAC range).
