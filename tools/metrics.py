"""Aggregate additive campaign rows for one currency, time window and attribution model."""
import argparse
import csv
import json
from decimal import Decimal, InvalidOperation, localcontext
from pathlib import Path

FIELDS = ("spend", "impressions", "clicks", "purchases", "revenue")


def ratio(n, d, scale=1):
    return float(round(n * scale / d, 4)) if d else None


def report(values):
    spend, impressions, clicks, purchases, revenue = values
    return {**dict(zip(FIELDS, map(float, values))),
            "ctr_pct": ratio(clicks, impressions, 100), "cpc": ratio(spend, clicks),
            "purchase_rate_pct": ratio(purchases, clicks, 100),
            "cpa": ratio(spend, purchases), "roas": ratio(revenue, spend)}


def compute(path):
    groups = {}
    total = [Decimal(0)] * len(FIELDS)
    with path.open(encoding="utf-8-sig", newline="") as handle, localcontext() as ctx:
        ctx.prec = 48
        reader = csv.DictReader(handle)
        headers = reader.fieldnames or []
        if len(set(headers)) != len(headers) or not {"campaign", *FIELDS} <= set(headers):
            raise ValueError("Use unique columns including campaign," + ",".join(FIELDS))
        for number, row in enumerate(reader, 2):
            name = (row["campaign"] or "").strip()
            if not name or None in row:
                raise ValueError(f"Check campaign name and column count at row {number}")
            sums = groups.setdefault(name, [Decimal(0)] * len(FIELDS))
            for i, field in enumerate(FIELDS):
                try:
                    val = Decimal(row[field] or "")
                    if not val.is_finite() or not 0 <= val <= 10**18 or val.as_tuple().exponent < -12:
                        raise ValueError
                except (InvalidOperation, ValueError):
                    raise ValueError(f"Invalid {field} at row {number}") from None
                sums[i] += val
                total[i] += val
    if not groups:
        raise ValueError("No campaign data")
    return {"total": report(total), "campaigns": {k: report(v) for k, v in groups.items()}}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(compute(args.csv), allow_nan=False, indent=2))
    except (ValueError, OSError, csv.Error) as exc:
        parser.error(str(exc))
