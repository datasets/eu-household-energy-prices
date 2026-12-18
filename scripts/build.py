"""Build data/*.csv from the Eurostat files in archive/.

- household-prices.csv: the typical household (electricity 2,500-4,999 kWh a year; gas 20-199 GJ a year),
  one row per energy, country and half-year, in euros and purchasing power standards per kWh.
- household-prices-all-bands.csv: every consumption band, tax level and currency, long format.

Bands from the old method (to 2007) are left out. A price of 0 is Eurostat's placeholder for no supply (for example gas in Albania) and becomes blank.
Python 3.9+, standard library only:

    python3 scripts/build.py
"""
import csv, gzip, io, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
COUNTRIES = {
    "EU27_2020": "European Union (27)", "EA": "Euro area", "AL": "Albania", "AT": "Austria", "BA": "Bosnia and Herzegovina",
    "BE": "Belgium", "BG": "Bulgaria", "CY": "Cyprus", "CZ": "Czechia", "DE": "Germany", "DK": "Denmark", "EE": "Estonia",
    "EL": "Greece", "ES": "Spain", "FI": "Finland", "FR": "France", "GE": "Georgia", "HR": "Croatia", "HU": "Hungary",
    "IE": "Ireland", "IS": "Iceland", "IT": "Italy", "LI": "Liechtenstein", "LT": "Lithuania", "LU": "Luxembourg",
    "LV": "Latvia", "MD": "Moldova", "ME": "Montenegro", "MK": "North Macedonia", "MT": "Malta", "NL": "Netherlands",
    "NO": "Norway", "PL": "Poland", "PT": "Portugal", "RO": "Romania", "RS": "Serbia", "SE": "Sweden", "SI": "Slovenia",
    "SK": "Slovakia", "TR": "Türkiye", "UA": "Ukraine", "UK": "United Kingdom", "XK": "Kosovo",
}
EU27 = {"AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "EL", "ES", "FI", "FR", "HR", "HU", "IE", "IT", "LT", "LU",
        "LV", "MT", "NL", "PL", "PT", "RO", "SE", "SI", "SK"}
FILES = {"electricity": ("nrg_pc_204", "KWH2500-4999"), "gas": ("nrg_pc_202", "GJ20-199")}
BANDS = {
    "KWH_LT1000": "Under 1,000 kWh", "KWH1000-2499": "1,000-2,499 kWh", "KWH2500-4999": "2,500-4,999 kWh",
    "KWH5000-14999": "5,000-14,999 kWh", "KWH_GE15000": "15,000 kWh or more", "TOT_KWH": "All bands",
    "GJ_LT20": "Under 20 GJ", "GJ20-199": "20-199 GJ", "GJ_GE200": "200 GJ or more", "TOT_GJ": "All bands",
}
TAX = {"I_TAX": "All taxes and levies", "X_VAT": "Excluding VAT and other recoverable taxes", "X_TAX": "Excluding taxes and levies"}
FLAGS = {"": "", "p": "provisional", "e": "estimated", "d": "definition differs", "b": "break in series"}


def read(code):
    text = gzip.decompress((ROOT / "archive" / f"{code}.csv.gz").read_bytes()).decode("utf-8")
    return list(csv.DictReader(io.StringIO(text)))


def period(tp):
    y, s = tp.split("-S")
    assert s in ("1", "2"), tp
    return f"{y}-H{s}"


def value(r):
    v = r["OBS_VALUE"].strip()
    if v == "" or float(v) == 0:
        return ""
    return f"{float(v):.4f}"


def main():
    allrows, head = [], {}
    for energy, (code, typical) in FILES.items():
        for r in read(code):
            assert r["unit"] == "KWH" and r["geo"] in COUNTRIES, r
            v = value(r)
            if v == "" or r["nrg_cons"] not in BANDS:  # old pre-2008 standard consumers (KWH3500 and so on) overlap in 2007
                continue
            row = {
                "energy": energy, "country_code": r["geo"], "country": COUNTRIES[r["geo"]], "period": period(r["TIME_PERIOD"]),
                "band": BANDS[r["nrg_cons"]], "taxes": TAX[r["tax"]], "currency": r["currency"], "price_per_kwh": v,
                "flag": FLAGS[r["OBS_FLAG"]],
            }
            allrows.append(row)
            if r["nrg_cons"] == typical and r["currency"] in ("EUR", "PPS"):
                k = (energy, r["geo"], row["period"])
                h = head.setdefault(k, {"energy": energy, "country_code": r["geo"], "country": COUNTRIES[r["geo"]],
                                        "eu27": "true" if r["geo"] in EU27 else "false", "period": row["period"],
                                        "year": int(row["period"][:4]), "half": int(row["period"][-1]),
                                        "start_date": f'{row["period"][:4]}-{"01" if row["period"][-1] == "1" else "07"}-01',
                                        "eur_per_kwh": "", "eur_per_kwh_excl_vat": "", "eur_per_kwh_excl_taxes": "",
                                        "pps_per_kwh": "", "flag": ""})
                col = {("EUR", "I_TAX"): "eur_per_kwh", ("EUR", "X_VAT"): "eur_per_kwh_excl_vat",
                       ("EUR", "X_TAX"): "eur_per_kwh_excl_taxes", ("PPS", "I_TAX"): "pps_per_kwh"}.get((r["currency"], r["tax"]))
                if col:
                    h[col] = v
                    if col == "eur_per_kwh":
                        h["flag"] = row["flag"]
    order = lambda r: (r["energy"], r["country_code"] not in ("EU27_2020", "EA"), r["country"], r["period"])
    heads = sorted((h for h in head.values() if h["eur_per_kwh"] or h["pps_per_kwh"]), key=order)
    allrows.sort(key=lambda r: order(r) + (list(BANDS.values()).index(r["band"]), r["taxes"], r["currency"]))
    (ROOT / "data").mkdir(exist_ok=True)
    for name, rows in (("household-prices.csv", heads), ("household-prices-all-bands.csv", allrows)):
        with open(ROOT / "data" / name, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
        print(name, len(rows))


if __name__ == "__main__":
    main()
