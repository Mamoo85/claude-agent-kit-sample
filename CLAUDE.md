# Sample: Maple Street Bakery (demo)

This is a demo agent kit. The business is fictional. Job: every week, turn the order CSV files in `data/` into a short summary report.

## The one job
- Read every `data/orders_*.csv`. Columns: `order_id,date,item,qty,unit_price,channel`.
- Write `reports/weekly-summary.md`: total revenue, top 3 items by quantity, revenue by channel (counter, online, wholesale), and anything odd (negative qty, missing price, duplicate order_id).
- Money is in US dollars, two decimals. Do not guess missing numbers; list them under "Needs a human look".

## Rules
- Work only inside this folder. Never delete files. Never edit anything in `data/`.
- Only write to `reports/`.
- Keep the report under one page. Plain words, no jargon.
- If a file is missing or unreadable, say so in the report and carry on with the rest.

## Commands
- `/weekly-report` runs the whole job.
- The `order-checker` subagent checks the CSVs for problems before the report is written.
