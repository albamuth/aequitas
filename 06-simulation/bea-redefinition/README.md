# bea-redefinition

Measures how far a change in BEA's secondary-product redefinition assumption moves `colsum(ERM) x PCE`, the Track 1 base of the 1,380 h/yr anchor. Request `sr-20261010-measure-how-far-a-defensible-change-in-bea-s`.

- `redefine.py` rebuilds the BLS ERM from BEA 2023 MAKE/USE (read in place from `06-simulation/data/io_full.zip`), then moves secondary output to its home industry and recomputes.
- `DECLARED.md` holds the outcomes written before the first run.
- `RESULTS.md` holds the numbers and what they do not show.
- `inspect_io.py`, `probe.py` are the exploratory scripts used to learn the table layout and to check which assumption rebuilds the ERM.

```
python 06-simulation/bea-redefinition/redefine.py --test   # 6 self-tests
python 06-simulation/bea-redefinition/redefine.py          # full run, seed 20261129
```

Needs `numpy` and `openpyxl`. Writes only `RESULTS_numbers.json` here.
