# Runbook (sample: Maple Street Bakery, demo)

## Normal week
1. Monday 7:00 AM the scheduled job runs `claude -p "/weekly-report"`.
2. It writes `reports/weekly-summary.md` and a log in `reports/run.log`.
3. Read the "Needs a human look" section. Fix source CSVs by hand if needed, then rerun.

## If something goes wrong
| Symptom | Likely cause | Fix |
|---|---|---|
| No new report file | Job did not run (PC off, task disabled) | Run `claude -p "/weekly-report"` by hand; check the scheduler |
| "Not logged in" in run.log | Claude login expired | Run `claude` once in a terminal and log in again |
| Report says a file is unreadable | CSV open in Excel or wrong columns | Close it, check the 6 column names in CLAUDE.md |
| Command blocked by block_deletes.py | Claude tried to delete outside the folder | Working as intended. Read the message; fix the prompt if it keeps happening |
| Numbers look wrong | Bad rows in the CSV | Open "Needs a human look"; correct the CSV, rerun |

## Changing the job
Edit `CLAUDE.md` (rules) or `.claude/commands/weekly-report.md` (steps), then rerun and compare the report. Keep the hook and deny list as they are unless you know why.

## Rolling back
Everything is plain text. Copy the folder before big edits, or use git.

## GitHub Actions note
The workflow in `.github/workflows/` runs on a schedule. A runner has no login, so it needs `CLAUDE_CODE_OAUTH_TOKEN` (made with `claude setup-token`) saved as a repository secret. Without it the workflow runs only the free checks (hook test and file checks).
