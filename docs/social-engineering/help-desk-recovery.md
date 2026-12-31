# Help desk impersonation and account recovery

The ticket says *resolved*. The employee says they never called. The identity log shows a new authenticator. Which event would you use as the start of the incident?

Social engineering tries to influence a person's decision. In a help desk investigation, the useful question is which decision allowed an account change and what evidence supported it. A convincing voice on a call leaves little in the identity log. The resulting change often leaves a much clearer record.

## Reconstruct the decision

This fictional case uses one account, `U-047`. All times are UTC on the same day. The event names are illustrative.

| Time | Source | Event |
| --- | --- | --- |
| 09:02 | Service desk | Recovery ticket R-81 opened for U-047 |
| 09:05 | Service desk | Agent recorded “verified” with no method or reference |
| 09:08 | Identity provider | Authenticator A-19 registered for U-047 |
| 09:09 | Notification service | Change notice sent to the pre-existing contact |
| 09:12 | Service desk | Employee disputed the change through a separate support channel |
| 09:17 | Identity provider | Sessions revoked for U-047 |

**Before opening the answer**, decide which facts you can report, which records you still need and whether the account is safe to return to its owner.

??? example "Compare your incident timeline"

    Start the review at 09:02. The earliest confirmed change to the account is 09:08. At 09:12 there is a dispute. The “verified” flag tells you what the agent recorded, but the record lacks the evidence needed to reproduce that decision.

    Nine minutes elapsed between registration and session revocation. These events alone establish neither a successful sign-in with A-19 nor removal of A-19. Check authentication details, the current list of bound authenticators and any application activity in that interval.

## What to preserve

- **Service desk** — ticket history, agent ID, approval reference and verification method. Keep secret answers and recovery codes out of tickets.
- **Identity provider** — immutable account ID, change actor, authenticator ID, enrollment and removal events. Distinguish the administrator who made a change from the account affected by it.
- **Account owner** — a record of independent confirmation using a contact established before the disputed change. A notification marked “sent” gives no evidence that the recipient saw it.

## Close the loop

Coordinate with the identity team to suspend disputed access, remove any unauthorized method and restore access through the approved recovery process. Check that the employee can sign in again and that no activity remains unexplained. Record the evidence for each decision.

For the next exercise, measure how often a reviewer can reconstruct the verification decision from a ticket. A count of closed tickets cannot answer that question.

**Further reading** · [NIST guidance on account recovery](https://pages.nist.gov/800-63-4-Implementation-Resources/account-recovery/index.html) · [A payment change with two approvals](payment-change.md)
