# Services off the receiver, two lists, two care figures — declared before running

> **Date:** 2026-12-08 · **Request:** `sr-20261129-addendum-to-sr-20261128-us-method-stable-ban`
> **Written before the first run of `stable_band_services.py`.**

## Inputs (fixed)

- Population, gate, capacity, ages: as `stable_band_kappa.py` (N = 60,000, seed 7, age seeds 11–15, M = 100, `R_max` = 56,446 units = 0.85 × 66,407 wanted, `P` = 0, κ = 1,380/365).
- A unit is one median year of lifestyle, 1,380 h. A person who wants `w` units has `s·w` units of services, with `s = S/1,380`, where `S` is the list's hours (list a: care + 87; list b: care + 87 + 59 + 13).
- **Services arm (capacity used):** the service units are never refused and are counted against `R_max`. The gated request is `(1 − s)·w`. Past debit is rebuilt at `1,380 − S` h/yr. The band counts as rationing while `gated admitted + s·Σw ≤ R_max`.
- **No-capacity arm (N1):** same request and past debit, but the service units are not counted against `R_max`. `R_max` stays 56,446 for the gated goods.
- **Sensitivity (N2):** services use no capacity, and `R_max` is cut to `(1 − s)·R_max`, which is the goods-only capacity. This is arithmetic that I expect to give `(1 − s) × 1.017`.
- `F` = 2 (asked) and 10 (context).

## Declared outcomes

| # | Kind | Declared |
|---|---|---|
| D1 | **Level** | Instrument: with `S` = 0 the code reproduces 1.017 at F = 2 and 0.330 at F = 10, one-day and cumulative, within 0.005 |
| D2 | **Level** | Capacity used, F = 2, one-day ρ\*: list (a) at care 253 in **[0.60, 0.78]**; list (b) at care 253 in **[0.50, 0.72]**. Both below their lower edges, 0.815 and 0.716, so both bands are closed |
| D3 | **Level** | Capacity used, care 218: list (a) in [0.62, 0.80]; list (b) in [0.52, 0.74] |
| D4 | **Level** | N1, F = 2: ρ\* is **censored (above 4.0)** for all four lists-and-care cases. Reason: gated wants are `(1 − s)·66,407` = 46,600–50,100 units, below `R_max` = 56,446, so the gate never has to ration for capacity. This **contradicts the requester's "stays near 1.017"** if it holds |
| D5 | Relation | N2: ρ\*(2) = `(1 − s)·1.017` within 0.01 (one-day). This is a check on the code |
| D6 | Relation | Cumulative within 5% of one-day, as in the κ run, because past debit equals the later rate |
| D7 | Relation | Ordering: ρ\*(list b) < ρ\*(list a) and ρ\*(care 253) < ρ\*(care 218) in the capacity-used arm |

**What would falsify me.** D2/D3: any cell outside its band. D4: any N1 cell that returns a finite edge below 4.0. The requester's own declarations are tested too: list (a) closed at both care figures; list (b) not predicted; N1 "near 1.017" and both bands open.

**Not claimed.** Whether services use capacity is a reading (german-prime-sweep RESULTS limit 9). Both arms are reported; neither is chosen.
