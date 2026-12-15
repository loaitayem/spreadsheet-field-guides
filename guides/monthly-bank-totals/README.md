# Turn a bank CSV into monthly category totals without uploading it

You can group a bank export locally with a small Python script. The difficult part is deciding what each row means: a refund, a transfer and a salary may all be positive numbers, but they answer different questions.

This tutorial produces **signed cash movements by calendar month and category**. It does not infer categories, make a budget recommendation, calculate tax or reconcile multiple currencies.

## 1. Agree on three columns

Work on a copy with these headers and rules:

| Column | Rule | Example |
|---|---|---|
| `date` | Real date in `YYYY-MM-DD`; use one documented date basis | `2027-01-03` |
| `amount` | Negative for money out, positive for money in; decimal point, no symbols or thousands separators | `-24.50` |
| `category` | Your own consistent label, 1–40 ASCII letters/digits/spaces/underscores/hyphens, starting with a letter | `groceries` |

The script permits extra columns but requires unique headers. Convert your bank's debit/credit representation deliberately. If debit and credit columns both contain positive magnitudes, `credit - debit` produces the sign convention above, but first confirm that convention against one known purchase and one known deposit. Do not apply it to a bank that already signs its debit column.

Use one currency per file and amounts with at most two decimal places. This example is not suitable for currencies or assets requiring a different minor unit. Pending and posted exports may overlap; choose the statement's posted rows and keep the statement's date basis consistent.

## 2. Try the fictional example first

From the downloaded repository directory:

```sh
python3 tools/clean_csv.py examples/messy.csv clean.csv
python3 tools/monthly_totals.py clean.csv
```

If you already created `clean.csv` in the cleanup guide, skip the first command. The [full reporting script](../../tools/monthly_totals.py) needs only Python 3.9+ and runs without a network connection. Its complete output is:

```csv
month,category,signed_total
2027-01,groceries,-20.00
2027-01,income,2000.00
2027-01,transport,-3.20
2027-02,groceries,-10.00
```

January groceries are `-24.50 + 4.50 = -20.00`: the refund reduces net cash outflow. January's total across categories is `1976.80`; February's is `-10.00`. Together they equal the input total, `1966.80`.

Internally, the script converts each validated amount to integer cents and then adds integers. It does not sum binary floating-point values. [Python's Decimal documentation](https://docs.python.org/3/library/decimal.html) explains why decimal inputs need careful representation.

## 3. Classify before interpreting

Assign transfers a distinct label such as `transfer`, and include them when checking your full-file total. A transfer out of one of your own accounts is not necessarily an expense. If you combine checking and credit-card records, counting both card purchases and the card payment as spending double-counts the same money. Decide which rows represent spending before making an expense-only view.

To see gross purchases and refunds separately, give refunds a separate category such as `grocery_refund`. To see net grocery outflow, use `groceries` for both, as above. Neither labeling choice is automatic.

## 4. Fail visibly and reconcile

Run the report on your copy. A date such as `2027-02-29`, a value such as `$1,200.00`, or a blank amount stops the report with the offending record number. No partial report is printed. Fix the input using the bank's documented format; do not silently replace failed amounts with zero.

Check that the category totals sum to the original export's signed total. Where the export covers exactly the statement period and its balance convention matches, also check `opening balance + signed movements = closing balance`. A credit-card statement may use a different balance sign. An unexplained difference means the report is not ready to use.

If you save output with shell redirection, use a new filename and never redirect onto your input. The shell can truncate a file before Python reads it.

## Optional ready-made product

Maker disclosure: we make [Bank CSV to Monthly Budget Report](https://payhip.com/b/DxPfZ). It is an optional paid packaged alternative. This guide's local report is complete without buying it; consult the listing for the paid product's exact input requirements and scope.
