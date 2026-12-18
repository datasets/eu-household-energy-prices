Irish households paid 39 cents per kWh of electricity in the first half of 2026, more than three times as much as Hungarians (11 cents), the cheapest in the EU. On average, EU households paid 28 cents for electricity and 11 cents for gas, 29% and 72% more than in the first half of 2021, before the energy shock. This dataset has Eurostat's household electricity and gas prices for 41 European countries and the EU and euro-area averages, every half-year since 2007, with and without taxes, in euros, national currencies and purchasing power standards.

## What stands out

- **In the EU, electricity costs three times as much in some countries as in others.** In January to June 2026 a typical household paid 39 cents per kWh in Ireland, 36 in Germany and 36 in Belgium, against 11 in Hungary, 13 in Malta and 13 in Bulgaria, where prices are regulated.
- **Adjusted for what money buys locally, the ranking changes.** In purchasing power standards Romania (47) and Poland (41) are the most expensive, and Ireland (33) falls to fourth, behind Czechia (34); the EU average is 28.
- **Prices have not gone back down since 2022.** The EU average for electricity rose from 22 cents in the first half of 2021 to 29 cents in 2024 and was 28 cents in 2026; gas went from 6.4 cents to 12 cents at its highest and was 11 cents in 2026 (in euros of each year, not adjusted for inflation).
- **Gas varies even more.** Swedish households paid 22 cents per kWh for gas in early 2026 and Dutch households 16, against 3 cents in Hungary, the cheapest in the EU (Georgia and Türkiye, also in the data, are cheaper still).
- **Taxes are more than a quarter of the electricity bill.** Of the EU's 28 cents, 8 cents are taxes and levies (net of subsidies, which Eurostat counts against taxes from 2021).

## Data

- `data/household-prices.csv`: the headline table, one row per energy, country and half-year since 2007, for a typical household (electricity 2,500 to 4,999 kWh a year; gas 20 to 199 GJ, about 5,600 to 55,000 kWh, a year). Prices per kWh in euros with all taxes, excluding VAT and excluding all taxes, and in purchasing power standards, with Eurostat's flag.
- `data/household-prices-all-bands.csv`: every consumption band (five for electricity and three for gas, plus all bands combined where Eurostat gives it), tax level and currency (euros, national currency, purchasing power standards), long format.

## Caveats

- **From 2021 prices are net of government support.** Eurostat deducts subsidies and allowances paid to households, so in countries that capped or subsidised bills in 2022-2023 the price shown is what households paid, not the market price; prices excluding taxes can be higher than with taxes.
- **These are averages for a consumption band,** weighted across suppliers and tariffs; a household's own bill depends on its contract.
- **Not adjusted for inflation.** Euros are euros of each half-year.
- **Some countries have no gas prices.** Cyprus, Malta and Finland report none for households, and Eurostat marks Poland's gas prices confidential from 2024. Eurostat's zero and confidential prices are left out.
- **Bands changed in 2007.** Eurostat's older method (standard consumers such as 3,500 kWh) runs to 2007 and is not included.

## Source and licence

Eurostat, [Electricity prices for household consumers (nrg_pc_204)](https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_204/default/table) and [Gas prices for household consumers (nrg_pc_202)](https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_202/default/table), bi-annual data from 2007, via the Eurostat API (prices per kWh), last updated by Eurostat on 19 October 2026 and retrieved 18 December 2026. The files are archived, gzipped, in `archive/`, with their URLs and the SHA-256 of each uncompressed CSV.

CC BY 4.0. Eurostat's [copyright notice](https://ec.europa.eu/eurostat/web/main/help/copyright-notice): "Except where otherwise stated, ... the re-use of Eurostat data is authorised under the Creative Commons Attribution 4.0 International licence (CC BY 4.0)." Credit: "Source: Eurostat (nrg_pc_204, nrg_pc_202)".

Changes made here: half-years written as 2026-H1, the typical-household band and four price measures picked out into one table, labels written out, Eurostat's flags spelled out, zero and confidential prices left out and the pre-2008 method left out.

## Upkeep

Living, updated monthly from the Eurostat API. Eurostat publishes January-June prices in the autumn and July-December prices in the spring; a GitHub Action (`.github/workflows/update.yml`) runs on the 5th of every month, rebuilds `data/` when Eurostat changes anything, runs the data gate and commits, and opens an issue so the figures quoted here and in the charts are updated.
