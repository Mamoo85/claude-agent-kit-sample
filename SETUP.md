# Setup (sample: Maple Street Bakery, demo)

Time: about 10 minutes. You need Claude Code installed and logged in, and Python 3.

1. Put this folder anywhere, for example `Documents/bakery-agent`.
2. Open a terminal in the folder.
3. Check the safety hook works: `python tests/test_hook.py` (you should see ALL PASS).
   On Linux or Mac, if `python` is not found, use `python3` and change `python` to `python3` in `.claude/settings.json`.
4. Run Claude Code once in this folder interactively and accept the trust prompt (otherwise the allow list is ignored). Then run the job by hand: `claude -p "/weekly-report"`.
5. Open `reports/weekly-summary.md`.

## What each file does
- `CLAUDE.md`: the standing instructions Claude reads every time.
- `.claude/settings.json`: what Claude may and may not do, plus the safety hook.
- `.claude/hooks/block_deletes.py`: blocks any delete command aimed outside this folder.
- `.claude/commands/weekly-report.md`: the `/weekly-report` command.
- `.claude/agents/order-checker.md`: the helper that checks the CSVs first.
- `scheduling/`: the weekly schedule for Windows, Linux/Mac, or GitHub Actions.

## Make it run every Monday
- Windows: run `scheduling/windows_task.ps1` once (it creates a hidden weekly task).
- Linux/Mac: add the line in `scheduling/weekly.cron` with `crontab -e` (edit the folder path).
- GitHub: `.github/workflows/weekly-report.yml` (see RUNBOOK.md for the login step).
