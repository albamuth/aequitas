# Sigma 0.80 sample against the q4 closed form, at the old and new rho*

Request: sr-20261120-addendum-to-sr-20261112-re-find-rho-in-stabl. Run 2026-12-07.

## 1. The question
"Addendum to sr-20261112-re-find-rho-in-stable-band-kappa-py-s-own-po (same population, seed 7, sigma 0.80, capacity 56,446). In the sigma 0.80 sample, print the share whose yearly request exceeds rho x 8,760 at BOTH rho = 0.330 (the sigma 0.45 edge) and the newly found rho*, at F = 2, 10, 14, beside the q4 closed form at the same rho (17.74% at 0.330, F = 10). Report the difference between the two sample rows."

## 2. Declared before running (written in the script header before the first run)
1. **Level:** at F = 10, rho = 0.330, the sample share is within 17.74% +/- 1.5 points.
2. **Level:** at F = 10, rho* = 0.371, the sample share is within the closed form +/- 1.5 points.
3. **Size:** the F = 10 difference (0.330 row minus rho* row) is between 2.0 and 5.0 points (closed form about 3.5).
4. **Direction:** the share falls as rho rises "in every F row".
Failure: a gap above 1.5 points at either rho.

## 3. Numbers (N = 60,000, seed 7, kappa = 3.7808, capacity 56,446, one deterministic run)

The share depends on rho only, not on F. The 0.330 row is the same at every F.

| F | rho | Sample share (people) | Closed form | Sample minus closed | Admitted units |
|--:|--:|--:|--:|--:|--:|
| 2 | 0.330 | 17.782% (10,669) | 17.766% | +0.015 | 28,408 |
| 2 | 0.998 (rho*) | 1.027% (616) | 1.051% | -0.025 | 56,443 |
| 10 | 0.330 | 17.782% (10,669) | 17.766% | +0.015 | 53,086 |
| 10 | 0.371 (rho*) | 14.312% (8,587) | 14.197% | +0.115 | 56,444 |
| 14 | 0.330 | 17.782% (10,669) | 17.766% | +0.015 | 60,377 |
| 14 | 0.286 (rho*) | 22.765% (13,659) | 22.782% | -0.017 | 56,435 |

**Difference between the two sample rows** (0.330 row minus rho* row), against the closed form's difference:

| F | Sample | Closed form |
|--:|--:|--:|
| 2 | +16.755 points | +16.715 |
| 10 | **+3.470 points** (17.782 - 14.312) | +3.569 |
| 14 | -4.983 points | -5.015 |

## 4. Outcomes
- (1) **Held.** Gap at 0.330 is +0.015 points. The sample matched the closed form, so the population is not a mismatch.
- (2) **Held.** Gap at rho* 0.371 is +0.115 points, inside 1.5.
- (3) **Held.** F = 10 difference is 3.47 points, inside 2.0 to 5.0.
- (4) **Failed as written.** At F = 14 rho* (0.286) is below 0.330, so the share rises from 17.78% to 22.77%. I had checked only F = 2 and F = 10 when I wrote it. F = 2 and F = 10 fall as declared.
- The closed form of 17.74% in the request is the value at the unrounded sigma 0.45 rho* (about 0.3299). At rho = 0.330 exactly it is 17.766%. The gap is 0.03 points.
- Reading: the closed form assumes a lognormal with sigma 0.80 and median 1,380. The sample is that lognormal after a credit tilt and a re-set of the median. They agree to 0.12 points at every rho tested, so a failed rho* prediction would not show up as a miss on this share. The share is a function of rho alone; it cannot test whether rho* is right.

## 5. What this does not show
1. **That rho* is right.** The share is computed from wants and rho only. It never uses the gate, so it agrees with the closed form at any rho. This comparison cannot fail on a wrong rho*. It shows the sample matches the closed form, nothing more.
2. **Spread across seeds.** One seed (7), one draw of 60,000. At 17.78% the binomial noise is about 0.16 points (one standard error); I did not measure the seed spread.
3. **That lock share means anything for the gate.** The earlier run (`RESULTS_gated_vs_locked.md`) found this line is not the gate's own count of who is held below want (35.7% at F = 10 rho* in this population). The two are different quantities.
4. **Cumulative edge.** Only the one-day rho* from `stable_band_sigma.py` is used. The cumulative edge was not re-found.
5. **The q4 tail.** The closed form has no Pareto tail or billionaire sliver. The earlier sampled-with-tail column moved 0.1 to 0.4 points; not re-run here.

## 6. Command and seed
```
python 06-simulation/stable-band/sigma_addendum_closed_form.py --test    # 4 self-tests
python 06-simulation/stable-band/sigma_addendum_closed_form.py           # seconds, no files written
```
Seed 7 (population), N = 60,000. Extends `stable_band_sigma.py`.
