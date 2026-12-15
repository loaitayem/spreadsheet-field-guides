# Calculate habit completion without counting future days or nonexistent dates

If you have completed a habit twice in the first three days of February, your completion rate is not `2 / 28`. For a daily habit it is `2 / 3`, or **66.67%**. Future days are not missed opportunities.

You also need to decide whether a planned rest day belongs in the denominator. This guide makes that choice visible with a Planned column. It builds one month for one habit; duplicate the sheet for other habits or months.

## 1. Set the month and the observation date

In a blank sheet, enter these controls:

| Cell | Value |
|---|---|
| H1 | Year |
| I1 | `2028` |
| H2 | Month |
| I2 | `2` |
| H3 | As of |
| I3 | `=DATE(2028,2,3)` |

Use a four-digit year and a month number from 1 to 12. The as-of date makes your report reproducible; you can replace it with `=TODAY()` when you want it to move with the calendar. An as-of date after the displayed month counts the whole month; one before it counts no days.

Put `Date`, `Planned`, `Done`, `Eligible`, `Credited`, `Check` in A1:F1.

## 2. Generate only real calendar dates

Enter this in A2 and fill down through A32:

```excel
=IF(ROW()-1<=DAY(DATE($I$1,$I$2+1,0)),DATE($I$1,$I$2,ROW()-1),"")
```

Format column A as dates. The expression `DATE(year,month+1,0)` means the last day of the chosen month. In February 2028 there are 29 dates; the last two rows are blank. Change the year to 2027 and there should be 28 dates. This avoids turning February 30 into a March date. See Microsoft's [DATE documentation](https://support.microsoft.com/en-us/excel/functions/date-function).

In B2 enter the following and fill down through B32:

```excel
=IF(A2="","",1)
```

This schedules every real day. Replace a particular day's Planned value with numeric `0` if it was a planned rest day, or `1` if scheduled. For a habit that starts mid-month, set earlier days to `0`. Decide the schedule in advance; deleting failed days from the plan afterward inflates the score.

## 3. Record outcomes and separate the denominator

Enter numeric `1` in column C for done, `0` for not done, or leave it blank. A blank on an eligible past day counts as not done. Use data validation to allow only whole numbers 0 and 1 in B and C; the check formula below also catches many paste mistakes.

In D2, then fill down through D32:

```excel
=IF(A2="","",IF(AND(A2<=$I$3,B2=1),1,0))
```

In E2, then fill down through E32:

```excel
=IF(A2="","",IF(AND(D2=1,C2=1),1,0))
```

In F2, then fill down through F32:

```excel
=IF(A2="",IF(C2="","","Check input"),IF(AND(ISNUMBER(B2),OR(B2=0,B2=1),OR(C2="",AND(ISNUMBER(C2),OR(C2=0,C2=1)))),"","Check input"))
```

Put `Completion` in H5 and this in I5; format I5 as a percentage with two decimals:

```excel
=IF(COUNTIF(F2:F32,"Check input")>0,"Check input",IF(SUM(D2:D32)=0,"",SUM(E2:E32)/SUM(D2:D32)))
```

No eligible days produces a blank, not an artificial 0% or 100%. An invalid Done value such as `2` or text `yes` produces `Check input`; numeric 0 and 1 are required. Input on a nonexistent calendar day is also flagged. Correct errors rather than ignoring the flag.

## 4. Verify four cases

With February 2028 and the as-of date February 3, enter `1, 0, 1` in C2:C4:

| Change | Eligible | Credited | Result |
|---|---:|---:|---:|
| All three days planned | 3 | 2 | 66.67% |
| Set February 2 Planned to 0 | 2 | 2 | 100.00% |
| Also enter 1 on February 10 | 2 | 2 | 100.00%; future day excluded |
| Change as-of to January 31 | 0 | 0 | blank |

Reset February 2 Planned to 1 for the daily-habit example. Blanks on eligible days count in the denominator; changing a miss to blank must not improve the percentage. Check these cases in your own spreadsheet program before relying on it. English formula names and comma separators are shown; locale settings may differ. No interactive Excel or Google Sheets verification is claimed here.

## Optional annual workbook

Maker disclosure: we make [Annual Habit Tracker](https://loaitayem.gumroad.com/l/wzmjkk), a paid workbook for up to 30 habits over 12 months. Its published rule uses **elapsed calendar days**, with blanks counted as 0 and streaks reset each month; it does not claim the optional rest-day denominator used in this free guide. Read the listing's formula-testing and spreadsheet-application limitations before buying. You can use the complete one-month method above without it.
