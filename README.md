How much money does Russia still earn from selling oil, gas and coal abroad? This dataset gives the Centre for Research on Energy and Clean Air's estimates of Russia's fossil fuel export revenue for every day since January 2022, by fuel, with monthly totals and yearly revenue by destination. It is updated weekly.

## What stands out

- **Revenue roughly halved after 2022.** CREA estimates Russia earned about €376 billion from fossil fuel exports in 2022 and €191 billion in 2025.
- **It climbed back in 2026.** By mid-December 2026 revenue had reached €210 billion, already more than in all of 2025. Monthly revenue rose from €12 billion in February 2026 to €22 billion in June, the most since January 2023, and was €21 billion in November.
- **The buyers changed.** The EU paid an estimated €184 billion in 2022 and €16 billion in 2025. China is now the largest buyer (€81 billion in 2026 to mid-December), followed by India (€46 billion).
- **Oil is most of it.** Crude oil and oil products brought in €146 billion of the €210 billion in 2026; gas €45 billion and coal €19 billion.

## Data

- `data/monthly-by-fuel.csv`: estimated revenue each month from oil, gas and coal, in billion euros.
- `data/annual-by-destination.csv`: estimated revenue each year by destination (China, EU, India, South Korea, Türkiye, United Kingdom, United States and others), in billion euros.
- `data/daily-by-fuel.csv`: the daily estimates behind the monthly figures, in euros.

The current month and year are incomplete.

## Method and caveats

These are CREA's estimates, not official figures: Russia stopped publishing detailed export statistics after 2022. CREA tracks shipments by tanker and bulk carrier, pipeline flows and LNG cargoes, and values them at estimated market prices for each grade and route, including the discount on Russian crude. They are revised as data and methods improve (this copy uses CREA's model version v2 and its default, actual-price scenario), so figures differ slightly from those in CREA's past reports. Revenue by destination is where the fuel goes, which for re-exports may not be where it is finally used. Revenue is export earnings, not the taxes the Russian state collects from them.

## Source and licence

Centre for Research on Energy and Clean Air (CREA), [Russia Fossil Tracker](https://www.russiafossiltracker.com/) API ([methodology](https://www.russiafossiltracker.com/methodology)), retrieved 19 December 2026 and archived in `archive/`. CREA says its data tools "are all free for you to use and share" ([data products](https://energyandcleanair.org/data-products/)); there is no formal licence. Credit: Centre for Research on Energy and Clean Air (CREA), Russia Fossil Tracker.

## Upkeep

Living, updated weekly. A GitHub Action (`.github/workflows/update.yml`) re-downloads the estimates every Monday (`scripts/fetch.sh`), rebuilds the CSVs (`scripts/build.py`) and commits them when they change, after a data check. Because CREA revises its model, past values can change between updates.
