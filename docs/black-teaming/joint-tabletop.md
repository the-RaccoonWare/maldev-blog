# Run a joint exercise with facilities and the CSIRT

A visitor pass is still active after the visitor has signed out. Reception assumes the pass expired automatically. The identity team believes reception disabled it. Who owns the next decision?

This Black Teaming tabletop uses fictional records only. You can run it in a meeting room without approaching a live facility, contacting uninvolved people or changing production access.

## Agree on the rules

Write down the sponsor, exercise controller, participating teams, start and end times, permitted evidence and stop conditions. Use a fictional site, test identities and a separate exercise channel. Assign one person to record decisions and one to call a stop.

If a real incident appears, a participant raises a safety concern or live personal data enters the exercise, pause the scenario. Hand real events to the normal response process. The controller decides whether the exercise can resume.

## Thirty minutes, three decisions

Give participants one row at a time. Ask them to name the owner, the evidence they need and how they will confirm completion.

| Elapsed | Controller provides | Decision to record |
| --- | --- | --- |
| 00 min | Visitor register shows checkout at 16:40 for pass V-12 | Who checks the state of the pass? |
| 08 min | Pass inventory still shows active at 16:55 | Who can authorize suspension, and who verifies the result? |
| 16 min | Reception finds the returned pass in its storage tray | What risk remains, and what evidence closes the case? |
| 24 min | Controller ends the scenario | Which process change will be retested, by whom and when? |

??? example "Facilitator notes and worked outcome"

    Checkout and physical return are established. The inventory may be stale, so ask the access-control owner for the authoritative state and the last synchronization time. Keep the case open until the responsible team confirms the effective state.

    In one possible outcome, facilities confirms that the credential expired at 16:42 and the inventory last synchronized at 16:35. The apparent exposure is a reporting delay. Record the two-minute interval separately and compare it with the agreed expiry policy.

    If the credential actually remains active, the exercise team should describe the approved suspension and verification steps. No one should change a real credential as part of this tabletop.

## Make the finding testable

A useful finding might read “Reception cannot tell whether checkout revoked a pass because the inventory omits the last synchronization time.” Give the access-control owner a concrete retest. Repeat the tabletop with a delayed inventory update and check whether reception can distinguish pending synchronization from an active pass.

Measure the time to assign an owner and the time to verify the final state. A fast acknowledgement and a verified resolution answer different questions.

## Add a conversation to the exercise

In [Elicitation in Black Teaming](elicitation-at-checkout.md), the host assumes that returning a badge also ends access to the demo PDF. Run the interviews before showing the log entries, then compare the team's predictions with the recorded decisions.

**Further reading** · [NIST SP 800-115, assessment planning and rules of engagement](https://csrc.nist.gov/pubs/sp/800/115/final) · [What a badge event can prove](badge-and-door.md)
