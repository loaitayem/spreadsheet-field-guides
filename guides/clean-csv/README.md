# Clean a CSV without losing leading zeros or splitting quoted commas

A reference such as `000041` is an identifier, not a quantity. If an application turns it into `41`, adding a number format later does not recover the original value. The safe sequence is to preserve the raw export, clean only fields whose meaning you know, and choose column types when importing.

This guide fixes two narrow problems: spaces around headers and unwanted spaces at the ends of the `description` field. It deliberately leaves dates, identifiers, amounts and duplicate records unchanged.

## 1. Keep the original and identify its format

Make a copy of your export. Open the copy in a plain-text editor, not by double-clicking it in a spreadsheet. Find the actual header. The supplied tool expects a comma-delimited UTF-8 file, optionally with a UTF-8 BOM, with the header on its first record. A semicolon export or a statement with introductory lines needs an explicit conversion or a working copy with those introductory lines removed first. Do not guess the delimiter from a comma inside a quoted description.

The [fictional sample](../../examples/messy.csv) starts like this:

```csv
 date , reference ,description,amount,category
2027-01-03,000041,"  Corner shop, groceries  ",-24.50,groceries
```

There are five fields in that transaction. Splitting the line with a plain string operation would mistake the comma in the shop description for another column.

## 2. Run the complete free cleaner

Download the repository as described in the [main README](../../README.md), open a terminal in its extracted directory, and run:

```sh
python3 tools/clean_csv.py examples/messy.csv clean.csv
```

The [complete script](../../tools/clean_csv.py) uses Python's CSV parser, reads strings, trims the headers, and trims only the beginning and end of `description`. It validates record widths and refuses blank or colliding headers. For example, headers `reference` and ` reference ` would collide, so the script stops rather than silently losing a column.

Expected message:

```text
Wrote 5 data records; no rows deduplicated; IDs and amounts unchanged.
```

The first output record is:

```csv
date,reference,description,amount,category
2027-01-03,000041,"Corner shop, groceries",-24.50,groceries
```

The output name must be new. If `clean.csv` already exists, choose another name or inspect and deliberately remove that generated copy first. The command will not overwrite your source or an existing output. It validates the whole input before creating output; an interrupted disk write can still leave an incomplete output, so check it before use.

## 3. Import with explicit types

In Excel, use its text/CSV import workflow rather than opening the file directly. Treat `reference` as Text before loading; a long identifier can lose digits as well as zeros if converted to a number. Date interpretation must match the export's documented order. `03/04/2027` cannot tell you its intended order by itself. See the [Colorado Department of Education's illustrated CSV import instructions](https://www.cde.state.co.us/datapipeline/convertcsvtoexcel) for the leading-zero problem.

This cleaner is not a spreadsheet-formula sanitizer. If a file is untrusted, import text columns as text and do not enable or evaluate embedded formulas. Quoting a CSV field is not a guarantee that a spreadsheet treats it as plain text.

## 4. Prove that the cleanup preserved meaning

For this sample, check five data records, reference `000041`, the quoted comma in the first description, and the amounts `-24.50`, `2000.00`, `-3.20`, `4.50`, `-10.00`. Their signed total is `1966.80`. Count CSV records, not physical lines: a quoted description can span lines.

For your own file, compare the original and output record counts and the statement totals before replacing any downstream input. A tidier appearance is not proof of correct accounting.

Technical reference: [Python's CSV reader and writer](https://docs.python.org/3/library/csv.html) handle quoting and embedded line breaks when files are opened with `newline=""`.

## Optional ready-made product

Maker disclosure: we make [CSV Tidy Kit](https://payhip.com/b/x6Qqh). It is an optional paid alternative if you want the packaged tool; the full cleanup above is free. Check the product page for its supported inputs and terms before buying.
