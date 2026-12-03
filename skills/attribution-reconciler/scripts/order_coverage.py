"""Compare Shopify order IDs with GA4 transaction IDs for an aligned reporting window."""

import argparse
import csv
import json
from collections import Counter

def read_rows(path, required):
    with open(path, newline="", encoding="utf-8-sig") as source:
        reader = csv.DictReader(source, strict=True)
        headers = reader.fieldnames or []
        missing = sorted(set(required) - set(headers))
        if missing:
            raise ValueError(f"{path}: missing columns: {', '.join(missing)}")
        if len(set(headers)) != len(headers):
            raise ValueError(f"{path}: duplicate columns")
        rows = []
        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f"{path}:{reader.line_num}: row width differs from header")
            rows.append({key: value.strip() for key, value in row.items()})
        if not rows:
            raise ValueError(f"{path}: no data rows")
        return rows


def order_coverage(shop_path, ga4_path):
    shop = read_rows(shop_path, ("Name", "Financial Status", "Cancelled at", "Tags"))
    ga4 = read_rows(ga4_path, ("Transaction ID",))
    seen_orders = set()
    eligible = set()
    for row in shop:
        order_id = row["Name"].removeprefix("#").strip()
        if not order_id or order_id in seen_orders:
            raise ValueError("Shopify export must have one row per non-empty order ID")
        seen_orders.add(order_id)
        tags = {tag.strip().casefold() for tag in row["Tags"].split(",")}
        if row["Financial Status"].casefold() == "paid" and not row["Cancelled at"] and "test" not in tags:
            eligible.add(order_id)
    if not eligible:
        raise ValueError("Shopify export has no eligible paid orders")

    missing_id_values = {"", "(not set)", "(not provided)"}
    ids = Counter(row["Transaction ID"] for row in ga4 if row["Transaction ID"].casefold() not in missing_id_values)
    matched = eligible & ids.keys()
    return {
        "eligible_orders": len(eligible),
        "ga4_rows": len(ga4),
        "ga4_rows_without_id": len(ga4) - sum(ids.values()),
        "matched_orders": len(matched),
        "missing_orders": len(eligible - matched),
        "match_rate_percent": round(100 * len(matched) / len(eligible), 2),
        "duplicate_transaction_ids": sorted(key for key, count in ids.items() if count > 1),
        "unmatched_transaction_ids": sorted(ids.keys() - eligible),
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("shopify_orders")
    parser.add_argument("ga4_transactions")
    args = parser.parse_args()
    try:
        result = order_coverage(args.shopify_orders, args.ga4_transactions)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
