# Runtime Data Manipulation

A failed build shows a green check mark. Pin the worker record, stored result, API reply and rendered status to the same attempt and result version. A retry can reuse a commit ID.

## Find the first mismatch

`results.jsonl` contains one row per finalized attempt and version. The array order is worker, store, reply, UI. A null value means missing evidence.

```json
{"run":"a","v":1,"s":["fail","fail","pass","pass"]}
{"run":"b","v":1,"s":["fail","fail","fail","pass"]}
{"run":"c","v":2,"s":["fail","fail",null,"pass"]}
{"run":"d","v":1,"s":["pass","pass","pass","pass"]}
```

```bash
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
' results.jsonl
```

```text
a   1   store   reply   mismatch
b   1   reply   ui      mismatch
c   2   store   reply   gap
```

* **a** — compare the stored version with the serialization and cache path.
* **b** — inspect client state, response handling and rendering.
* **c** — obtain the missing reply before assigning fault.
* **d** — unchanged control. No output expected.

A stale cache or a UI bug can produce either mismatch. Deliberate modification in storage can fit [T1565.001](https://attack.mitre.org/techniques/T1565/001/). For manipulation during processing, assess [T1565.003](https://attack.mitre.org/techniques/T1565/003/). Both classifications require independent evidence of tampering.
