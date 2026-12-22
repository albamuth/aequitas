# anchor-sweep

Sweeps hours per job and median/mean ratio on the 1,380 h median-adult anchor, and prints the anchor values at which the 30% shock rate crosses the essentials-basket lines. Request `sr-20261110-sweep-the-two-single-number-assumptions-medi`.

```
python 06-simulation/anchor-sweep/sweep.py --test
python 06-simulation/anchor-sweep/sweep.py
```

Reads `../median-lifestyle/track3_result.json`. Result: [`RESULTS.md`](RESULTS.md).
