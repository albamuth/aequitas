# sf_sweep — the saturated fraction s and the floor F, swept apart

> **Status:** the rubric it scores is void as evidence (author ruling 2026-09-23, see `README.md`). This sweep maps the rubric's **domain**. It says nothing about the ceiling.

Answers `sr-20260923-sweep-the-saturated-fraction-s-and-the-floor`. Results: [`SF_RESULTS.md`](SF_RESULTS.md).

## What it does

- Builds a population where `s` is **set**, not produced: exactly `round(s·N)` accounts sit at the 24-hour cap. The rest are drawn from a body that never reaches the cap. The body scales with the band `24 − F`, so `F` does not move `s`.
- Runs all 12 `ceiling_rubric.py` self-tests on a 27 × 27 grid: 27 floors (1.0 to 14.0, step 0.5) and 27 values of `s` (0, then 26 log-spaced from 1e-5 to 0.5).
- Calls each test **invariant**, **monotone** or **sensitive** on each axis, and compares the call with the class declared in `EXPECTED` before the first run.

## Run

```bash
python sf_sweep.py --test        # 9 self-tests, about 4 seconds
python -u sf_sweep.py > SF_RUN.txt   # full grid, about 12 minutes, seed 20261123
```
