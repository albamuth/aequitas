# claim-arithmetic-audit

Finds every `a × b = c` in the five core documents and recomputes it. Enumerates the sentences that follow a table or an equation and states what it shows, and lists the numbers in them that are not in the digits above.

Run: `python -I claim_audit.py --out out` (prints counts, writes `out/audit.json`).
Self-tests: `python -I test_claim_audit.py` (12 tests; each one fails if the tool is a rubber stamp).
Results and the enumeration convention: [`RESULTS.md`](RESULTS.md).

It checks sums. It cannot check an inference. See "What this does not show" in RESULTS.
