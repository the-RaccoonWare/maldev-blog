# Field Notes

Explore eight investigations or [replay the samples](#replay-the-samples) with synthetic logs.

## Active Directory { .rw-notes }

* [DNS Hijacking via Dynamic Updates](Redteaming/active-directory/ad-integrated-dns.md#dns-hijacking-via-dynamic-updates)
    Did the server accept a change, or is a resolver still serving an old answer?
* [Persistence via Group Policy](Redteaming/active-directory/ad-adds-group-policy-objects.md#persistence-via-group-policy)
    Did a policy change its settings or its scope?
* [Privileged Group Membership Changes](Redteaming/active-directory/ad-adds-groups.md#privileged-group-membership-changes)
    Who added the member, and who removed them?

## Endpoint persistence { .rw-notes }

* [Windows Persistence](Redteaming/TTPs/persistence/windows-persistence.md#windows-persistence-tasks-services-and-run-keys)
    Can a task change and revert between inventory scans?
* [Linux Persistence](Redteaming/TTPs/persistence/linux-persistence.md#linux-persistence-systemd-cron-and-ssh)
    Did the schedule change, or did the same timer start a different workload?

## Network and application logs { .rw-notes }

* [Internal Proxy](Redteaming/TTPs/evasion/proxy-bypass.md#internal-proxy-request-correlation)
    Which client initiated a request that the proxy retried?
* [Credential Exposure in Backups](Redteaming/methodology/backup-credential-exposure.md)
    Can a single role recover both settings and credentials?
* [Runtime Data Manipulation](Redteaming/methodology/runtime-data-integrity.md)
    At which step did the displayed status diverge from the stored result?

## Replay the samples

[Download all eight samples (.zip)](assets/field-notes.zip){ .md-button .md-button--primary }

Extract the archive and run the checks from the directory containing `lab/`. You need a POSIX shell, `diff` and `jq` 1.7. The checks use synthetic data and run offline.

```bash
sh lab/check.sh
```

For individual queries, switch to `lab/` first. Compare the output with the matching TSV file. The Windows and Linux administration commands require a separate lab or exported logs.

## Related reading

* [AWS detection notes](Redteaming/cloud/aws/aws-ioc-detection.md)
* [SQL Server audit checks](Redteaming/databases/mssql-audit-checks.md)
* [Source code analysis](Redteaming/methodology/source-code-analysis.md)
