"""Write datapackage.json (metadata only; data comes from scripts/build.py)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = lambda name, type_, desc, **kw: {"name": name, "type": type_, "description": desc, **kw}
TYP = "a typical household: electricity 2,500-4,999 kWh a year, gas 20-199 GJ (about 5,600-55,000 kWh) a year"
pkg = {
    "name": "eu-household-energy-prices",
    "title": "Household Electricity and Gas Prices in Europe",
    "description": "In early 2026 Irish households paid 39 cents per kWh of electricity, more than three times as much as Hungarians (11 cents), and EU households paid 29% more for electricity and 72% more for gas than before the 2022 energy shock. Electricity and gas prices for households in 41 European countries, every half-year since 2007, with and without taxes, in euros and purchasing power, from Eurostat. Updated monthly.",
    "status": "monitored",
    "version": "2026.12.0",
    "keywords": [
        "electricity prices by country Europe", "gas prices by country Europe", "household energy prices EU",
        "price per kWh Europe", "Eurostat electricity prices", "energy crisis prices 2022", "electricity price Ireland Germany",
        "cheapest electricity in Europe", "most expensive electricity in Europe", "energy taxes Europe",
        "nrg_pc_204", "nrg_pc_202",
    ],
    "licenses": [{
        "name": "CC-BY-4.0",
        "title": "Eurostat: \"Except where otherwise stated, ... the re-use of Eurostat data is authorised under the Creative Commons Attribution 4.0 International licence (CC BY 4.0)\" (Commission Decision 2011/833/EU); credit Eurostat",
        "path": "https://ec.europa.eu/eurostat/web/main/help/copyright-notice",
    }],
    "sources": [
        {"title": "Eurostat, Electricity prices for household consumers, bi-annual data from 2007 onwards (nrg_pc_204)",
         "path": "https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_204/default/table"},
        {"title": "Eurostat, Gas prices for household consumers, bi-annual data from 2007 onwards (nrg_pc_202)",
         "path": "https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_202/default/table"},
        {"title": "Eurostat copyright notice and free re-use of data", "path": "https://ec.europa.eu/eurostat/web/main/help/copyright-notice"},
    ],
    "upkeep": {
        "mode": "living", "refresh": "monthly", "workflow": ".github/workflows/update.yml", "maxLagDays": 240,
        "gate": {"resources": {"household-prices": {"minRows": 2600, "maxKeyLoss": 0.02,
                                                    "key": ["energy", "country_code", "period"]}}},
    },
    "resources": [
        {
            "path": "data/household-prices.csv", "name": "household-prices",
            "title": "Electricity and gas prices for a typical household, by country and half-year",
            "mediatype": "text/csv", "encoding": "utf-8",
            "schema": {"fields": [
                F("energy", "string", "electricity or gas.", constraints={"enum": ["electricity", "gas"]}),
                F("country_code", "string", "Eurostat country code (EL is Greece; EU27_2020 the EU of 27; EA the euro area)."),
                F("country", "string", "Country or group name."),
                F("eu27", "boolean", "True for the 27 EU member states (not the EU and euro-area averages)."),
                F("period", "string", "Half-year: H1 is January to June, H2 July to December."),
                F("year", "integer", "Year."),
                F("half", "integer", "1 or 2.", constraints={"enum": [1, 2]}),
                F("start_date", "date", "First day of the half-year."),
                F("eur_per_kwh", "number", f"Price per kWh in euros, all taxes and levies included, for {TYP}. From 2021 net of government subsidies and allowances."),
                F("eur_per_kwh_excl_vat", "number", "Price per kWh in euros excluding VAT and other recoverable taxes."),
                F("eur_per_kwh_excl_taxes", "number", "Price per kWh in euros excluding all taxes and levies."),
                F("pps_per_kwh", "number", "Price per kWh with all taxes, in purchasing power standards (euros adjusted for price levels in each country)."),
                F("flag", "string", "Eurostat's flag on the all-taxes euro price: provisional, estimated, definition differs or break in series; blank if none."),
            ], "primaryKey": ["energy", "country_code", "period"]},
        },
        {
            "path": "data/household-prices-all-bands.csv", "name": "household-prices-all-bands",
            "title": "Household electricity and gas prices for every consumption band, tax level and currency",
            "mediatype": "text/csv", "encoding": "utf-8",
            "schema": {"fields": [
                F("energy", "string", "electricity or gas.", constraints={"enum": ["electricity", "gas"]}),
                F("country_code", "string", "Eurostat country code."),
                F("country", "string", "Country or group name."),
                F("period", "string", "Half-year (YYYY-H1 or YYYY-H2)."),
                F("band", "string", "Annual consumption band (kWh for electricity, GJ for gas), or All bands (weighted average, from 2017 for electricity and 2019-2024 for gas)."),
                F("taxes", "string", "Tax level: all taxes and levies, excluding VAT and other recoverable taxes, or excluding taxes and levies."),
                F("currency", "string", "EUR (euros), NAC (national currency) or PPS (purchasing power standards).", constraints={"enum": ["EUR", "NAC", "PPS"]}),
                F("price_per_kwh", "number", "Price per kWh in that currency."),
                F("flag", "string", "Eurostat's flag: provisional, estimated, definition differs or break in series; blank if none."),
            ], "primaryKey": ["energy", "country_code", "period", "band", "taxes", "currency"]},
        },
    ],
    "views": [
        {
            "name": "electricity-by-country",
            "title": "Irish households pay more than three times as much for electricity as Hungarians",
            "description": "Household electricity price per kWh in euros, all taxes included, January to June 2026, for a typical household using 2,500 to 4,999 kWh a year, EU countries. Ireland 39 cents, Germany 36 and Belgium 36; Hungary 11, Malta 13 and Bulgaria 13.",
            "resourceName": "household-prices",
            "specType": "plot",
            "spec": {
                "height": 560, "marginLeft": 100,
                "x": {"grid": True, "label": "Euros per kWh, all taxes, first half of 2026"},
                "y": {"label": None},
                "marks": [{"type": "barX", "x": "eur_per_kwh", "y": "country", "fill": "#111827", "sort": "eur_per_kwh",
                           "filter": [{"field": "energy", "eq": "electricity"}, {"field": "period", "eq": "2026-H1"}, {"field": "eu27", "eq": True}]}],
            },
        },
        {
            "name": "eu-average-over-time",
            "title": "EU households pay 72% more for gas and 29% more for electricity than in early 2021",
            "description": "EU average household price per kWh in euros, all taxes included, each half-year, for a typical household; not adjusted for inflation. Electricity 22 cents in the first half of 2021 and 28 cents in the first half of 2026; gas 6.4 cents and 11 cents.",
            "resourceName": "household-prices",
            "specType": "plot",
            "spec": {
                "height": 340, "marginLeft": 50, "dateFields": ["start_date"],
                "x": {"label": None},
                "y": {"grid": True, "label": "Euros per kWh, all taxes", "domain": [0, 0.32]},
                "marks": [
                    {"type": "line", "x": "start_date", "y": "eur_per_kwh", "stroke": "#111827",
                     "filter": [{"field": "energy", "eq": "electricity"}, {"field": "country_code", "eq": "EU27_2020"}]},
                    {"type": "line", "x": "start_date", "y": "eur_per_kwh", "stroke": "#9ca3af",
                     "filter": [{"field": "energy", "eq": "gas"}, {"field": "country_code", "eq": "EU27_2020"}]},
                    {"type": "text", "staticData": [{"start_date": "2008-01-01", "y": 0.172, "label": "Electricity"}],
                     "x": "start_date", "y": "y", "text": "label", "dy": -10, "textAnchor": "start"},
                    {"type": "text", "staticData": [{"start_date": "2008-01-01", "y": 0.062, "label": "Gas"}],
                     "x": "start_date", "y": "y", "text": "label", "dy": -10, "textAnchor": "start"},
                ],
            },
        },
    ],
}
(ROOT / "datapackage.json").write_text(json.dumps(pkg, indent=2, ensure_ascii=False) + "\n")
