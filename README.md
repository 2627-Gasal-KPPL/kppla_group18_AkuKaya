### AkuKaya

A simple expense tracker for the terminal. Add your expenses, see the list, check the total, search by category, filter by date, and delete a wrong entry. Your data is saved in a file, so it is still there next time

| NRP | Name |
|:---:|------|
| 5025251210 | Fany Haikal Ahmad |
| 5025251206 | Rexa Matutu Harsaputra |

## How to Run

Needs Python 3.10 or newer. No other packages are needed.

From the root of the repository:

```
python src/akukaya.py
```

On some systems the command is `python3`.

## Commands

| Command | What it does |
|---------|--------------|
| `add <amount> <category> [note]` | Add an expense |
| `list` | Show all expenses |
| `total` | Show the total of all expenses |
| `search <category>` | Show expenses in one category |
| `filter <date> [end-date]` | Show expenses on one date, or from a date to an end date (`YYYY-MM-DD`) |
| `delete <number>` | Delete the expense with that number |
| `help` | Show the list of commands |
| `exit` | Close the app |

Data is saved to `expenses.json` in the root of the repository after each change.

## Documents

| File | Step |
|------|------|
| `docs/01_plan.md` | Plan |
| `docs/02_requirements.md` | Requirements |
| `docs/03_use_case/` | Use case diagram and descriptions |
| `docs/04_design.md` | Design |
| `src/akukaya.py` | Code |

## Live Demo

https://drive.google.com/file/d/1AyTRuoSzNjbUXxS-UvL9v_wqKHp7UwJ9/view?usp=drive_link

## File PPT

https://drive.google.com/file/d/1PsQwTS6a6WDAAXZbyc9qoH_z4toStfz-/view?usp=drive_link
