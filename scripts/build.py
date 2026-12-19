"""Build NOAA's relative sea level trends for US tide gauges from the CO-OPS sea level trends service:
https://api.tidesandcurrents.noaa.gov/dpapi/prod/webapi/product/sealvltrends.json?affil=US&units=metric
The service sometimes returns a single station, so the build retries until the list is complete. Trends are kept in
millimetres per year (inches per decade, if the service returns those, are converted x 2.54). Writes data/sea-level-trends.csv.
Standard library only. Run: python3 scripts/build.py
"""
import csv
import json
import time
import urllib.request
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = "https://api.tidesandcurrents.noaa.gov/dpapi/prod/webapi/product/sealvltrends.json?affil=US&units=metric"


def fetch():
    for attempt in range(12):
        d = json.loads(urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=120).read())
        stations = d["SeaLvlTrends"]
        if len(stations) > 100 and len(stations) == d["count"]:
            return stations
        time.sleep(5 + 5 * attempt)
    raise SystemExit(f"incomplete station list after retries ({len(stations)} stations)")


def month(s):
    return datetime.strptime(s, "%m/%d/%Y").strftime("%Y-%m") if s else ""


def mm(v, factor):
    return "" if v is None else f"{v * factor:.2f}"


def main():
    rows = []
    for s in fetch():
        factor = {"mm/yr": 1.0, "inches/decade": 2.54}[s["trendUnits"]]
        events = "; ".join(f"{e['eventType']} {month(e['startDate'])}" for e in s["events"])
        rows.append([s["stationId"], s["stationName"], f"{s['latitude']:.5f}", f"{s['longitude']:.5f}",
                     month(s["startDate"]), month(s["endDate"]), mm(s["trend"], factor), mm(s["trendError"], factor),
                     mm(s["trend0"], factor), month(s["startDate0"]), month(s["endDate0"]), events])
    rows.sort(key=lambda r: r[0])
    assert len({r[0] for r in rows}) == len(rows)
    with open(ROOT / "data" / "sea-level-trends.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["station_id", "station", "latitude", "longitude", "first_month", "last_month", "trend_mm_per_year",
                    "trend_ci95_mm_per_year", "earlier_trend_mm_per_year", "earlier_first_month", "earlier_last_month", "events"])
        w.writerows(rows)
    print(f"{len(rows)} stations")


if __name__ == "__main__":
    main()
