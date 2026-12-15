# Services off the receiver at the sealed anchor-basis care figure — result

> **Version:** 0.1 · **Date:** 2026-12-11
> **Run:** `python 06-simulation/stable-band/stable_band_services_anchor.py > 06-simulation/stable-band/SERVICES_ANCHOR_RUN.txt` · **Self-tests:** `python 06-simulation/stable-band/stable_band_services_anchor.py --test`, 5 pass
> **Transcript:** [`SERVICES_ANCHOR_RUN.txt`](SERVICES_ANCHOR_RUN.txt) · **Declared first:** [`SERVICES_ANCHOR_DECLARED.md`](SERVICES_ANCHOR_DECLARED.md)
> **Request:** `sr-20261130-second-addendum-to-sr-20261129-addendum-to-s` · **Seeds:** population 7, age seeds 11–15

## 1. The question

> Second addendum to sr-20261129 (same population, gate, settings, F = 2, both lists). Add a care arm at the anchor-basis figure sealed before any arm is read: HEALTH_SHARE.md case B, anchor 1,194 h (care services 180 h and insurance administration 6 h off the receiver; drugs and devices 33 h stay on the receiver, because Foundations 5.3 says medicines are goods a person takes on whatever the list says). Schooling 87 h, land transport 59 h, post and telecoms 13 h are basket figures used on both sides. Label the arm where listed services use no gated capacity a COUNTERFACTUAL. Report one-day and cumulative ρ\*(2) beside 0.815 (list a) and 0.716 (list b).

**Terms.** ρ\* is the highest debit tolerance at which the gate still rations (admitted units ≤ capacity `R_max` = 56,446 units, of 66,407 wanted). One unit = one median year, 1,380 h. `S` = hours of the list taken off the receiver. `s` = S/1,380.

**Basket figures used on both sides (printed as the request asks):** schooling 87 h, land transport 59 h, post and telecoms 13 h. The subtracted care figure is 180 + 6 = **186 h** (anchor basis 1,380 − 186 = 1,194 h). List (a) `S` = 186 + 87 = **273 h**. List (b) `S` = 273 + 59 + 13 = **345 h**.

## 2. Declared before running

| # | Declared | Result |
|---|---|---|
| D1 (level) | S = 0 reproduces 1.017 at F = 2 | **Held.** Full population 1.0172; 6,000-person self-test within 0.005 |
| D2 (level) | cap arm: list (a) in [0.68, 0.75], list (b) in [0.60, 0.67], both closed | **Held.** 0.712 and 0.637 |
| D3 (level) | counterfactual nocap_scaled: (a) 0.816 ± 0.01, sign against 0.815 not predicted; (b) 0.763 ± 0.01, open | **Held.** 0.816 and 0.763 |
| D4 (level) | nocap: censored above 4.0 for both lists | **Held** |
| D5 | cumulative within 5% of one-day | **Held.** Ratio 1.000–1.001 |
| D6 | b < a; each cap value above its S = 305 / 377 counterpart (0.679 / 0.604) | **Held.** 0.712 > 0.679; 0.637 > 0.604 |

## 3. The numbers

**Absolute.** 60,000 people want 66,407 units; capacity 56,446 (85%). Age-seed sd ≤ 0.00012 (age draws only; population not varied).

### 3.1 F = 2 beside the lower edge

| List | `S` h | Services' units (s × 66,407) | Gated limit (units) | **cap**: one-day / cumulative | **COUNTERFACTUAL** nocap_scaled: one-day / cumulative | COUNTERFACTUAL nocap | Bound (1 − s) × 1.0172 | Lower edge | cap band | counterfactual band |
|---|--:|--:|--:|--:|--:|--:|--:|--:|---|---|
| a | 273 | 13,137 | 43,309 | **0.712 / 0.712** | 0.816 / 0.816 | ≥ 4.0 | 0.8159 | **0.815** (0.8151) | **Closed** | **Open by 0.0009** |
| b | 345 | 16,602 | 39,844 | **0.637 / 0.638** | 0.763 / 0.763 | ≥ 4.0 | 0.7629 | **0.716** (0.7164) | **Closed** | **Open** by 0.047 |

*Closed = ρ\* below the lower edge. For comparison the no-services figure is 1.017.*

**Reading of the counterfactual arm.** With listed services using no gated capacity and `R_max` cut to `(1 − s) × R_max`, list (a) ρ\* is 0.8160, which is 0.0009 above 0.8151: open, by a margin below the rounding of the 0.815 figure (595/730 = 0.81507). With `R_max` left unchanged (nocap), gated wants (53,270 and 49,805 units) are below capacity, so ρ\* is above 4.0 and both bands are open.

### 3.2 F = 10 (context)

| List | `S` h | cap: one-day / cumulative | nocap_scaled | Lower edge (595/3,650, 523/3,650) |
|---|--:|--:|--:|--:|
| a | 273 | 0.240 / 0.240 | 0.265 | 0.163 → open |
| b | 345 | 0.218 / 0.218 | 0.248 | 0.143 → open |

### 3.3 Against the requester's declarations

| Requester declared | Result |
|---|---|
| List (a): bound 0.816 vs 0.815, margin 0.001, no prediction | **Bound confirmed to the digit** (0.8159). The simulated counterfactual edge is 0.8160, margin +0.0009: open, **by less than the rounding of either figure** |
| List (b): bound 0.763 vs 0.716, not closed by the bound, no prediction | **Bound 0.7629 confirmed.** Counterfactual edge 0.763, open. **cap arm 0.637 is closed** |
| The counterfactual arm opens both | **Held** for nocap_scaled (0.816 > 0.815, 0.763 > 0.716) and for nocap (above 4.0) |

**What decides the band is the capacity reading, not the care figure.** At the sealed 273 / 345 h, with services using gated capacity, both bands are closed (0.712 < 0.815; 0.637 < 0.716). With services using none, both are open. The sealed figure moves ρ\* by +0.033 (a) and +0.033 (b) against the earlier S = 305 and 377 care-218 cells (0.679 → 0.712; 0.604 → 0.637), which does not change a verdict.

## 4. What this does not show

1. **Whether listed services use gated capacity.** Foundations 3.9 says the hours people can work are scarce, which favours the cap arm (closed). The counterfactual arm is labelled so and is not a prediction.
2. **That the list (a) counterfactual margin of 0.0009 is a result.** It is under the rounding of 0.815 (0.81507) and of 1.017 (1.0172), and it is set by arithmetic: (1 − s) × S=0 edge. A change of 0.001 in the S = 0 edge (a different population seed) could flip it.
3. **That services scale with wants.** Each person's listed units are `s·w`. Real care use does not scale with consumption.
4. **That the 186 h is the right subtraction.** It is HEALTH_SHARE case B as sealed. The three components sum to 219 h (180 + 33 + 6) while the table's total reads 218, a one-hour rounding; Foundations 3.9 reads all care as 218 h, so §3.9 and the case-B reading differ and that wording goes to the author. This run uses 186 and does not choose between them.
5. **Anything about the population seed, deaths, births or later joining.** One population, everyone joins on day one, M = 100. Cumulative equals one-day by construction, since past debit equals the later rate (1,194 h/yr in the history of the person is not a measurement of any real life).
6. **That a drug is on the receiver in every case.** Drugs and devices (33 h) stay on the receiver per Foundations 5.3. The self-test shows taking them off would lower the cap-arm edge from 0.712 to 0.677 (6,000-person copy).

## 5. Re-run

```
python 06-simulation/stable-band/stable_band_services_anchor.py --test
python 06-simulation/stable-band/stable_band_services_anchor.py > 06-simulation/stable-band/SERVICES_ANCHOR_RUN.txt
```

Seeds: population 7, age seeds 11–15. About 3 minutes. New files: under 20 KB.
