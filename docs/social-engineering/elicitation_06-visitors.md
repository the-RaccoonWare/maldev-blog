# Elicitation 06 · Visitor access beyond the front desk

**Part 06 of 08** · [Elicitation series](elicitation.md#choose-a-path-through-the-series)

## The morning after a site visit

Imagine you hosted a supplier yesterday. You showed a dashboard using synthetic data. This morning a familiar name appears in your inbox.

> “Could you send over the dashboard from yesterday? I'd like to show my team.”

You remember promising to send *something*. The meeting notes say “share demo slides.” The attachment suggested by your mail client is a workbook with a very similar name. Which one would you send?

```mermaid
flowchart TD
    A["Demo slides promised"] --> C{"Which item is ready to send?"}
    B["Supplier asks for the dashboard"] --> C
    C -->|Slide deck| D{"Approved version and audience?"}
    C -->|Workbook or live link| E["Hold the request for review"]
    D -->|Unclear| E
    D -->|Yes| F["Share the approved deck"]
    E --> G["Ask the data owner to confirm scope"]
```

I would open the approved copy of the slides and check who may receive it. A workbook can contain source data behind a chart. A live link can expose tomorrow's data as well as today's. Even if all three look identical on screen, they give the recipient very different things.

**Before the visit**, agree with the data owner on a copy guests can take away and who else may see it. **During the demo**, name that copy when you promise a follow-up. **Afterwards**, check the actual file and recipients against that agreement. If you have already sent the wrong item, report it promptly with the file version, recipients and time.

If the deck is cleared for attendees only, you can say something like this.

> “I can send you the demo slides for your own reference. Let me check what we can share with the wider team.”

The same distinction comes up in [what a badge event can prove](../black-teaming/badge-and-door.md). A record can answer one question very well while leaving the next one open.

## Write the handoff before the tour

The FBI visitor guidance covers preparation, the visit itself and later contact. Here is a compact brief for the fictional demo. A host should be able to use it without calling the analyst who wrote it.

| Control | Decision for visit V-17 | Who checks it |
| --- | --- | --- |
| Room and route | Meeting room 2, escorted demo, shared screen shows a clean demo session | Facilities and host |
| Material | Synthetic dataset on screen. Only PDF D17 revision 3 may leave the room. | Data owner |
| Audience | Named attendees. Forwarding to a wider supplier team needs a new review. | Sponsor |
| Delivery | Approved guest workspace, named accounts, read access until the agreed expiry | Workspace owner |
| Closeout | Return visitor passes, verify temporary grants have ended, retain the approved revision reference | Facilities and workspace owner |
| Exception | A request for workbook W33 goes to the data owner. Stop a mistaken share and alert the CSIRT. | Host and responder |

During a walkthrough, I would ask the host to show me D17. If they have to search their recent files for “dashboard final”, the team has already found something worth fixing. Put the approved copy in a dedicated location and give the host a reliable reference to it.

## A permission has a lifecycle

A badge return and a guest account expiry are two separate events. Neither answers whether a collaboration link is still effective. In a controlled exercise, use a test account and synthetic files to verify the experience at the receiving end.

```mermaid
flowchart TD
    A["Visit V-17 ends"] --> B["Facilities checks pass return"]
    A --> C["Owner reviews digital access"]
    C --> D["Direct and group grants"]
    C --> E["Sharing links and expiry"]
    D --> F{"Still accessible after expiry?"}
    E --> F
    F -->|Yes| G["Review grant paths and retest"]
    F -->|No| H["Record result and test time"]
    B --> I["Reconcile both records"]
    H --> I
    G --> F
```

Test the approved document and a negative control. The attendee account should open D17 during the visit window and fail to open W33 throughout. After expiry it should lose D17 as well. If the account cannot open either document during the window, the negative control tells you very little. Start by confirming that the test identity and delivery channel work.

## Read the sharing audit carefully

Suppose a SharePoint export includes the following operations. The short IDs are local aliases for the exercise. Check the original records and field availability in your own tenant before making a finding.

| Operation | Useful question | What remains unresolved |
| --- | --- | --- |
| `SecureLinkCreated` | Which resource got a specific-people link? | Who was added and whether they used it |
| `AddedToSecureLink` | Which target appears in `TargetUserOrGroupName` for the link? | Whether the target read the item |
| `FileAccessed` | Which user or system identity is associated with a read? | Whether a person saw the content or intended to open it |
| `FileDownloaded` | Which document and account appear in a download event? | What happened to the copy afterwards |

Check the resource as carefully as the operation. An access event for the PDF and a grant for the workbook describe different objects. A shared display name, a familiar account and timestamps one second apart cannot turn them into the same document.

Microsoft also documents event suppression for repeated access to the same file by the same user within five minutes. Two access records are a poor counter for how many times someone looked at a file. Applications can generate events too. Retain the application context and any available item identifiers when exporting the records.

??? example "The wrong file was shared. What now?"

    Record the item and link identifiers while the owner stops the unintended grant. Check residual access through other links and group memberships. Establish which revision was exposed and whether the workbook contained any real data. Preserve available audit records according to the response plan.

    If a local copy was downloaded, expiring the link cannot recall those bytes. Hand that uncertainty to the incident lead. Route any external follow-up through the authorized contact.

## Reading notes

- [FBI, *Visitors: Risks & Mitigations*](https://www.fbi.gov/file-repository/counterintelligence/risks-mitigations-of-visitors-brochure.pdf) covers the visitor lifecycle and follow-up enquiries.
- [Microsoft, *Use sharing auditing in the audit log*](https://learn.microsoft.com/en-us/purview/audit-log-sharing) explains the relationship between the link and its target.
- [Microsoft, *Audit log activities*](https://learn.microsoft.com/en-us/purview/audit-log-activities) describes file reads, downloads, repeated access and application activity.

Use [the joint exercise with Facilities and the CSIRT](../black-teaming/joint-tabletop.md) to test whether both teams can reconstruct the same visit.

---

[← Information aggregation in SQL](elicitation_05-aggregation.md) · [Series guide](elicitation.md#choose-a-path-through-the-series) · [Practicing counter-elicitation →](elicitation_07-counter-elicitation.md)
