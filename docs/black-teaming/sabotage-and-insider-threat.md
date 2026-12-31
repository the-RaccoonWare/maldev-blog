# From OSS Sabotage to Modern Insider Threat

In 1944 the Office of Strategic Services published Field Manual No. 3, better known today as
the *Simple Sabotage Field Manual*. It was written for ordinary citizens in occupied territory who
had no training, no tools, and no safe way to receive instructions beyond a leaflet or a radio
broadcast. The CIA declassified it in 2008 with a note that it can be used as the reader sees fit.
What survived best from that document is not the fire starting and machine damage sections,
which were written for wartime sabotage against an occupying power and have no place in a
black team engagement or in anything resembling a lawful activity today. What survived, and
is still directly useful, is Section 3's organizational sabotage: a list of purely behavioral,
non destructive ways for an insider to degrade an organization's effectiveness without ever
touching a piece of equipment.

Read that list next to a modern insider threat job aid and the overlap is uncomfortable. The OSS
manual is, functionally, the oldest documented insider threat playbook on record. It is worth
pulling into any black teaming reference not for the parts about tool damage, but because it
gives a tester a ready made taxonomy of low and slow degradation that is nearly impossible to
attribute to malice, which is exactly the property a modern insider threat simulation should
be testing detection capability against.

## The organizational sabotage taxonomy

The manual's own framing is that purposeful stupidity, a non cooperative attitude, and faulty
decisions are a second category of sabotage that requires no tools at all and produces damage
through delay, friction, and morale loss rather than destruction. Paraphrased and grouped,
the recurring patterns are:

**Process inflation.** Insist everything go through official channels, refer decisions to committees,
and make those committees as large as possible. Demand written orders for things that never
needed them, then quibble over the wording once they arrive.

**Deliberate misunderstanding.** Ask for instructions to be repeated, claim confusion about
routine requests, and multiply the paperwork and clearances required for ordinary tasks.

**Delay as default.** Hold up delivery of anything until it is completely ready rather than releasing
it in parts. Order materials only once current stock is nearly exhausted, so routine delay
becomes an outage.

**Selective quality.** Apply perfectionist standards to unimportant work while waving through
defects in things that actually matter, so effort gets spent in the wrong places without an
obvious policy violation anywhere.

**Morale erosion.** Promote or praise weak performers, complain unfairly about strong ones, and
hold meetings when there is more pressing work to do. None of this is sabotage in any legal
sense. All of it measurably slows an organization down, and all of it is very hard to pin on a
single person because each individual act looks like ordinary incompetence or bad luck.

This is the part of the manual that belongs in a black team playbook: as a model for the kind of
low signal, high deniability friction an actual malicious insider produces, useful for designing
detection exercises, not as instructions to carry out.

## Why this maps onto modern insider threat doctrine

NCSC's National Insider Threat Awareness Month material defines an insider threat as anyone
with authorized access who uses it to harm an organization, wittingly or unwittingly, and the
same material lists espionage, unauthorized disclosure, and sabotage side by side as outcomes
of the same underlying access problem. The 1944 manual and the 2024 insider threat definition
are describing the same failure mode eighty years apart: someone with legitimate access, acting
in ways that are individually explainable, cumulatively damaging, and resistant to any single
control.

CDSE's own counterintelligence student guide lists the modern indicators that a security
program is supposed to be watching for: unexplained affluence, repeated security violations,
hostile or vindictive behavior, inconsistent work hours, and misuse of information systems. None
of those indicators would catch the OSS manual's behavioral sabotage at all, because that
playbook was deliberately designed to look like ordinary human error. That gap is the actual
takeaway for a black team: a detection program tuned only to look for theft, exfiltration, or
financial motive will miss degradation that has no financial signature and no data movement to
alert on.

## Case study: Ana Montes

Montes spent seventeen years as a DIA senior analyst for Cuban affairs while working as a Cuban
intelligence asset, recruited during graduate school through a personal relationship rather than
a financial pitch. She took no payment beyond expense reimbursement, which defeated the
financial anomaly detection that most insider threat programs still lean on heavily. She never
removed a single document from her workplace in any form; she memorized details, wrote them
up at home, and transferred the result to encrypted disks for handoff. She passed a routine
polygraph with no deception indicated, and investigators later learned the Cuban service had
specifically trained her to control it through deliberate muscle tension.

A colleague's gut feeling in 1996, reported and then not acted on for four years, was the only
internal signal that ever surfaced before an unrelated FBI investigation connected the pieces.
That timeline is the clearest argument available for why insider threat detection cannot rely on
any single control, financial, technical, or behavioral, and needs the kind of layered reporting
culture that CDSE and NCSC guidance both push for.

For a black team, Montes is useful as a design target for tabletop and technical exercises: an
insider threat scenario with no financial anomaly, no unusual data transfer, no failed polygraph,
and only a colleague's unverified suspicion as the entry point. If your client's program has no
path for that suspicion to reach someone who will act on it, that is the finding worth writing up,
and it is a finding the OSS manual's behavioral taxonomy above can help you build realistic non
technical pretext scenarios around.

## Sources

- Office of Strategic Services, *Simple Sabotage Field Manual*, Strategic Services Field Manual No. 3 (1944, declassified 2008)
- National Counterintelligence and Security Center, press release on National Insider Threat Awareness Month (2024)
- Center for Development of Security Excellence, *Counterintelligence Awareness and Security Brief* student guide
- Center for Development of Security Excellence, case study: *Ana Belen Montes, Conspiracy to Commit Espionage*
