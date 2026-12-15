# Build a reading log that counts books finished in the right month and year

A monthly reading count should not include books you only started, books on your wish list or January completions from a different year. You can avoid those mistakes with one row per reading and a date-range formula.

This guide builds a small log from an empty spreadsheet. It needs no template purchase, macros or book-service account.

## 1. Create the log

Name the first sheet `Books`. Put these headers in row 1:

| Column | Header | Meaning |
|---|---|---|
| A | Title | Book name |
| B | Status | `To read`, `Reading`, `Finished`, or `Stopped` |
| C | Started | Actual start date, if known |
| D | Finished | Actual completion date; blank until finished |
| E | Rating | Optional personal rating, 1–5 |

Use a dropdown for Status to prevent variants such as `Finish` or `Completed`. Use one row per reading, including rereads if you want to count rereads. That choice means the count measures completed readings, not unique titles. Keep audiobook duration separate from printed page counts if you add either later.

## 2. Enter a small example with real date values

These book titles are fictional. Use the formulas below in the date cells rather than typing ambiguous dates. Format columns C and D as dates after entering them.

| Row | Title | Status | Started | Finished | Rating |
|---|---|---|---|---|---|
| 2 | The Quiet Observatory | Finished | `=DATE(2026,12,28)` | `=DATE(2027,1,2)` | 4 |
| 3 | A Map of Small Roads | Finished | `=DATE(2027,1,4)` | `=DATE(2027,1,31)` | 5 |
| 4 | Winter Notebook | Finished | `=DATE(2027,1,20)` | `=DATE(2027,2,1)` | 3 |
| 5 | River Questions | Reading | `=DATE(2027,1,10)` | leave blank | leave blank |
| 6 | Last Year's Garden | Finished | `=DATE(2026,1,1)` | `=DATE(2026,1,15)` | 4 |

Do not put the literal words “leave blank” in the cells. Clear them. `DATE(year,month,day)` makes a numeric spreadsheet date; it avoids the day/month ambiguity of a string such as `01/02/2027`. Microsoft's [DATE reference](https://support.microsoft.com/en-us/excel/functions/date-function) documents how it constructs dates.

## 3. Count a half-open date range

Create a second sheet named `Summary`. Put `Month` in A1 and `Finished` in B1. In A2 enter:

```excel
=DATE(2027,1,1)
```

In B2 enter:

```excel
=COUNTIFS(Books!$B$2:$B$1000,"Finished",Books!$D$2:$D$1000,">="&A2,Books!$D$2:$D$1000,"<"&DATE(YEAR(A2),MONTH(A2)+1,1))
```

It counts a row only when Status is `Finished` and its finish date is on or after the month's first day but before the next month's first day. January's answer is **2**. The February 1 finish is excluded, the unfinished row is excluded, and January of the previous year is excluded.

In A3 enter the following, then fill A3 down through A13:

```excel
=DATE(YEAR(A2),MONTH(A2)+1,1)
```

Fill B2 down through B13. Format A2:A13 as `mmm yyyy`. February's count is **1**, the remaining ten months are **0**, and `=SUM(B2:B13)` is **3**. You can select the two columns and insert a column chart.

## 4. Catch common mistakes before trusting the chart

- A finish date that looks correct may be stored as text. In an empty cell, `=ISNUMBER(Books!D2)` should return TRUE for the example date.
- A row marked Finished with no finish date is incomplete and will not count. Filter for that combination and repair it from your own record; do not invent a date.
- If there are more than 999 log rows, extend **all three** ranges together. COUNTIFS requires matching range sizes.
- Regional settings may require semicolons instead of commas between function arguments. The examples use English function names.
- Do not count January by month number alone; it combines January across every year.

Microsoft's [COUNTIFS reference](https://support.microsoft.com/en-us/excel/functions/countifs-function) describes the multiple-condition behavior. The formulas here have worked expected values for you to check; this publication does not claim an interactive Excel or Google Sheets test.

## Optional workbook bundle

Maker disclosure: we make [Spreadsheet Starter Bundle 2](https://loaitayem.gumroad.com/l/umyyy). It includes an English reading log, an English annual habit tracker and a Spanish-language household budget workbook. Data entry is manual; it is not a book lookup or synchronization service. The free log above stands on its own. Read the listing's compatibility and testing limitations before choosing the paid bundle.
