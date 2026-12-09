# Design: AkuKaya

## Commands

| Command | What it does | Example |
|---------|--------------|---------|
| `add <amount> <category> [note]` | Add a new expense with today's date | `add 15000 food lunch` |
| `list` | Show all recorded expenses in a table | `list` |
| `total` | Show the total amount and count of all expenses | `total` |
| `search <category>` | Find expenses matching a category (case-insensitive) | `search food` |
| `delete <number>` | Delete an expense by its list number | `delete 2` |
| `filter <date> [end-date]` | Filter expenses by a single date or date range (`YYYY-MM-DD`) | `filter 2026-12-01 2026-12-31` |
| `exit` | Close the application | `exit` |

## Data Storage

Expenses are saved automatically to `expenses.json` whenever an expense is added or deleted, and loaded when the application starts. Each record stores the date, amount, category, and an optional note (defaulting to an empty string if omitted):

```json
[
  {
    "date": "2026-12-06",
    "amount": 15000,
    "category": "food",
    "note": "lunch"
  },
  {
    "date": "2026-12-07",
    "amount": 50000,
    "category": "transport",
    "note": ""
  }
]
```

## Code Structure

| Function | Job | Req |
|----------|-----|-----|
| `load_expenses()` | Read `expenses.json` when the app starts (creates empty list if file does not exist) | R5 |
| `save_expenses()` | Write the current list of expenses to `expenses.json` | R5 |
| `add_expense()` | Validate amount, append new expense with today's date, and trigger save | R1, R5 |
| `list_expenses()` | Display all expenses in a formatted table (number, date, category, amount, note) | R2 |
| `view_total()` | Calculate and display the sum of all expense amounts and total count | R3 |
| `search_category()` | Filter and display expenses matching the given category (case-insensitive) | R4 |
| `delete_expense()` | Validate list number, remove the corresponding expense, and trigger save | R6, R5 |
| `filter_by_date()` | Validate date format (`YYYY-MM-DD`) and display expenses within the given date/range | R7 |
| `main()` | Run the main CLI loop, parse user input, and route commands | - |