# sf_sweep results — s and F swept apart

> **Status:** the rubric scored here is void as evidence (author ruling 2026-09-23). This file maps where the rubric's 12 self-tests return which verdict. It is not evidence about the disparity ceiling.

## 1. The question

> *"Sweep the saturated fraction s and the floor F INDEPENDENTLY across the 27-point grid, holding the other free, and report for each of the 12 self-tests whether its verdict is invariant, monotone, or sensitive in each axis. Declare each test's expected class BEFORE the run."* — `sr-20260923-sweep-the-saturated-fraction-s-and-the-floor`

**Terms.** `s` is the share of accounts pinned at the 24-hour cap. `F` is the floor, in hours a day. **Invariant on an axis:** the verdict never changes as that axis moves, at any value of the other. **Monotone:** it changes at most once, in one direction, on every row. **Sensitive:** anything else.

## 2. Declared before running

The class table is in `sf_sweep.py`, in `EXPECTED`, written before the first run. In short: tests 1, 2, 3, 5, 10, 11 invariant on both axes. Tests 4, 6, 7, 8, 8b, 9 monotone on `s` and invariant on `F`.

Four statements about the size of a number:

| | Declared | Observed | Held? |
|---|---|---|---|
| L1 | At `s` = 0 the failing set is inside {6, 7, 8, 9} and holds 6, 7, 9, at all 27 floors | {6, 7, 9} at 26 floors; {6, 7, 8, 9} at F = 1.0 | **Yes** |
| L2 | Test 8b flips pass → fail at `s` between 0.5% and 1.5% | Between 0.66% and 1.02% | **Yes** |
| L3 | At least 9 of 12 tests invariant on `F` | 11 of 12 | **Yes** |
| L4 | At least 600 of 729 cells pass all 12 | **378 of 729** | **No. Declared too high by 222 cells** |

## 3. The numbers

Grid: 27 floors (1.0 to 14.0, step 0.5) × 27 values of `s` (0, then 26 log-spaced from 1e-5, which is 2 accounts, to 0.5). N = 200,000. One draw per cell. 729 cells.

**Declared class against observed class.** 22 of 24 declarations held.

| Test | What it checks | On `s`: declared → observed | On `F`: declared → observed | Cells failing of 729 |
|---|---|---|---|--:|
| 1 | pre-registration hashes stably | invariant → invariant | invariant → invariant | 0 |
| 2 | artifact is the sibling simulator | invariant → invariant | invariant → invariant | 0 |
| 3 | `F` reported, ceiling = 24/F | invariant → invariant | invariant → invariant | 0 |
| 4 | every challenge changes the population | monotone → monotone | invariant → invariant | 270 |
| 5 | positive control exceeds 24 h | invariant → invariant | invariant → invariant | 0 |
| 6 | clean statistic sits at 24/F | monotone → monotone | invariant → invariant | 27 |
| 7 | identical across ten clean seeds | monotone → monotone | invariant → invariant | 27 |
| 8 | deleting a random fifth does not move it | monotone → **sensitive** (miss) | invariant → **monotone** (miss) | 55 |
| 8b | deleting the top 1% moves it down | monotone → monotone | invariant → invariant | 270 |
| 9 | nothing that adds or inflates raises it | monotone → monotone | invariant → invariant | 27 |
| 10 | positive control fires | invariant → invariant | invariant → invariant | 0 |
| 11 | no completeness witness on a generator | invariant → invariant | invariant → invariant | 0 |

**Where each test flips on `s`** (grid neighbours, the same at every floor unless noted):

| Test | Flip | Pinned accounts, of 200,000 |
|---|---|---|
| 6, 7, 9 | fail → pass between `s` = 0 and 1e-5 | 0 → 2 |
| 8 | pass → fail between 0 and 1e-5; fail → pass between 1.54e-5 and 2.38e-5 | fails at 2 and 3 pinned, passes from 5 |
| 4, 8b | pass → fail between 0.66% and 1.02% | 1,320 → 2,040 |

**Test 8 is the one miss, and it has a second flip on `F`.** With 2 or 3 pinned accounts, a random 20% deletion removes all of them in 0.2² = 4% and 0.2³ = 0.8% of draws. Five seeds are averaged, so one such draw moves the mean by more than 0.005. At `s` = 0 and `F` = 1.0 only, the test also fails: the body's top accounts differ by more than 0.005 × F = 0.005 h between the full and the thinned set.

**The window where all 12 pass:** `s` from 2.4e-5 to 6.6e-3 (5 to about 1,320 accounts of 200,000). That is 14 of 27 `s` values, at every floor: 14 × 27 = **378 cells of 729**. Outside it:

| Region | Cells | Tests that fail |
|---|--:|---|
| `s` = 0 | 27 | 6, 7, 9 (and 8 at F = 1.0) |
| 2 or 3 pinned accounts | 54 | 8 |
| `s` ≥ 1.02% | 270 | 4, 8b |

**The Foundations-consistent row is `s` = 0.** §5.5.5 says nobody reaches the 24-hour wall. On that row 3 of 12 tests fail at 26 floors and 4 of 12 at F = 1.0.

## 4. What this does not show

1. **That the rubric is valid anywhere.** The rubric is void as evidence. This maps its domain, and the domain is a band of `s` about 0.0024% to 0.66% wide. A population with Foundations' `s` = 0 is outside it.
2. **That `F` does not matter.** `F`-invariance is partly built in: exactly `round(s·N)` accounts are pinned, and the body scales with the band 24 − F. A different body shape, such as a heavy tail, could make `s` and `F` interact. Only test 8 showed any `F` effect, at one cell.
3. **That the thresholds are right.** The fire threshold 0.005 is unsourced (see `README.md`). Tests 8 and 8b depend on it. A smaller threshold would likely widen test 8's failures to more pinned counts.
4. **Anything about sampling noise.** One draw per cell, one seed. The 4% and 0.8% chances in test 8 mean a different seed could shift its flip by a grid step. The other flips sit between values that differ by a factor of 1.5 or more.
5. **A realistic `s`.** The grid is a design choice, from 2 accounts to half the population. No source supplies `s` for a real network.
6. **That the declarations were independent of the code.** I wrote the declarations after reading the rubric's source. L4 was a real miss, and the test-8 class was a real miss. The rest were predictable from the code.
7. **The first run's classifier was wrong on `F`.** It called flat rows that differ from each other "monotone", so it reported 6 of 12 invariant on `F`. That is `SF_RUN_first_pass_bad_F_class.txt`. The classifier was fixed, a self-test added, and the grid re-run. The cell results did not change.

## 5. Command and seed

```bash
cd 06-simulation/ceiling-rubric
python sf_sweep.py --test            # 10 self-tests
python -u sf_sweep.py > SF_RUN.txt   # seed 20261123, N = 200,000, about 12 minutes
```

Per-cell failures are in `SF_GRID.csv`.
