"""Build data/*.csv from CREA's Russia Fossil Tracker downloads in archive/."""
import csv, os
from collections import defaultdict

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
A, D = os.path.join(ROOT, "archive"), os.path.join(ROOT, "data")


def load(name):
    rows = list(csv.DictReader(open(os.path.join(A, name), encoding="utf-8")))
    assert {r["pricing_scenario"] for r in rows} == {"default"}, "expected the default (actual prices) scenario only"
    return rows


fuel = load("counter-by-commodity-date.csv")
dest = load("counter-by-destination-region-date.csv")
version = sorted({r["version"] for r in fuel + dest})
assert len(version) == 1, version
daily = defaultdict(dict)
for r in fuel:
    daily[r["date"]][r["commodity_group"]] = float(r["value_eur"])
last = max(daily)
with open(os.path.join(D, "daily-by-fuel.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["date", "oil_eur", "gas_eur", "coal_eur", "total_eur"])
    for d in sorted(daily):
        v = daily[d]
        w.writerow([d] + [round(v.get(k, 0)) for k in ("oil", "gas", "coal")] + [round(sum(v.values()))])

monthly = defaultdict(lambda: defaultdict(float))
for d, v in daily.items():
    for k, x in v.items():
        monthly[d[:7]][k] += x
with open(os.path.join(D, "monthly-by-fuel.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["month", "oil_eur_bn", "gas_eur_bn", "coal_eur_bn", "total_eur_bn"])
    for m in sorted(monthly):
        if m >= last[:7]:  # complete months only; the current month is in the daily file
            continue
        v = monthly[m]
        w.writerow([f"{m}-01"] + [f"{v.get(k, 0) / 1e9:.2f}" for k in ("oil", "gas", "coal")] + [f"{sum(v.values()) / 1e9:.2f}"])

annual = defaultdict(lambda: defaultdict(float))
for r in dest:
    annual[r["date"][:4]][r["destination_region"]] += float(r["value_eur"])
regions = sorted({r["destination_region"] for r in dest})
with open(os.path.join(D, "annual-by-destination.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["year", "destination", "revenue_eur_bn", "complete_year"])
    for y in sorted(annual):
        for g in regions:
            w.writerow([y, g, f"{annual[y][g] / 1e9:.2f}", "true" if y < last[:4] else "false"])
print(len(daily), "days to", last, "; model version", version[0])
