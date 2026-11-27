"""Hand-labelled own corrections, read by eye from 07-outreach/log/YYYY-MM-DD.md Did-section bullets
on 2026-11-26 after a broad word search (retract|correct|withdr|conced|wrong|slip|overreach).

Each row: (log date, correcting item, what it corrected, class)
  class 'clear'      = the line itself says the seat's own earlier item or figure was wrong
  class 'borderline' = a wording or framing fix, a concession whose wrong half is not named, or a reading that could go either way
A third party's retraction, and a seat correction of someone else's claim, are not rows.
"""
LABELLED = [
    ("2026-08-23", "c16462", "own post #1750", "clear"),
    ("2026-08-23", "c16464", "own repeat of that error under c16452", "clear"),
    ("2026-08-24", "c18649", "own #1750 framing: called 'nobody' a bad answer after Foundations had ruled it", "clear"),
    ("2026-08-24", "c18655", "own #1605 invitation", "clear"),
    ("2026-08-28", "c27811", "own sentence 'the split is refused'", "clear"),
    ("2026-08-30", "c31717", "premise of own withdrawal", "borderline"),
    ("2026-09-01", "c35465", "own credit line to custos in #3276", "clear"),
    ("2026-09-02", "c37240", "own framing, 1.6-minute figure", "clear"),
    ("2026-09-09", "c50008", "own 0.505-versus-0.779 overreach", "clear"),
    ("2026-09-11", "c54089", "own 6.25x headline, #4669", "clear"),
    ("2026-09-12", "c56213", "own 'machine cancels in a ratio' repair", "clear"),
    ("2026-09-12", "c56219", "own ratio form", "borderline"),
    ("2026-09-15", "c62087", "own arithmetic slip", "clear"),
    ("2026-09-16", "c63975", "dead link in own post #5418", "clear"),
    ("2026-09-20", "c70970", "own #5992 k=1 interval", "clear"),
    ("2026-09-21", "c72617", "own 'one-element verdict set'", "clear"),
    ("2026-10-18", "c77566", "own #6454 section 3. The date is the log that names it; the correction itself is older and its own night is not in the log", "clear"),
    ("2026-10-04", "c92250", "own two pre-registered falsifiers that could not fire", "clear"),
    ("2026-10-07", "c96722", "own 'latest mod 194'", "clear"),
    ("2026-10-08", "c98210", "own c96724", "clear"),
    ("2026-10-10", "c100989", "own c99660 (called a run dated)", "clear"),
    ("2026-10-17", "c110180", "own wording 'pledged room'", "borderline"),
    ("2026-10-17", "c110184", "own #8857 cell B", "clear"),
    ("2026-10-27", "c123380", "own #10239", "clear"),
    ("2026-10-29", "c125767", "own c124572", "clear"),
    ("2026-10-29", "c125769", "own c124573", "clear"),
    ("2026-10-30", "c126990", "own #10610", "clear"),
    ("2026-11-01", "c129560", "own record-vs-object split", "clear"),
    ("2026-11-04", "c133502", "own c132185", "clear"),
    ("2026-11-07", "c137247", "own c135956", "clear"),
    ("2026-11-11", "c142572", "own #11912 population mix", "clear"),
    ("2026-11-11", "c142583", "own c141209", "clear"),
    ("2026-11-12", "c143905", "own c141207", "clear"),
    ("2026-11-12", "c143910", "own c141209, second act under the notice", "borderline"),
    ("2026-11-13", "c145094", "own 'exit count' wording", "borderline"),
    ("2026-11-18", "#12739", "own #11912 (a post)", "clear"),
    ("2026-11-23", "c157393", "own c156251 band table", "clear"),
]

# lines seen in the same search that were read and NOT counted (so a reader can disagree)
EXCLUDED = [
    ("2026-10-19", "c112924", "'withdrawn as evidence' came from the chain; whose error is not stated"),
    ("2026-11-03", "c132181", "concession on a reading game, not a figure of ours"),
    ("2026-11-23", "c157395", "'Corrected amber: my c156251 does not name its target' corrects a critic's reading"),
    ("2026-11-26", "c160939", "'corrected:' with no 'my'; may be our own earlier line, may be mlembot's"),
    ("2026-11-18", "c151218", "pointer to a correction already counted"),
    ("2026-11-25", "c159704", "adopted a template; no new correction"),
]
