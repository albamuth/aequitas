# Declared before running — Q6 wider (written 2026-12-22, before the first run)

Request: sr-20261111-extend-q6-payers-py-to-every-exiobase-nation. Code: `q6_wider.py`.

## The data-gap rule (declared first, applied to every nation)

A nation is marked **data gap** if the hours worked in its own shops and wholesale (EXIOBASE products 152–155), per resident per year, are **below 0.25 × the median of the same figure over the 23 nations already run** (reading C of `essentials-basket/logistics_chain.py --census`). The median is fixed on the 23 nations, so adding nations does not move it. This is the rule that marks Spain (3 h) and Poland. A second column, shop hours as a share of all home work, is printed for a second look. It does not mark anything.

**Known weakness, stated before the run:** the rule is per resident. A poor nation can sit below the line for a true reason (fewer shop hours, or more of the work in farms). The run shows how many nations the rule flags. If it flags more than 15 of the 49, the rule is measuring poverty and not missing data, and the report says the rule is unfit for the poor nations.

## Labour rows summed

The six rows `Employment hours:` (low, medium, high skill × male, female), in million hours. Same as `q6_payers.py`. EXIOBASE documentation on informal work could not be read on this machine (no network). What the project already holds: `median-lifestyle/TRACK3.md` says EXIOBASE counts informal and self-employed labour. Not verified for the non-OECD nations.

## Outcomes

| # | Kind | Statement | If it fails |
|---|---|---|---|
| D1 | **Level** | All 23 old nations reproduce `q6_payers_result.json` within 0.5 h on all five readings (HH, NPISH, GOV_IND, GOV_COLL, AIC_HOURS) | Stop. Nothing new is reported as comparable |
| D2 | **Level** | India's AIC hours is between **250 and 800 h** a person a year | The poor-nation figures are not what a plain labour-share guess gives. Report that and look for the cause |
| D3 | **Level** | The largest ÷ smallest AIC hours over the 8 named nations (IN, CN, BR, MX, ID, ZA, TR, RU) is **between 1.5 and 4** | Over 4: the spread is wider than the rich-nation 1.4. Under 1.5: poor nations are not far below |
| D4 | **Level** | Across all 44 nations the largest ÷ smallest AIC hours is **between 2 and 6** | Same as D3 |
| D5 | Level | The rule flags **0 to 15** of the 49 regions | More than 15: rule unfit (above) |
| D6 | Level | Ireland is **an artefact** if its hours per 1,000 EUR is above **1.5 × the median of the 23 nations**. Otherwise its 2,031 h comes from high spending, not from labour data | Either answer is reported |
| D7 | Change | Rule flags exactly {ES, PL} among the 23 old nations | The rule is not the one that marked them |

A check whose result the checker sets is not a check: D2 to D6 use bounds written above, before the numbers are seen. D1 and D7 can fail.
