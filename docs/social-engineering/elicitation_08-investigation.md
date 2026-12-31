# Elicitation 08 · Investigating a disclosure

**Part 08 of 08** · [Elicitation series](elicitation.md#choose-a-path-through-the-series)

The host of a supplier demo has just called. “I may have sent the wrong dashboard.” You have a file access event, a guest account and a room booking. Before opening the logs, write down the question you need to answer.

**Did the guest receive permission to open the workbook, and what evidence exists of a read or a download?**

Those are three distinct findings. It is possible to have enough evidence for the first one and very little for the other two. Start with a spoken disclosure to see why the distinction matters, then apply it to the supplier visit.

## What would you tell the CSIRT?

In a separate case, a conference speaker gets a follow-up message. Read the fictional records in order and decide what, if anything, was disclosed.

| Time (UTC) | Record | Observation |
| --- | --- | --- |
| 10:00 | Published slides | A service is described as available in two regions. The slides give no customer names. |
| 10:35 | Speaker's recollection | During a break, the speaker remembers saying “We haven't announced who joined the trial.” |
| 11:10 | Follow-up message | The sender names a customer and asks for confirmation. |
| 11:14 | Outgoing reply | The speaker sends a link to the public slides. |
| 11:20 | Internal report | The speaker asks security to review the exchange. |

**Before opening the answer**, write down the most important distinction between the 10:35 conversation and the 11:10 message.

??? example "Compare your assessment"

    The only customer name in the available records came from the sender. The speaker's reply did not confirm it. A report stating that the speaker disclosed a customer name would reverse the direction of the evidence.

    The remembered sentence may have confirmed that a trial existed. Check whether the organization had announced the trial before 10:35. The public slides alone cannot settle that question. The recollection is also less precise than the preserved message.

    A reasonable initial assessment is “Possible confirmation of an unpublished trial. No customer identity confirmed in the available correspondence. Purpose of the enquiry unknown.”

## A report someone can act on

If you think you disclosed something sensitive or the contact persists, use your organization's reporting channel promptly. You can report an uncertainty. You do not need to resolve it first.

Here is how I would use the **five Ws** to write up the conference case. The last W is about why the team needs a report. The sender's motive can stay unknown.

| Question | Entry in the case record |
| --- | --- |
| **Who** introduced the name? | The sender named a customer in the follow-up. The speaker replied with a link. |
| **What** might have been disclosed? | The speaker recalls mentioning a trial and did not confirm the name in writing. |
| **Where** did each exchange happen? | The conversation took place during a conference break. The later exchange is preserved in the message thread. |
| **When** did it happen? | Around 10:35 UTC from memory. The messages are timestamped 11:10 and 11:14 UTC. |
| **Why** does this need review? | The slides do not mention a trial. Can the project owner check whether it was public by 10:35 UTC? |

Attach the original thread and the version of the slides shown that day through the approved case system. If you remember the gist of a sentence, write it as a paraphrase. Quotation marks make a rough memory look like a transcript.

For a team exercise, ask two people to review the same case independently. Give one the slides and the correspondence. Give the other the speaker's recollection as well. Compare the findings. Which conclusions changed, and which stayed the same?

## From the visitor brief to an audit timeline

Return to [visit V-17](elicitation_06-visitors.md). The only approved handout was PDF D17 revision 3. The host now identifies workbook W33 as the possible mistake. The workspace owner has removed the unintended grant and is checking for other access. Your task is to bound the exposure.

```mermaid
flowchart TD
    A["Possible workbook share"] --> B["Preserve message and audit history"]
    A --> C["Owner restricts unintended access"]
    B --> D["Match link, item and recipient"]
    C --> E["Verify effective access"]
    D --> F{"Evidence for the same item and account?"}
    F -->|Grant only| G["Report permission window"]
    F -->|Read or download| H["Review application and copy risk"]
    E --> I["Summarize residual exposure"]
    G --> I
    H --> I
```

## Lab · Which rows belong together?

Run this with Python 3.10 or later. It uses only the standard library. The rows are synthetic and normalized for this exercise. They are deliberately out of order. The short item, account and link keys come from our fictional evidence register. They are not literal field names from a Microsoft export.

The register contains one direct grant for the guest on W33. Its start and removal times were independently verified by the owner. We use a half-open interval, including its start and excluding its end. Events near an uncertain boundary would need separate review.

```python
from datetime import datetime

def utc(value):
    return datetime.fromisoformat("2026-06-02T" + value + "+00:00")

# Evidence ID, UTC time, operation, item, principal, link if known.
# For a grant the principal is the target. For a read it is the actor.
rows = [
    ("e5", "11:02:12", "FileAccessed",      "W33", "guest7", None),
    ("e1", "11:00:00", "SecureLinkCreated", "W33", "host",   "L8"),
    ("e3", "11:02:00", "FileDownloaded",    "D17", "guest7", None),
    ("e4", "11:03:00", "FileAccessed",      "W33", "svc2",   None),
    ("e2", "11:01:00", "AddedToSecureLink", "W33", "guest7", "L8"),
    ("e6", "11:09:00", "FileAccessed",      "W33", "guest7", None),
]

item, guest, link = "W33", "guest7", "L8"
start, end = utc("11:01:00"), utc("11:08:00")
grants = []
during = []
outside = []
for ref, stamp, op, obj, principal, key in sorted(rows, key=lambda r: utc(r[1])):
    if (obj, principal) != (item, guest):
        continue
    at = utc(stamp)
    if op == "AddedToSecureLink" and key == link and at == start:
        grants.append(ref)
    if op in {"FileAccessed", "FileDownloaded"}:
        bucket = during if start <= at < end else outside
        bucket.append((ref, op))

print("Grant evidence", grants)
print("Inside window", during)
print("Outside window", outside)
assert grants == ["e2"]
assert during == [("e5", "FileAccessed")]
assert outside == [("e6", "FileAccessed")]
```

Before reading on, identify the row that would create a false workbook download if the analyst joined only on the guest account.

??? example "Read all six rows"

    **e1** documents link creation. **e2** associates the guest with that link. **e3** is a download of the authorized PDF. Dropping the item comparison would misattribute it to W33. **e4** concerns W33 under a different principal.

    **e5** records a read for the matching guest and workbook during the seven-minute grant. There is no link key on this read. We cannot tell which access path served it. **e6** records another read after the reported removal. Preserve it as a lead. Check time accuracy, other grants, group membership and application context before deciding whether removal was effective.

    Microsoft documents a five-minute suppression window for repeated FileAccessed events by the same user on the same file. The two example records are more than five minutes apart. Silence between them cannot tell you how often the guest interacted with the file.

## Stress-test the conclusion

Change the time of e6 to exactly 11:08:00. It stays outside by definition. Now change it to 11:07:59. The final assertions should fail because a second event has entered the window. An analyst who discarded out-of-window events at ingestion would never get the chance to test this.

In production, keep the original export with its query, time range, source time zone and collection time. Preserve original IDs, raw timestamps, identities, target types and application context. Document how each alias was resolved. Split multiple grants into intervals and keep uncertain matches visible. A group target requires membership history. Today's group roster cannot establish who belonged to it during the visit.

## What would change the assessment?

| New evidence | Impact on the finding | Follow-up |
| --- | --- | --- |
| A second group granted access before 11:01 | The direct grant covers only part of the possible exposure. | Recover membership and permission history for that group. |
| The application field identifies an automated read | A service read may explain the event attributed to the guest context. | Correlate with the application's activity and document how it acts for a user. |
| The workspace owner shows that W33 was replaced at 11:04 | The two reads may refer to different content. | Retrieve the version history and verify item identity across the replacement. |
| The export ends at 11:10 | The record says little about later activity. | Request a follow-up export that includes the containment check. |

Record the original finding, the new evidence and the reason for each revision. If another shift takes over, they should be able to reproduce the change without asking you to remember why you made it.

## A finding the incident lead can use

> The guest was added to the W33 link at 11:01 UTC. The owner reports removal at 11:08. A matching read appears inside that interval. The available download record concerns D17. A further W33 read appears after removal and remains under review. We have no evidence here of which cells anyone saw.

The workspace owner should verify effective access again and explain the later read. The data owner should identify what W33 contained during the window. The incident lead can then assess impact and any notification requirements under the organization's response plan. Keep sensitive content in the case system and restrict the report to what each audience needs.

## Reading notes

- [Microsoft, *Use sharing auditing in the audit log*](https://learn.microsoft.com/en-us/purview/audit-log-sharing) and [Microsoft, *Audit log activities*](https://learn.microsoft.com/en-us/purview/audit-log-activities) define the operations and their limits.
- [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final) places investigation, response and improvement in a wider risk management process.
- The five-W table adapts the planning graphic to incident reporting. The cases, event register and code are original exercises.

For a team debrief, run [the joint tabletop](../black-teaming/joint-tabletop.md). Give the host the approval record and the analyst the six events. Compare their first conclusions before exchanging notes.

---

[← Practicing counter-elicitation](elicitation_07-counter-elicitation.md) · [Series guide](elicitation.md#choose-a-path-through-the-series)
