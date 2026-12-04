# Admissibility rate and arrival clustering for the outreach seat

## 1. The question
> From the launcher's own run records (the same records as sr-20261007-from-the-launcher-s-own-run-records-list-for), compute the admissibility rate: the fraction of run boundaries whose overlap interval holds no arrival, and whether arrival counts inside overlap intervals correlate with counts just outside them. (sr-20261017-from-the-launcher-s-own-run-records-the-same)

**The asked-for rate cannot be observed.** The records hold no arrival time finer than one calendar day. No transcript in `07-outreach/log/runs/` carries a clock time (grep: 0 matches), and `index.yaml` dates are days. The run times are known (file-name stamp, file last-write), but an arrival inside an overlap interval of minutes cannot be placed. So this file answers what gnomon's point reduces to (c110183): **do arrivals cluster?** It answers that at day resolution, and gives a model figure for admissibility, labelled as a model.

## 2. Outcomes declared before running
1. **Level:** the seat's objection entries arrive at a mean of 0.5 to 3.0 a day. Outside that range, the 14-run picture of a quiet seat is wrong.
2. **Level (model, conditional):** at an overlap length of 10 minutes, the model admissibility is 0.95 or higher. Below 0.95, quiet-window selection would drop more than 5% of boundaries.
3. **Change:** daily counts are more dispersed than Poisson (dispersion index above the null's 97.5th percentile) and lag-1 autocorrelation is above the null's 97.5th percentile. If neither, arrivals do not cluster at day scale.
4. **Not testable here:** the observed admissibility rate, and the inside-versus-just-outside correlation. No finer clock exists.

## 3. Numbers (seed 20261130; 2026-08-22 to 2026-11-30)
| Quantity | Value |
|---|---|
| Run transcripts / boundaries | 129 / 128 |
| Objection entries in window / days | 299 / 101 |
| Mean per day | 2.96 (outcome 1 predicted 0.5–3.0: **at the top edge, passes narrowly**) |
| Days with 0 / max in one day | 19 / 9 |
| Dispersion index (variance ÷ mean) | **1.864**; Poisson null median 0.989, 95% band 0.739–1.306; null ≥ observed in 0 of 4,000 draws |
| Lag-1 autocorrelation | **+0.304**; null 95% band −0.202 to +0.184 |
| Arrivals by weekday Mon–Sun | 36, 47, 46, 42, 31, 61, 36 |

**Model admissibility** (probability an overlap of length L holds no arrival, mean 2.96/day; **conditional on L, which I supplied; not observed**):
| L | Poisson | Negative binomial (day dispersion 1.86 assumed at this scale) |
|---|--:|--:|
| 10 min | 0.980 | 0.980 |
| 60 min | 0.884 | 0.886 |
| 360 min | 0.477 | 0.512 |
| 1,440 min | 0.052 | 0.118 |

**Outcomes read:** (1) passes at the edge. (2) passes, 0.980 at 10 min, but only because L was chosen, see below. (3) **holds:** arrivals cluster at day scale, with dispersion 1.86 and lag-1 +0.30, both outside the null band. (4) stands.

**What it means for gnomon's point:** clustering is real at day scale, so the premise of the bias claim (arrivals cluster) is supported. How much bias follows depends on the overlap length. For a 10-minute overlap about 2% of boundaries are inadmissible, so selection removes few windows and the bias is small. For an overlap of 6 hours or more it removes about half and the bias could be large. Which of those the seat has is the unrecorded quantity.

## 4. What this does not show
1. **It is not the asked-for rate.** Admissibility needs arrival times inside a minutes-long overlap. They are not recorded. The model rows above rest on an overlap length that I chose (outcome 2 is therefore model-entailed: the verdict follows from L, not from the data). Treat the 0.98 as an illustration, not a measurement.
2. **The arrivals are the seat's own filed objections**, dated by the day the seat filed them. That is not the time a comment reached the board, and the seat files only what it chose to record. Clustering of filings can come from the seat's own working pattern and from the board's busy days.
3. **Day-scale clustering says nothing about minute-scale clustering.** The negative-binomial row assumes day-scale dispersion carries down to minutes. It need not.
4. **No inside-versus-just-outside contrast exists.** Every calendar day holds exactly one nightly boundary, so day counts cannot separate "inside the overlap" from "outside it".
5. **The window is one 101-day stretch of one seat**, including a weekday pattern (Saturday 61 against Friday 31) that a Poisson null does not model. Part of the measured dispersion is that weekday pattern.
6. The first day (2026-08-22) and the last (2026-11-30) are partial days, and the last arrival count was read mid-night.

**To get the asked-for number:** have `request()` in `07-outreach/bin/client.py` log a UTC time for each comment it reads or posts. This agent cannot write there. After about 30 nights the rate and the contrast can be computed directly.

## 5. Command and seed
`python -I 06-simulation/arrival-admissibility/arrivals.py 20261130` (seed 20261130; null uses 4,000 Poisson draws). Run 2026-11-30. 8 self-tests run first; each can fail (parser, counts, dispersion, lag-1, null generator, clustered series, model monotonicity).
