# Linux Persistence - systemd, Cron and SSH

Check the timer, the activated unit and the actual process. A change to a service drop-in can leave the timer untouched.

## systemd

```bash
systemctl status gallery.timer
systemctl status gallery.service
ps aux | grep gallery
```

The last command can match grep itself. A completed oneshot service may already have exited. For the effective unit paths and the last trigger, use the manager's properties.

```bash
systemctl show gallery.timer -p Unit -p LastTriggerUSec
systemctl show gallery.service -p FragmentPath -p DropInPaths
journalctl --directory=./journal --utc --no-pager \
  -u gallery.timer -u gallery.service
```

The first two commands use the running lab host. The last reads a copied journal. Keep the boot IDs separate. A calendar timer with `Persistent=true` can run after a missed activation.

## Compare the effective definitions

`units.jsonl` contains approved and observed labels for the schedule and workload. Use distinct labels for changes to arguments, user or executable.

```json
{"job":"gallery","before":["daily","A"],"after":["hourly","A"]}
{"job":"index","before":["daily","B"],"after":["daily","C"]}
```

```bash
jq -r '
  . as $r | range(0;2) as $i
  | $r.before[$i] as $a | $r.after[$i] as $b
  | select($a == null or $b == null or $a != $b)
  | [$r.job, ["timer","service"][$i], $a // "?", $b // "?"]
  | @tsv
' units.jsonl
```

```text
gallery   timer     daily   hourly
index     service   B       C
```

For cron, compare job owner, schedule and command with the approved deployment. For SSH, compare authorized fingerprints with successful logins. A key in an inventory alone proves no login.

[Timers](https://www.freedesktop.org/software/systemd/man/latest/systemd.timer.html) · [T1053.006](https://attack.mitre.org/techniques/T1053/006/) · [T1543.002](https://attack.mitre.org/techniques/T1543/002/) · [T1053.003](https://attack.mitre.org/techniques/T1053/003/) · [T1098.004](https://attack.mitre.org/techniques/T1098/004/)
