# Elicitation 02 · The psychology of answering

**Part 02 of 08** · [Elicitation series](elicitation.md#choose-a-path-through-the-series)

I can leave a typo in a slide alone for about half a second. Put a wrong date next to a project I worked on and I have to make a conscious effort to let it sit there.

That reflex is useful in an engineering review. At a conference it can put an unpublished date into the record. The first thing I want to understand in a debrief is why the answer felt so appropriate at the time.

## Four explanations for the same correction

The Center for Development of Security Excellence groups conversational techniques under *ego*, *reciprocity*, *social pressure* and *cognitive cues*. These are useful prompts for a conversation with the speaker. Only the speaker can tell you which, if any, fits.

| CDSE category | What the speaker might remember | Debrief question |
| --- | --- | --- |
| Ego | “I owned that release. I couldn't let the wrong story stand.” | Which part of the record did you want to put right? |
| Reciprocity | “They had told me a lot about their own rollout.” | Did you feel you owed them a comparable example? |
| Social pressure | “Everyone at the table was waiting for me.” | What would have made it easier to defer the answer? |
| Cognitive cue | “I was busy working out which month they meant.” | What did you take for granted while you were thinking about the date? |

A team can do something about each of these. Give a speaker a reliable public reference. Agree on a way to defer questions. Let a colleague take over the microphone while the speaker checks a fact. Labelling someone “too helpful” gives the team very little to change.

## The assumption hidden inside an answer

Take the correction from [the coffee break](elicitation.md). Someone mentions April and the speaker replies that the date was only for the pilot. Write the possible claims separately.

- **A** · A date in April appears somewhere in a plan.
- **B** · The plan concerns a pilot.
- **C** · That pilot took place.
- **D** · The pilot involved a named customer.

The speaker may have intended to clarify A. The words also supply B. To establish C you would need evidence of execution. To establish D you would need a reliable record of participation. Keep those questions separate when you check the story.

```mermaid
flowchart TD
    A["I want to correct the date"] --> B{"What can I cite?"}
    B -->|Release note| C["June release"]
    B -->|Internal plan| D["April pilot date"]
    C --> E["Share the public wording"]
    D --> F{"Can I answer the public part alone?"}
    F -->|Yes| E
    F -->|No| G["Defer to the project owner"]
```

A useful reply is “The release note says June. I can send you the link.” Read that sentence again and list every fact it adds about April. The list is empty.

## A calibration exercise for the room

Suppose a fictional workshop uses 100 written scenarios. Ten include a detail outside the approved brief. Reviewers flag eight of those and eighteen of the remaining ninety because the exchange sounds awkward.

| Review outcome | Outside the brief | Within the brief |
| --- | ---: | ---: |
| Flagged for review | 8 | 18 |
| Left alone | 2 | 72 |

Reviewers caught 8/10 cases, or **80% recall**. Of the 26 cases they flagged, only 8 were outside the brief, or **31% precision** after rounding. Those are properties of this invented exercise. They tell us nothing about the frequency of elicitation at real conferences.

Here is the practical consequence. If the team records every flag as a confirmed disclosure, it will write eighteen bad reports. If it treats the flags as questions, it can examine the underlying claims and find out why the two misses looked ordinary.

??? example "Run a second round"

    Keep the answer key fixed. Give reviewers the exact public brief and remove adjectives such as “nervous” and “friendly” from the case notes. Ask them to underline the words that exceed the brief. Count the misses and false alarms again.

    If the same people review the same cases twice, they may remember the answers. Swap equivalent case sets between groups before drawing conclusions about training quality.

## Reading notes

[CDSE, *Accidental Conversations* (June 2025)](https://www.cdse.edu/Portals/124/Documents/jobaids/ci/Accidental-Conversations.pdf), printed pages 3 and 4, provides the four categories. The claim labels and the workshop numbers above are RaccoonWare examples. The [FBI briefing](https://ucr.fbi.gov/investigate/counterintelligence/elicitation-brochure) also describes why people correct mistakes and volunteer explanations.

---

[← The detail you almost corrected](elicitation.md) · [Series guide](elicitation.md#choose-a-path-through-the-series) · [Recognizing 17 conversational patterns →](elicitation_03-techniques.md)
