# Privileged Group Membership Changes

Filter on `TargetSid` for the local Administrators group. `MemberSid` identifies the principal that gained access. `SubjectUserSid` identifies the account that made the change.

## Local Administrators

```powershell
$f = @{
    Path = '.\Security.evtx'
    ProviderName = 'Microsoft-Windows-Security-Auditing'
    Id = 4732,4733
}
Get-WinEvent -FilterHashtable $f -Oldest | ForEach-Object {
    $d = @{}
    foreach ($n in ([xml]$_.ToXml()).Event.EventData.Data) {
        $d[$n.GetAttribute('Name')] = $n.InnerText
    }
    if ($d.TargetSid -eq 'S-1-5-32-544') {
        [pscustomobject]@{
            Record = $_.RecordId
            Event = $_.Id
            Actor = $d.SubjectUserSid
            Member = $d.MemberSid
            Logon = $d.SubjectLogonId
        }
    }
}
```

Use the subject logon ID to pivot to the actor's logon on the same host and boot. It belongs to the account that changed the group.

## Replay the audit trail

`groups.jsonl` uses short labels for the two identity fields. Keep the public well-known SID for the target.

```bash
jq -r '
  select(.TargetSid == "S-1-5-32-544")
  | select(.id == 4732 or .id == 4733)
  | [.id, .SubjectUserSid, .MemberSid] | @tsv
' groups.jsonl
```

```text
4732   operator   tester
4733   reviewer   tester
```

A current group listing misses the temporary membership. Check the member's logons during the interval separately. These event IDs cover security-enabled local groups. Global and universal groups use different IDs.

[4732](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4732) · [4733](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4733) · [Well-known SIDs](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-identifiers) · [T1098.007](https://attack.mitre.org/techniques/T1098/007/)
