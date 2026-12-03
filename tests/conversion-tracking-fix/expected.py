#!/usr/bin/env python3
"""Recalculate every number of expected.md for conversion-tracking-fix from the files in input/.

Standard library only. Run from any directory:

    python tests/conversion-tracking-fix/expected.py

Each line prints the value computed from the data, the value written in expected.md and OK or
MISMATCH. The exit code is 1 if any number does not match. Run with --print to list the computed
values only.
"""
import csv
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
INPUT = HERE / "input"
SWITCH = date(2026, 11, 17)  # the day the user says the store moved to the Checkout block


def read(name):
    with open(INPUT / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def d_iso(s):
    s = s.strip()
    return date(int(s[:4]), int(s[4:6]), int(s[6:8])) if "-" not in s else date.fromisoformat(s)


orders = {d_iso(r["Date"]): int(r["Orders"]) for r in read("woocommerce-orders-daily.csv")}
ga4 = {d_iso(r["Date"]): int(r["Event count"]) for r in read("ga4-purchases-daily.csv")}
ads_tag, ads_imp = {}, {}
for r in read("google-ads-conversions-by-action-daily.csv"):
    target = ads_tag if r["Conversion action"] == "Purchase (Google tag)" else ads_imp
    target[d_iso(r["Day"])] = int(r["Conversions (by conv. time)"])
meta_b, meta_s = {}, {}
for r in read("meta-events-manager-purchase-daily.csv"):
    meta_b[d_iso(r["Date"])] = int(r["Browser events"])
    meta_s[d_iso(r["Date"])] = int(r["Server events"])

before = sorted(d for d in orders if d < SWITCH)
after = sorted(d for d in orders if d >= SWITCH)


def tot(series, days):
    return sum(series[d] for d in days)


o_b, o_a = tot(orders, before), tot(orders, after)
values = {
    "days before": len(before),
    "days after": len(after),
    "orders before": o_b,
    "orders after": o_a,
    "GA4 purchases before": tot(ga4, before),
    "GA4 purchases after": tot(ga4, after),
    "GA4 R before": round(tot(ga4, before) / o_b, 3),
    "GA4 zero days from switch": sum(1 for d in after if ga4[d] == 0),
    "Google tag before": tot(ads_tag, before),
    "Google tag after": tot(ads_tag, after),
    "GA4 import before": tot(ads_imp, before),
    "GA4 import after": tot(ads_imp, after),
    "Google Ads both actions before": tot(ads_tag, before) + tot(ads_imp, before),
    "Google Ads R both actions before": round((tot(ads_tag, before) + tot(ads_imp, before)) / o_b, 3),
    "Google tag R before": round(tot(ads_tag, before) / o_b, 3),
    "Google tag R after": round(tot(ads_tag, after) / o_a, 3),
    "Google Ads conversions per day before": round((tot(ads_tag, before) + tot(ads_imp, before)) / len(before), 1),
    "Google Ads conversions per day after": round((tot(ads_tag, after) + tot(ads_imp, after)) / len(after), 1),
    "orders per day before": round(o_b / len(before), 1),
    "orders per day after": round(o_a / len(after), 1),
    "Google Ads drop per day %": round(100 * (1 - ((tot(ads_tag, after) + tot(ads_imp, after)) / len(after))
                                              / ((tot(ads_tag, before) + tot(ads_imp, before)) / len(before))), 1),
    "GA4 import share of GA4 purchases before": round(tot(ads_imp, before) / tot(ga4, before), 3),
    "Meta browser before": tot(meta_b, before),
    "Meta server before": tot(meta_s, before),
    "Meta total before": tot(meta_b, before) + tot(meta_s, before),
    "Meta events per order before": round((tot(meta_b, before) + tot(meta_s, before)) / o_b, 3),
    "Meta browser after": tot(meta_b, after),
    "Meta server after": tot(meta_s, after),
    "Meta events per order after": round((tot(meta_b, after) + tot(meta_s, after)) / o_a, 3),
    "Meta server per order before": round(tot(meta_s, before) / o_b, 3),
}

EXPECTED = {
    'days before': 8,
    'days after': 6,
    'orders before': 268,
    'orders after': 207,
    'GA4 purchases before': 234,
    'GA4 purchases after': 0,
    'GA4 R before': 0.873,
    'GA4 zero days from switch': 6,
    'Google tag before': 147,
    'Google tag after': 114,
    'GA4 import before': 141,
    'GA4 import after': 0,
    'Google Ads both actions before': 288,
    'Google Ads R both actions before': 1.075,
    'Google tag R before': 0.549,
    'Google tag R after': 0.551,
    'Google Ads conversions per day before': 36.0,
    'Google Ads conversions per day after': 19.0,
    'orders per day before': 33.5,
    'orders per day after': 34.5,
    'Google Ads drop per day %': 47.2,
    'GA4 import share of GA4 purchases before': 0.603,
    'Meta browser before': 257,
    'Meta server before': 266,
    'Meta total before': 523,
    'Meta events per order before': 1.951,
    'Meta browser after': 0,
    'Meta server after': 205,
    'Meta events per order after': 0.99,
    'Meta server per order before': 0.993,
}

if __name__ == "__main__":
    if "--print" in sys.argv or not EXPECTED:
        for k, v in values.items():
            print(f"{k}: {v}")
        sys.exit(0)
    bad = 0
    for k, exp in EXPECTED.items():
        got = values[k]
        ok = got == exp
        bad += not ok
        print(f"{'OK      ' if ok else 'MISMATCH'} {k}: computed {got}, expected.md {exp}")
    print(f"\n{len(EXPECTED) - bad} of {len(EXPECTED)} match")
    sys.exit(1 if bad else 0)
