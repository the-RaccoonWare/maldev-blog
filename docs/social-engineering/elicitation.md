# Elicitation: the detail you almost corrected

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

## Recognize the urge to answer

The technique names in elicitation briefings are helpful vocabulary for a debrief. In the moment, it is often easier to notice your own reaction.

| What you catch yourself thinking | Pattern you may recognize | A reply you can actually use |
| --- | --- | --- |
| “That is wrong. I should fix it.” | Assumption or deliberate error | “The announcement is the source I can point you to.” |
| “Neither of those numbers is right.” | Bracketing, where someone suggests a range | “I can only discuss published figures.” |
| “They told me about their project. I owe them the same.” | Reciprocity | “Thanks for sharing that. I can talk about our published results.” |
| “I should prove I know what I'm talking about.” | Flattery or skepticism | “I can explain the method using a public example.” |
| “They repeated the last word. Maybe I was unclear.” | Word echo | “Was there something in the talk you wanted me to clarify?” |

A colleague might repeat a word because the room is noisy. A journalist may ask for a range because you have just declined to give an exact figure. Neither observation establishes intent. Pay attention to the information at stake and whether the person respects a clear limit.

The CDSE guide *Accidental Conversations* makes a useful distinction between a **pull** and a **push**. In a pull, you feel invited to fill a gap. In a push, the other person supplies a detail and you feel like correcting it. Back at the coffee machine, April came from the other person. The word *pilot* came from you.

Try underlining only the words you added. It is a quick way to see what the other person learned, even if they did most of the talking.

## Keep the conversation useful

A common awareness exercise asks people to spot the moment a conversation becomes suspicious. I prefer a smaller question. **Which part of my answer could I show everyone in this room?**

```mermaid
flowchart TD
    A["Pause before confirming a detail"] --> B{"Is this exact detail public?"}
    B -->|Yes| C["Point to the published source"]
    B -->|No or unsure| D{"Can you verify authorization?"}
    D -->|Yes| E["Continue in the approved channel"]
    D -->|No| F["Leave the detail unconfirmed"]
    F --> G["Offer a public example or end the exchange"]
```

If you are speaking at an event, keep a link to the public slides handy. That gives you somewhere useful to send people. If someone genuinely needs a private answer for work, the relevant project owner can check the request through an established channel.

A relaxed manner, a long conversation and good rapport tell you very little about what a person is entitled to know. There is no need to diagnose their motives before deciding what you can share.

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

## Field note: what would you tell the CSIRT?

Back at the conference, a speaker gets a follow-up message. Read the fictional records in order and decide what, if anything, was disclosed.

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
| **What** might have been disclosed? | The speaker recalls mentioning a trial. The speaker did not confirm the name in writing. |
| **Where** did each exchange happen? | The conversation took place during a conference break. The later exchange is preserved in the message thread. |
| **When** did it happen? | Around 10:35 UTC from memory. The messages are timestamped 11:10 and 11:14 UTC. |
| **Why** does this need review? | The slides do not mention a trial. Can the project owner check whether it was public by 10:35 UTC? |

Attach the original thread and the version of the slides shown that day through the approved case system. If you remember the gist of a sentence, write it as a paraphrase. Quotation marks make a rough memory look like a transcript.

For a team exercise, ask two people to review the same case independently. Give one the slides and the correspondence. Give the other the speaker's recollection as well. Compare the findings. Which conclusions changed, and which stayed the same?

That is the skill worth practicing over coffee. You can be generous with what you know and precise about what you are free to share.

## Sources and related cases

- Federal Bureau of Investigation, [*Elicitation*](https://ucr.fbi.gov/investigate/counterintelligence/elicitation-brochure), particularly the discussion of conversational cues and deflection.
- FBI Office of Private Sector, *Eliciting Corporate Information*, one-page awareness brief.
- Defense Counterintelligence and Security Agency, *Elicitation* (2021), on aggregation and handling unexpected enquiries. See also the [DCSA counterintelligence guide, page 5](https://www.dcsa.mil/Portals/128/Documents/CI/DCSA%20Outreach%20Pamphlet_CIBestPracticesBook_2024.pdf#page=5).
- Center for Development of Security Excellence, [*Accidental Conversations*](https://www.cdse.edu/Portals/124/Documents/jobaids/ci/Accidental-Conversations.pdf#page=5) (June 2025), on the direction of information in a conversation.
- Federal Bureau of Investigation, [*Visitors: Risks & Mitigations*](https://www.fbi.gov/file-repository/counterintelligence/risks-mitigations-of-visitors-brochure.pdf), on preparing hosts and handling follow-up requests.

Continue with [help desk impersonation](help-desk-recovery.md) or [a payment change with two approvals](payment-change.md).
