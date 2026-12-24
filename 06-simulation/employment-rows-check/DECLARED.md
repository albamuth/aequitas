# Declared before the first run (2026-12-24)

Request sr-20261222-check-the-farm-fishing-and-water-rows-of-the.
Rows: farm = the 15 crop and animal products (Paddy rice to Wool, silk-worm cocoons; manure rows apart);
fishing = "Fish and other fishing products; services incidental of fishing"; water = "Collected and purified water, distribution services of water".
Hours a person = hours / persons, summed over the six skill-sex rows.

| # | Outcome | Kind | Fails if |
|---|---|---|---|
| D1 | US farm rows: hours a person is under 600 | level | 600 or more |
| D2 | US farm persons are within 25% of 2.71 million (so the fault is in hours, not people) | level | outside 2.03 to 3.39 million |
| D3 | World fishing persons are within 50% of 61.8 million | level | outside 30.9 to 92.7 million |
| D4 | EU27 water-supply persons are under half of 407,200 | level | 203,600 or more |
| D5 | At least 10 of the 49 regions have farm hours a person outside 1,000 to 3,000 | count | fewer than 10 |
| D6 | Germany and Japan farm hours a person both lie inside 1,000 to 3,000 | level | either outside |

Not a check: the 1,000 / 3,000 band is the request's flag, not a test of the table.
