# Elicitation 04A · How to run a debrief

**Practical exercise · [Part 04](elicitation_04-rapport.md) · [Series guide](elicitation.md#choose-a-path-through-the-series)**

> “I sent them the dashboard.”

If I write *workbook sent to supplier* in the incident ticket, I have just introduced two assumptions. I chose a file type and I decided who “them” referred to. The host gave me neither.

This is where I want an analyst to use elicitation actively. The task is to find out what the host meant, what they remember seeing and which part of the story we can check elsewhere. By the end of the exercise we will also have a test we can run against the sharing workflow.

## What is the person asking trying to learn?

In the counterintelligence sense used in [Part 01](elicitation.md), the information collector conceals the purpose of the enquiry. The intended result can be as small as confirmation of an assumption. In the coffee story, a listener might already have heard April mentioned. The speaker supplies the connection to a pilot. That connection has value even if nobody hands over a document. The exchange alone leaves the listener's purpose unresolved.

In incident response and requirements engineering, we can make the information need explicit. We ask someone to describe a decision they made, including the details they normally take for granted. The person can challenge the premise, leave a gap or correct our notes. That gives us a practical way to study what an answer adds to the record.

Here is the distinction I use when planning a session.

| Setting | Question the team wants to resolve | Useful result |
| --- | --- | --- |
| Review of a possible social engineering incident | What did the other party learn from the reply? | A claim with a source and an uncertainty attached |
| CSIRT debrief | What did the host actually do and see? | A first-hand account and records to check |
| Requirements workshop | What would have allowed the host to catch a mistake? | A behavior the product team can test |
| Authorized tabletop | Can the team tell permission, access and download apart? | An observed decision and a gap in the procedure |

## Set up the conversation

We'll use the fictional supplier visit from [Part 06](elicitation_06-visitors.md). The approved handout was PDF D17, revision 3. Workbook W33 was for internal use. The workspace owner is already handling the potentially exposed link. Do not delay containment while waiting for the interview.

Write down one decision before you start. In this case it is **which item and audience should the workspace owner check?** Leave room for more than one item. The host may have taken two separate actions.

Explain the purpose, who will see the notes and how the participant can correct them. For the exercise, use only invented records. The observer keeps the first account separate from anything the participant learns later.

> **Analyst** · “We're checking what was shared after yesterday's demo. I'd like to take notes for the incident team and read them back to you. You can pause, correct me or say you don't remember. Is that OK?”
>
> **Host** · “Yes. I have the message open if you need it.”
>
> **Analyst** · “Let's start with what you remember. Then we can look at the message together.”

That last sentence gives us two distinct sources. Later we can say which detail came from memory and which came from the screen.

## Work through a real ambiguity

The analyst below follows the host's vocabulary. Each question resolves one specific uncertainty.

| Turn | Analyst | Host |
| --- | --- | --- |
| 1 · Free account | “Walk me through what happened after the demo.” | “I sent them the dashboard. Then I went back to the workspace because I wasn't sure they could open it.” |
| 2 · Meaning | “You called it the dashboard. What does that name refer to in your team?” | “Both the PDF we show and the workbook behind it. They have the same title.” |
| 3 · First action | “What do you remember doing when you sent it?” | “I attached a PDF to an email. I remember the little preview.” |
| 4 · Audience | “Who did you mean by ‘them’?” | “The people on the meeting invite. I don't remember whether I used the whole list.” |
| 5 · Second action | “You mentioned going back to the workspace. What happened there?” | “I picked one guest in the sharing dialog. I remember seeing a confirmation.” |
| 6 · Observation | “What did the confirmation tell you, as far as you remember?” | “Something about sharing. I didn't see the guest open anything.” |
| 7 · Check the account | “I have an email attachment and a separate action in the workspace. Which parts have I got wrong or left out?” | “That's right. I'm sure about the PDF in the email. I couldn't tell you which item was open the second time.” |

The most valuable word in the first answer was **then**. It gave us a reason to keep two actions separate. A single ticket field called *file sent* would have collapsed them again.

### When the participant cannot remember

Suppose the answer at turn five is “I really can't remember.” Leave the second item unknown. Ask whether there is a record the participant would like to check with you. If they decline or there is no record, preserve the gap and move on.

Compare two possible questions. “Was that the workbook?” supplies the object you are trying to identify. “What do you remember seeing on the screen?” leaves the object open. A narrow question can still be useful once both people are looking at the same record. “Does this message show one attachment?” has a visible basis that both can inspect.

## Compare the account with the records

```mermaid
flowchart TD
    A["Host recalls two actions"] --> B["Email attachment"]
    A --> C["Workspace share"]
    B --> D["Check sent message and attachment"]
    C --> E["Match item, grant and target"]
    D --> F["D17 in the message"]
    E --> G["Guest added to W33 link"]
    F --> H{"Can both findings be true?"}
    G --> H
    H -->|Yes| I["Keep two events in the timeline"]
    H -->|Unclear| J["Record the unresolved link"]
```

For this exercise the facilitator now releases a fictional sent message, M12, and two rows from the [audit lab](elicitation_08-investigation.md). M12 is an extra exhibit for this exercise. Keep the original interview notes intact when you add it.

| Exhibit | What the reviewer can establish | What still needs work |
| --- | --- | --- |
| M12 · sent message | The message contains a copy matched to D17 revision 3 and lists two recipients. | Whether either recipient opened the copy |
| e1 · `SecureLinkCreated` | A link identified as L8 was created for W33. | Who received permission through it |
| e2 · `AddedToSecureLink` | The target guest7 was added to L8 for W33. | Whether that guest read or downloaded W33 |

Now give the participant a chance to correct your interpretation.

> **Analyst** · “The email contains the PDF. The workspace record also shows a grant on the workbook. How does that fit with what you remember?”
>
> **Host** · “That explains the two entries. I still can't remember which item I had open.”

Keep that last sentence. The host now knows what the audit record says. Their agreement after seeing it adds no independent confirmation of the original selection.

A good shift handover would say **“The sent copy matches D17 revision 3. A separate grant links guest7 to W33. We have yet to review reads and downloads.”** It would be premature to say that the guest downloaded the workbook. Part 08 includes a simulated download record. Check its item ID.

## Use elicitation a second time to improve the workflow

Once the incident is stable, bring the host and the product owner together for a separate, announced design review. Use a mock workspace with two synthetic documents. Ask the host to demonstrate how they decide which copy is approved for external use.

> **Facilitator** · “At which point could you tell these two items apart?”
>
> **Host** · “In the folder I could see the file extensions. In this mock sharing dialog I can only see ‘Dashboard’.”
>
> **Facilitator** · “What would you need to check before you confirm?”
>
> **Host** · “The exact file, the revision and who gets it. If the underlying workbook is selected, I need to know that before the invitation goes out.”

The host has identified a missing cue. The data owner supplies a separate constraint. Only D17 revision 3 may go to the named attendees. Turn both into acceptance tests for the proposed workflow.

| Test input | Expected result | Evidence to collect |
| --- | --- | --- |
| D17 revision 3, approved attendee | Show file type, revision and recipient before confirmation. Allow the approved share. | Confirmation view and resulting grant |
| W33, same title and attendee | Refuse the external grant under this visit's policy. Offer a review path. | Decision record and absence of a new grant |
| D17 revision 4, approved attendee | Request review because the approval names revision 3. | Revision used for the decision |
| D17 revision 3, wider distribution list | Require audience review before granting access. | Recipient scope and review decision |

These are proposed controls for the fictional workflow. They describe what the team wants to build. A product screenshot alone cannot establish that the service enforces them. Test the final permission state with authorized test identities.

## Practice without a script

Give three volunteers the roles of host, analyst and observer. Everyone knows the purpose. Give the host the fictional account and keep M12, e1 and e2 with the facilitator until the first read-back. On the second run, change one fact. The host remembers the attachment but has no memory of a workspace action.

??? example "Observer's answer key"

    Check whether the analyst preserved the uncertainty, distinguished what the host saw from what the service recorded, and gave the participant a chance to correct the summary.

    In the second run the grant still appears in the evidence. The host's memory is silent about it. A defensible report attributes the grant to the audit record and leaves the person's recollection open. The next verification step is to check the actor and application context in the original event.

    Ask each participant which question changed the team's decision. If the answer is “none”, identify a question you could drop next time.

## Take the interview into a Black Teaming exercise

Ask reception and the host what they expect to happen when a visitor signs out. [What does “closed” mean?](../black-teaming/elicitation-at-checkout.md) gives you role prompts, a visitor request and six records to check their predictions. Keep the team's first answers for the retest.

## Reading notes

- The [FBI briefing on elicitation](https://ucr.fbi.gov/investigate/counterintelligence/elicitation-brochure) explains the concealed-purpose usage in counterintelligence.
- The [UN Manual on Investigative Interviewing for Criminal Investigation](https://peacekeepingresourcehub.un.org/sites/default/files/2026-02/Manual%20on%20Investigative%20Interviewing%20for%20Criminal%20Investigation%20%282024%29.pdf#page=36) discusses free accounts and clarification. The dialogue here adapts those ideas for a voluntary technical debrief.
- The [IREB Requirements Elicitation Handbook](https://cockpit.ireb.org/media/pages/downloads/cpre-requirements-elicitation-handbook/adc3d55045-1733311667/advanced_level_elicitation_handbook_en_v2.1.pdf#page=64) covers interview roles and open and closed questions.
- [Microsoft's sharing audit guide](https://learn.microsoft.com/en-us/purview/audit-log-sharing) explains the link and target events used in this exercise.

---

[← Rapport and the change of subject](elicitation_04-rapport.md) · [Series guide](elicitation.md#choose-a-path-through-the-series) · [Information aggregation in SQL →](elicitation_05-aggregation.md)
