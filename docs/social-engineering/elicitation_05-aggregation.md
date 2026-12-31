# Elicitation 05 · Information aggregation in SQL

**Part 05 of 08** · [Elicitation series](elicitation.md#choose-a-path-through-the-series)

The project owner sends you a URL. Right there on the page, in plain English, it says the pilot was scheduled for April. You are about to close the case when somebody asks when that line went up.

You have the right page. You may have the wrong version.

## A claim needs a subject and a clock

DCSA discusses the risk of combining small pieces of information. In a review of our own releases, the difficult part is deciding which facts were actually available together. A month without a project name means very little. A month tied to a particular pilot can settle an open question about the schedule.

For this lab the project is **Juniper**, a fictional service. The speaker remembers confirming an April pilot date at approximately 10:35 UTC. A page reviewed at noon includes the same date. The content owner supplies two possible publication histories for us to test.

```mermaid
flowchart TD
    A["Claim about Juniper at 10:35"] --> B["Match project and milestone"]
    C["Published revision history"] --> B
    B --> D{"Same value in a public revision?"}
    D -->|No match| E["Ask the owner about missing sources"]
    D -->|Match| F{"Published by 10:35?"}
    F -->|Yes| G["Earlier publication documented"]
    F -->|No| H["Only a later match"]
    H --> E
```

## Reproduce the comparison in SQLite

Run this as one script in a fresh in-memory SQLite database. All timestamps use the same day, UTC and fixed-width text. The dataset distinguishes a publication from an internal draft. Each row represents one assertion in a revision. The two histories differ only in the time the relevant public revision appeared.

```sql
CREATE TABLE revision (
    id TEXT PRIMARY KEY,
    project TEXT, claim TEXT, value TEXT,
    audience TEXT, published_at TEXT
);

INSERT INTO revision VALUES
  ('r1','Juniper','release','June','public',  '2026-06-02T09:00:00Z'),
  ('r2','Juniper','pilot',  'April','staff',  '2026-06-02T09:15:00Z'),
  ('r3','Cedar',  'pilot',  'April','public', '2026-06-02T09:30:00Z'),
  ('r4','Juniper','pilot',  'April','public', '2026-06-02T11:00:00Z');

CREATE VIEW review AS
WITH spoken(project, claim, value, heard_at) AS (
  VALUES ('Juniper','pilot','April','2026-06-02T10:35:00Z')
)
SELECT s.project, s.claim, s.value, s.heard_at,
       MIN(r.published_at) AS first_public_match,
       CASE
         WHEN COUNT(r.id) = 0 THEN 'no match in export'
         WHEN MIN(r.published_at) <= s.heard_at THEN 'earlier or equal'
         ELSE 'later only'
       END AS finding
FROM spoken AS s
LEFT JOIN revision AS r
  ON r.project = s.project AND r.claim = s.claim
 AND r.value = s.value AND r.audience = 'public'
GROUP BY s.project, s.claim, s.value, s.heard_at;

SELECT * FROM review;
SAVEPOINT alternate_history;
UPDATE revision SET published_at = '2026-06-02T10:00:00Z' WHERE id = 'r4';
SELECT * FROM review;
ROLLBACK TO alternate_history;
RELEASE alternate_history;
```

| History | First matching public revision | Finding at 10:35 |
| --- | --- | --- |
| Original | 11:00 UTC | Later only |
| Alternate | 10:00 UTC | Earlier or equal |

A join on the month alone would find Cedar at 09:30. Dropping the audience check would find a staff draft at 09:15. Both errors would make the Juniper date look public too early. The audience predicate belongs in the join so that a claim with no public match still produces a row for review.

## Break the exercise deliberately

Try the following after the first script. Predict how many rows the view will return before running it.

```sql
SAVEPOINT missing_revision;
DELETE FROM revision WHERE id = 'r4';
SELECT * FROM review;
ROLLBACK TO missing_revision;
RELEASE missing_revision;
```

??? example "Why retaining the row matters"

    The view returns one row with a null first match and the finding *no match in export*. An inner join would lose the claim altogether. An analyst scanning that empty result could easily mistake a missing comparison for a clean bill of health.

    This lab can establish prior publication within a supplied history. It cannot establish that the attendee read the page, that a pilot ran or that the export contains every publication channel.

## The timestamp is an estimate

Now place the conversation between 10:30 and 10:40 and put the publication at 10:36. If the exchange happened at 10:32, publication came later. At 10:39 the order reverses. Preserve the interval and mark the order unresolved. More decimal places on the publication timestamp cannot repair uncertainty about the conversation.

A practical way to preserve that uncertainty is to compare two intervals. Let the earliest and latest possible publication times be P1 and P2. Let the corresponding bounds for the conversation be C1 and C2. These bounds should include known clock uncertainty.

| Test | Defensible result |
| --- | --- |
| `P2 < C1` | Even the latest possible publication precedes the earliest possible conversation. |
| `C2 < P1` | Even the latest possible conversation precedes the earliest possible publication. |
| All other cases | The ranges overlap or touch. The sequence needs more evidence. |

The SQL result *earlier or equal* deliberately includes ties. When both systems round to whole minutes, a tie deserves the interval check before you close a case.

For an actual review, ask for immutable release IDs, the public visibility history and any withdrawals. A draft creation time is different from the first moment the public could see it. A withdrawn release may still establish earlier publication while current sharing rules have changed. Check those rules before sending anything today.

## Reading notes

[DCSA, *Elicitation* (2021)](https://www.dcsa.mil/Portals/91/Documents/CI/DCSA-CI_Elicitation_2021.pdf) provides the aggregation principle. The schema, queries and two histories are original exercises. For the next layer of evidence, compare [the file a host promised](elicitation_06-visitors.md) with [the file a service recorded](elicitation_08-investigation.md).

---

[← Rapport and the change of subject](elicitation_04-rapport.md) · [Series guide](elicitation.md#choose-a-path-through-the-series) · [Visitor access beyond the front desk →](elicitation_06-visitors.md)
