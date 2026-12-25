# Spreadsheet field guides

Five free, practical guides for messy CSV files, monthly totals, reading logs and habit tracking. Each includes a worked example and a way to check the answer. No purchase, account, upload or paid dependency is needed to use these guides.

| Your question | Start here | What you finish with |
|---|---|---|
| How do I clean a CSV without losing leading zeros? | [Clean a CSV safely](guides/clean-csv/README.md) | A new file with normalized headers and preserved identifiers |
| How do I total a bank CSV by month? | [Monthly totals offline](guides/monthly-bank-totals/README.md) | Exact category totals with refunds handled by sign |
| Can I remove these duplicate transactions? | [Review duplicates before deleting](guides/duplicate-transactions/README.md) | A repeat report and a reconciliation procedure |
| How do I count books finished each month? | [Build a reading log](guides/reading-log/README.md) | A monthly summary that separates years and unfinished books |
| Why is my habit completion percentage wrong? | [Count only elapsed habit days](guides/habit-completion/README.md) | A calendar with explicit denominators and leap-year handling |

## Run the CSV examples

Download this repository using **Code → Download ZIP** and extract it, or use:

```sh
git clone https://github.com/loaitayem/spreadsheet-field-guides.git
cd spreadsheet-field-guides
python3 tools/clean_csv.py examples/messy.csv clean.csv
python3 tools/monthly_totals.py clean.csv
python3 tools/review_duplicates.py examples/overlap.csv
python3 -m unittest discover -s tests -v
```

Use Python 3.9 or later. On Windows with the Python launcher, replace `python3` with `py -3`. These three scripts use only Python's standard library and have no network calls. They are small educational tools with documented input limits, not universal bank parsers. Read a script before running it on private data. Never upload real financial records to GitHub issues.

The workbook guides can be followed in an empty spreadsheet. They use English formula names and comma separators; regional settings may use semicolons. Check the worked examples in your spreadsheet program before using your own data.

## Authorship and scope

Published by the maker of the optional spreadsheet products linked at the end of each guide. The guides and scripts were written with AI assistance and checked with executable examples. There are no paid testimonials, invented customer results or purchase requirements. The public tests check the CSV tools; the spreadsheet guides include manual check cases, not a claim that Excel or Google Sheets was exercised by this author.

All example transactions and book names are fictional. No telemetry, email collection or customer data is included. The free materials are free to use, not to resell; linked paid products have their own terms.

© 2026 FABROQ LLC. Terms of use: see [LICENSE](LICENSE).
