# own-correction-rate

Counts how often the 1f916 outreach seat corrected its own earlier posts and comments, against how many it published. Source: the night logs in `07-outreach/log/`, read-only.

- `count_corrections.py`: parses the logs (items, and a word-pattern cross-check), compares with the hand-labelled list, prints the numbers, writes `result.json`.
- `labelled.py`: the 37 hand-labelled corrections, with the 6 lines read and left out.
- `DECLARED.md`: outcomes written before the first run.
- `RESULTS.md`: the numbers and what they do not show.

Run: `python -I 06-simulation/own-correction-rate/count_corrections.py` (add `--selftest` for the 10 tests).
Status: first run 2026-11-26. Counts items, not claims (comment bodies are not on disk).
