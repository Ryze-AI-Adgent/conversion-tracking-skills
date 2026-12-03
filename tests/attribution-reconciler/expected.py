#!/usr/bin/env python3
"""Recalculate every number of expected.md for attribution-reconciler from the files in input/.

Standard library only. Run from any directory:

    python tests/attribution-reconciler/expected.py

Each line prints the value computed from the data, the value written in expected.md and OK or
MISMATCH. The exit code is 1 if any number does not match. Run with --print to list the computed
values only.
"""
import csv
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
INPUT = HERE / "input"
FX_EUR_PER_USD = 0.92  # stated by the user in prompt.md


def read(name):
    with open(INPUT / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def r2(x):
    return round(x + 1e-9, 2)


shop = read("shopify-orders.csv")
ga4 = read("ga4-transactions.csv")
gads = read("google-ads-purchases-by-campaign-daily.csv")
meta = read("meta-purchases-by-campaign-daily.csv")

# Step 1. Truth set: paid, not cancelled, not tagged test. Order name "#1203" and GA4 "1203" are the same order.
real = {}
excluded = []
for o in shop:
    oid = o["Name"].lstrip("#").strip()
    if o["Financial Status"] == "paid" and not o["Cancelled at"] and "test" not in o["Tags"]:
        real[oid] = (o["Created at"][:10], float(o["Total"]))
    else:
        excluded.append(oid)
real_rev = sum(v for _, v in real.values())
real_by_day = Counter(d for d, _ in real.values())

# Step 3a. GA4 transactions against the truth set.
ga4_ids = Counter(t["Transaction ID"].strip() for t in ga4)
dup_ids = sorted(i for i, n in ga4_ids.items() if n > 1)
dup_extra_rows = sum(n - 1 for n in ga4_ids.values())
dup_extra_rev = sum(float(t["Purchase revenue"]) for i in dup_ids for t in ga4 if t["Transaction ID"] == i) - sum(
    float(next(t for t in ga4 if t["Transaction ID"] == i)["Purchase revenue"]) for i in dup_ids)
not_in_shop = sorted(i for i in ga4_ids if i not in real)
matched = sorted(i for i in ga4_ids if i in real)
shop_only = sorted(i for i in real if i not in ga4_ids)
shop_only_rev = sum(real[i][1] for i in shop_only)

first_row = {}
for t in ga4:
    first_row.setdefault(t["Transaction ID"].strip(), t)


def channel(src):
    s = src.split(" / ")[0].strip().lower()
    m = src.split(" / ")[-1].strip().lower()
    if s == "google" and m == "cpc":
        return "Google Ads"
    if s in ("facebook", "instagram", "fb", "ig", "meta") and m in ("paid", "cpc", "paid_social"):
        return "Meta"
    return "Other"


ga4_ch = Counter()
ga4_ch_rev = defaultdict(float)
ga4_ch_day = defaultdict(Counter)
src_counts = Counter()
for i in matched:
    t = first_row[i]
    ch = channel(t["Session source / medium"])
    ga4_ch[ch] += 1
    ga4_ch_rev[ch] += real[i][1]
    ga4_ch_day[ch][real[i][0]] += 1
    src_counts[t["Session source / medium"]] += 1

# Step 2. Platform claims, one currency (EUR).
g_day, g_val, g_cost = Counter(), 0.0, 0.0
for r in gads:
    g_day[r["Day"]] += int(r["Conversions (by conv. time)"])
    g_val += float(r["Conv. value (by conv. time)"])
    g_cost += float(r["Cost"])
m_day, m_val_usd, m_spend_usd = Counter(), 0.0, 0.0
for r in meta:
    m_day[r["Day"]] += int(r["Purchases"])
    m_val_usd += float(r["Purchases conversion value"])
    m_spend_usd += float(r["Amount spent (USD)"])
g_claims, m_claims = sum(g_day.values()), sum(m_day.values())
m_val_eur, m_spend_eur = m_val_usd * FX_EUR_PER_USD, m_spend_usd * FX_EUR_PER_USD

# Step 3b. Day-level labels.
days = sorted(real_by_day)
overlap_lb = sum(max(0, g_day[d] + m_day[d] - real_by_day[d]) for d in days)
g_backed = sum(min(g_day[d], ga4_ch_day["Google Ads"][d]) for d in days)
m_backed = sum(min(m_day[d], ga4_ch_day["Meta"][d]) for d in days)

# Step 5. Credit views of the same 64 orders.
n_real = len(real)
scale = n_real / (g_claims + m_claims)
g_scaled, m_scaled = g_claims * scale, m_claims * scale

values = {
    "shop rows": len(shop),
    "excluded orders": ",".join(excluded),
    "real orders": n_real,
    "real revenue EUR": r2(real_rev),
    "GA4 rows": len(ga4),
    "GA4 distinct transaction IDs": len(ga4_ids),
    "GA4 duplicate IDs": ",".join(dup_ids),
    "GA4 duplicate extra rows": dup_extra_rows,
    "GA4 duplicate extra revenue": r2(dup_extra_rev),
    "GA4 IDs not in truth set": ",".join(not_in_shop),
    "matched real orders": len(matched),
    "GA4 match rate": round(len(matched) / n_real, 3),
    "orders GA4 missed": len(shop_only),
    "orders GA4 missed revenue": r2(shop_only_rev),
    "GA4 Google Ads orders": ga4_ch["Google Ads"],
    "GA4 Google Ads revenue": r2(ga4_ch_rev["Google Ads"]),
    "GA4 Meta orders": ga4_ch["Meta"],
    "GA4 Meta revenue": r2(ga4_ch_rev["Meta"]),
    "GA4 other orders": ga4_ch["Other"],
    "GA4 other revenue": r2(ga4_ch_rev["Other"]),
    "GA4 direct": src_counts["(direct) / (none)"],
    "GA4 organic": src_counts["google / organic"],
    "GA4 email": src_counts["newsletter / email"],
    "GA4 paypal referral": src_counts["paypal.com / referral"],
    "Google Ads claims": g_claims,
    "Google Ads value EUR": r2(g_val),
    "Google Ads cost EUR": r2(g_cost),
    "Meta claims": m_claims,
    "Meta value USD": r2(m_val_usd),
    "Meta value EUR": r2(m_val_eur),
    "Meta spend USD": r2(m_spend_usd),
    "Meta spend EUR": r2(m_spend_eur),
    "claims total": g_claims + m_claims,
    "claimed value EUR (both platforms)": r2(g_val + m_val_eur),
    "claimed value / real revenue": round((g_val + m_val_eur) / real_rev, 3),
    "claims-to-orders ratio (claims / real orders)": round((g_claims + m_claims) / n_real, 3),
    "daily excess (provisional if date basis differs)": overlap_lb,
    "Google Ads claims backed by GA4 google/cpc (day-level)": g_backed,
    "Google Ads claims beyond GA4": g_claims - g_backed,
    "Meta claims backed by GA4 Meta (day-level)": m_backed,
    "Meta claims beyond GA4": m_claims - m_backed,
    "scaled Google Ads": round(g_scaled, 1),
    "scaled Meta": round(m_scaled, 1),
    "ROAS Google Ads, platform": round(g_val / g_cost, 2),
    "ROAS Meta, platform": round(m_val_eur / m_spend_eur, 2),
    "ROAS Google Ads, GA4 session credit": round(ga4_ch_rev["Google Ads"] / g_cost, 2),
    "ROAS Meta, GA4 session credit": round(ga4_ch_rev["Meta"] / m_spend_eur, 2),
    "cost per order Google Ads, platform": r2(g_cost / g_claims),
    "cost per order Meta, platform": r2(m_spend_eur / m_claims),
    "cost per order Google Ads, GA4 session credit": r2(g_cost / ga4_ch["Google Ads"]),
    "cost per order Meta, GA4 session credit": r2(m_spend_eur / ga4_ch["Meta"]),
    "blended cost per real order (both platforms)": r2((g_cost + m_spend_eur) / n_real),
    "blended ROAS on real revenue": round(real_rev / (g_cost + m_spend_eur), 2),
}
daily = [(d, real_by_day[d], g_day[d], m_day[d], ga4_ch_day["Google Ads"][d], ga4_ch_day["Meta"][d],
          max(0, g_day[d] + m_day[d] - real_by_day[d])) for d in days]

# Campaign view for the whole period (claims and GA4 session credit per campaign; Meta spend in EUR).
camp = defaultdict(lambda: [0, 0, 0.0])
for r in gads:
    camp[r["Campaign"]][0] += int(r["Conversions (by conv. time)"])
    camp[r["Campaign"]][2] += float(r["Cost"])
for r in meta:
    camp[r["Campaign name"]][0] += int(r["Purchases"])
    camp[r["Campaign name"]][2] += float(r["Amount spent (USD)"]) * FX_EUR_PER_USD
for i in matched:
    t = first_row[i]
    if channel(t["Session source / medium"]) != "Other":
        camp[t["Session campaign"]][1] += 1
for c, (cl, g, cost) in sorted(camp.items()):
    values[f"campaign {c}: claims"] = cl
    values[f"campaign {c}: GA4 orders"] = g
    values[f"campaign {c}: cost EUR"] = r2(cost)

for c, (cl, g, cost) in sorted(camp.items()):
    values[f"campaign {c}: cost per order, claims"] = r2(cost / cl)
    values[f"campaign {c}: cost per order, GA4"] = r2(cost / g)
values["spend EUR (both platforms)"] = r2(g_cost + m_spend_eur)
values["cost per order Google Ads, scaled"] = r2(g_cost / g_scaled)
values["cost per order Meta, scaled"] = r2(m_spend_eur / m_scaled)
values["GA4 paid revenue (Google Ads + Meta)"] = r2(ga4_ch_rev["Google Ads"] + ga4_ch_rev["Meta"])
for d, rl, g, m, gg, gm, ex in daily:
    values[f"day {d}"] = f"{rl} {g} {m} {gg} {gm} {ex}"

EXPECTED = {
    'shop rows': 66,
    'excluded orders': '1214,1239',
    'real orders': 64,
    'real revenue EUR': 5125.61,
    'GA4 rows': 59,
    'GA4 distinct transaction IDs': 58,
    'GA4 duplicate IDs': '1230',
    'GA4 duplicate extra rows': 1,
    'GA4 duplicate extra revenue': 54.34,
    'GA4 IDs not in truth set': '1214',
    'matched real orders': 57,
    'GA4 match rate': 0.891,
    'orders GA4 missed': 7,
    'orders GA4 missed revenue': 470.68,
    'GA4 Google Ads orders': 22,
    'GA4 Google Ads revenue': 1956.78,
    'GA4 Meta orders': 16,
    'GA4 Meta revenue': 1222.6,
    'GA4 other orders': 19,
    'GA4 other revenue': 1475.55,
    'GA4 direct': 9,
    'GA4 organic': 6,
    'GA4 email': 2,
    'GA4 paypal referral': 2,
    'Google Ads claims': 34,
    'Google Ads value EUR': 2560.81,
    'Google Ads cost EUR': 1850.0,
    'Meta claims': 41,
    'Meta value USD': 4105.18,
    'Meta value EUR': 3776.77,
    'Meta spend USD': 2100.0,
    'Meta spend EUR': 1932.0,
    'claims total': 75,
    'claimed value EUR (both platforms)': 6337.58,
    'claimed value / real revenue': 1.236,
    'claims-to-orders ratio (claims / real orders)': 1.172,
    'daily excess (provisional if date basis differs)': 11,
    'Google Ads claims backed by GA4 google/cpc (day-level)': 22,
    'Google Ads claims beyond GA4': 12,
    'Meta claims backed by GA4 Meta (day-level)': 16,
    'Meta claims beyond GA4': 25,
    'scaled Google Ads': 29.0,
    'scaled Meta': 35.0,
    'ROAS Google Ads, platform': 1.38,
    'ROAS Meta, platform': 1.95,
    'ROAS Google Ads, GA4 session credit': 1.06,
    'ROAS Meta, GA4 session credit': 0.63,
    'cost per order Google Ads, platform': 54.41,
    'cost per order Meta, platform': 47.12,
    'cost per order Google Ads, GA4 session credit': 84.09,
    'cost per order Meta, GA4 session credit': 120.75,
    'blended cost per real order (both platforms)': 59.09,
    'blended ROAS on real revenue': 1.36,
    'campaign PMax - All products: claims': 14,
    'campaign PMax - All products: GA4 orders': 6,
    'campaign PMax - All products: cost EUR': 740.0,
    'campaign Prospecting - Broad: claims': 22,
    'campaign Prospecting - Broad: GA4 orders': 6,
    'campaign Prospecting - Broad: cost EUR': 1352.4,
    'campaign Retargeting - 30d: claims': 19,
    'campaign Retargeting - 30d: GA4 orders': 10,
    'campaign Retargeting - 30d: cost EUR': 579.6,
    'campaign Search - Brand: claims': 12,
    'campaign Search - Brand: GA4 orders': 9,
    'campaign Search - Brand: cost EUR': 407.0,
    'campaign Search - Generic: claims': 8,
    'campaign Search - Generic: GA4 orders': 7,
    'campaign Search - Generic: cost EUR': 703.0,
    'campaign PMax - All products: cost per order, claims': 52.86,
    'campaign PMax - All products: cost per order, GA4': 123.33,
    'campaign Prospecting - Broad: cost per order, claims': 61.47,
    'campaign Prospecting - Broad: cost per order, GA4': 225.4,
    'campaign Retargeting - 30d: cost per order, claims': 30.51,
    'campaign Retargeting - 30d: cost per order, GA4': 57.96,
    'campaign Search - Brand: cost per order, claims': 33.92,
    'campaign Search - Brand: cost per order, GA4': 45.22,
    'campaign Search - Generic: cost per order, claims': 87.88,
    'campaign Search - Generic: cost per order, GA4': 100.43,
    'spend EUR (both platforms)': 3782.0,
    'cost per order Google Ads, scaled': 63.76,
    'cost per order Meta, scaled': 55.22,
    'GA4 paid revenue (Google Ads + Meta)': 3179.38,
    'day 2026-11-16': '8 5 5 3 2 2',
    'day 2026-11-17': '10 5 6 3 3 1',
    'day 2026-11-18': '9 4 6 3 2 1',
    'day 2026-11-19': '11 6 7 4 3 2',
    'day 2026-11-20': '9 5 6 3 2 2',
    'day 2026-11-21': '8 4 5 3 2 1',
    'day 2026-11-22': '9 5 6 3 2 2',
}

if __name__ == "__main__":
    if "--print" in sys.argv or not EXPECTED:
        for k, v in values.items():
            print(f"{k}: {v}")
        print("day, real, google claims, meta claims, ga4 google, ga4 meta, excess")
        for row in daily:
            print(*row, sep=", ")
        sys.exit(0)
    bad = 0
    for k, exp in EXPECTED.items():
        got = values[k]
        ok = got == exp
        bad += not ok
        print(f"{'OK      ' if ok else 'MISMATCH'} {k}: computed {got}, expected.md {exp}")
    print(f"\n{len(EXPECTED) - bad} of {len(EXPECTED)} match")
    sys.exit(1 if bad else 0)
