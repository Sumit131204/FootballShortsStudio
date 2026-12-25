param([Parameter(Mandatory)][ValidateSet('Enable','Disable','Run','Status')]$Action)
$ErrorActionPreference='Stop'
$name='FootballShortsStudio-Analytics'
$root=Split-Path $PSScriptRoot
$python=Join-Path $root '.venv\Scripts\python.exe'
switch ($Action) {
    'Enable' {
        $task=Get-ScheduledTask -TaskName $name -ErrorAction SilentlyContinue
        $user=[System.Security.Principal.WindowsIdentity]::GetCurrent().Name
        $principal=New-ScheduledTaskPrincipal -UserId $user -LogonType Interactive -RunLevel Limited
        $job=New-ScheduledTaskAction -Execute $python -Argument 'scripts\channel.py monitor' -WorkingDirectory $root
        $start=(Get-Date).Date.AddMinutes(3).AddSeconds(30)
        while ($start -le (Get-Date)) {$start=$start.AddMinutes(15)}
        $trigger=New-ScheduledTaskTrigger -Once -At $start -RepetitionInterval (New-TimeSpan -Minutes 15)
        $settings=New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -MultipleInstances IgnoreNew -ExecutionTimeLimit (New-TimeSpan -Hours 2)
        if ($task -and ($task.Actions.Execute -ne $python -or $task.Actions.Arguments -notin @('scripts\channel.py sync','scripts\channel.py monitor'))) {throw 'Unexpected existing task'}
        Register-ScheduledTask -TaskName $name -Trigger $trigger -Principal $principal -Action $job -Settings $settings -Description 'Local due check and read-only YouTube collection' -Force
    }
    'Disable' {Disable-ScheduledTask -TaskName $name}
    'Run' {Start-ScheduledTask -TaskName $name}
    'Status' {Get-ScheduledTask -TaskName $name; Get-ScheduledTaskInfo -TaskName $name}
}
