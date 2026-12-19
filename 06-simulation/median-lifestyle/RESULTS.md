# Median lifestyle — results

> **Version:** 0.1
> **Date:** 2026-09-16

> **Read this instead of re-running.** From the track `--test` runs, last verified 2026-08-24.
> This is the summary layer. The originals are kept in full beside it: [`MEDIAN_LIFESTYLE_RESULT.md`](MEDIAN_LIFESTYLE_RESULT.md) (the assembly), [`TRACK1.md`](TRACK1.md), [`TRACK3.md`](TRACK3.md), [`TRACK4.md`](TRACK4.md), [`Q6.md`](Q6.md), and the running log [`median_lifestyle_RESULTS.md`](median_lifestyle_RESULTS.md).

---

## The headline

> **A median US adult's yearly consumption embodies about 1,350–1,400 hours of human labour.**

Set that against the **≈ 3,650 hours a year** every person earns simply by being alive, at a 10-hour self-care floor:

> **The median lifestyle commands about one third of one person's annual credit.**

**That is the anchor under the whole disparity argument.** The median sits far below the ceiling, and labour turns out to be abundant rather than scarce.

## Where the hours are

| Track | What | Hours per adult per year |
|---|---|---|
| 1 | Domestic embodied labour | **612** per capita (**772** per adult on the payroll basis) |
| 2 | Housing structure, annualised | **45** (range 31–61) |
| 3 | Foreign labour in imports | **≈ 47%** of the total; domestic cross-check 671 h against track 1's 612 h |
| 4 | Remediating own pollution | **6–29** (mid ≈ 18) |
| | **Total** | **≈ 1,350–1,400** |

**Track 4 is small and that is the finding, not a gap.** Only pollution a person causes by their own action counts — the fuel they burn, the gas in their furnace, their rubbish. Everything upstream stays permanently on the producer.

**Track 2 is almost entirely housing.** Vehicles, furniture and appliances are already inside tracks 1 and 3, because in a rough steady state the annual purchase of a durable equals the annualised labour of holding it. Counting them again would double-count. **The one durable genuinely missing is the housing structure**, because residential construction is booked as investment rather than consumption — which is exactly why track 1 reported construction at zero hours.

## Where the hours sit, by category

Top three buckets: **healthcare, food and alcohol, housing.** Healthcare alone is **131 hours** against **7 hours** for energy and fuels.

> **Labour is in services, not in stuff.** That single comparison reshapes what "an expensive lifestyle" means.

## Q6 — the American way of producing it is the expensive part

Embodied labour hours per person per year in household consumption, from EXIOBASE 3 (2022), domestic plus imported:

| Country | Hours per person | Life expectancy 2022 | Hours per life-year |
|---|---|---|---|
| **US** | **1,283** | 77.4 | **16.6** |
| UK | 1,007 | 80.4 | 12.5 |
| **Spain** | **709** | **83.2** | — |

> **Spain delivers a comparable material life on 709 hours against the US's 1,283 — and Spaniards live nearly six years longer.**

The US also sits **below the median** on material consumption per hour worked (117 against a median of 132). The hypothesis that the US-median standard looks unaffordable mainly because of *how* America produces it **holds, hard.**

## What would falsify this

- Track 1 and track 3 disagreeing by more than an order of magnitude on the domestic figure. They do not: 612 against 671, on two different bases.
- The category breakdown failing to sum to the total. It does sum — the partition covers all 176 sectors.
- Track 2 turning out large. If housing were a big number, the double-counting argument would need rechecking.
- Any rich country delivering a comparable life on hours close to the US figure. Spain and the UK both undercut it substantially.

## The method's own limits

- **All figures are US-2023, one internally consistent year.** Tracks 3 and 6 use 2022 EXIOBASE, the latest available.
- **Track 1's source is import-adjusted**, so its 612 hours is a domestic **lower bound** by construction. Track 3 supplies the rest.
- **The bases differ between tracks.** Track 1 counts payroll hours; EXIOBASE counts all labour including the self-employed. The two are the same order, which is the check, not the same number.
- **The v1 top-down estimate in [`99-superseded/`](99-superseded/) is not a result.** It assumed the labour allocation instead of measuring it. It is kept only as a sanity bracket, and the two methods do agree in magnitude.

## Figures

| File | Shows |
|---|---|
| `figA_breakdown.png` | The four-track total, domestic against foreign |
| `figB_domestic.png` | Where the domestic hours are, by sector group |
| `figC_foreign.png` | Which countries the offshore hours are in |
| `figD_average.png` | Mean against median |

Three older figures from the superseded v1 estimate are in [`99-superseded/`](99-superseded/).

## The middle fifth with paid leave taken out (2026-12-19)

**Why.** The hours table counts each worker's usual week for 52 weeks, so it counts paid holidays as work. The project [`essentials-by-category`](../essentials-by-category/RESULTS.md) sets each named country's hours to the hours of its national accounts. This run applies those hours to the middle-fifth figures of [`MIDDLE_FIFTH.md`](MIDDLE_FIFTH.md). Nothing else is changed.

**Two runs were made on the same day.** The first used a paid-leave step that a test then withdrew (it took too much out of most European countries). Its five declared checks (N1 to N5, in [`DECLARED.md`](DECLARED.md)) held as written. The figures below are from the second run, with the repaired step.

| Id | Declared before the second run (in `../essentials-by-category/DECLARED.md`) | Result |
|---|---|---|
| H4 | Peer ratio Germany ÷ United States, every payer, between 0.80 and 0.85 | **HELD:** 0.815 |
| H5 | Germany's middle fifth between 930 and 990; the Netherlands' between 1,380 and 1,440 | **HELD:** 935 and 1,388 |

The script's six self-tests pass with the option.

| Country | Middle fifth, the table as it is | First run (withdrawn) | **Middle fifth, repaired step** | Change against the table | Average, repaired step | Share of the hours worked abroad |
|---|--:|--:|--:|--:|--:|--:|
| Netherlands | 1,454 | 1,382 | **1,388** | -4.5% | 1,430 | 79% |
| Belgium | 1,437 | 1,344 | **1,349** | -6.1% | 1,385 | 82% |
| Denmark | 1,284 | 1,168 | **1,184** | -7.8% | 1,326 | 74% |
| Great Britain | 1,270 | 1,154 | **1,148** | -9.6% | 1,193 | 64% |
| Norway | 1,227 | 1,104 | **1,112** | -9.4% | 1,123 | 65% |
| Finland | 1,118 | 1,017 | **1,029** | -8.0% | 1,048 | 62% |
| United States | 1,104 | 1,031 | **1,011** | -8.4% | 1,175 | 50% |
| Sweden | 1,070 | 951 | **965** | -9.8% | 1,011 | 65% |
| Austria | 1,061 | 940 | **956** | -9.9% | 971 | 67% |
| France | 1,036 | 927 | **938** | -9.5% | 998 | 62% |
| Germany | 1,048 | 914 | **935** | -10.8% | 957 | 65% |

*Hours per person per year, every payer. EXIOBASE 3, 2022.*

**In plain words: with paid holidays taken out, a typical life in these countries takes 935 to 1,388 hours of other people's work a year, which is 18 to 27 hours a week. The table as it is gave 1,036 to 1,454, or 20 to 28 hours a week.**

**The peer ratios, every payer, averages:** Germany 957 ÷ United States 1,175 = 0.815; Japan 944 (0.804); France 998 (0.849); Sweden 1,011 (0.860). In the table as it is they were 0.836, 0.836, 0.858 and 0.873.

**What it does not show.** Whether one factor fits every industry of a country. The hours of the "rest of" regions, which keep the table's figure. Whether the national-accounts hours can be compared between countries: the OECD says that its hours figures are for comparing years and are unsuitable for comparing the level between countries. The United States anchor of 1,380 hours: its home part uses 1,800 hours a job a year, which is an hours-worked figure, and its import part was not run again (see `../stable-band/RESULTS_PAYERS_PAID_LEAVE.md`, section 4).

**Run it.** `python middle_fifth.py --pwt` (about 4 minutes; writes `middle_fifth_pwt_result.json`) and `python q6_payers.py --pwt`. Outputs: `MIDDLE_FIFTH_PWT_RUN.txt`, `Q6_PAYERS_PWT_RUN.txt`.
