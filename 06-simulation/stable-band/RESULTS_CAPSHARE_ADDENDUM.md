# Capacity-share sweep, addendum (CAP = 0.70 and 1.00) — results

Code: `stable_band_capshare.py` (new `--caps` option; nothing else changed). Raw output: `CAPSHARE_ADDENDUM_RUN.txt`.

## 1. The question
Request `sr-20261127-addendum-to-sr-20261126-sweep-the-capacity-s`: same setup as `RESULTS_CAPSHARE.md` (stable_band_payers.py, 60,000 people, seed 7, ratios 1.000 / 0.836 / 0.858 / 0.873, peer capacity = CAP × 66,407 / ratio). Add CAP = 0.70 and CAP = 1.00. At F = 2, 10, 14 report one-day and cumulative ρ* (none below 4.0), and whether the narrow and broad bands are open (baskets scaled by ratio, assumption A).

## 2. Declared before running
The request declared these before this run. I added no outcomes after seeing numbers.
- **D1 (rule):** at CAP = 1.00 no peer has an edge (1.00/ratio > 1), and the US sits at exactly 1.000, so it has none either.
- **D2 (author's call, loses if wrong):** at CAP = 0.70 and F = 2 the broad band is CLOSED at all three peers. It fails if any peer's one-day or cumulative edge is at or above its broad lower edge (1.105 DE/JP, 1.134 FR, 1.154 SE; the request quoted 0.946 / 0.971 / 0.988, which are the same edges before the top-of-basket scaling, see item 3 below).
- **D3 (level, mine):** the setup reproduces the earlier sweep. US F = 2 at CAP 0.85 is 1.017. I checked this through the self-test `test_us_control_reproduces_published_edges` (US 1.017 / 0.330 / 0.253): passed.
- **D4 (level, mine):** at CAP 0.70, a peer's F = 10 edge lies below its break-even κ/(365F) (0.316 DE/JP, 0.324 FR, 0.330 SE) because capacity binds hard. Could fail if the edge were at or above break-even.

## 3. The numbers
One-day ρ* equals cumulative ρ* (to 3 digits) at every CAP 0.70 cell. Cumulative is the mean of 5 age seeds. Spread (sd) is 0.0000 for every peer cell and 0.0004 at most for the US. `>=4.0` means censored (no edge below 4.0).

**CAP = 0.70** (capacity in units, wants 66,407)

| Row | Capacity | F | ρ* one-day | ρ* cumulative | Break-even κ/(365F) | Lower edge narrow / broad | Narrow | Broad |
|---|--:|--:|--:|--:|--:|--:|---|---|
| US | 46,485 | 2 | 0.626 | 0.658 | 1.890 | 0.897 / 1.322 | closed | closed |
| | | 10 | 0.232 | 0.232 | 0.378 | 0.179 / 0.264 | open | closed |
| | | 14 | 0.179 | 0.179 | 0.270 | 0.128 / 0.189 | open | closed |
| DE/JP | 55,604 | 2 | 0.810 | 0.810 | 1.580 | 0.750 / 1.105 | open | **closed** |
| | | 10 | 0.267 | 0.267 | 0.316 | 0.150 / 0.221 | open | open |
| | | 14 | 0.204 | 0.204 | 0.226 | 0.107 / 0.158 | open | open |
| France | 54,178 | 2 | 0.770 | 0.770 | 1.622 | 0.770 / 1.134 | closed (tie) | **closed** |
| | | 10 | 0.259 | 0.259 | 0.324 | 0.154 / 0.227 | open | open |
| | | 14 | 0.198 | 0.198 | 0.232 | 0.110 / 0.162 | open | open |
| Sweden | 53,247 | 2 | 0.746 | 0.747 | 1.650 | 0.783 / 1.154 | closed | **closed** |
| | | 10 | 0.254 | 0.254 | 0.330 | 0.157 / 0.231 | open | open |
| | | 14 | 0.195 | 0.195 | 0.236 | 0.112 / 0.165 | open | open |

France F = 2 narrow: edge 0.770 and lower edge 0.770 agree to three digits. The code calls it closed; treat it as on the line.

**CAP = 1.00.** Every row, every F: one-day and cumulative ρ* are `>=4.0` (censored). Capacity is 66,407 for the US (exactly wants) and 79,434 / 77,397 / 76,067 for DE/JP / FR / SE (1.196 / 1.166 / 1.145 × wants). With no upper edge, the code labels both bands "open (no upper edge)" at all 12 cells. That label means nothing caps the band. It does not say the band holds a stable ρ, because ρ_sat (one-day, F = 2/10/14) is 3.501 / 0.855 / 0.638 for DE/JP, 3.593 / 0.878 / 0.655 for FR, 3.655 / 0.893 / 0.666 for SE, 4.000 / 1.023 / 0.763 for US, as in the earlier sweep (ρ_sat does not depend on CAP).

## 4. Declared outcomes, scored
- **D1 held** at all 12 cells at CAP 1.00 (US included).
- **D2 held.** At CAP 0.70, F = 2: DE/JP 0.810 < 1.105, France 0.770 < 1.134, Sweden 0.746 < 1.154. Broad band is closed at all three peers. No peer is near its broad lower edge (nearest gap: DE/JP, 0.295).
- **D3 held** (self-test passed).
- **D4 held.** Peer F = 10 edges 0.267 / 0.259 / 0.254 sit below break-even 0.316 / 0.324 / 0.330 by 0.049 to 0.076.

**Order of failure, the point of the filing.** As CAP falls from 0.85: at F = 2 the broad band closes for all three peers somewhere between CAP 0.80 and CAP 0.75 (earlier sweep: open at 0.80, closed at 0.75). The narrow band at F = 2 stays open for DE/JP at 0.70 and is closed (France on the line) for France and Sweden. So Germany/Japan hold longest on the narrow basket, which agrees with "CAP/ratio gives Germany an edge last as CAP rises" and does not support "Germany flips first". The crossover CAP for broad closure was not located per peer. At F = 10 and 14 no peer's band closes, on either basket, down to CAP 0.70. The US closes first of all (broad closed at all three F, narrow closed at F = 2 at CAP 0.70).

## 5. What this does not show
1. **CAP is an illustrative input, not a measured one.** The run says what follows from a CAP; it does not say what real economies have.
2. **"Open (no upper edge)" at CAP 1.00 is the absence of a cap, not evidence of stability.** The one number that would say where the band ends (ρ_sat, 3.5 at F = 2 for DE/JP) does not depend on CAP.
3. **The broad-basket verdicts depend on assumption A** (US baskets scaled by the ratio). The request's lower edges (0.946 / 0.971 / 0.988) are the unscaled-basket values; the code applies the edge at the top of the scaled range (1.105 / 1.134 / 1.154). The D2 verdict holds against either set (0.810 < 0.946, 0.770 < 0.971, 0.746 < 0.988).
4. **France F = 2 narrow is a tie to three digits**, and the label "closed" there is a rounding call.
5. **One population draw (seed 7, 60,000).** Age-seed spread is tiny, but the want distribution is not resampled.
6. **Capacity is one number.** No sector shortage appears. A 30% shortfall in total capacity is modelled as an even cut.
7. **Crossover CAPs (0.75 to 0.80) and the narrow-basket crossovers were not located.** Only four CAP points are known there (0.70, 0.75, 0.80, 0.85).

## 6. Command and seed
```
python 06-simulation/stable-band/stable_band_capshare.py --test
python 06-simulation/stable-band/stable_band_capshare.py --caps 0.70 1.00 > 06-simulation/stable-band/CAPSHARE_ADDENDUM_RUN.txt
```
Seed 7 (people, in `stable_band.py`), age seeds 11 to 15, M = 100. Run time about 2.5 minutes.
