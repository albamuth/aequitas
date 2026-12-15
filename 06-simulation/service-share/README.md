# service-share

Share of the 1,380 h/yr median-adult anchor (US method) that is labour in services delivered to the person with no physical good handed over. Extends `../median-lifestyle/health_share.py` (same data, same scaling).

- Code: `service_share.py`. Needs `data/` in place (BLS ERM, NOMINAL_FD, EXIOBASE 2022). EXIOBASE parse takes about 3 minutes.
- Run: `python 06-simulation/service-share/service_share.py` (writes `service_share_partb.json`, `service_share_result.json`)
- Self-tests (11): `python 06-simulation/service-share/service_share.py --test`
- Re-run Part A only from the cache: `--no-exio`
- Outcomes declared before running: `DECLARED.md`. Results: `RESULTS.md`.
