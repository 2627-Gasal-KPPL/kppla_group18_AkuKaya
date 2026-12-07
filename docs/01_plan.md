# Project Plan: AkuKaya

## Problem and Users

Students often do not know where their money goes. Small daily purchases are easy to forget, so at the end of the month it is hard to see how much was spent and on what.

AkuKaya is a small expense tracker for the terminal. It is for students who use a laptop and want a quick way to write down each expense, see all of them, check the total, look at one category or one period, and remove an entry that was a mistake.

## Scope

The app has six features. Each one is a use case.

| Feature | Use case |
|---------|----------|
| Add an expense (amount, category, note) | UC1 |
| See the list of all expenses | UC2 |
| See the total of all expenses | UC3 |
| Search expenses by category | UC4 |
| Delete an expense by its number | UC5 |
| Filter expenses by a date or a date range | UC6 |

Data is saved to a file, so it is still there the next time the app starts.

note: editing an expense, exporting data, charts, and multiple users arent available.

## SDLC Method

Waterfall. The app is small and the features are clear from the start. We do each step once, in order: plan, requirements, use case, design, code, test. We only start a step when the one before it is finished, and we push each document to GitHub as soon as it is ready.

## Members and Tasks

| Member | Tasks |
|--------|-------|
| Fany Haikal Ahmad | Project plan, use case diagram, design, all code (the six commands and save/load), README, fixing bugs found in testing |
| Rexa Matutu  | Requirements, use case descriptions, all test cases, running the tests and reporting bugs to Member A, slides |

## Schedule

| Date (WIB) | Step | Output |
|------------|------|--------|
| Dec 6 | Plan, Requirements | `01_plan.md`, `02_requirements.md` |
| Dec 7 | Use Case, Design | `03_use_case/`, `04_design.md` |
| Dec 8-9 | Code | `src/akukaya.py`, `README.md` |
| Dec 10-11 | Test and fix bugs | `05_testing.md` |
| Dec 12-13 | Slides, rehearsal, final check | `slides.pdf` |
| Dec 14 | Submit | All files in the repository |
