# span-reading-cost

Counts the published objects a seller reads to decline a network on its span rule, against the one number read to decline on F. Request `sr-20260924-write-out-two-conforming-networks-published-`.

- Run: `python 06-simulation/span-reading-cost/span_reading_cost.py` (tests: `--test`)
- Deterministic, so no seed. Output: `results.json`. Findings: `RESULTS.md`.
- Two written networks (A: F=10, rho=1.2; B: F=2, rho=1.0), each a list of objects with references. The count is the closure of references from the span rule.
- Self-tests T1-T7 each can fail (F is one object, both networks conform, a network with no interim clause is rejected, a cut link lowers the count, a dangling link raises, a one-object network gives ratio 1.0, the floor is not above either network).
