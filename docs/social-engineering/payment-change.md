# A payment change with two approvals

Two people approved a supplier's new bank details. Both followed the checklist. The supplier still disputes the change. Before you write “human error” in the incident report, trace where each reviewer got their information.

This is a fictional business email compromise (BEC) investigation. The records contain no real account numbers or payments.

## Follow the evidence

| Time (UTC) | Record | Observation |
| --- | --- | --- |
| 13:06 | Mail gateway | Message M-6 requests a change for supplier S-22 |
| 13:18 | Case C-11 | First reviewer attaches M-6 as supporting evidence |
| 13:30 | Finance system | Second reviewer approves C-11 using the same attachment |
| 13:32 | Supplier register | Payment destination changes from D-1 to D-2 |
| 13:41 | Treasury | Payment batch P-7 placed on hold |
| 13:50 | Supplier management | Existing supplier contact disputes the request |

**Your call:** how many independent confirmations of D-2 do you have? Can you already report a financial loss?

??? example "Compare your assessment"

    The file records two approvals and zero independent confirmations of D-2. Both decisions depend on M-6. The change to the register is confirmed. A hold on P-7 does not establish whether funds ever moved.

    Ask treasury for the settlement status and all payments referencing D-2, including earlier batches. Preserve the change history before correcting the record. The supplier's dispute warrants investigation, but it does not identify which mailbox, if any, was compromised.

## Separate three questions

1. **Who sent the message?** Preserve the original message with headers and the gateway trace. Distinguish evidence about the sending domain from evidence about the person authorized to change a contract.
2. **Who authorized the change?** Compare the request with the supplier agreement. Record how a known supplier contact independently confirmed or disputed it. Use a contact record that predates the request.
3. **What actually changed?** Join the supplier audit trail to payment instructions and settlement records. Capture the old and new destination identifiers, the time the change took effect and the correction time.

## A practical retest

Give finance a synthetic case in a training environment. Ask a second reviewer to locate the source of each approval. A useful outcome is a documented hold, an independent confirmation reference and a named person responsible for releasing or rejecting the change.

If the process requires a second click but gives the second reviewer no independent source, fix the workflow before scheduling another awareness session.

**Further reading** · [FTC guidance on independent verification](https://consumer.ftc.gov/articles/how-avoid-scam) · [Help desk impersonation](help-desk-recovery.md)
