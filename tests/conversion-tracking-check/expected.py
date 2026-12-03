#!/usr/bin/env python3
"""Recalculate the key numbers of expected.md from the files in input/.

Standard library only. Run from any directory:

    python tests/conversion-tracking-check/expected.py

Each line prints the value computed from the data, the value written in expected.md
and OK or MISMATCH. The exit code is 1 if any number does not match.
"""
import csv
import statistics
import sys
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
INPUT = HERE / "input"

results = []


def read(name):
    with open(INPUT / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check(label, computed, expected):
    ok = computed == expected
    results.append(ok)
    print(f"{'OK      ' if ok else 'MISMATCH'}  {label}: computed {computed}, expected {expected}")


def r2(x):
    return f"{x:,.2f}"


def r3(x):
    return f"{x:.3f}"


def iso(d):
    return d.isoformat()


# --- Real orders (ground truth) ---------------------------------------------------------
orders_rows = read("sample-orders-daily.csv")
orders = {date.fromisoformat(r["Date"]): int(r["Orders"]) for r in orders_rows}
days = sorted(orders)
total_orders = sum(orders.values())
revenue = sum(float(r["Revenue (EUR)"]) for r in orders_rows)

print("Real orders")
check("period", f"{iso(days[0])} to {iso(days[-1])}, {len(days)} days", "2026-10-24 to 2026-11-22, 30 days")
check("orders", total_orders, 573)
check("revenue EUR", r2(revenue), "42,228.52")
check("average order value EUR", r2(revenue / total_orders), "73.70")
check("orders per day", f"{total_orders / len(days):.1f}", "19.1")

# --- GA4 purchases -----------------------------------------------------------------------
ga4 = {}
for r in read("sample-ga4-purchases-daily.csv"):
    d = r["Date"]
    ga4[date(int(d[:4]), int(d[4:6]), int(d[6:]))] = int(r["Event count"])
ga4_total = sum(ga4.values())
avg_orders = total_orders / len(days)
broken = [d for d in days if ga4[d] == 0 and orders[d] >= 3 and orders[d] >= 0.3 * avg_orders]
orders_outside_break = total_orders - sum(orders[d] for d in broken)

print("\nGA4")
check("GA4 purchases", ga4_total, 456)
check("GA4 / orders", r3(ga4_total / total_orders), "0.796")
check("GA4 / orders below 0.80 before rounding", ga4_total / total_orders < 0.80, True)
check("broken days (GA4 = 0)", ", ".join(iso(d) for d in broken), "2026-11-08, 2026-11-09, 2026-11-10")
check("orders on the broken days", ", ".join(str(orders[d]) for d in broken), "23, 18, 15")
check("GA4 / orders without the broken days", f"{ga4_total / orders_outside_break:.2f}", "0.88")
removed = {date.fromisoformat(r["Date"]): int(r["Cancelled or test orders removed"]) for r in orders_rows}
all_orders = total_orders + sum(removed.values())
all_outside_break = all_orders - sum(orders[d] + removed[d] for d in broken)
check("cancelled or test orders removed", sum(removed.values()), 11)
check("all orders before removal", all_orders, 584)
check("GA4 / all orders", r3(ga4_total / all_orders), "0.781")
check("removed orders on the broken days", sum(removed[d] for d in broken), 3)
check("all orders outside the broken days (584 - 56 - 3)", all_outside_break, 525)
check("GA4 / all orders outside the broken days", r3(ga4_total / all_outside_break), "0.869")

# --- Google Ads ---------------------------------------------------------------------------
actions = {r["Conversion action"]: r for r in read("sample-google-ads-conversion-actions.csv")}
tag = int(actions["Purchase (Google tag)"]["All conv."])
imp = int(actions["Shop - GA4 (web) purchase"]["All conv."])
lead = actions["Wholesale enquiry form"]
primary_purchases = [n for n, r in actions.items()
                     if r["Action optimization"] == "Primary" and r["Category"] == "Purchase"]

gads_daily = {date.fromisoformat(r["Day"]): r for r in read("sample-google-ads-daily.csv")}
gads_cost_total = sum(float(r["Cost"]) for r in gads_daily.values())
gads_mixed_all_conv = sum(int(r["All conv. (by conv. time)"]) for r in gads_daily.values())
gads_cost_broken = sum(float(gads_daily[d]["Cost"]) for d in broken)

spend = read("sample-spend-by-campaign.csv")
auto_bids = {"Target ROAS", "Maximize conversion value", "Maximize conversions", "Target CPA"}
g_spend = {r["Campaign"]: float(r["Cost (EUR)"]) for r in spend if r["Platform"] == "Google Ads"}
g_auto = sum(float(r["Cost (EUR)"]) for r in spend
             if r["Platform"] == "Google Ads" and r["Bid strategy or optimisation event"] in auto_bids)
g_total = sum(g_spend.values())
brand_generic = g_spend["Search - Brand"] + g_spend["Search - Generic"]

print("\nGoogle Ads")
check("primary purchase actions", ", ".join(primary_purchases), "Purchase (Google tag), Shop - GA4 (web) purchase")
check("Purchase (Google tag) All conv.", tag, 349)
check("Purchase (Google tag) / orders", f"{tag / total_orders:.2f}", "0.61")
check("GA4 import All conv.", imp, 274)
check("GA4 import / orders", f"{imp / total_orders:.2f}", "0.48")
check("both primary purchases All conv.", tag + imp, 623)
check("both primary purchases / orders", r3((tag + imp) / total_orders), "1.087")
check("lead action: optimization, count, All conv.",
      f"{lead['Action optimization']}, {lead['Count']}, {lead['All conv.']}", "Primary, Every, 56")
check("daily file mixed All conv. (not comparable with orders)", gads_mixed_all_conv, 679)
check("daily cost total EUR = campaign cost total", r2(gads_cost_total) == r2(g_total), True)
check("total Google Ads cost EUR", r2(g_total), "12,105.93")
check("cost of campaigns on conversion-based bidding EUR (upper bound)", r2(g_auto), "11,137.46")
check("Search - Wholesale cost EUR (manual CPC, reporting only)", r2(g_spend["Search - Wholesale"]), "968.47")
check("Google Ads cost on the GA4 broken days EUR", r2(gads_cost_broken), "1,242.44")

# --- Google Ads goals by campaign (variant B only) ----------------------------------------
goals = read("sample-google-ads-goals-by-campaign.csv")
purchase_names = set(primary_purchases)
conv_b = sum(int(r["Conversions"]) for r in goals if r["Conversion action"] in purchase_names)
all_b = sum(int(r["All conv."]) for r in goals if r["Conversion action"] in purchase_names)
both_in_conv = sorted({r["Campaign"] for r in goals
                       if all(int(x["Conversions"]) > 0 for x in goals
                              if x["Campaign"] == r["Campaign"] and x["Conversion action"] in purchase_names)
                       and r["Bid strategy type"] in auto_bids})
both_in_conv_spend = sum(g_spend[c] for c in both_in_conv)
pmax_import = [r for r in goals if r["Campaign"].startswith("Performance Max")
               and r["Conversion action"] == "Shop - GA4 (web) purchase"][0]
lead_by_campaign = {r["Campaign"]: int(r["Conversions"]) for r in goals
                    if r["Conversion action"] == "Wholesale enquiry form"}

print("\nGoogle Ads goals by campaign (variant B)")
check("both purchases, All conv.", all_b, 623)
check("both purchases, Conversions", conv_b, 542)
check("Conversions / orders", r3(conv_b / total_orders), "0.946")
check("bidding campaigns with both purchases in Conversions", ", ".join(both_in_conv), "Search - Brand, Search - Generic")
check("their cost EUR", r2(both_in_conv_spend), "6,052.97")
check("Performance Max GA4 import: Conversions / All conv.",
      f"{pmax_import['Conversions']} / {pmax_import['All conv.']}", "0 / 81")
check("Performance Max goal", pmax_import["Campaign goals"], "Custom goal: Online sales (Google tag)")
check("lead action in Conversions: Brand, Generic, Wholesale",
      f"{lead_by_campaign['Search - Brand']}, {lead_by_campaign['Search - Generic']}, {lead_by_campaign['Search - Wholesale']}",
      "3, 12, 41")

# --- Meta ---------------------------------------------------------------------------------
meta = {date.fromisoformat(r["Day"]): r for r in read("sample-meta-daily.csv")}
mp = {d: int(r["Purchases"]) for d, r in meta.items()}
meta_total = sum(mp.values())
base_days = days[:14]
baseline = statistics.median(mp[d] / orders[d] for d in base_days)
line = 1.5 * baseline
change = next(d for d in days[14:] if mp[d] / orders[d] > line)


def sum3(d):
    w = [d - timedelta(days=i) for i in range(3)]
    return sum(mp[x] for x in w) / sum(orders[x] for x in w)


above = [d for d in days[2:] if sum3(d) > line]
first_two = above[:2]
consecutive = len(first_two) == 2 and first_two[1] - first_two[0] == timedelta(days=1)
trigger = first_two[1]
meta_spend_from_change = sum(float(r["Amount spent (EUR)"]) for d, r in meta.items() if d >= change)
m_rows = [r for r in spend if r["Platform"] == "Meta Ads"]
m_total = sum(float(r["Cost (EUR)"]) for r in m_rows)
m_purchase = sum(float(r["Cost (EUR)"]) for r in m_rows if r["Bid strategy or optimisation event"] == "Purchase")
m_daily_total = sum(float(r["Amount spent (EUR)"]) for r in meta.values())

print("\nMeta")
check("Meta purchases", meta_total, 340)
check("Meta / orders", f"{meta_total / total_orders:.2f}", "0.59")
check("baseline: median daily R, first 14 days", f"{baseline:.2f}", "0.45")
check("spike line 1.5 x baseline", f"{line:.3f}", "0.675")
check("change date (first single day above the line)", iso(change), "2026-11-14")
check("change day purchases / orders / R", f"{mp[change]} / {orders[change]} / {mp[change] / orders[change]:.2f}", "23 / 25 / 0.92")
check("first two 3-day sums above the line end on",
      ", ".join(f"{iso(d)} ({sum3(d):.2f})" for d in first_two), "2026-11-15 (0.79), 2026-11-16 (0.91)")
check("the two windows are consecutive", consecutive, True)
check("trigger date", iso(trigger), "2026-11-16")
check("Meta spend from the change date EUR", r2(meta_spend_from_change), "2,371.60")
check("Meta daily spend total = campaign spend total", r2(m_daily_total) == r2(m_total), True)
check("Meta purchase-optimised campaign spend, whole period EUR", r2(m_purchase), "7,316.84")
check("Meta total spend EUR", r2(m_total), "7,953.08")
check("purchase-optimised share", f"{m_purchase / m_total:.0%}", "92%")

# --- Sum of ad platforms --------------------------------------------------------------------
print("\nSum of ad platforms")
check("Google Ads both purchases + Meta", tag + imp + meta_total, 963)
check("sum / orders", f"{(tag + imp + meta_total) / total_orders:.2f}", "1.68")

# --- GA4 source / medium ----------------------------------------------------------------------
src = {r["Session source / medium"]: int(r["Key events (purchase)"]) for r in read("sample-ga4-source-medium.csv")}
pay = src["paypal.com / referral"] + src["checkout.stripe.com / referral"]
print("\nGA4 source / medium")
check("source / medium total = GA4 purchases", sum(src.values()), ga4_total)
check("paypal.com / referral", src["paypal.com / referral"], 32)
check("checkout.stripe.com / referral", src["checkout.stripe.com / referral"], 9)
check("payment referrals", pay, 41)
check("payment referrals share", f"{pay / ga4_total:.1%}", "9.0%")
check("(not set) / (not set)", src["(not set) / (not set)"], 9)
check("(not set) share (below the 5% rule of thumb)", f"{src['(not set) / (not set)'] / ga4_total:.0%}", "2%")

# --- Estimates (computed with an assumption; a run is judged on order of magnitude) ---------
print("\nEstimates with an assumption (expected.md rounds these)")
check("Meta spike spend, share assumption EUR", f"{meta_spend_from_change * m_purchase / m_total:,.0f}", "2,182")
check("GA4 break, variant A upper bound EUR", f"{gads_cost_broken * g_auto / g_total:,.0f}", "1,143")
check("GA4 break, variant B Brand + Generic EUR", f"{gads_cost_broken * brand_generic / g_total:,.0f}", "621")
check("Meta purchase campaigns whole period, reference EUR", f"{m_purchase:,.0f}", "7,317")
check("Google Ads double count, variant A upper bound EUR", f"{g_auto:,.0f}", "11,137")

bad = results.count(False)
print(f"\n{len(results) - bad} OK, {bad} MISMATCH")
sys.exit(1 if bad else 0)
