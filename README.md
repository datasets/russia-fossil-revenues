How much money does Russia still earn from selling oil, gas and coal abroad? This dataset gives the Centre for Research on Energy and Clean Air's estimates of Russia's fossil fuel export revenue for every day since January 2022, by fuel, with monthly totals and yearly revenue by destination. It is updated weekly.

## What stands out

- **Revenue roughly halved after 2022.** CREA estimates Russia earned about €376 billion from fossil fuel exports in 2022, a year whose first two months came before the invasion and before the price spike, and €191 billion in 2025.
- **It climbed back in 2026.** By mid-December 2026 revenue had already passed €200 billion, more than in all of 2025. Monthly revenue rose from €12 billion in February 2026 to €22 billion in June, the most since January 2023, and was between €20 billion and €22 billion in both October and November.
- **The buyers changed.** The EU paid an estimated €184 billion in 2022 and €16 billion in 2025. China is now the largest buyer (over €80 billion in 2026 by mid-December), followed by India (over €45 billion).
- **Oil is most of it.** Crude oil and oil products bring in about 70% of the 2026 revenue, gas about 20% and coal about 10%.

## Stories from this data

- [Who still buys Russia's oil and gas?](https://datahub.io/blog/who-buys-russian-oil): Europe paid Russia €184 billion for fuel in 2022, the year Russia invaded Ukraine, then mostly stopped. Nobody made up the difference. So why did Russia's income go up again in 2026?

## Data

- `data/monthly-by-fuel.csv`: estimated revenue each complete month from oil, gas and coal, in billion euros.
- `data/annual-by-destination.csv`: estimated revenue each year by destination (China, EU, India, South Korea, Türkiye, United Kingdom, United States and others), in billion euros.
- `data/daily-by-fuel.csv`: the daily estimates behind the monthly figures, in euros.

The current year is incomplete, and the latest days and weeks are provisional.

## Method and caveats

These are CREA's estimates, not official figures: since April 2022 Russia has not published detailed export statistics by product and country. CREA tracks shipments by tanker and bulk carrier, pipeline flows and LNG cargoes, and values them at estimated market prices for each grade and route, including the discount on Russian crude. Recent weeks are partly extrapolated, since some sources (Eurostat, customs and pipeline data) arrive late, and will be revised. CREA also revises past estimates as methods improve: this copy uses its model version v2 and its default "USD60/bbl (actual)" scenario, which values oil carried by price-cap-country tankers at the $60 cap (the lower EU and UK caps are not yet modelled). After a change to its Urals crude pricing in May 2026, the figures run 5-10% below those in CREA's earlier reports (€184 billion against €193 billion for the year to February 2026). LPG and oil shipped through the CPC terminal (counted as Kazakh) are not included. Revenue by destination is where the fuel goes, which for re-exports may not be where it is finally used. Revenue is export earnings, not the taxes the Russian state collects from them.

## Source and licence

Centre for Research on Energy and Clean Air (CREA), [Russia Fossil Tracker](https://www.russiafossiltracker.com/) API ([methodology](https://www.russiafossiltracker.com/methodology)), retrieved 19 December 2026 and archived in `archive/`. CREA says its data tools "are all free for you to use and share" ([data products](https://energyandcleanair.org/data-products/)); there is no formal licence. Credit: Centre for Research on Energy and Clean Air (CREA), Russia Fossil Tracker.

## Upkeep

Living, updated weekly. A GitHub Action (`.github/workflows/update.yml`) re-downloads the estimates every Monday (`scripts/fetch.sh`), rebuilds the CSVs (`scripts/build.py`) and commits them when they change, after a data check. Because CREA revises its model, past values can change between updates.
