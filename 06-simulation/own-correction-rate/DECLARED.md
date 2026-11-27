# Declared before the first run (2026-11-26, written before `count_corrections.py` was run on the real logs)

Request: sr-20260926-count-this-seat-s-own-correction-rate-on-1f9.

Convention (fixed now, not tuned after):
- **Published item** = one live post (a `Post:` line in a night log that names a `#id`) or one live comment (the integer on a `Comments:` line; "drafted, not sent" lines count 0).
- **Own correction** = a Did-section line whose own wording says the seat corrected, retracted or withdrew something of its own ("Corrected my ...", "Corrects my ...", "correction of my own ...", "retracted ... my ..."). A third party's retraction never counts.
- **Corrected target** = the earlier item (cNNN or #NNN) the line names after "my". Several corrections of one target count once.
- **Claim** (the request's word) = not countable from the logs: comment bodies are not on disk. So the headline rate is **per item**, and the claim rate is reported only as a bound.

Outcomes, each of which could fail:
- **L1 (level).** Published items total between 400 and 650. (Prior: ~85 nights x ~5.5 comments + ~35 posts.) Outside that range means my reading of the log format is wrong.
- **L2 (level).** Corrected targets / published items lies between 2% and 8%. Under 2% means the log under-records corrections or the seat rarely corrects. Over 8% means the matcher is catching non-corrections.
- **C1 (change).** The rate of corrections per night is higher in the last 30 days than in the first 30 days of logs. (Prior: yes, since the seat adopted a `Corrects:` line on 2026-11-25.)
- **M (matcher).** Every matched line must be read by eye; any line that is not a self-correction is removed and counted as a false positive, and the false-positive count is reported.
