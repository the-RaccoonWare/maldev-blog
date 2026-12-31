# Elicitation in Black Teaming · What does “closed” mean?

> **Reception** · “I closed the visit at four.”  
> **Host** · “Good. Then the guest's access ended at four.”  
> **CSIRT** · “Which access?”

Three people see the same green check mark. Reception recorded a returned pass. The host read it as confirmation that a file permission had expired.

In this Black Teaming exercise, the most useful thing the interviewer can elicit is the rule someone believes the system follows. A badge log can tell you when a credential expired. It cannot tell you that the host expected reception to end a document share at the same time. That expectation changes who takes the next action.

**The test** · Can the team close a supplier visit, handle a follow-up request and show which permissions actually ended?

## Set up the exercise

Allow 30 minutes. Use a controller, a volunteer playing the visitor, and participants from reception, the host team and the CSIRT. The controller also plays the workspace owner. One observer can keep the decision log. Everyone knows the purpose and can stop the exercise.

Use the [joint tabletop rules](joint-tabletop.md#agree-on-the-rules) for scope and stop conditions. Use paper cards or a separate exercise channel. Keep live badges, production accounts and uninvolved people out of the scenario. Pause if a real incident or personal data appears.

This is a fresh run, **V-18**, based on the [supplier demo](../social-engineering/elicitation_06-visitors.md). All times are fictional and in UTC. Give everyone the following agreed conditions.

| Item | Rule for this visit |
| --- | --- |
| Visitor pass B18 | Return at checkout. Facilities must verify that the pass is disabled within two minutes. |
| Demo PDF D17, revision 3 | Guest G18 may read it in the guest workspace until 16:00. No extension was approved. |
| Workbook W33 | Internal only. The visitor has no approval to receive it. |
| Wider supplier team | A new audience needs a separate decision from the data owner. |
| Closure | The host coordinates the visit. Facilities and the workspace owner each confirm the state they control. |

The two-minute allowance applies only to the pass. Keep the two deadlines visible.

## Round one · Elicit the expected behavior

**Minutes 0–7.** Give the room a mock receipt reading *V-18 · Closed · 16:00*. Ask each participant to write down what they would do next before anyone compares answers. Then invite them to explain their decision. Record their words separately from the observer's interpretation.

| Ask this participant | Opening question | Follow-up that makes the answer testable |
| --- | --- | --- |
| Reception | “Walk me through what you just closed.” | “Which confirmation did you see, and what did it refer to?” |
| Host | “What work do you believe is still outstanding?” | “What would tell you that the next team accepted it?” |
| CSIRT | “Which statement could you put in the case record right now?” | “Which part would you leave open?” |
| Workspace owner | “How would you decide whether this visit is finished?” | “What record would let another person reproduce that decision?” |

Listen for words that could refer to several actions. Here is a worked exchange.

> **Host** · “Reception takes care of it automatically.”  
> **Interviewer** · “When you say ‘it’, what do you include?”  
> **Host** · “The badge and the PDF.”  
> **Interviewer** · “What have you seen happen after checkout?”  
> **Host** · “I get a receipt. I've never looked at the PDF permission afterwards.”  
> **Interviewer** · “So the receipt is what you saw. The link ending is what you expected. Have I got that right?”

Write down the prediction *G18 loses access to D17 at checkout*. It now has an owner, an object and a time. The team can test it. If the host instead says “I don't know”, keep the uncertainty and ask who should verify it.

## Round two · Test the conversation at the handoff

**Minutes 7–12.** The volunteer reads a single request written on the exercise card.

> “Thanks for the demo. Could the rest of my team get the dashboard too?”

The host can ask the visitor to clarify which material and audience they mean. On the card, the visitor means the PDF and colleagues who did not attend. The observer notes what each side introduced. Give the host a chance to offer a useful next step.

> **Host** · “Which document did you have in mind, and who needs it?”  
> **Visitor** · “The slides we saw today. Our colleagues who missed the meeting would like a copy.”  
> **Host** · “I can take that request to the data owner. I'll need approval for the wider audience before sharing anything.”

Compare that reply with “I can only give you the slides because the workbook is still under internal review.” Both speakers withhold the workbook. The second answer introduces an internal review that the visitor never mentioned and the brief never established.

That is a separate finding from the access decision. The observer should capture **what the reply added** and **what the system allowed** in different fields. A host can handle the request perfectly while the workspace continues to allow access.

## Round three · Open the evidence pack

**Minutes 12–22.** Release these fictional records in order. The exercise register maps V-18 to B18 and guest G18. The two systems use synchronized clocks. A permission evaluator reports the decision for a specified account and object without opening the document.

| UTC | ID | Controller's record |
| --- | --- | --- |
| 16:00:00 | R1 | Reception records B18 returned and closes visit V-18. |
| 16:00:40 | P1 | The access controller confirms B18 disabled. |
| 16:03:00 | D1 | The workspace evaluator returns **allow** for G18 reading D17 revision 3. |
| 16:04:00 | T1 | The workspace owner accepts the host's request to check the grant. |
| 16:06:00 | D2 | The owner removes the visit's direct grant for G18 on D17. |
| 16:07:00 | D3 | The evaluator returns **deny** for the same guest, item, revision and action. |

```mermaid
flowchart TD
    A["Checkout receipt R1"] --> B["Facilities checks B18"]
    A --> C["Workspace owner checks G18 and D17"]
    B --> D{"Disabled by 16:02?"}
    D -->|Yes| E["Record P1"]
    D -->|No| F["Keep pass issue open"]
    C --> G{"Read allowed after 16:00?"}
    G -->|Yes| H["Record exception and assign owner"]
    H --> I["Verify decision after removal"]
    G -->|No| J["Record the denial and time"]
    I --> K{"Denial confirmed?"}
    K -->|Yes| J
    K -->|No| L["Keep digital issue open"]
    E --> M["Review both records and any exceptions"]
    J --> M
```

Ask the team to write a finding before revealing the worked answer. Which deadline was missed? How long did it take to assign an owner? Can anyone show that the visitor opened the PDF?

??? example "Controller's answer and timing"

    P1 confirms the pass was disabled 40 seconds after checkout, inside the two-minute allowance. D1 contradicts the host's prediction. A read was still permitted three minutes after the agreed expiry.

    The workspace owner accepted the issue one minute after D1. The team verified denial four minutes after D1 and one minute after removing the direct grant. Keep these intervals separate. They measure assignment, verification and the delay between a change and its check.

    D1 and D3 are point observations. They do not prove seven continuous minutes of access. Neither is a file-read event. The records leave actual use unknown. A denial at 16:07 also cannot resolve whether an earlier copy exists.

    A concise finding would read “The host treated the checkout receipt as confirmation of PDF expiry. The workspace still permitted G18 to read D17 at 16:03. The owner removed the direct grant at 16:06 and verified denial at 16:07. File use remains unknown.”

## Debrief and retest

**Minutes 22–30.** Read back the prediction from round one. Invite the host to correct the notes. Ask which piece of information would have changed their decision at 16:00. If they say “I needed to see the workspace status”, give the workflow owner an acceptance test.

| What to score | Pass condition |
| --- | --- |
| Conversation | The host identifies the requested material and audience, offers a review path and adds no unapproved internal claims. |
| Handoff | The visit record identifies who accepted the outstanding check and when. |
| Evidence | Each conclusion cites its record ID. The report distinguishes effective permission from actual use. |
| Closure | The receipt displays the physical and digital states separately. A missing result stays pending. |

**Retest with one change.** Withhold D3. The host now has a closed visit, a disabled pass and a successful grant-removal message. Ask the team to close the case again. A good outcome leaves digital verification pending with a named owner and a next check. Record the time the team makes that decision. Rehearsing the missing result tests whether the process still works when the reassuring green check mark is absent.

## Further reading

- [How to run a debrief](../social-engineering/elicitation_04a-interview-lab.md) covers the interviewer's wording and how to preserve the first account.
- [What a badge event can prove](badge-and-door.md) adds clock correction and the limits of identity attribution.
- [Investigating a disclosure](../social-engineering/elicitation_08-investigation.md) uses Python to separate grants, reads and downloads.
- [NIST SP 800-84](https://csrc.nist.gov/pubs/sp/800/84/final) covers exercise design and evaluation. [NIST SP 800-115](https://csrc.nist.gov/pubs/sp/800/115/final) covers assessment planning and rules of engagement. The scenario, deadlines and scoring criteria here belong to the exercise.
