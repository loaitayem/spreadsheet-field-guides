#!/usr/bin/env python3
"""Normalize headers and description whitespace without changing IDs or amounts."""
import argparse
import csv
from pathlib import Path


def clean(source, target):
    with Path(source).open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.reader(handle, strict=True)
        original = next(reader, None)
        if not original:
            raise ValueError("Missing header")
        headers = [value.strip() for value in original]
        if any(not value for value in headers) or len(set(headers)) != len(headers):
            raise ValueError("Blank or duplicate normalized header")
        rows = []
        description = headers.index("description") if "description" in headers else None
        for number, row in enumerate(reader, 2):
            if len(row) != len(headers):
                raise ValueError(f"CSV record {number}: wrong number of fields")
            if description is not None:
                row[description] = row[description].strip()
            rows.append(row)
    # Validate every record before creating output; never overwrite a file.
    with Path(target).open("x", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(headers)
        writer.writerows(rows)
    return len(rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source")
    parser.add_argument("target")
    args = parser.parse_args()
    try:
        count = clean(args.source, args.target)
        print(f"Wrote {count} data records; no rows deduplicated; IDs and amounts unchanged.")
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(1, f"Stopped: {error}\n")
