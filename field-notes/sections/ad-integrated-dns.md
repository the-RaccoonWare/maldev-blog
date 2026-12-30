# DNS Hijacking via Dynamic Updates

A client uses `nsupdate` to request an additional A record with a TTL of 60 seconds. Two subsequent lookups query a different DNS server. Both return the original address.

**What does that prove?** Only what the second server returned. An addition can leave the original A record in place. The TTL controls caching. It does not delete the record from the zone after a minute.

## Check the zone on the DNS server

On the Windows DNS server hosting the zone, open **DNS Manager → Forward Lookup Zones → example.test → Properties → General → Dynamic updates**. The setting belongs to the zone, even when the DNS service runs on a domain controller.

```powershell
# Local, read-only. Requires the DnsServer module.
$zone = 'example.test'
Get-DnsServerZone -Name $zone |
    Select-Object ZoneName, ZoneType, IsDsIntegrated, DynamicUpdate
```

| DynamicUpdate | Interpretation |
| --- | --- |
| NonsecureAndSecure | The zone permits unsigned updates. This is the suspected misconfiguration. |
| Secure | The server requires secure updates. Check the authenticated writer and the object's ACL if an unexpected change still occurred. |
| None | Dynamic updates are disabled. |

For an AD-integrated zone that needs registration, use **Secure only**. Check DHCP registration and record ownership before changing policy. The present configuration cannot establish how the zone was configured earlier.

## Read the stored A records

```powershell
Get-DnsServerResourceRecord -ZoneName $zone -Name 'files' -RRType A |
    Select-Object HostName, TimeToLive,
        @{n='Address';e={$_.RecordData.IPv4Address.IPAddressToString}}
```

Check every row on the server that received the update. Compare with the last trusted record set and the audit history. A clean snapshot can follow a temporary change.

[Zone properties](https://learn.microsoft.com/en-us/powershell/module/dnsserver/get-dnsserverzone) · [Update modes](https://learn.microsoft.com/en-us/powershell/module/dnsserver/set-dnsserverprimaryzone) · [Record lookup](https://learn.microsoft.com/en-us/powershell/module/dnsserver/get-dnsserverresourcerecord) · [RFC 2136](https://www.rfc-editor.org/rfc/rfc2136.html)

## Compare the A records

Query the default resolver, then pin the query to a specific server.

```bat
nslookup files.example.test
nslookup files.example.test dns-a.example.test
```

Use the resolver IP to remove the extra lookup for the DNS server itself. These are documentation addresses for an isolated lab.

```bat
nslookup -type=A files.example.test. 192.0.2.53
nslookup -type=A files.example.test. 192.0.2.54
```

Keep the TTL. With a single A record per answer, the following PowerShell snippet prints one row per resolver.

```powershell
$name = 'files.example.test.'
foreach ($server in '192.0.2.53','192.0.2.54') {
    Resolve-DnsName $name -Type A -Server $server -DnsOnly |
        Where-Object Type -eq 'A' |
        Select-Object @{n='Resolver';e={$server}}, IPAddress, TTL
}
```

```text
Resolver    IPAddress       TTL
--------    ---------       ---
192.0.2.53  192.0.2.80      150
192.0.2.54  198.51.100.80    60
```

Both replies can be valid cache hits. Compare the full RRset in the same DNS view on each authoritative replica. A different sort order is harmless. An extra address merits a closer look.

[nslookup](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup) · [Resolve-DnsName](https://learn.microsoft.com/en-us/powershell/module/dnsclient/resolve-dnsname)

## Trace a dynamic update

Check the logs of the server that received the update. Permission to create a new name does not establish permission to modify a protected one.

```powershell
# Export the Audit and Analytical channels separately as EVTX.
$logs = @{
    '.\Audit.evtx'      = 515,516,519,520,521
    '.\Analytical.evtx' = 263,264
}
$events = foreach ($path in $logs.Keys) {
    $filter = @{Path=$path; Id=$logs[$path]}
    Get-WinEvent -FilterHashtable $filter -Oldest
}
$events | Sort-Object TimeCreated |
    Select-Object TimeCreated, LogName, Id, RecordId
```

| Event | DNS Server channel | What to check |
| --- | --- | --- |
| 263 / 264 | Analytical | UPDATE request and response, security flag and RCODE |
| 519 / 520 | Audit | Dynamic record creation and deletion, RDATA and source |
| 515 / 516 | Audit | Record creation and deletion outside the dynamic event pair |
| 521 | Audit | Scavenging |

Match events 263 and 264 on server, peer, transaction ID and time. Check the request's `SECURE` flag and the response's `RCODE`. Record IDs are local to each channel.

* **Unsigned + REFUSED** — this attempt was denied. An authorized client may retry securely.
* **Unsigned + NOERROR** — check 519 for the same name, type, scope and address. A duplicate addition may succeed without changing anything.
* **Matching 519** — the server logged a creation. Check 520 for later removal. Confirm the writer and rule out concurrent updates before attributing the change.

**Gotcha.** The source of a dynamic update may be a DHCP server. Check the lease history before assigning the change to a client. Analytical logging must have been active during the interval.

Without matching historical evidence, classify the update outcome as **unconfirmed**.

[DNS Server events](https://learn.microsoft.com/en-us/windows-server/networking/dns/dns-logging-and-diagnostics) · [Dynamic updates](https://learn.microsoft.com/en-us/windows-server/networking/dns/dynamic-update) · [RFC 2136](https://www.rfc-editor.org/rfc/rfc2136.html) · [T1565.001](https://attack.mitre.org/techniques/T1565/001/)

## Compare the cached answers

The authoritative server returned `198.51.100.80` from second 60 to 120. At second 150 both resolvers still hold a usable reply. Each row in `dns.jsonl` is a synthetic cache insertion. Times are elapsed seconds.

```json
{"at":0,"ttl":300,"dns":"192.0.2.53","a":"192.0.2.80"}
{"at":90,"ttl":120,"dns":"192.0.2.54","a":"198.51.100.80"}
```

```bash
jq -r --argjson now 150 '
  (.at + .ttl) as $expires
  | select(.at <= $now and $now < $expires)
  | [.dns, .a, ($expires - $now)] | @tsv
' dns.jsonl
```

```text
192.0.2.53   192.0.2.80     150
192.0.2.54   198.51.100.80   60
```

Resolver B can retain the old answer until second 210. That leaves **90 seconds after repair** and **60 seconds at the time of the check**. Changing the zone TTL at repair time cannot shorten the TTL already cached. This assumes ordinary caching without eviction, refresh or serve-stale behavior.

## Check the connection

* **Sysmon 22** — filter on `QueryName` and inspect `QueryResults`.
* **Sysmon 3** — join on device and `ProcessGuid`. Compare `DestinationIp` with the returned addresses in a bounded interval. Network logging is disabled by default.
* **Service logs** — check the authenticated identity and the operation. Changing the A record leaves the Kerberos SPN and its account keys untouched.

A DNS query alone cannot establish interception. Reserve [T1557](https://attack.mitre.org/techniques/T1557/) for evidence of an intermediary in the traffic path.

[Sysmon](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon) · [SPNs](https://learn.microsoft.com/en-us/windows/win32/ad/service-principal-names) · [RFC 1035](https://www.rfc-editor.org/rfc/rfc1035.html)
