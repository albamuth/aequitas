# wants-follow-allowance

> **⚠️ The German rows of this run are not usable.** They use 883 h a year for one median German lifestyle. That figure counts households only, and it was replaced on 2026-11-19 by **1,153 h**, which counts every payer ([`../anchor-peers/RESULTS.md`](../anchor-peers/RESULTS.md)). So the German headline, a ratio of 0.872 at `F` = 10, is wrong. Arithmetic on the run's own cap gives about 0.67, and that is not a run. The request `sr-20261208-re-run-the-german-arm-of-wants-follow-allowa` runs the German arm again. **The US rows do not use the figure and are not affected.** `RESULTS.md` is left as the run wrote it, so that its stamped hash still opens.

**Re-run, 2026-12-10:** the German arm at 1,153 h is in [`de1153/RESULTS.md`](de1153/RESULTS.md); run `python rerun_de1153.py` (`--test` for 8 self-tests). At F = 10, m = 0.35, k = 0.83 the German ratio is 0.668, not 0.872.

Request `sr-20261124-at-rho-1-0-sweep-f-2-3-78-6-10-14-at-the-us-`. Extends `../stable-band/` (population, ceilings). Read [`RESULTS.md`](RESULTS.md).

```
python wants_follow_allowance.py --test   # 10 self-tests
python wants_follow_allowance.py          # 160 cells, US and German methods; output in RUN.txt
```

Reads `../data/cex/…2023.xlsx` (CE Table 1101), `../data/hbs/hbs_str_t223.tsv`, `../data/hbs/hbs_exp_t133.tsv`, `../anchor-file/`. Writes nothing but `RUN.txt` and `TEST.txt` (by shell redirect). `dump_cex.py` is a helper that prints CE top-level rows.
