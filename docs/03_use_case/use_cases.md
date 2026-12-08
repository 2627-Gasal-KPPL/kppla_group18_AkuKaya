# Use Cases: AkuKaya

![Use case diagram](use_case_diagram.png)

The only actor is the **user**. There are six use cases.

| Use case | Command | Requirement |
|----------|---------|-------------|
| UC1: Add Expense | `add <amount> <category> [note]` | R1, R5 |
| UC2: List Expenses | `list` | R2 |
| UC3: View Total | `total` | R3 |
| UC4: Search by Category | `search <category>` | R4 |
| UC5: Delete Expense | `delete <number>` | R6, R5 |
| UC6: Filter by Date | `filter <date> [end-date]` | R7 |

R5 (saving and loading data) is not a separate use case. It happens automatically: data is loaded when the app starts, and saved after every change (UC1 and UC5).

## UC1: Add Expense

- **Actor:** User
- **Requirement:** R1, R5
- **Main steps:**
  1. User types `add <amount> <category> [note]`, for example `add 15000 food lunch`
  2. App checks the amount
  3. App saves the new expense with today's date to `expenses.json`
  4. App shows "Expense <n> added: <amount> (<category>) - <note>"
- **Wrong input:**
  - No amount or no category: app shows "Usage: add <amount> <category> [note]"
  - Amount is not a whole number (for example `abc` or `1.5`): app shows "Amount must be a whole number."
  - Amount is zero or negative: app shows "Amount must be greater than zero."
  - Amount is more than Rp1.000.000.000: app shows "Amount is too large (maximum Rp1.000.000.000)."

## UC2: List Expenses

- **Actor:** User
- **Requirement:** R2
- **Main steps:**
  1. User types `list`
  2. App reads all expenses
  3. App shows a table with number, date, category, amount, and note
- **Wrong input:**
  - No expenses yet: app shows "No expenses recorded yet."
  - Extra text after the command: app shows "Usage: list"

## UC3: View Total

- **Actor:** User
- **Requirement:** R3
- **Main steps:**
  1. User types `total`
  2. App adds up the amount of all expenses
  3. App shows "Total: <amount> (<n> expenses)"
- **Wrong input:**
  - No expenses yet: app shows "No expenses recorded yet."
  - Extra text after the command: app shows "Usage: total"

## UC4: Search by Category

- **Actor:** User
- **Requirement:** R4
- **Main steps:**
  1. User types `search <category>`, for example `search food`
  2. App finds all expenses in that category, ignoring upper and lower case
  3. App shows them in the same table as `list`, with their original numbers, and the number of matches
- **Wrong input:**
  - No category, or more than one word: app shows "Usage: search <category>"
  - No expense in that category: app shows "No expenses found in category: <category>"

## UC5: Delete Expense

- **Actor:** User
- **Requirement:** R6, R5
- **Main steps:**
  1. User types `delete <number>`, where the number is the one shown by `list`, for example `delete 2`
  2. App checks that the number is in the list
  3. App removes the expense and saves the change to `expenses.json`
  4. App shows "Expense <n> deleted: <amount> (<category>) - <note>"
  5. The remaining expenses are numbered again
- **Wrong input:**
  - No number, or more than one: app shows "Usage: delete <number>"
  - Not a number (for example `abc`): app shows "Please enter a number."
  - Number is zero, negative, or bigger than the number of expenses: app shows "Expense not found."
  - No expenses yet: app shows "No expenses recorded yet."
- **Note:** In every wrong-input case, no expense is deleted.

## UC6: Filter by Date

- **Actor:** User
- **Requirement:** R7
- **Main steps:**
  1. User types `filter <date> [end-date]`, with dates in the format `YYYY-MM-DD`. For one day: `filter 2026-12-06`. For a range: `filter 2026-12-01 2026-12-31`
  2. App checks the dates
  3. App finds the expenses on that date, or from the first date to the end date (both days included)
  4. App shows them in the same table as `list`, with their original numbers, and the number of matches
- **Wrong input:**
  - No date, or more than two dates: app shows "Usage: filter <date> [end-date]"
  - Date is not in the format `YYYY-MM-DD`, or is not a real date (for example `06-12-2026` or `2026-13-45`): app shows "Invalid date. Use the format YYYY-MM-DD."
  - End date is before the first date: app shows "End date cannot be before the start date."
  - No expense on that date or in that range: app shows "No expenses found for that date." or "No expenses found in that date range."
