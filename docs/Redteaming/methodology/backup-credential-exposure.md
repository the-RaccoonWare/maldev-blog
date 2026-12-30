# Credential Exposure in Backups

An encrypted configuration and an independently usable recovery key can land in the same backup. Check effective permissions on both objects, including inherited access and restore destinations.

## Effective access

Use a sanitized access review. Each row represents one role and one recovery set. `recover` means the role can recover the value independently from that export. A reference to a separately protected key does not qualify.

```bash
head recovery.jsonl
```

```json
{"role":"support","read":true,"recover":false}
{"role":"reader","read":true,"recover":true}
{"role":"reviewer","read":true,"recover":null}
```

```bash
jq -r '
  if .read == true and .recover == true then
    [.role, "combined access"]
  elif (.read|type) != "boolean" or
       (.recover|type) != "boolean" then
    [.role, "unknown"]
  else empty end | @tsv
' recovery.jsonl
```

```text
reader     combined access
reviewer   unknown
```

Avoid `// false` for missing permissions. An incomplete review would look like an explicit denial.

## Validate the finding

| Claim | Evidence |
| --- | --- |
| Exposure | Same role can access the settings and recover the credential. |
| Retrieval | Audit records tie an export or restore to a principal and recovery-set version. |
| Use | Authentication telemetry shows the service identity in an unexpected context. |

A private copy of an exported key can leave the key service's audit trail silent. Check the export destination and subsequent authentication independently. Keep raw credentials out of the audit dataset.

[Credentials In Files](https://attack.mitre.org/techniques/T1552/001/) · [Valid Accounts](https://attack.mitre.org/techniques/T1078/) · [Secrets Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
