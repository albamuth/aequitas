# How far does BEA's secondary-product assumption move the Track 1 base of the 1,380 h/yr anchor?

> **Date:** 2026-11-29 · **Seed:** 20261129 · **Request:** `sr-20261010-measure-how-far-a-defensible-change-in-bea-s`

## 1. The question

*"Measure how far a defensible change in BEA's secondary-product redefinition assumption moves colsum(ERM) x PCE, the Track 1 base of the 1,380 h/yr anchor. Report the direction and size of the move."*

Terms. **ERM** is the BLS Employment Requirements Matrix: jobs, direct plus indirect, per $1M of final demand. **PCE** is personal consumption expenditure, a 176-sector vector. A **secondary product** is output that an industry makes but that is not its main product, such as a dairy's hides. **Redefinition** moves that output, with its inputs, to the industry that mainly makes it.

## 2. Outcomes declared before the first run

Full text in [`DECLARED.md`](DECLARED.md), written before `redefine.py` ran.

| | Declared | Result |
|---|---|---|
| **L1, a level** | The rebuilt baseline reproduces the published 113.9 M PCE-embodied jobs and 633 h/yr Track 1 figure, each within 3% | **Passed.** 115.56 M jobs (+1.46%) and 642.5 h (+1.5%). The rebuild matches the published ERM matrix at Frobenius error 0.0154 |
| **L2, a level** | Secondary products are under 10% of total output | **Passed.** 7.64% of total 2023 output |
| **O1, size** | Largest absolute move: under 2% / 2 to 10% / over 10% | **Under 2%.** Largest move 0.81% |
| **O2, direction** | Not known in advance. Report the sign and whether every cell agrees | **Mostly down, not unanimous.** See section 3 |

## 3. The numbers

Baseline (industry-technology assumption, which the rebuild test shows BLS used): **115.56 M PCE-embodied jobs, 620.9 h per capita, 642.5 h Track 1 median adult.** The published-ERM computation on the same 174 active sectors gives 113.51 M jobs, 609.9 h per capita, 631.1 h.

Move in PCE-embodied jobs against that baseline, `theta` greater than 0. Cells: `tau` is the smallest secondary share of an industry's output that counts as secondary.

| Input cap | Cells | Smallest move | Largest move | Mean | Track 1 median adult, range |
|---|--:|--:|--:|--:|---|
| **none** (inputs may go negative, as in BEA's own redefinition) | 32 | **−0.810%** | −0.011% | −0.214% | 637.3 to 642.4 h |
| **clip** (inputs clipped at what the industry uses) | 32 | −0.615% | **+0.133%** | −0.109% | 638.5 to 643.3 h |
| **all** (scale the move until no input is negative) | 32 | 0.000% | 0.000% | 0.000% | 642.5 h (the move is scaled to nothing) |
| Monte Carlo, `none`, 200 draws of per-cell `theta` ~ U(0,1) | 200 | −0.585% | +0.103% | −0.213% (sd 0.149) | |
| Monte Carlo, `clip`, 200 draws | 200 | −0.537% | +0.162% | −0.136% (sd 0.150) | |

**Absolute size.** The worst case, `none`, `weighted` home, `tau` = 0.01, `theta` = 1, takes the base from 115.56 M to 114.62 M jobs (−0.94 M) and Track 1 from 642.5 h to 637.3 h (−5.2 h). Against the 1,380 h/yr anchor, with Tracks 2 to 4 held fixed, that is 5.2 ÷ 1,380 = **0.38%**. The most positive cell (`clip`, `tau` = 0.10, `theta` = 1) adds 0.15 M jobs and 0.8 h.

**Why the net is small.** Redefinition does move labour between commodities. Under full redefinition the gross reallocation is **4.15 M jobs, 3.6% of the base**, but it nets to −0.43% because the moves go in both directions: +0.44 M jobs to "All other food and drinking places" and +0.32 M to "Home healthcare services", against −0.26 M for "Gambling industries" and −0.26 M for "Hospitals; private". The basket total is far less sensitive than any single line.

**Direction.** Down in 54 of the 64 cells under `none` and `clip`; the 10 that go up are all `clip`, with `tau` = 0.10 or (`tau` = 0.05 and `theta` = 1). The sign depends on the input cap and on `tau`, so a single direction cannot be stated with confidence. The honest summary is *a small downward lean, mean about −0.1% to −0.2%, with a sign that flips for the least strict readings*.

## 4. What this does not show

- **It does not use BEA's actual redefinition.** The MAKE and USE tables on disk may already be *after* redefinitions, or may be before; the files do not say. The run rebuilds the BLS ERM from them under industry technology at 1.5% error, which says the tables behave like the ones BLS used, and it does not say which stage they are at. If they are already redefined, this run moves the output a second time. A test against BEA's own before/after pair would settle it, and no such pair is on disk.
- **It tests one family of alternatives.** Redefinition here means by-product technology: the secondary output takes the home industry's inputs and jobs per dollar. Commodity technology as a full rebuild, BEA's fixed-product-sales assumption, and mixed assumptions by sector are not run. A different family could move the figure more. The six toy and rebuild tests show the code is right on what it does, and say nothing about whether this family spans the defensible range.
- **Employment per dollar is fitted, not read from BLS employment data.** `e` is the row-wise least-squares fit of the published ERM to the rebuilt requirements. It carries the 1.5% rebuild error, and any error in BLS employment by industry is inside it.
- **It moves only Track 1.** Tracks 2, 3 and 4 (durables, imports, own-pollution remediation) are not recomputed. Track 3 uses EXIOBASE, with its own allocation conventions, and is not touched here. The 0.38% is on the base of 1,380 h/yr only through Track 1.
- **One year and a fixed basket.** 2023 PCE, with 1,800 h per job-year, the 0.80 median-over-mean factor and the population figures of `track1_embodied_hours.py`. The moves are percentages of a computation, so they carry over to those constants unchanged. They do not test the constants.
- **The `all` arm is a null by construction.** Scaling the move down until no input is negative scales it to zero, because almost every industry lacks at least one input that its home industry uses. It is reported because it is the reading under which the answer is exactly zero, and it is not evidence that the assumption does not matter.
- **Two sectors with PCE are dropped.** Sectors 175 and 176 have zero industry output in 2023 and $59.9 B of PCE (0.32% of the total). They are outside the model in the baseline and in every arm.

## 5. Exact command

```
python 06-simulation/bea-redefinition/redefine.py --test
python 06-simulation/bea-redefinition/redefine.py            # seed 20261129, under 3 minutes
```

Full output: [`run_output.txt`](run_output.txt). Numbers in machine form: [`RESULTS_numbers.json`](RESULTS_numbers.json).
