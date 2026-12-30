# What a badge event can prove

At 18:04, the access panel says *granted*. At 18:06, a workstation records a sign-in. Someone asks whether the badge holder used the workstation. Can you defend that conclusion?

At RaccoonWare, **Black Teaming** means an authorized exercise that examines physical security, human decisions and digital evidence together. The term varies between organizations. We define the exercise by its written scope and the question the team has agreed to test.

## The exercise

Facilities and the CSIRT are reviewing a simulated incident in a training room. The controller supplies the following fictional records. The badge reader and workstation use UTC. A clock check found that the door sensor was **45 seconds fast** throughout this interval.

| Source | Recorded time | Event |
| --- | --- | --- |
| Reader R-2 | 18:04:00 | Access granted to badge B-17 |
| Door contact D-2 | 18:04:50 | Door opened |
| Door contact D-2 | 18:04:58 | Door closed |
| Endpoint WS-8 | 18:06:00 | Interactive sign-in for training account U-42 |
| Inventory | 18:09:00 | WS-8 listed in training room 2 |

**Try it first.** Correct the clock difference, calculate how long the door was open and write a one-sentence finding that does not overstate the evidence.

??? example "Compare your finding"

    Subtract 45 seconds from the door sensor times. The door opened at 18:04:05 and closed at 18:04:13, an eight-second interval. The workstation sign-in followed the opening by 115 seconds.

    **A defensible finding** — Reader R-2 accepted B-17 five seconds before D-2 reported opening. WS-8 recorded an interactive sign-in for U-42 later in the same interval. The records do not identify who crossed the threshold or operated the workstation.

## Check the joins

- **Reader to door.** Ask facilities to confirm the reader-to-door mapping that applied at the time. Similar asset names are a weak basis for correlation.
- **Badge to person.** An assignment record tells you who was issued the badge. Treat the identity of the presenter as a separate question.
- **Workstation to room.** A later inventory snapshot may be stale. Check the asset history before attributing an event to a location.
- **Clock to clock.** Retain both the original and corrected time. Record who measured the offset, when they measured it and the uncertainty.

## Debrief

Ask facilities and the CSIRT to write their conclusions independently, then compare them. If either account names a person without supporting evidence, revise the reporting template. Give each claim a source, a confidence level and a practical way to resolve uncertainty.

**Further reading** · [NIST SP 800-53 Rev. 5, physical access and audit controls](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final) · [Design a joint tabletop exercise](joint-tabletop.md)
