# Elicitation 04 · Rapport and the change of subject

**Part 04 of 08** · [Elicitation series](elicitation.md#choose-a-path-through-the-series)

Ask our fictional conference speaker what stood out. The coffee was the most memorable part of the conversation. It was terrible. By the time the speaker sat down again, the two of them had spent five minutes agreeing on that point.

A colleague later asks what they talked about. “Mostly coffee” is accurate. It also leaves out the only sentence the project owner needs to review.

## Reconstruct the change of subject

The course material describes rapport, a move towards a narrower subject and a return to the original conversation. CDSE calls one version *macro to micro to macro*. For a debrief I draw two tracks. One follows the topic. The other follows the material that was available to share.

```mermaid
flowchart TD
    A["Conference break"] --> B["Talk and coffee"]
    B --> C["Release schedule"]
    C --> D["Back to coffee"]
    E["Public slides"] --> F["June release"]
    G["Speaker recollection"] --> H["Possible pilot reference"]
    C --> I{"Which claim needs review?"}
    F --> I
    H --> I
    I --> J["Was the pilot public at the time?"]
```

Remembering how the exchange ended will not answer that last question. The end of the conversation and the end of the disclosure window can be several minutes apart.

## Three passes over the same notes

Here is a fictional reconstruction. The speaker has given a rough order. There is no recording.

| Segment | Speaker remembers | Independent record | Open question |
| --- | --- | --- | --- |
| A | Discussing the keynote with another attendee | Event programme lists the keynote | Did these two people attend it together? Unknown. |
| B | Referring to a June release | Slides distributed at 10:00 UTC | Which version was visible at the time? |
| C | Possibly mentioning an April pilot | No transcript | Who first used the word *pilot*? |
| D | Returning to coffee | A receipt has a time, no dialogue | Does the time actually constrain segment C? |
| E | Receiving a message later | Original message and timestamp | Which details appear for the first time in writing? |

**First pass, preserve the account.** Let the speaker describe the exchange in their own words. Record approximate order, any uncertainty and the time the account was taken. Keep a later clarification as a separate entry. A speaker who changes their estimate after checking a calendar has given you useful provenance.

**Second pass, test the boundary.** Mark the earliest point at which the answer might have depended on internal material. In this example that is C. One reviewer might want to start at B if the public slide version is disputed. Record why the two reviewers disagree.

**Third pass, look for independent support.** A forwarded copy and a screenshot of the same message have one origin. A colleague who heard the story after lunch can confirm when they were told. They cannot independently confirm the words at the coffee machine.

## What to do with rapport and baseline

The course uses *baseline* for the point of comparison you carry into an interaction. In a security review I use the agreed purpose of the meeting as the baseline. For a public Q&A that might be the released deck. For a supplier visit it might be an approved demonstration with a named audience.

A fast conversation, a long pause, eye contact or a change in posture may stand out to a witness. None answers whether a person had permission to receive a file. A useful note describes the specific change in scope.

> “The session covered a public release. The later message asked for confirmation of a customer identity. We sent the slide link.”

That note still works if everyone involved was acting in good faith.

## Change one fact

Suppose the speaker set a limit during the break and the follow-up asks for exactly the same private detail. How would you document persistence?

??? example "A record that another analyst can check"

    Preserve the original message. Record the speaker's recollection of the earlier limit and identify the repeated subject. If the limit also appears in writing, cite that message separately. If the follow-up instead asks for the slide URL the speaker offered, record that difference. Both versions involve a second contact. Only one revisits the declined request.

For a deeper comparison of witness accounts and service records, see [what a badge event can prove](../black-teaming/badge-and-door.md).

## Take the interviewer’s seat

In [the practical exercise](elicitation_04a-interview-lab.md), a host remembers sending “the dashboard”. Follow the interview from that ambiguous phrase to two separate records, then use a design workshop to turn the host's account into testable requirements.

## Reading notes

Compare the opening and closing scenes of [CDSE, *Accidental Conversations* (June 2025)](https://www.cdse.edu/Portals/124/Documents/jobaids/ci/Accidental-Conversations.pdf) with the topic changes in the *Elicitation Process* illustration. The two tracks and three review passes above form a retrospective exercise. The [visitor case](elicitation_06-visitors.md) applies the same test to a document.

---

[← Recognizing 17 conversational patterns](elicitation_03-techniques.md) · [Series guide](elicitation.md#choose-a-path-through-the-series) · [How to run a debrief →](elicitation_04a-interview-lab.md)
