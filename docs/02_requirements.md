# Requirements: AkuKaya

## What the App Must Do

| ID | Requirement |
|----|-------------|
| R1 | User can add an expense with an amount, a category, and an optional note |
| R2 | User can see a list of all expenses |
| R3 | User can see the total of all expenses |
| R4 | User can search expenses by category |
| R5 | Expenses are saved to `expenses.json` and loaded again when the app starts |
| R6 | User can delete an expense by its number |
| R7 | User can filter expenses by a date or by a range of dates |

## Notes

- Each expense gets the date it was added automatically. The user does not type it.
- Dates use the format `YYYY-MM-DD`, for example `2026-12-06`.
- A date range includes both its first and last day.
- The number of an expense is the number shown in the list. After an expense is deleted, the remaining expenses are numbered again.
- A change made by R6 is saved the same way as in R5.
- Amounts are whole numbers in Rupiah.
- Categories are not case sensitive: `Food` and `food` are the same category.
- Wrong input is described in the use cases (`03_use_case/use_cases.md`) and checked in the tests.

## Out of Scope

Editing an expense, exporting data, charts, and multiple users are not part of this version.
