# Creates a hidden weekly task (Mondays 7:00 AM). Run once in PowerShell from the kit folder.
$dir = (Get-Location).Path
$cmd = "claude -p `"/weekly-report`" >> `"$dir\reports\run.log`" 2>&1"
$action = New-ScheduledTaskAction -Execute "conhost.exe" -Argument "--headless cmd.exe /c $cmd" -WorkingDirectory $dir
$trigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Monday -At 7:00AM
Register-ScheduledTask -TaskName "BakeryWeeklyReport" -Action $action -Trigger $trigger -Description "Sample: weekly bakery report"
