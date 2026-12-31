# Elicitation 01 · The detail you almost corrected

**Part 01 of 08** · [Series guide](#choose-a-path-through-the-series)

The part of the conversation I would put in the incident report lasted about three seconds.

> “No, that date was only for the pilot.”

Imagine saying that over coffee after a conference talk. You have just corrected a mistake about a public announcement. You might also have confirmed the existence of an internal pilot. The person you were talking to never asked whether there was one.

That is the uncomfortable bit about **elicitation**. In the social engineering sense, it means trying to obtain information through conversation while keeping the purpose of the enquiry hidden. It can happen in person, on a call or in a message. The FBI's two briefings on the subject describe something most of us do every day in good faith. We explain, fill in gaps and correct people.

So how do you decide what to do when the conversation feels perfectly ordinary?

## What changed when you spoke?

Take the fictional exchange above. The public announcement says a product will be available in June. It says nothing about a pilot. The other person mentions April. You know why that month sounds familiar.

There are three different things to keep apart here.

```mermaid
flowchart TD
    A["Public announcement"] --> B["June release"]
    C["Your correction"] --> D["April was a pilot date"]
    B --> E["What could the listener infer?"]
    D --> E
    E --> F["A pilot was planned before release"]
```

The announcement establishes a release month. Your correction connects a different month to a specific internal milestone. The listener could infer a sequence. They still do not know whether the pilot actually ran, who participated or what happened during it.

The DCSA briefing makes a useful point about **aggregation**. Several details can tell a story that none of them tells alone. An internal review should ask what the conversation added to information that was already available. That is a more useful question than whether any one sentence sounded secret.

The CDSE guide *Accidental Conversations* makes a useful distinction between a **pull** and a **push**. In a pull, you feel invited to fill a gap. In a push, the other person supplies a detail and you feel like correcting it. Back at the coffee machine, April came from the other person. The word *pilot* came from you.

Try underlining only the words you added. It is a quick way to see what the other person learned, even if they did most of the talking.

## Replay those three seconds

Imagine you are taking notes at the next table. Which line would you be comfortable signing your name to?

| Line in the report | Basis for the statement |
| --- | --- |
| The other attendee mentioned April. | An observation, if you heard it yourself. |
| The speaker connected April to a pilot. | A second observation. Record the speaker separately. |
| The pilot ran in April. | An assumption. A date can belong to a plan that never happened. |
| The attendee set out to obtain the schedule. | An attribution of intent. This exchange alone cannot settle it. |

Now change a single fact. A release note published last week explicitly lists an April pilot. The words spoken over coffee stay the same. What changes in your report?

??? example "Compare the two versions"

    In the first version there is a possible disclosure to check with the project owner. In the second, the same claim was already public. Preserve the earlier release note, including its publication time. Check that it describes the same product and pilot. A screenshot taken after the conference may show a later edit.

    In both versions the attendee's intent remains unknown. You can resolve the question about the schedule without resolving the question about the person.

## Choose a path through the series

All cases are fictional. The conference story follows one sentence from memory into an incident record. The supplier story follows a file from a demo into an audit log. Both ask the same question. **What changed hands, and how would we know?**

| Part | Field note | What you will work with |
| --- | --- | --- |
| 01 | The detail you almost corrected | A public announcement and a spoken correction |
| 02 | [The psychology of answering](elicitation_02-psychology.md) | Four reasons to keep talking and a calibration exercise |
| 03 | [Recognizing 17 conversational patterns](elicitation_03-techniques.md) | A field guide to the vocabulary in the training material |
| 04 | [Rapport and the change of subject](elicitation_04-rapport.md) | A conversation mapped by topic, permission and evidence |
| 04A | [How to run a debrief](elicitation_04a-interview-lab.md) | A worked interview, an evidence check and four acceptance tests |
| 05 | [Information aggregation in SQL](elicitation_05-aggregation.md) | A reproducible SQLite exercise with two publication histories |
| 06 | [Visitor access beyond the front desk](elicitation_06-visitors.md) | A visitor brief, a file handoff and a SharePoint audit trail |
| 07 | [Practicing counter-elicitation](elicitation_07-counter-elicitation.md) | A three-person drill with a scoring sheet |
| 08 | [Investigating a disclosure](elicitation_08-investigation.md) | A five-W report and a Python lab for testing a timeline |

If you suspect that you shared something sensitive, use your organization's reporting channel promptly. [The incident walkthrough](elicitation_08-investigation.md) shows what to record while the conversation is fresh.

For a short team session, give the host [the visitor brief](elicitation_06-visitors.md) and give the analyst [the audit exercise](elicitation_08-investigation.md). Ask each to name the one piece of evidence they need from the other. The host knows what was approved. The analyst knows which object the service recorded.

**Black Teaming exercise** · [What does “closed” mean?](../black-teaming/elicitation-at-checkout.md) gives reception, the visit host and the CSIRT 30 minutes to test a checkout decision against badge and document permissions.

## Sources and related cases

- [FBI, *Elicitation*](https://ucr.fbi.gov/investigate/counterintelligence/elicitation-brochure) and the FBI Office of Private Sector brief *Eliciting Corporate Information* cover conversational cues and ways to respond.
- [CDSE, *Accidental Conversations* (June 2025)](https://www.cdse.edu/Portals/124/Documents/jobaids/ci/Accidental-Conversations.pdf), especially the discussion of information flowing in either direction on printed page 4.
- [DCSA, *Elicitation* (2021)](https://www.dcsa.mil/Portals/91/Documents/CI/DCSA-CI_Elicitation_2021.pdf) covers aggregation and unexpected enquiries. See also the [DCSA counterintelligence guide, page 5](https://www.dcsa.mil/Portals/128/Documents/CI/DCSA%20Outreach%20Pamphlet_CIBestPracticesBook_2024.pdf#page=5).

For two other decisions under pressure, try [help desk impersonation](help-desk-recovery.md) or [a payment change with two approvals](payment-change.md).

---

[The psychology of answering →](elicitation_02-psychology.md)
