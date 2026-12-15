# Find duplicate bank CSV transactions without deleting real purchases

Two same-day bus fares can be real. Two identical exports of the same fare can be an accidental duplicate. A rule based only on date and amount cannot distinguish them.

The useful first step is a **review report**, followed by a decision supported by transaction identifiers or the original statement. This guide gives you that report and a controlled way to remove confirmed copies.

## 1. Define what “duplicate” means

Start with one unchanged CSV export. Do not combine pending and posted transactions until you understand how the bank changes their identifiers. If you combine two overlapping downloads, retain the source filenames separately so you can trace each candidate back to its origin.

An exact repeated row is a candidate, not proof. A bank may omit unique identifiers or emit two identical legitimate purchases. Conversely, the same transaction can have slightly different text in different exports and escape an exact-match check.

## 2. Run a report that preserves every row

Download the repository and run this from its directory:

```sh
python3 tools/review_duplicates.py examples/overlap.csv
```

The [complete script](../../tools/review_duplicates.py) reads UTF-8 comma-delimited CSV, checks that each record has the header's number of fields, groups identical parsed records, and prints only record positions and counts. It does not edit or delete your file and does not print transaction values.

The [sample](../../examples/overlap.csv) contains four transactions. Records 3 and 4 are identical; record 5 has the same date, description and amount but a different reference. Expected output:

```json
{
  "data_records": 4,
  "identical_record_groups": [[3, 4]],
  "extra_copies_if_confirmed": 1,
  "rows_deleted": 0
}
```

Record numbers include the header as record 1. They are CSV record positions, not necessarily text-editor line numbers: a quoted field can contain a newline. Run this on the unmodified file you intend to inspect; sorting or filtering it afterward changes the positions.

## 3. Resolve one candidate group at a time

For each reported group, check the statement and any stable transaction identifier. Confirm whether both copies came from the same account and the same transaction. Never treat an identifier as globally unique across different banks or accounts.

In this fictional example, suppose the statement confirms one fare under reference `000043` and another under `000046`. Then one of records 3 and 4 is redundant; record 5 stays. If that evidence is absent, keep both candidate rows and label the issue unresolved.

In a working spreadsheet copy, add an `action` column and mark only the confirmed surplus record `remove`. Keep an audit note with its original record number, evidence and reason. Filter to `keep`, copy to a new sheet and export a new CSV. Preserve the untouched export and the audit copy. Import references as text so their leading zeros survive.

## 4. Check the deletion mathematically

The sample's original signed total is `-34.10`. Removing one confirmed `-3.20` duplicate should leave three transactions totaling `-30.90`:

```text
output total = input total - removed total
             = -34.10 - (-3.20)
             = -30.90
```

Also check `4 input rows = 3 retained + 1 removed`. A matching equation proves that the edit was executed as planned; the statement evidence proves whether that plan was justified. Both checks matter.

Run the report again on the new file. An empty repeated-record list means no **exact** duplicates remain; it does not prove the absence of altered or incomplete duplicates. The parser's behavior follows [Python's CSV documentation](https://docs.python.org/3/library/csv.html).

## Optional help with a file

Maker disclosure: we offer [One-File CSV Cleanup](https://payhip.com/b/HNqL6), an optional paid service using AI. It refuses files containing bank/card numbers, passwords, identity numbers or other people's personal data. Check its current scope, file limits and privacy instructions before ordering; do not assume an unredacted bank export is eligible. The review and cleanup method above is free, and you should not post private transaction files in public comments or repository issues.
