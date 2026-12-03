#!/usr/bin/env python3
"""Recalculate every number of expected.md for conversion-value-mapper from the files in input/.

Standard library only. Run from any directory:

    python tests/conversion-value-mapper/expected.py

Each line prints the value computed from the data, the value written in expected.md and OK or
MISMATCH. The exit code is 1 if any number does not match. Run with --print to list the computed
values only.
"""
import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
INPUT = HERE / "input"

# Stated by the user in prompt.md (wholesale leads, last quarter).
WHOLESALE_LEADS = 120
WHOLESALE_ORDERS = 18
WHOLESALE_NET_AOV = 1400.00
WHOLESALE_MARGIN = 0.30


def read(name):
    with open(INPUT / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def num(s):
    return float(str(s).replace("%", "").replace(",", "") or "nan")


def r2(x):
    return round(x + 1e-9, 2)


def r3(x):
    return round(x + 1e-12, 3)


types = read("shopify-sales-by-product-type.csv")
summary = read("shopify-sales-summary.csv")[0]
margins = {m["Product type"]: m["Gross margin on net sales"] for m in read("margins.csv")}
actions = {a["Conversion action"]: a for a in read("google-ads-conversion-actions.csv")}
camps = read("google-ads-campaigns.csv")
meta_c = read("meta-campaigns.csv")
meta_d = read("meta-purchases-daily.csv")

orders = num(summary["Orders"])
net = num(summary["Net sales"])
total = num(summary["Total sales"])
net_check = sum(num(t["Net sales"]) for t in types)
total_check = sum(num(t["Total sales"]) for t in types)

# Step 3. What the purchase value contains: compare Google Ads value per purchase with the shop's net and total per order.
pur = actions["Purchase - Google tag"]
g_value_per_purchase = num(pur["Conv. value"]) / num(pur["Conversions"])
shop_total_per_order = total / orders
shop_net_per_order = net / orders
net_to_total = net / total

# Step 4. Margin. Known categories only; Rugs has no margin (needs input).
known = [t for t in types if margins.get(t["Product type"])]
unknown = [t["Product type"] for t in types if not margins.get(t["Product type"])]
contrib = {t["Product type"]: num(t["Net sales"]) * num(margins[t["Product type"]]) / 100 for t in known}
known_net = sum(num(t["Net sales"]) for t in known)
known_contrib = sum(contrib.values())
blended_known = known_contrib / known_net
known_share = known_net / net

# Step 7. Value against contribution (Estimated: assumes the Google Ads order mix equals the shop mix
# and Rugs at the blended margin of the known categories).
value_to_contrib = g_value_per_purchase / (shop_net_per_order * blended_known)
net_value_share = shop_net_per_order / g_value_per_purchase

# Profit ROAS per campaign from purchase value only.
def profit_roas(c):
    return num(c["Purchase value"]) / num(c["Cost"]) / value_to_contrib

pmax = next(c for c in camps if c["Campaign"].startswith("PMax"))
generic = next(c for c in camps if c["Campaign"] == "Search - Generic")
brand = next(c for c in camps if c["Campaign"] == "Search - Brand")

# Instead of assuming a Rugs margin: the Rugs margin at which a campaign's profit ROAS reaches 1.0
# (shop mix, purchase value includes tax and shipping).
rugs_net = num(next(t for t in types if t["Product type"] == "Rugs")["Net sales"])
def rugs_breakeven(c):
    roas_net = num(c["Purchase value"]) / num(c["Cost"]) * net_value_share
    return (net / roas_net - known_contrib) / rugs_net

# Step 5. Proxy for wholesale leads.
close_rate = WHOLESALE_ORDERS / WHOLESALE_LEADS
proxy = WHOLESALE_NET_AOV * WHOLESALE_MARGIN * close_rate
lead_now = 100.00
lead_over = lead_now / proxy

# Meta static value.
per_day = {round(num(d["Purchases conversion value"]) / num(d["Purchases"]), 2) for d in meta_d}
meta_purchases = sum(num(d["Purchases"]) for d in meta_d)
meta_value = sum(num(d["Purchases conversion value"]) for d in meta_d)
meta_spend = sum(num(d["Amount spent (EUR)"]) for d in meta_d)
meta_val_c = next(c for c in meta_c if c["Campaign name"].startswith("Advantage+"))

signups = actions["Newsletter signup"]
brand_non_purchase = num(brand["Leads"]) + num(brand["Signups"])

computed = {
    "orders": orders,
    "net sales": r2(net),
    "net sales check": r2(net_check),
    "total sales": r2(total),
    "total sales check": r2(total_check),
    "google value per purchase": r2(g_value_per_purchase),
    "shop total per order": r2(shop_total_per_order),
    "shop net per order": r2(shop_net_per_order),
    "net to total": r3(net_to_total),
    "contribution sofas": r2(contrib["Sofas"]),
    "contribution cushions": r2(contrib["Cushions"]),
    "known net": r2(known_net),
    "known contribution": r2(known_contrib),
    "blended margin known": r3(blended_known),
    "known share of net": r3(known_share),
    "rugs net sales": r2(num(next(t for t in types if t["Product type"] == "Rugs")["Net sales"])),
    "value to contribution": r2(value_to_contrib),
    "pmax purchase roas": r2(num(pmax["Purchase value"]) / num(pmax["Cost"])),
    "pmax profit roas": r2(profit_roas(pmax)),
    "generic purchase roas": r2(num(generic["Purchase value"]) / num(generic["Cost"])),
    "generic profit roas": r2(profit_roas(generic)),
    "pmax target on profit": round(400 / value_to_contrib),
    "generic target on profit": round(350 / value_to_contrib),
    "close rate": r3(close_rate),
    "wholesale proxy": r2(proxy),
    "lead overvalue": r2(lead_over),
    "signups": num(signups["Conversions"]),
    "signup value": r2(num(signups["Conv. value"])),
    "brand non-purchase conversions": brand_non_purchase,
    "brand conversions": num(brand["Conversions"]),
    "meta distinct value per purchase": len(per_day),
    "meta value per purchase": min(per_day),
    "meta purchases": meta_purchases,
    "meta value": r2(meta_value),
    "meta spend": r2(meta_spend),
    "meta value campaign roas": r2(num(meta_val_c["Purchases conversion value"]) / num(meta_val_c["Amount spent (EUR)"])),
    "value per purchase / net per order": r3(g_value_per_purchase / shop_net_per_order),
    "value per purchase / total per order": r3(g_value_per_purchase / shop_total_per_order),
    "profit per order": round(shop_net_per_order * blended_known),
    "pmax target on net revenue": round(400 * net_value_share),
    "generic target on net revenue": round(350 * net_value_share),
    "pmax signups": num(pmax["Signups"]),
    "pmax conversions": num(pmax["Conversions"]),
    "brand signups": num(brand["Signups"]),
    "meta days": len(meta_d),
    "pmax rugs breakeven margin": r3(rugs_breakeven(pmax)),
    "generic rugs breakeven margin": r3(rugs_breakeven(generic)),
}

expected = {
    "orders": 552,
    "net sales": 94950.00,
    "net sales check": 94950.00,
    "total sales": 118120.00,
    "total sales check": 118120.00,
    "google value per purchase": 214.04,
    "shop total per order": 213.99,
    "shop net per order": 172.01,
    "net to total": 0.804,
    "contribution sofas": 21420.00,
    "contribution cushions": 9207.00,
    "known net": 76050.00,
    "known contribution": 30627.00,
    "blended margin known": 0.403,
    "known share of net": 0.801,
    "rugs net sales": 18900.00,
    "value to contribution": 3.09,
    "pmax purchase roas": 3.35,
    "pmax profit roas": 1.08,
    "generic purchase roas": 2.54,
    "generic profit roas": 0.82,
    "pmax target on profit": 129,
    "generic target on profit": 113,
    "close rate": 0.15,
    "wholesale proxy": 63.00,
    "lead overvalue": 1.59,
    "signups": 388,
    "signup value": 388.00,
    "brand non-purchase conversions": 34,
    "brand conversions": 60,
    "meta distinct value per purchase": 1,
    "meta value per purchase": 50.00,
    "meta purchases": 172,
    "meta value": 8600.00,
    "meta spend": 6440.00,
    "meta value campaign roas": 1.35,
    "value per purchase / net per order": 1.244,
    "value per purchase / total per order": 1.0,
    "profit per order": 69,
    "pmax target on net revenue": 321,
    "generic target on net revenue": 281,
    "pmax signups": 300,
    "pmax conversions": 450,
    "brand signups": 18,
    "meta days": 28,
    "pmax rugs breakeven margin": 0.245,
    "generic rugs breakeven margin": 0.838,
}

if "--print" in sys.argv:
    for k, v in computed.items():
        print(f"{k}: {v}")
    sys.exit(0)

bad = 0
for k, v in expected.items():
    ok = abs(computed[k] - v) < 1e-6
    bad += not ok
    print(f"{'OK      ' if ok else 'MISMATCH'} {k}: computed {computed[k]}, expected.md {v}")
print(f"\n{len(expected) - bad} of {len(expected)} numbers match")
sys.exit(1 if bad else 0)
