# Data — How much US household consumption keeps its rank from year to year (PSID)

> **Version:** 0.1
> **Date:** 2026-12-24

**Type:** data source (printed tables, two papers and one article) · **Retrieved:** 2026-12-24 · **Unit:** share of people who stay in, or move between, fifths of the population ranked by consumption

*PSID* is the Panel Study of Income Dynamics, a US survey by the University of Michigan. It has interviewed the same families since 1968. A *fifth* (quintile) is 20% of the people, ranked from the lowest consumption (Q1) to the highest (Q5).

## Why this matters to Aequitas

The simulation request `sr-20261111-from-a-sourced-us-panel-psid-consumption-mod` asks what share of people stay above the lock line for a whole life. The script `06-simulation/scenario-suite/q4_locked_ledgers.py` gives the share for one year only. The step from one year to a life needs one measured quantity: how much a person's place in the consumption ranking stays the same.

## The answer

**The place in the ranking is partly kept.** After about 15 years, the correlation between a person's two places is **0.34 to 0.60**. A correlation of 1 means that no one changes place. A correlation of 0 means that the first place says nothing about the second.

**The sources disagree, and the gap is large.** A simulation must run a low case and a high case, and print both.

## The sources

| Short name | Source | Consumption is | People |
|---|---|---|---|
| **RSF 2016** | Fisher, Johnson, Latner, Smeeding and Thompson, [Inequality and Mobility Using Income, Consumption, and Wealth for the Same Individuals](https://www.rsfjournal.org/content/2/6/44), *RSF* 2(6), 2016 ([PDF](https://www.rsfjournal.org/content/rsfjss/2/6/44.full.pdf)), Tables 3 and 4 | **Reported by the household**, one definition in all years | Aged 25 to 50 in 1999 |
| **JF 2018** | Johnson and Fisher, [Inequality and mobility over the past half century using income, consumption and wealth](https://www.aeaweb.org/conference/2019/preliminary/paper/GQQf6s7E), conference draft, 30 December 2018, Tables 1A to 1D, 2 and 3 | **Imputed** (estimated from food, rent and family facts, with random noise added) | About 1,200 people, heads or spouses aged 21 to 40 in 1972 |
| **NY Fed 2016** | De Giorgi and Dussault, [Household Consumption Mobility over the Life-Cycle](https://libertystreeteconomics.newyorkfed.org/2016/05/household-consumption-mobility-over-the-life-cycle), *Liberty Street Economics*, 11 May 2016, figures in the text | **Imputed**, another method | Household heads present in 1981 |

All three adjust for the number of people in the household.

## The tables

Each row is the fifth at the start. Each column is the fifth at the end. Figures are percent. Rows add to 100, apart from rounding.

**RSF 2016, Table 3: 1999 to 2013 (14 years)**

| From | Q1 | Q2 | Q3 | Q4 | Q5 |
|---|--:|--:|--:|--:|--:|
| Q1 | 51 | 25 | 15 | 7 | 2 |
| Q2 | 27 | 28 | 21 | 17 | 7 |
| Q3 | 11 | 24 | 24 | 24 | 17 |
| Q4 | 6 | 16 | 24 | 29 | 25 |
| Q5 | 4 | 7 | 16 | 24 | 50 |

In plain words: half of the top fifth in 1999 was in the top fifth in 2013.

**JF 2018, Tables 1A to 1D: four periods**

| From | 1972–1980 (8 years) | 1984–1999 (15 years) | 1999–2015 (16 years) | 1972–2015 (43 years) |
|---|---|---|---|---|
| Q1 | 39, 20, 20, 14, 7 | 38, 25, 17, 11, 9 | 43, 26, 17, 6, 7 | 31, 28, 14, 14, 14 |
| Q2 | 22, 21, 23, 19, 15 | 22, 16, 25, 18, 18 | 25, 24, 21, 17, 12 | 21, 19, 24, 19, 17 |
| Q3 | 23, 25, 20, 18, 14 | 16, 23, 22, 23, 16 | 16, 21, 19, 25, 18 | 18, 23, 19, 18, 22 |
| Q4 | 9, 16, 22, 26, 26 | 13, 19, 18, 24, 26 | 12, 16, 23, 27, 21 | 11, 18, 18, 27, 25 |
| Q5 | 5, 15, 16, 26, 39 | 8, 16, 19, 24, 33 | 4, 12, 20, 24, 40 | 13, 12, 24, 26, 24 |

In plain words: after 43 years, 24% of the top fifth was still there. Pure chance gives 20%.

**NY Fed 2016: the share that is still in the same fifth as in 1981**

| Fifth in 1981 | After 1 year | After 30 years |
|---|--:|--:|
| Bottom | about 63% | about 33% |
| Top | about 70% | about 60% |

The article prints that "about 30 percent" leave the top fifth in the first year. The 70% is 100% minus that figure. In plain words: this source finds a top fifth that hardly changes, and JF 2018 does not.

## The tables as one number each

The *Shorrocks index* is printed in both papers. It is (5 − the sum of the five "stay" shares) ÷ 4. It is 0 when no one moves and 1 when the final place is pure chance.

The correlation column is **our calculation, not the authors'**. It is the correlation that a two-variable normal distribution needs to give the same table (best fit), or the same index where only the index is printed.

| Source | Years apart | Printed index | Correlation (ours) |
|---|--:|--:|--:|
| RSF 2016, 2001–2007 | 6 | 0.741 | 0.71 |
| RSF 2016, 2007–2013 | 6 | 0.731 | 0.72 |
| **RSF 2016, 1999–2013** | 14 | 0.794 | **0.60** |
| JF 2018, 1999–2003 to 2011–2015 (four periods) | 4 | 0.835 to 0.860 | 0.47 to 0.53 |
| JF 2018, 1972–1980 | 8 | 0.888 | 0.40 |
| **JF 2018, 1984–1999** | 15 | 0.918 | **0.34** |
| JF 2018, 1999–2015, imputed | 16 | 0.866 | 0.46 |
| JF 2018, 1999–2015, reported (note under Table 2) | 16 | 0.841 | 0.52 |
| JF 2018, 1972–2015 | 43 | 0.948 | 0.23 |

**Worked example of the index.** RSF 2016, 1999–2013: the stay shares are 0.51 + 0.28 + 0.24 + 0.29 + 0.50 = 1.82. The index is (5 − 1.82) ÷ 4 = 0.795. The paper prints 0.794.

## What a simulation can use

- **High case:** RSF 2016. It uses spending that households reported, so it has no imputation noise. It covers 14 years.
- **Low case:** JF 2018. It is the only source that covers 43 years.
- **Top-heavy case:** NY Fed 2016. The lock line at ρ = 0.330 cuts off about the top 18% of people. So the persistence of the top fifth matters most, and one correlation for all people cannot reproduce this source: the top fifth gives 0.86 after 1 year and 0.75 after 30, and the bottom fifth gives 0.78 and 0.30.
- **Any path model must be tested against the tables above** at 6, 14 and 43 years before its lifetime share is read.

## Limits

- **Money, not hours.** The papers rank people by spending. The simulation ranks them by hours of labour in what they consume. The two rankings are not the same.
- **Errors in the survey push the correlation down.** Imputation adds noise, which also pushes it down. But imputation from slow-changing facts such as schooling pushes it up. So no single row is a floor or a ceiling.
- **United States only.** One search found no such table for Germany, which is the project's usual reference.
- **The top 1% is thin in this survey.** The tables say nothing about the very highest consumption, which decides the result at ρ = 1.5.
- **A figure in the request is out of date.** The request prints 0.42% as the one-year share at ρ = 1.5. With a median of 1,380 hours the share is **0.24%**. The 0.42% belongs to a median of 1,600 hours. `PLAN-2026-11-11.md` section 7.1 checked this.
- **How it was read.** The two papers were read from the text inside the PDF files, not from page images. The index was calculated again from all five tables, and each result is within 0.002 of the printed one.

## Not used

- **The raw PSID files.** They need a free account and acceptance of terms, so only the author can get them. They would allow a direct count and a one-year or two-year correlation: [PSID](https://psidonline.isr.umich.edu/).
- Blundell, Pistaferri and Saporta-Eksten, [Consumption Inequality and Family Labor Supply](https://doi.org/10.1257/aer.20121549), *American Economic Review* 106(2), 2016. The main text was searched and prints no rank or year-to-year correlation of consumption.
- An article in the *Journal of Economic Inequality* (2024) on consumption in the PSID, 1999 to 2017: [link](https://link.springer.com/article/10.1007/s10888-023-09618-1). The site did not answer, so it was **not read**. A search summary says that it ranks the same households 10 years apart. It is the first place to look for a third figure.

## Related

- [`Data_survey-of-consumer-finances-2022.md`](Data_survey-of-consumer-finances-2022.md)
