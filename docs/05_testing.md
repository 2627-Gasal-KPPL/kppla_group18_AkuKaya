# Testing: AkuKaya

## Test Cases (Run 1)

| ID | Req | Input | Expected Result | Actual Result | Result |
|----|-----|-------|-----------------|---------------|--------|
| T1 | R1 | `add 15000 food lunch` | Expense 1 added: Rp15.000 (food) - lunch | Expense 1 added: Rp15.000 (food) - lunch | Pass |
| T2 | R1 | `add 50000 transport` | Expense 2 added: Rp50.000 (transport) | Expense 2 added: Rp50.000 (transport) | Pass |
| T3 | R1 | `add` | Error: "Usage: add `<amount>` `<category>` [note]" | Usage: add `<amount>` `<category>` [note] | Pass |
| T4 | R1 | `add abc food` | Error: "Amount must be a whole number." | Amount must be a whole number. | Pass |
| T5 | R1 | `add 0 food` | Error: "Amount must be greater than zero." | Amount must be greater than zero. | Pass |
| T6 | R1 | `add 1500000000 food` | Error: "Amount is too large (maximum Rp1.000.000.000)." | Amount is too large (maximum Rp1.000.000.000). | Pass |
| T7 | R2 | `list` | Table showing all recorded expenses (No, Date, Category, Amount, Note) | Formatted table displayed with expenses 1 and 2 | Pass |
| T8 | R2 | `list` (when empty) | Error: "No expenses recorded yet." | No expenses recorded yet. | Pass |
| T9 | R2 | `list extra` | Error: "Usage: list" | Usage: list | Pass |
| T10 | R3 | `total` | Total: Rp65.000 (2 expenses) | Total: Rp65.000 (2 expenses) | Pass |
| T11 | R3 | `total extra` | Error: "Usage: total" | Usage: total | Pass |
| T12 | R4 | `search FOOD` | Table showing matching expenses in category `food` (case-insensitive) | Table with expense 1 and "1 expense(s) in category 'food'." | Pass |
| T13 | R4 | `search clothes` | Error: "No expenses found in category: clothes" | No expenses found in category: clothes | Pass |
| T14 | R4 | `search` | Error: "Usage: search `<category>`" | Usage: search `<category>` | Pass |
| T15 | R5 | Restart app (`python src/AkuKaya.py`) | Previously added expenses are loaded automatically from `expenses.json` | Data loaded properly when running `list` | Pass |
| T16 | R6 | `delete 2` | Expense 2 deleted: Rp50.000 (transport) | Expense 2 deleted: Rp50.000 (transport) | Pass |
| T17 | R6 | `delete abc` | Error: "Please enter a number." | Please enter a number. | Pass |
| T18 | R6 | `delete 99` | Error: "Expense not found." | Expense not found. | Pass |
| T19 | R7 | `filter 2026-12-12` | Table showing expenses on `2026-12-12` | Unknown command: filter. Type 'help' to see the commands. | Fail |
| T20 | R7 | `filter 2026-12-01 2026-12-31` | Table showing expenses in the date range | Unknown command: filter. Type 'help' to see the commands. | Fail |

## Run 2 (after implementing `filter` for R7)

| ID | Req | Input | Expected Result | Actual Result | Result |
|----|-----|-------|-----------------|---------------|--------|
| T19 | R7 | `filter 2026-12-12` | Table showing expenses on `2026-12-12` | Table with matching expenses and "1 expense(s) found." | Pass |
| T20 | R7 | `filter 2026-12-01 2026-12-31` | Table showing expenses in the date range | Table with matching expenses and "1 expense(s) found." | Pass |
| T21 | R7 | `filter` | Error: "Usage: filter `<date>` [end-date]" | Usage: filter `<date>` [end-date] | Pass |
| T22 | R7 | `filter 12-12-2026` | Error: "Invalid date. Use the format YYYY-MM-DD." | Invalid date. Use the format YYYY-MM-DD. | Pass |
| T23 | R7 | `filter 2026-12-31 2026-12-01` | Error: "End date cannot be before the start date." | End date cannot be before the start date. | Pass |
| T24 | R7 | `filter 2025-01-01` | Error: "No expenses found for that date." | No expenses found for that date. | Pass |


## Summary

* **Total Test Cases:** 24
* **Run 1:** 18 Pass, 2 Fail (`T19` and `T20` failed because `filter` was not yet implemented).
* **Run 2:** All 24 Pass (re-tested `T19`–`T20` and added wrong-input checks `T21`–`T24` for R7).