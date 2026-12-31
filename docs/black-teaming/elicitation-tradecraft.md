# Elicitation Tradecraft for Black Team Engagements

Most social engineering writeups focus on phishing templates and pretext scripts. What they
skip is the actual mechanism that makes a pretext work once you are face to face, or voice to
voice, with a target: elicitation. This is the part of the craft that civilian counterintelligence
agencies have been teaching their own people for decades, and it maps almost one to one onto
what a black team operator needs during an authorized in person or vishing engagement.

This note is a working reference for engagements that are in scope, written, and authorized.
Elicitation as described here is a conversational technique for drawing out information the
target did not intend to share. It is not a recruitment playbook, and nothing here should be
read as guidance for turning an employee into a long term asset. That is a different activity
with a different legal status, covered briefly in the case study section as a cautionary example,
not as a method.

## Why elicitation beats a script

A scripted pretext breaks the moment a target asks an unscripted question. Elicitation does not
rely on the target believing your cover story in full. It relies on exploiting a short list of very
ordinary human tendencies: the wish to be polite to a stranger, the wish to sound competent
about your own job, the habit of correcting someone who got a detail wrong, and the general
assumption that other people are telling the truth. Civilian counterintelligence material, most
usefully the FBI's elicitation brochure and the CDSE job aid "Accidental Conversations", groups
these tendencies into four buckets that double as a planning checklist for an operator:

- **Ego**: the target wants to look knowledgeable, competent, or important.
- **Reciprocity**: the target feels obligated to match what you just shared.
- **Social pressure**: the target wants to avoid looking rude, evasive, or difficult.
- **Cognitive cue**: the target has trouble spotting assumptions baked into your question.

A pretext built only on cover identity will stall as soon as it is tested. A conversation built on
one or two of these levers keeps moving even when the target is half suspicious, because the
target's own instincts are doing the work of filling silences and correcting your errors.

## The technique catalog

The following techniques are paraphrased from FBI, DCSA, and CDSE counterintelligence
awareness material. They were written for defenders, which is exactly what makes them useful
offensively: they are a distillation of what reliably works against untrained people.

**Feigned ignorance.** Present yourself as new to the topic and ask the target to explain it. This
is the single most reliable opener for a researcher, journalist, or "new hire from another site"
pretext, because it gives the target permission to talk at length without feeling interrogated.

**Flattery and appeal to ego.** Compliment the target's competence or the sophistication of their
work before asking a specific question. People who have just been told they are clearly the
expert in the room tend to keep demonstrating it.

**Assumed knowledge.** Reference a detail, a team, or a tool as if you already know it, so the
target either confirms it or corrects you with a more accurate detail. "The integration team you
work with on the XR line, right?" gets you further than "which team do you work with?"

**Deliberate false statement.** State something plausible but slightly wrong. Most people cannot
resist correcting a stranger who got a technical detail wrong, and the correction is usually more
precise than anything a direct question would have produced.

**Bracketing.** Offer a wide high and low estimate so the target narrows it for you. "I'd guess
your refresh cycle is somewhere between a day and a couple of weeks" invites a specific answer
in a way that "how often does it refresh" does not.

**Criticism and feigned disbelief.** Mildly criticize the target's organization, tooling, or approach.
People defend what they are proud of, and the defense usually contains the detail you wanted.

**Quid pro quo.** Volunteer a piece of information, real or invented but plausible, before asking.
"We had the same incompatibility issue with our old platform, did you see it too?" sets up an
expectation of reciprocal sharing that a cold question does not.

**Good listener and mirroring.** Nod, repeat the target's last few words back as a question, and
let silences sit. Most people are uncomfortable with silence and will fill it with more detail than
they intended to give.

**Oblique reference.** Ask about something adjacent to the real target. A question about catering
or badge procedures during a facility visit can establish vendor access patterns without ever
asking about the thing you actually care about.

**Macro to micro, and back.** Open on an industry wide or economic topic, narrow gradually to
the target's specific program, then widen back out before the conversation ends. People recall
the start and end of a conversation far better than the middle, which is where you do your work.

**Three step structure.** Build rapport on something irrelevant, shift to the topic of interest, then
return to something irrelevant before parting. This is the same memory effect as macro to micro
applied to the whole interaction rather than a single exchange.

## Where this fits in an engagement

Conferences and trade shows are the highest value, lowest suspicion venue for this kind of work,
and the DSS and CDSE material is explicit that technical experts get targeted this way routinely,
not rarely. A badge, a name tag, and an honest sounding affiliation buy you more legitimacy at a
booth or in a hallway conversation than almost any phone pretext will. Vendor and long term
visit scenarios work the same way: a joint venture, an internship, or a multi day site visit gives
you repeated contact with the same people, which lets you build the rapport that makes later
elicitation attempts land softer.

For a vishing or help desk pretext, feigned ignorance combined with assumed knowledge is the
strongest opening pair. For an in person badge tailgate or vendor visit, oblique reference and the
three step structure do the most work, because you have time and repeated contact to spend.

## What the defenders are trained to notice

Know this list, because it is exactly what a trained target or a security officer has been told to
watch for, and it is what your pretext needs to avoid triggering:

- disproportionate interest in one narrow topic
- a question reformulated after it was deflected once
- conversational bridging from small talk toward a specific program or technology
- density of questions circling back to the same subject
- unusual persistence after a vague or evasive answer

The deflections they are trained to use are equally short: answering with a question, giving a
vague non answer, referring you to a public source, or simply stating they would need to clear
the topic with security. If you get any of these on a first attempt, do not push on the same
thread. Back off to irrelevant topics and either end the interaction cleanly or come back to the
subject through a different angle later.

## Case studies worth knowing, not imitating

**Glenn Duffie Shriver** was approached through a paid academic writing opportunity while
studying in China, praised for an unclassified paper, and paid for it. The initial contact looked
exactly like academic solicitation as described in the DoD counterintelligence material: a benign
request, flattery, a plausible sponsor. It only became espionage later. The lesson for an operator
is about pacing: a single low stakes interaction, repeated and rewarded, is how trust gets built
without ever feeling like a recruitment pitch.

**Ana Montes**, covered in more depth in the companion black teaming note on insider threat, is
the long game version of the same principle. Seventeen years of undetected access came from
patience and the absence of financial motive that typical fraud detection looks for, not from any
single clever trick.

Neither case is a technique to copy. Both are reminders that the four psychological levers above
are not theoretical, they are the actual mechanism behind real operations, which is why they
belong in an authorized assessment rather than being left as something only the other side
understands.

## Sources

- FBI, Office of Private Sector, *Eliciting Corporate Information* and *Elicitation* brochure
- OSAC Research & Information Support Center, *"Have you got a minute?" Understanding elicitation approaches* (2018)
- Center for Development of Security Excellence, *Accidental Conversations: Elicitation Techniques and the Science Behind Them* (2025)
- Defense Counterintelligence and Security Agency, *Elicitation* (2021)
- CDSE, *Foreign Collection Methods: Indicators and Countermeasures*
