# Wants spread raised to sigma 0.80: does the rho* edge move?

Request: sr-20261112-re-find-rho-in-stable-band-kappa-py-s-own-po. Run 2026-12-06.

## 1. The question
"Re-find rho* in stable_band_kappa.py's own population (60,000, seed 7, kappa 1,380/365, capacity fixed at 56,446 real units, tilt credit^0.25 unchanged) with the wants lognormal sigma raised from 0.45 to 0.80 at the same median. At F = 2, 10, 14 report the one-day rho*, and at each rho* (a) the share of people held below what they wanted (stable_band.py line 171) and (b) the share whose yearly request exceeds rho x 8,760. Beside them print the sigma 0.45 rho* (1.017 / 0.330 / 0.253). Declared outcome before running: rho* at F = 10 comes back below 0.330."

## 2. Declared before running
See `SIGMA_DECLARED.md` (written before the first run).
1. Author's direction: rho* at F = 10, sigma 0.80, is below 0.330.
2. Level: the sigma 0.45 arm reproduces 1.017 / 0.330 / 0.253 within 0.005.
3. Size: capacity falls to about 0.68 of wants; rho* at F = 10 lands between 0.20 and 0.30.
4. Failure condition: rho* >= 0.330 at sigma 0.80 refutes the author's direction.

## 3. Numbers (N = 60,000, seed 7, kappa = 3.7808, capacity R = 56,446 real units, one run, deterministic)

| Population | Mean want | Total wants | Capacity / wants | p95 want | Max want |
|---|--:|--:|--:|--:|--:|
| sigma 0.45 | 1.1068 | 66,407 | 85.0% | 2.11 | 6.14 |
| sigma 0.80 | 1.3734 | 82,407 | 68.5% | 3.74 | 24.54 |

Mean ratio 1.3734 / 1.1068 = 1.241 (the request said 1.245).

| F (h/day) | rho* sigma 0.45 | rho* sigma 0.80 | Change | (a) held below want, 0.45 / 0.80 | (b) request > rho x 8,760, 0.45 / 0.80 |
|--:|--:|--:|--:|--:|--:|
| 2 | 1.017 | 0.998 | -0.019 | 33.2% / 37.2% | 0.00% / 1.03% |
| 10 | 0.330 | **0.371** | **+0.041** | 35.4% / 35.7% | 5.11% / 14.31% |
| 14 | 0.253 | 0.286 | +0.033 | 35.5% / 35.5% | 14.93% / 22.77% |

Admitted total at each rho* is 56,435 to 56,445 real units, so every edge sits on capacity.

Cross-check, the sigma 0.80 population run at the sigma 0.45 edge: F = 10, rho = 0.330 admits 53,110 (within 56,446); F = 14, rho = 0.253 admits 52,858 (within). F = 2, rho = 1.017 admits 56,914 (over by 468, 0.8%).

## 4. Outcomes
- Level check (2): passed. The sigma 0.45 arm gives 1.017 / 0.330 / 0.253 to three places.
- Author's direction (1): **failed.** rho* at F = 10 rose from 0.330 to 0.371. It did not fall.
- Size prediction (3): **failed.** I expected 0.20 to 0.30. I assumed capacity falling to 0.685 of wants would pull rho* down. It did not.
- Why, in plain words: a person's admitted debit is capped by their own gate. At F = 10 a typical person has about 10 + work credit per day. A person with want 24 asks for 24 x 3.78 x 365 debit-hours a year, but the gate stops them at the room they have. So the extra wants of the top tail are mostly refused, and they do not add to the admitted total. More people are held back or capped (the share over rho x 8,760 goes from 5.11% to 14.31%), and the median person is the one who fills capacity. Raising rho is then needed to admit the same total. I did not run a separate test of this mechanism; it is my reading of the table.

## 5. What this does not show
1. **One seed, one run.** No spread over seeds for the population. The edge is deterministic given seed 7; a different seed would move it by an amount I did not measure.
2. **Capacity held at 56,446 as the request said.** If capacity should scale with the population's wants (stay 0.85 of total wants = 70,046 at sigma 0.80), rho* would rise further. That is a different question and I did not run it.
3. **One-day edge only.** The cumulative (age-history) edge of stable_band_kappa.py was not re-found at sigma 0.80.
4. **Only sigma 0.80.** I did not sweep sigma, so I cannot say the edge rises smoothly in sigma. The F = 2 row moved the other way (-0.019), so it is not monotone across F.
5. **The mechanism in section 4 is a reading, not a measured decomposition.** The gate also caps people through credit that includes work hours, which the tilt ties to wants.
6. **A different quantity from the Foundations table.** Foundations 5.3 prints rho* for sigma 0.45 only. Nothing here says which sigma is realistic.

## 6. Command and seed
```
cd 06-simulation/stable-band
python stable_band_sigma.py --test     # 5 self-tests
python stable_band_sigma.py            # about a few minutes, no files written
```
Seed 7 for the population, N = 60,000, kappa from `anchor-file`. Population draw order is identical to `stable_band.build_people` (self-test checks equality at sigma 0.45).
