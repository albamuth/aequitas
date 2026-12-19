# waste-by-sector — the waste of each sector, and what it does to the band

> **Version:** 0.1
> **Date:** 2026-12-18

> **Status:** ⚠️ Run on 2026-12-18. **The author ruled on the same day that it is not a serious test: too many of its inputs are assumed. Quote no figure from it.** Request `sr-20261120-waste-by-sector-and-the-plausible-range-of-r`, from the author's ruling of 2026-11-19.
> **Result:** [`RESULTS.md`](RESULTS.md) · **Declared before the run:** [`DECLARED.md`](DECLARED.md)
> **Transcripts:** [`RUN.txt`](RUN.txt), [`SECTOR_HOURS_RUN.txt`](SECTOR_HOURS_RUN.txt)

## What it answers

**How much of the work behind a typical US life is waste, and how far does the band's upper edge move when the waste is taken out?**

**Terms used here.** The **anchor** is 1,380 hours a year: the work of other people behind a typical US life (Foundations §3.9). The **band** is the range of the debit tolerance ρ in which essentials are affordable and the consumption gate still rations (Foundations §5.3). Its **upper edge**, ρ\*, is the ρ above which the gate stops rationing.

**The inputs** are the rows of [`../../02-research/Data_sector-waste.md`](../../02-research/Data_sector-waste.md): a low and a high share of each sector's hours, in four classes. The rows were written before the run.

## The two programs

| Program | What it does |
|---|---|
| [`sector_hours.py`](sector_hours.py) | Reads EXIOBASE 2022 and gives the hours behind US consumption for each sector that a row names. It also gives the hours that are worked in finance, insurance, real estate and business services, and the share of all hours that is worked inside the United States. It writes `sector_hours_result.json` |
| [`waste_by_sector.py`](waste_by_sector.py) | Applies the rows, combines the classes, and finds ρ\* with the functions of [`../stable-band/`](../stable-band/README.md). It writes `waste_by_sector_result.json` |

## Run it

```bash
python sector_hours.py --test     # 4 self-tests, each able to fail
python waste_by_sector.py --test  # 6 self-tests, each able to fail
python waste_by_sector.py --arith # the hours table, in seconds
python waste_by_sector.py         # the full run, about 2 minutes
python sector_hours.py            # rebuild the sector hours, about 3 minutes
```

`sector_hours.py` needs `06-simulation/data/exiobase/IOT_2022_pxp.zip`, which is on the author's computer only.

## The one thing to know before you quote a figure

**Every figure starts from an assumed capacity of 85% of wants. Nobody measured it.** And several rows are one writer's judgement. `RESULTS.md`, section 10, has the list.
