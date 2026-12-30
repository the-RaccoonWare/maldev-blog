# Windows Persistence - Tasks, Services and Run Keys

A task can be updated, run and revert to its original definition between two inventory scans. Start with the Security log. Save the task XML privately.

## Scheduled Tasks

```powershell
$f = @{
    Path = '.\Security.evtx'
    ProviderName = 'Microsoft-Windows-Security-Auditing'
    Id = 4698,4699,4700,4701,4702
}
Get-WinEvent -FilterHashtable $f -Oldest | ForEach-Object {
    $data = @{}
    foreach ($n in ([xml]$_.ToXml()).Event.EventData.Data) {
        $data[$n.GetAttribute('Name')] = $n.InnerText
    }
    [pscustomobject]@{
        Record = $_.RecordId
        Event = $_.Id
        Task = $data.TaskName
        Actor = $data.SubjectUserSid
    }
}
```

| ID | Action | Detail |
| --- | --- | --- |
| 4698 | Created | Baseline XML in `TaskContent` |
| 4702 | Updated | New XML in `TaskContentNew` |
| 4700 / 4701 | Enabled / disabled | State transition |
| 4699 | Deleted | End of this registration |

Group by device and full task path. Split the timeline on deletion and recreation. Compare `Actions`, `Principals` and `Triggers` in consecutive definitions. A state change does not establish execution. Match task instances in the Task Scheduler operational log to process creation on the same device.

[4698](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4698) · [4702](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4702) · [T1053.005](https://attack.mitre.org/techniques/T1053/005/)

## Diff the task history

Use one ordered stream per device and task registration. In `tasks.jsonl`, `rev` labels a reviewed definition. The last row is a state change.

```json
{"t":0,"id":4698,"rev":"A"}
{"t":30,"id":4702,"rev":"B"}
{"t":90,"id":4702,"rev":"A"}
{"t":95,"id":4701}
```

```bash
jq -sr '
  map(select(.id == 4698 or .id == 4702)) as $r
  | range(1; $r|length) as $i
  | $r[$i-1] as $old | $r[$i] as $new
  | select($old.rev != $new.rev)
  | [$new.t, $old.rev, $new.rev] | @tsv
' tasks.jsonl
```

```text
30   A   B
90   B   A
```

The current definition matches the original. Check the 60-second interval in which B was active. Missing history before the first update leaves the earlier definition unknown.

## Services and logon entries

| Mechanism | Registration | Follow-up |
| --- | --- | --- |
| Service | Security 4697 | Compare the current image and service account against the installed values. |
| Run key | Sysmon 13 | Match the value change to process creation at a later logon. |
| Startup folder | Sysmon 11 | Resolve the shortcut target in the evidence copy. |

A legitimate installation event can predate an unauthorized service change. Confirm the effective configuration and execution history separately.

[4697](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4697) · [Sysmon](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon) · [T1543.003](https://attack.mitre.org/techniques/T1543/003/) · [T1547.001](https://attack.mitre.org/techniques/T1547/001/)
