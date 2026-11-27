# z_check results: s and z in the floor sweep and the spread scan

## 1. The question

> *"Print the saturated fraction s and the standardised distance z = (24-F-mu)/sigma in every cell of the floor sweep and the spread scan, and check both against the closed form s = 0.65*Phi((F-18)/sigma). The form matches five of five floor cells to three significant figures and MISSES the spread scan by 2.4x at sigma=3.11 (0.328 percent derived against 0.797 percent published). Name what the spread column actually varied."* — `sr-20260924-print-the-saturated-fraction-s-and-the-stand`

**Terms.** `s` is the share of accounts pinned at the 24-hour cap. `z` is how many standard deviations the cap `24 − F` sits above the mean `mu` of the work distribution. `Phi` is the standard normal cumulative curve. 0.65 is the share of accounts that draw discretionary hours.

## 2. Declared before running

| # | Declared | Kind |
|---|---|---|
| D1 | The request's form is the exact answer for arm A (mu = 6, sigma = 3) at all 27 floors. Derived `s` is within 4 binomial standard deviations of measured `s` | Level |
| D2 | The general form is `s = 0.65 × (1 − Phi((24 − F − mu)/sigma))`. With the spread scan's own mean (mu = 7) it reproduces 0.797% within ±0.05 points at sigma = 3.11 | Level |
| D3 | The form with mu = 6 misses the spread scan by a factor of 2.0 to 3.0 at sigma = 3.11 | Level (size of a miss) |
| D4 | If the spread scan used mu = 6, D2 would fail. It can fail: the measured value could have sat near 0.33% | Could-fail |
| D5 | The spread column varies sigma only. F is fixed at 10. Mu is fixed at 7 | Change |

## 3. The numbers

N = 200,000 accounts per cell, seed 20260922, one draw per cell. Full tables for all four arms and the spread scan: `Z_CHECK_RUN.txt`.

**Floor sweep, arm A (mu = 6, sigma = 3). Selected cells; all 27 are in the run file.**

| F | z | s derived | s measured |
|--:|--:|--:|--:|
| 8.0 | 3.333 | 0.0279% | 0.0290% |
| 10.0 | 2.667 | 0.2490% | 0.2640% |
| 12.0 | 2.000 | 1.4788% | 1.4965% |
| 14.0 | 1.333 | 5.9287% | 5.9310% |

The form matches arm A at every floor. At F ≤ 5 the counts are 0 to 2 accounts of 200,000, and three significant figures cannot be checked there.

**The spread scan (F = 10, mu = 7, sigma = 14 ÷ divisor).**

| divisor | sigma | z at mu = 7 | s derived, mu = 7 | s measured | s from form, mu = 6 | measured ÷ form |
|--:|--:|--:|--:|--:|--:|--:|
| 2.0 | 7.000 | 1.000 | 10.31% | 10.33% | 8.23% | 1.26 |
| 4.0 | 3.500 | 2.000 | 1.479% | 1.497% | 0.724% | 2.07 |
| **4.5** | **3.111** | **2.250** | **0.7946%** | **0.7970%** | **0.3292%** | **2.42** |
| 5.3 | 2.642 | 2.650 | 0.2616% | 0.2785% | 0.0799% | 3.49 |
| 6.0 | 2.333 | 3.000 | 0.0877% | 0.0960% | 0.0197% | 4.87 |

**Answer to "what did the spread column vary".** Sigma, and only sigma, at F = 10. The window scan builds its mean as `0.5 × (24 − F)`, which is 7.0 at F = 10. Arm A, the baseline that the form `(F − 18)/sigma` describes, uses a mean of 6.0. So the form in the request was run at mu = 6 against a population whose mu is 7. At sigma = 3.11 the distance to the cap is z = 2.25 (mu = 7), not z = 2.57 (mu = 6). The 2.4× miss is 0.797 ÷ 0.329 = 2.42. **The form is right. The published scan used a different mean.**

**Are the two scans one quantity?** Both move `z`. The floor sweep moves it through `24 − F` (and through mu in arms B, C, D). The spread scan moves it through sigma. In arms C and D z is constant at 2.000 and 2.650 across all 27 floors, so s is flat there (1.4788%, 0.2616%). The scans do not move one quantity in the sense the request fears: the spread scan holds F fixed. They do share the mechanism, `s = 0.65 × (1 − Phi(z))`. The printed `z` is the common axis.

## 4. What this does not show

1. **That any s is the right s for a real network.** Nobody has measured the share of real accounts near 24 hours. The 0.65 works-share and the normal shape are the simulator's own inventions.
2. **Anything about the rubric's verdicts.** The rubric is void as evidence (author ruling 2026-09-23). This file checks arithmetic on a population draw only.
3. **Whether post 6454's section 3 is mislabelled in other ways.** I did not read the post. I checked only the two numbers the request quotes, from the project's code. "Five of five floor cells" is not identified in the code; I checked all 27 arm A cells instead.
4. **The measured values to three significant figures at low s.** Below s = 0.01% the measured count is 0 to 20 accounts, so measured and derived differ by Poisson noise (for example 0.0005% measured against 0.0001% derived at F = 4). One draw per cell, one seed.
5. **That the 0.65 factor is exact.** `rng.random(n) > 0.35` gives 0.65 on average. The measured share differs from 0.65 by about ±0.001 at N = 200,000. That is inside the tolerance used here, and not a separate test.
6. **That a different mu would not also move F.** Mu = 0.5 × band ties mu to F in arms C and D. I did not test other couplings.

## 5. Command and seed

```bash
cd 06-simulation/ceiling-rubric
python z_check.py --test    # 6 self-tests, each can fail
python z_check.py           # writes Z_CHECK_RUN.txt; seed 20260922 (floor_sweep.SEED), N = 200,000; about 1 minute
```
