# Services off the receiver at the sealed anchor-basis care figure — declared before running

> **Date:** 2026-12-11 · **Request:** `sr-20261130-second-addendum-to-sr-20261129-addendum-to-s`
> **Written before the first run of `stable_band_services_anchor.py`.**

## Inputs (fixed)

- Everything as `stable_band_services.py`: N = 60,000, seed 7, age seeds 11–15, M = 100, `R_max` = 56,446 units (0.85 × 66,407), `P` = 0, one unit = 1,380 h.
- **Sealed care figure:** HEALTH_SHARE.md case B, anchor 1,194 h = 1,380 − 186. Care services 180 h and insurance administration 6 h come off the receiver (186 h). Drugs and devices, 33 h, stay on the receiver (Foundations 5.3: medicines are goods a person takes on).
- Basket figures used on both sides: schooling 87 h, land transport 59 h, post and telecoms 13 h.
- **List (a)** = care 186 + schooling 87 → `S` = 273 h, `s` = 0.1978. **List (b)** = 273 + 59 + 13 → `S` = 345 h, `s` = 0.2500.
- Arms: **cap** (services use gated capacity; the reading Foundations 3.9 supports); **nocap_scaled** and **nocap** are labelled **COUNTERFACTUAL** (listed services use no gated capacity, which Foundations 3.9 contradicts: the hours people can work are scarce).
- Lower edges at F = 2: list (a) 595/730 = 0.815; list (b) 523/730 = 0.716.
- `F` = 2 (asked), 10 (context).

## Declared outcomes

| # | Kind | Declared |
|---|---|---|
| D1 | **Level** | Instrument: `S` = 0 reproduces 1.017 at F = 2 (one-day, 6,000-person copy, within 0.005) |
| D2 | **Level** | cap arm, F = 2, one-day ρ\*: list (a) in **[0.68, 0.75]**; list (b) in **[0.60, 0.67]**. Both below their lower edges, so both closed |
| D3 | **Level** | nocap_scaled, F = 2: list (a) = (1 − 0.1978) × S=0 edge = **0.816 ± 0.01**; list (b) = **0.763 ± 0.01**. List (a) lies within 0.01 of 0.815, so the sign of its margin is **not predicted**; list (b) is **open** (0.763 > 0.716) |
| D4 | **Level** | nocap, F = 2: censored above 4.0 for both lists (gated wants (1 − s) × 66,407 = 53,270 and 49,805 units, both under `R_max` 56,446) |
| D5 | Relation | cumulative within 5% of one-day (past debit equals the later rate by construction) |
| D6 | Relation | Ordering: ρ\*(list b) < ρ\*(list a); and each cap-arm value here is above its S = 305 / 377 counterpart in `RESULTS_SERVICES.md` (0.679 / 0.604), because `S` is smaller |

**What would falsify me.** D2: any cap cell outside its range. D3: nocap_scaled outside ±0.01 of (1 − s) × edge. D4: any finite nocap edge below 4.0.

**Requester's declarations tested.** List (a): bound 0.816 vs 0.815, margin 0.001, no prediction. List (b): bound 0.763 vs 0.716, not closed by the bound. Counterfactual arm opens both.

**Not claimed.** Whether listed services use gated capacity. Both readings are printed; the cap arm is the reading Foundations 3.9 supports, and the counterfactual is labelled as such.
