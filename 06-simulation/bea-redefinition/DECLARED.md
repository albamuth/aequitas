# Outcomes declared before the first run (2026-11-29)

Written before `redefine.py` was executed. Unit of the move: percent change in PCE-embodied jobs, `colsum(ERM) x PCE`, against the industry-technology baseline.

**L1 (a level).** The rebuilt baseline reproduces the published figures: 113.9 M PCE-embodied jobs and a Track 1 median-adult figure of 633 h/yr, each within 3%. If it is off by more than 3%, every move below is measured on a model that is not the published one, and the run reports that and nothing stronger.

**L2 (a level).** Secondary products are under 10% of total 2023 US industry output. If it is above 10%, the redefinition assumption has room to move the anchor by more than a few percent.

**O1 (size of the move).** Across the grid and the 200 random draws, the largest absolute move is:
- under 2%: the anchor is insensitive to the assumption; the Track 1 base moves by under 13 h/yr.
- 2% to 10%: it moves the base by 13 to 63 h/yr; the anchor should be published with that band.
- over 10%: the upstream convention is a first-order uncertainty in the anchor.

**O2 (direction).** I do not know the direction before running. A positive mean move means redefinition raises the labour counted; a negative one lowers it. Whichever it is, the report names it and says whether all grid cells agree on the sign.

**What would count as a failed run.** The rebuild is off by over 3% (L1 fails), the conservation checks fail, or the self-tests fail.
