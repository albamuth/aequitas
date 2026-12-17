# cutout-ratio

For each named beef retail cut, the ratio between "whole process against the cut's mass" (Foundations §3.8, row 10a) and a mass-share split of the beef. The ratio is `M / m_i`, so it depends on masses only.

Run: `python -I 06-simulation/cutout-ratio/cutout_ratio.py` (seed 20261216, under 1 s). It has 4 self-tests.

**The cut-mass table in the code is declared from memory and unsourced.** Replace `CUTS` with a sourced USDA or extension table and re-run. Results: [`RESULTS.md`](RESULTS.md).
