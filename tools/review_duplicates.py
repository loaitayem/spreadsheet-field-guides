#!/usr/bin/env python3
"""Report repeated CSV records; never delete data or print transaction values."""
import argparse
from collections import defaultdict
import csv
import json
from pathlib import Path


def review(source):
    groups = defaultdict(list)
    count = 0
    with Path(source).open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.reader(handle, strict=True)
        headers = next(reader, None)
        if not headers or any(not h for h in headers) or len(headers) != len(set(headers)):
            raise ValueError("Need nonempty unique headers")
        for record, row in enumerate(reader, 2):
            if len(row) != len(headers):
                raise ValueError(f"CSV record {record}: wrong number of fields")
            groups[tuple(row)].append(record)
            count += 1
    repeated = [positions for positions in groups.values() if len(positions) > 1]
    return {"data_records": count, "identical_record_groups": repeated,
            "extra_copies_if_confirmed": sum(len(g) - 1 for g in repeated),
            "rows_deleted": 0}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source")
    args = parser.parse_args()
    try:
        print(json.dumps(review(args.source), indent=2))
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(1, f"Stopped: {error}\n")
