# run-record-gaps

Reads `07-outreach/log/runs/run-*.txt` (read-only) and prints the start time (from the file name, UTC), the end time (file last-write, converted to UTC), and the gaps between runs.

Run: `python -I 06-simulation/run-record-gaps/run_gaps.py 14`

Self-tests run first: the gap arithmetic is checked against a hand-built case, the file-name parser against a good and a bad name, and the run aborts if any run has negative length (which is what a time-zone mismatch looks like; it fired during development). See `RESULTS.md` for why this is not the asked-for "first and last API read".
