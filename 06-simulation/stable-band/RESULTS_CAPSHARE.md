# Capacity-share sweep (CAP) — results

Code: `stable_band_capshare.py` (reuses `stable_band_payers.py`, `stable_band_methods.py`, `stable_band_cumulative.py`).

## 1. The question
Request `sr-20261126-sweep-the-capacity-share-cap-illustrative-0-`: sweep CAP at 0.75, 0.80, 0.85, 0.90, 0.95 of wants on the `stable_band_payers.py` setup (60,000 people, seed 7, every-payer ratios 1.000 US, 0.836 Germany/Japan, 0.858 France, 0.873 Sweden; peer capacity = CAP × 66,407 / ratio). At F = 2, 10, 14 report one-day and cumulative ρ* (none below 4.0), ρ_sat, break-even κ/(365F), and whether the band is open on the narrow and broad baskets scaled by the ratio (assumption A).

## 2. Declared before running
- **D1 (rule, from the request):** an upper edge exists iff ratio > CAP (capacity < wants). Derived in one line, not a finding.
- **D2 (author's call):** at CAP = 0.80 the French cumulative edge at F = 2 is above 1.134, so the band stays open on the broad basket.
- **D3 (level):** at CAP = 0.85 the sweep must reproduce the published payers numbers: France F=2 cumulative ≈ 1.65, US F=2 = 1.017, US F=10 = 0.330, US F=14 = 0.253. A miss of more than 0.02 means the capacity formula is wrong.
- **D4 (level):** at CAP = 0.80 the German/Japanese F=10 cumulative edge lands within 0.05 of its break-even 0.316 (the cumulative edge hugs break-even where capacity binds weakly).
- **D5:** the band is closed on the broad basket at F=2 for France at CAP 0.75 if the edge is below 1.134.

## 3. The numbers (cumulative ρ*, mean of 5 age seeds; sd ≤ 0.0007 everywhere it is numeric)
`>=4.0` means no edge below 4.0 (censored). Break-even κ/(365F): DE/JP 1.580 / 0.316 / 0.226; FR 1.622 / 0.324 / 0.232; SE 1.650 / 0.330 / 0.236 (F = 2 / 10 / 14). Broad lower edge, top: DE/JP 1.105 / 0.221 / 0.158; FR 1.134 / 0.227 / 0.162; SE 1.154 / 0.231 / 0.165.

| Row | F | 0.75 | 0.80 | 0.85 | 0.90 | 0.95 |
|---|--:|--:|--:|--:|--:|--:|
| Capacity, DE/JP (units; wants 66,407) | | 59,575 | 63,547 | 67,519 | 71,490 | 75,462 |
| Capacity, France | | 58,048 | 61,918 | 65,788 | 69,657 | 73,527 |
| Capacity, Sweden | | 57,050 | 60,854 | 64,657 | 68,461 | 72,264 |
| **DE/JP** cum ρ* | 2 | 1.040 | 1.487 | ≥4.0 | ≥4.0 | ≥4.0 |
| | 10 | 0.316 | 0.320 | ≥4.0 | ≥4.0 | ≥4.0 |
| | 14 | 0.226 | 0.229 | ≥4.0 | ≥4.0 | ≥4.0 |
| **France** cum ρ* | 2 | 0.963 | 1.288 | 1.653 | ≥4.0 | ≥4.0 |
| | 10 | 0.304 | 0.326 | 0.342 | ≥4.0 | ≥4.0 |
| | 14 | 0.232 | 0.233 | 0.246 | ≥4.0 | ≥4.0 |
| **Sweden** cum ρ* | 2 | 0.920 | 1.196 | 1.656 | ≥4.0 | ≥4.0 |
| | 10 | 0.296 | 0.331 | 0.337 | ≥4.0 | ≥4.0 |
| | 14 | 0.226 | 0.237 | 0.242 | ≥4.0 | ≥4.0 |
| **US** cum ρ* | 2 | 0.739 | 0.850 | 1.017 | 1.261 | 1.686 |
| | 10 | 0.258 | 0.290 | 0.330 | 0.378 | 0.381 |
| | 14 | 0.199 | 0.223 | 0.253 | 0.271 | 0.273 |

One-day ρ* (single-day edge) is higher than cumulative where capacity is slack: France F=2 CAP 0.85 one-day 2.364 against cumulative 1.653; DE/JP F=2 CAP 0.80 one-day 1.487 (equal to cumulative). Full per-row output, including one-day ρ*, ρ_sat (one-day and cumulative) and both lower edges, is printed by the command in section 5.

ρ_sat does not depend on CAP: DE/JP 3.501 / 0.855 / 0.638 one-day and 3.312 / 0.796 / 0.592 cumulative (F = 2 / 10 / 14); France 3.593 / 0.878 / 0.655 and 3.399 / 0.817 / 0.608; Sweden 3.655 / 0.893 / 0.666 and 3.459 / 0.832 / 0.618.

**Band, broad basket (assumption A).** Closed only at CAP = 0.75 and F = 2 for DE/JP (edge 1.040 < 1.105), France (0.963 < 1.134) and Sweden (0.920 < 1.154). Open at every other cell. Narrow basket: open at every peer cell. At F = 10 and F = 14 the band is open on both baskets at every CAP.

**Edge exists iff ratio > CAP** (D1): confirmed by every cell. Cut points: DE/JP censored from CAP 0.85 (0.836 < 0.85); France and Sweden censored from CAP 0.90.

## 4. Declared outcomes, scored
- D1 held in all 45 peer cells (3 peers × 5 CAP × 3 F).
- **D2 held.** France, CAP 0.80, F=2: cumulative 1.288 > 1.134. Band open on broad.
- D3 held: US 1.017 / 0.330 / 0.253 and France 1.653 reproduced exactly.
- D4 held: DE/JP F=10 CAP 0.80 cumulative 0.320 vs break-even 0.316 (diff 0.004).
- D5 held: France CAP 0.75 F=2 is 0.963 < 1.134, closed. The crossover for France lies between CAP 0.75 and 0.80; not located.

## 5. What this does not show
1. **CAP is an illustrative input, not a measured one.** The run moves it and reports the consequence. It says nothing about which CAP real economies have.
2. **It does not decide whether Germany/Japan have no edge.** At CAP 0.85 the cut is 0.014 from the DE/JP ratio of 0.836. A CAP of 0.83 or 0.87 flips the label. The label in Foundations 5.5.3 is a statement about where an illustrative number sits against a measured ratio.
3. **Cumulative edge near break-even is not a second result.** Where capacity binds weakly the cumulative edge sits within 0.01 of break-even κ/(365F) (DE/JP F=10: 0.320 vs 0.316). That is arithmetic of the setup, so no cell there can distinguish CAP values.
4. **Basket scaling by the ratio (assumption A) is declared, not measured.** The broad closure at CAP 0.75, F=2 depends on it.
5. **One population draw (seed 7, 60,000).** Spread across five age seeds is small (sd ≤ 0.0007) but the want distribution is not resampled.
6. **ρ_sat and the lower edges do not depend on CAP** by construction, so the only things the sweep moves are the upper edge and whether it exists.
7. **Capacity enters as one number.** No sector-level shortage appears (see the standing note on sectoral scarcity).

## 6. Command and seed
```
python 06-simulation/stable-band/stable_band_capshare.py --test
python 06-simulation/stable-band/stable_band_capshare.py
```
Seed 7 (people, in `stable_band.py`), age seeds 11–15, M = 100. Run time about two minutes.
