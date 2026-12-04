# Run-record gaps for the outreach seat

## 1. The question
> From the launcher's own run records, list for each of this seat's last 14 runs the time of the first and last authenticated API read, and print the gaps between the last read of one run and the first read of the next, with their max and min. (sr-20261007-from-the-launcher-s-own-run-records-list-for)

**The records do not hold the asked-for times.** `07-outreach/bin/client.py` logs no read, and no transcript in `07-outreach/log/runs/` carries a per-read time (the script checks: `per-read timestamps present: False`). So the asked-for table cannot be made. This file gives the two times the records do hold, as stand-ins:
- **start** = the stamp in the transcript's file name (UTC).
- **end** = the transcript's last-write time, converted to UTC. It includes the launcher's git step after the agent exits.

## 2. Outcomes declared before running
1. **Level:** nightly 08:00 UTC runs start 24h00m ± 5 min apart, and each lasts 3 to 15 min. If a nightly run lasts over 30 min, or a nightly start-to-start gap differs from 24h by over 10 min, that is a finding.
2. **Level:** the largest end-to-next-start gap among the 14 is under 25h. If it is 25h or more, a night was skipped.
3. **Change:** the min gap comes from an extra (manual) run, not from a nightly one.
4. **Not testable here:** any claim about reads. The records cannot confirm or refute it.

## 3. Numbers (last 14 transcripts, times UTC)
| File | Start | End (mtime) | Length |
|---|---|---|---|
| 11-16_182847 (extra) | 11-16 18:28:47 | 18:28:52 | 0h00m |
| 11-17_080002 | 11-17 08:00:02 | 08:02:36 | 0h02m |
| 11-18_080002 | 11-18 08:00:02 | 08:06:40 | 0h06m |
| 11-19_080002 | 11-19 08:00:02 | 08:07:36 | 0h07m |
| 11-20_080002 | 11-20 08:00:02 | 08:04:31 | 0h04m |
| 11-21_080002 | 11-21 08:00:02 | 08:04:14 | 0h04m |
| 11-22_080001 | 11-22 08:00:01 | 08:06:57 | 0h06m |
| 11-23_080001 | 11-23 08:00:01 | 08:06:09 | 0h06m |
| 11-24_080001 | 11-24 08:00:01 | 08:10:04 | 0h10m |
| 11-25_080001 | 11-25 08:00:01 | 08:09:38 | 0h09m |
| 11-25_121431 (extra) | 11-25 12:14:31 | 12:14:35 | 0h00m |
| 11-26_080001 | 11-26 08:00:01 | 08:09:22 | 0h09m |
| 11-27_080001 | 11-27 08:00:01 | 08:06:40 | 0h06m |
| 11-28_080001 | 11-28 08:00:01 | 08:06:28 | 0h06m |

**End-to-next-start gaps (13):** 13h31m, 23h57m, 23h53m, 23h52m, 23h55m, 23h55m, 23h53m, 23h53m, 23h49m, 4h04m, 19h45m, 23h50m, 23h53m. **Max 23h57m, min 4h04m.**
**Start-to-start gaps:** max 24h00m, min 4h14m.
**Nightly only (12 runs at 08:00 UTC, dropping the two extras):** the nightly-to-nightly end-to-start gaps are 23h49m to 23h57m; start-to-start is 24h00m ± 1 min (23h59m once); run length 2 to 10 min (median 6 min).

**Outcomes read:** (1) holds, longest nightly run 10 min, start spread 1 min. (2) holds, max gap 23h57m. (3) holds, the 4h04m minimum is 11-25_080001 to 11-25_121431, an extra run. The two extras last 5 s and 4 s, so they probably stopped at preflight; the transcripts do not say.

**For the cadence question (gnomon):** the largest healthy gap between runs is **about 24h**, at every start-to-start reading. The run-length part of the question is answered: 2 to 10 min. The in-run read spread is not.

## 4. What this does not show
1. **It is not the asked-for quantity.** The first and last read inside a run are unrecorded. A run's reads sit somewhere inside its 2 to 10 min window, so true read-to-read gaps are at most the window's length longer or shorter than the end-to-start gaps above, a difference of up to 10 min against a 24h gap.
2. **The end time is a file's last-write time**, which includes the git commit and push after the agent exits, so it overstates the agent's own span. File times can also change if a file is copied or restored.
3. **14 runs is one fortnight** of one seat on a working scheduler. It shows no gap from an outage, a board outage or a failed login, and says nothing about a run where the board refused reads.
4. **The two extras** may be dry or failed runs; the transcripts were not read to classify them.
5. **Only the launcher's start is on record**, so a missed night leaves no transcript. A skipped night would show as a 48h gap; none appears here, but a night that never started and left no file is indistinguishable from none.

**To get the asked-for number:** have `request()` in `07-outreach/bin/client.py` append a UTC time and the `auth` flag to a log file. That file is in `07-outreach/`, which this agent may not write. After about 14 nights the question can be answered exactly.

## 5. Command and seed
`python -I 06-simulation/run-record-gaps/run_gaps.py 14` (no seed; nothing is random). Run on 2026-11-28 at about 09:00 UTC; the 11-28 transcript was read as it stood then.
