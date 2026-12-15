#!/usr/bin/env python3
"""Sum explicitly categorized, single-currency cash movements offline."""
import argparse
import csv
import datetime
from decimal import Decimal
import io
from pathlib import Path
import re
import sys


def report(source):
    totals = {}
    with Path(source).open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle, strict=True)
        headers = reader.fieldnames
        if not headers or len(headers) != len(set(headers)) or not {"date", "amount", "category"} <= set(headers):
            raise ValueError("Need unique headers including date, amount, category")
        for number, row in enumerate(reader, 2):
            if None in row or any(value is None for value in row.values()):
                raise ValueError(f"CSV record {number}: wrong number of fields")
            day, amount, category = (row[key] for key in ("date", "amount", "category"))
            if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", day):
                raise ValueError(f"CSV record {number}: expected YYYY-MM-DD")
            try:
                datetime.date.fromisoformat(day)
            except ValueError:
                raise ValueError(f"CSV record {number}: invalid calendar date") from None
            if not re.fullmatch(r"-?[0-9]{1,12}(?:\.[0-9]{1,2})?", amount):
                raise ValueError(f"CSV record {number}: expected plain signed decimal, at most two decimal places")
            if not re.fullmatch(r"[A-Za-z][A-Za-z0-9 _-]{0,39}", category):
                raise ValueError(f"CSV record {number}: category needs 1-40 ASCII letters, digits, spaces, _ or -, starting with a letter")
            key = (day[:7], category)
            # Convert each amount exactly, then sum integer minor units.
            totals[key] = totals.get(key, 0) + int(Decimal(amount) * 100)
    output = io.StringIO(newline="")
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(["month", "category", "signed_total"])
    for (month, category), cents in sorted(totals.items()):
        sign = "-" if cents < 0 else ""
        absolute = abs(cents)
        writer.writerow([month, category, f"{sign}{absolute // 100}.{absolute % 100:02d}"])
    return output.getvalue()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source")
    args = parser.parse_args()
    try:
        sys.stdout.write(report(args.source))
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(1, f"Stopped: {error}\n")
