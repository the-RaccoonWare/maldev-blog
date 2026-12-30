# Persistence via Group Policy

A setting returns after a policy refresh. Check which GPO applied, whether its scope changed and which version the client received.

## Group Policy changes

```bat
gpresult /scope computer /r
```

Read event 5136 from an exported domain controller Security log. Directory Service Changes auditing and an applicable SACL are required.

```powershell
$f = @{ Path='.\Security.evtx'; Id=5136 }
Get-WinEvent -FilterHashtable $f -Oldest | ForEach-Object {
    $d = @{}
    foreach ($n in ([xml]$_.ToXml()).Event.EventData.Data) {
        $d[$n.GetAttribute('Name')] = $n.InnerText
    }
    $attr = $d.AttributeLDAPDisplayName
    if ($attr -in 'gPLink','gPOptions','versionNumber') {
        [pscustomobject]@{
            Record = $_.RecordId
            Object = $d.ObjectGUID
            Op = $d.OpCorrelationID
            Attribute = $attr
            Change = $d.OperationType
        }
    }
}
```

* `gPLink` — check the object holding the link. A scope change can affect new clients without a new GPO version.
* `gPOptions` — check changes to inheritance.
* `versionNumber` — confirm the object class and compare the directory version with the policy files in SYSVOL.

## Pair the value changes

A replacement may generate two events. Normalize the field names and operation labels in `policy.jsonl` for one controller. Group by operation, object and attribute. Keep records with missing correlation IDs separate.

```bash
jq -sr '
  map(select(.op != null and .op != "")) |
  group_by([.op,.object,.attr])[] |
  [.[0].attr, (map(.change) | join(" -> "))] | @tsv
' policy.jsonl
```

```text
gPLink   delete -> add
```

This is one candidate replacement. Verify the values, policy files and client processing history before concluding persistence.

[gpresult](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpresult) · [5136](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-5136) · [T1484.001](https://attack.mitre.org/techniques/T1484/001/)
