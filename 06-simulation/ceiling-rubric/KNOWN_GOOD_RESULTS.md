# Known-good arm: the rubric's 12 self-tests on 27 floors

> **Date:** 2026-11-22 · **Code:** [`known_good_sweep.py`](known_good_sweep.py) (6 self-tests, each able to fail) · **Transcript:** not saved (shell redirect was refused); re-run the command in section 5
> **Status of the rubric:** void as evidence (author ruling 2026-09-23, see [`README.md`](README.md)). This run measures the rubric's *instrument*. It does not revive its results.

## 1. The question

> Run the rubric's 12 self-tests at every floor on the 27-point grid against a KNOWN-GOOD population built to satisfy each test, and report which tests fail at each floor. This is the cannot-pass arm. Report it beside the existing known-bad arm.
>
> (`sr-20260923-run-the-rubric-s-12-self-tests-at-every-floo`)

## 2. Declared before running

| # | Outcome | Kind |
|---|---|---|
| L1 | G1 (built-to-pass) passes all 12 at F = 10 and reproduces the baseline's published pass | **Level** |
| L2 | The baseline arm fails on **16 of 27** floors (the figure published from exit codes). Anything from 14 to 18 counts as a match; anything else means the 16 was wrong | **Level** |
| L3 | G1 saturated fraction is 0.26% (520 of 200,000) at every floor | **Level** |
| C1 | If G1 passes 27 of 27, no test is inert at any floor: the failures in the baseline come from the population, not the floor | Change |
| C2 | If any test fails on G1 at some floor, that test **cannot pass** there | Change |
| C3 | G0 (zero at the wall, as Foundations §5.5.5 says) is not built to pass. Declared expectation: tests 6 and 9 fail at every floor | Change |

## 3. The numbers

One draw per cell, N = 200,000, seed 20260922. No spread across seeds (see section 4).

| Population | Floors with all 12 passing | Failing tests (floors out of 27) |
|---|--:|---|
| A baseline (code as it stands) | **11 of 27**, so **16 fail** | 6: 10, 7: 10, 8: 9, 9: 8, 8b: 6, 4: 5 |
| **G1 built-to-pass**, 520 of 200,000 (0.26%) at the wall | **27 of 27** | none |
| G0 Foundations-consistent, 0 at the wall | **0 of 27** | 6: 27, 9: 27 |

G1 window scan (floors 2, 10, 14, identical at all three):

| Saturated share | Result |
|--:|---|
| 0.000% (0 accounts) | fails 6 and 9 |
| 0.05% (100 accounts) to 0.90% (1,800 accounts) | all 12 pass |
| 1.25% (2,500 accounts) and 2.00% | fails 4 and 8b |

## 4. What this does not show

1. **G1 passing is close to built in.** G1 was made from what tests 6, 7, 8b and 9 need: a reachable cap held by a small group. That it passes everywhere shows the floor is not the cause. It does not show the tests measure anything. Outcome C1 could have failed (a test might have needed a floor-dependent property), but it was a weak chance.
2. **Not one population is known to be good.** G1 needs 520 people at the 24-hour wall, and Foundations §5.5.5 says nobody reaches it. G0 is the population the theory describes, and it fails tests 6 and 9 at all 27 floors. So the rubric passes only on a population the theory says cannot exist. That matches the void ruling.
3. **One seed and one draw per cell.** The rubric's own checks use 5 and 10 seeds inside a cell, but this sweep has no spread across outer seeds. Neighbouring-floor results agree, which is some evidence, not a spread.
4. **Test 7 passes on G0 at every floor**, though G0 has no accounts at the wall. This run did not find out why. It may be a second sign that test 7 is weak.
5. **The window edges (0.05% and 1.25%) were read off one scan at three floors and two spreads.** They are rough. The scan step is coarse.
6. **The 0.005 fire threshold and the 35% non-worker share have no source** (README). Nothing here changes that.

## 5. Command and seed

```
python 06-simulation/ceiling-rubric/known_good_sweep.py --test
python 06-simulation/ceiling-rubric/known_good_sweep.py
```

Seed 20260922 (`floor_sweep.SEED`). About 2 minutes on the author's machine.
