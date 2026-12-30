#!/bin/sh
set -eu
cd "$(dirname "$0")"
echo dns
jq -r --argjson now 150 '
  (.at + .ttl) as $expires
  | select(.at <= $now and $now < $expires)
  | [.dns, .a, ($expires - $now)] | @tsv
' dns.jsonl | diff -u dns.tsv -
echo tasks
jq -sr '
  map(select(.id == 4698 or .id == 4702)) as $r
  | range(1; $r|length) as $i
  | $r[$i-1] as $old | $r[$i] as $new
  | select($old.rev != $new.rev)
  | [$new.t, $old.rev, $new.rev] | @tsv
' tasks.jsonl | diff -u tasks.tsv -
echo units
jq -r '
  . as $r | range(0;2) as $i
  | $r.before[$i] as $a | $r.after[$i] as $b
  | select($a == null or $b == null or $a != $b)
  | [$r.job, ["timer","service"][$i], $a // "?", $b // "?"]
  | @tsv
' units.jsonl | diff -u units.tsv -
echo policy
jq -sr '
  map(select(.op != null and .op != "")) |
  group_by([.op,.object,.attr])[] |
  [.[0].attr, (map(.change) | join(" -> "))] | @tsv
' policy.jsonl | diff -u policy.tsv -
echo groups
jq -r '
  select(.TargetSid == "S-1-5-32-544")
  | select(.id == 4732 or .id == 4733)
  | [.id, .SubjectUserSid, .MemberSid] | @tsv
' groups.jsonl | diff -u groups.tsv -
echo proxy
jq -sr '
  map(select(.id != null and .id != "")) | group_by(.id)[]
  | (map(select(.kind == "accept") | .src)
     | unique) as $clients
  | (if ($clients | length) == 1
     then $clients[0] else "?" end) as $client
  | .[] | select(.kind == "attempt")
  | [.id, $client, .peer, .status] | @tsv
' proxy.jsonl | diff -u proxy.tsv -
echo recovery
jq -r '
  if .read == true and .recover == true then
    [.role, "combined access"]
  elif (.read|type) != "boolean" or
       (.recover|type) != "boolean" then
    [.role, "unknown"]
  else empty end | @tsv
' recovery.jsonl | diff -u recovery.tsv -
echo results
jq -r '
  ["worker","store","reply","ui"] as $stage
  | . as $r
  | first(range(0;3) as $i
      | $r.s[$i] as $a | $r.s[$i+1] as $b
      | select($a == null or $b == null or $a != $b)
      | (if $a == null or $b == null then "gap"
        else "mismatch" end) as $why
      | [$r.run,$r.v,$stage[$i],$stage[$i+1],$why])
  | @tsv
' results.jsonl | diff -u results.tsv -
echo "All eight outputs match."
