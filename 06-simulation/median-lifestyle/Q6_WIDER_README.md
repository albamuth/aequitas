# Q6 wider — every EXIOBASE region

`q6_wider.py` is `q6_payers.py` for all 49 EXIOBASE 3 regions (44 countries, 5 rest-of-world regions), 2022, pxp.
It does not change `q6_payers.py`. The data-gap rule and the outcomes were written first, in `DECLARED_WIDER.md`.

| What | Command |
|---|---|
| Compute (about 4 min, about 3 GB of memory) | `python q6_wider.py` |
| Print from the saved result | `python q6_wider.py --show` |
| Self-tests (seven items; D1 and D7 can fail) | `python q6_wider.py --test` |

Result: `q6_wider_result.json`, `Q6_WIDER_RUN.txt`, and the write-up `Q6_WIDER.md`. No random numbers are used, so there is no seed.
