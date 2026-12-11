---
description: Build the weekly order summary from data/orders_*.csv into reports/weekly-summary.md
allowed-tools: Read, Write, Bash(python:*), Task
---
Run the weekly report for the bakery.

1. Ask the `order-checker` subagent to check every `data/orders_*.csv` and return its list of problems.
2. Read the CSVs. Compute total revenue (qty x unit_price), top 3 items by quantity, and revenue by channel.
3. Write `reports/weekly-summary.md` with those numbers, then a section "Needs a human look" listing the checker's problems (write "None" if there are none).
4. Reply with the path of the file and the total revenue, nothing else.
