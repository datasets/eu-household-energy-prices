"""Download Eurostat's household electricity (nrg_pc_204) and gas (nrg_pc_202) prices, per kWh, from 2007.

Saves archive/nrg_pc_204.csv.gz and archive/nrg_pc_202.csv.gz (SDMX-CSV as served, gzipped) and
archive/sources.json (url, sha256 of the uncompressed CSV, Eurostat's LAST UPDATE). Rewrites nothing when
the data is unchanged. Fails loudly on an HTTP error or an unexpected header.

    python3 scripts/fetch.py
"""
import datetime, gzip, hashlib, json, pathlib, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
API = "https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/"
QUERIES = {
    "nrg_pc_204": "nrg_pc_204/S.E7000..KWH...?format=SDMX-CSV&compressed=false&startPeriod=2007-S1",
    "nrg_pc_202": "nrg_pc_202/S.G3000..KWH...?format=SDMX-CSV&compressed=false&startPeriod=2007-S1",
}
HEADER = "DATAFLOW,LAST UPDATE,freq,siec,nrg_cons,unit,tax,currency,geo,TIME_PERIOD,OBS_VALUE,OBS_FLAG,CONF_STATUS"


def main():
    src_file = ROOT / "archive" / "sources.json"
    sources = json.loads(src_file.read_text()) if src_file.exists() else {}
    for code, q in QUERIES.items():
        req = urllib.request.Request(API + q, headers={"User-Agent": "datahub.io data bot"})
        with urllib.request.urlopen(req, timeout=180) as r:
            body = r.read()
        text = body.decode("utf-8")
        if not text.startswith(HEADER) or text.count("\n") < 20000:
            raise SystemExit(f"{code}: unexpected response")
        sha = hashlib.sha256(body).hexdigest()
        if sources.get(code, {}).get("sha256") == sha:
            print(code, "unchanged")
            continue
        (ROOT / "archive" / f"{code}.csv.gz").write_bytes(gzip.compress(body, mtime=0))
        last = max(datetime.datetime.strptime(line.split(",")[1], "%d/%m/%y %H:%M:%S")
                   for line in text.splitlines()[1:] if line).isoformat()
        sources[code] = {"url": API + q, "sha256": sha, "eurostat_last_update": last}
        print(code, "fetched")
    src_file.write_text(json.dumps(sources, indent=2) + "\n")


if __name__ == "__main__":
    main()
