# producer-reader-route

Prices two ways to get a fine chain reading for a small producer of an early-leaving co-product, in hours per kg, across 1e2 to 1e7 kg a year: (a) own instruments at 40 h per cut (resolution_tax.py default), (b) a credited third-party reader who visits and reads one independent mass meter per boundary. Request `sr-20261026-for-a-small-producer-of-an-early-leaving-co-`.

- Run: `python -I 06-simulation/producer-reader-route/reader_route.py` (tests only: `--test`)
- Seed 20261217 (Monte Carlo only; the tables are closed-form).
- Files: `reader_route.py`, `DECLARED.md` (outcomes written before the run), `RESULTS.md`, `run_output.txt`.
- Builds on `../resolution-tax/` (H = 40 h per cut, affordability rule) and `../false-passage/` (what a third-party meter catches).
- 7 self-tests, each can fail.
