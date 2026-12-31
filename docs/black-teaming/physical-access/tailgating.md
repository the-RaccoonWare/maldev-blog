# Tailgating and residual access · One badge, two people

At 14:02, a training reader accepts one badge. An observer counts two people crossing the marked line. Five seconds later, the door contact reports *closed*.

Did the reader make the wrong decision? Did the second person have permission to enter? Could either person come back after the exercise?

Those are three separate findings. In this Black Teaming lab, the first person holds a valid test badge. The second is a volunteer playing a visitor. The controller knows who is allowed to cross in each round. The team has to ask for that information before it can interpret the count.

## What we are testing

For this exercise, **tailgating** means a second person enters on the same opening without the authorization required by the scenario. **Residual access** means the ability to enter remains after permission should have ended. Either can happen without the other.

An anti-passback rule concerns reuse of a credential. It does not provide an independent count of people. If the reader sees one presentation, a second crossing may never produce a second badge record. Decide in advance who or what can observe a crossing, and who should receive the report.

## The two STL files and the printed exhibits

![Two exercise exhibits against a light background. The red model has a tapered end and the dark model has an upright end.](exercise-exhibits.png)

*Exhibits A and B. The image is a rendering. It establishes appearance only.*

Keep the picture with the controller until the evidence round. The controller's inventory uses the first 12 hexadecimal characters of each source file's SHA-256 digest. These short references distinguish the two files in the case notes.

| Exhibit | Source model | SHA-256 prefix | Question for the observer |
| --- | --- | --- | --- |
| A · red | `Federkeil.stl` | `889b2a74afae` | What did you actually observe, and when? |
| B · dark | `Federwinkel.stl` | `348cf1a91bfc` | Which independent record would you need before reporting an effect on access? |

### Read the files before the session

Both supplied files are binary STL meshes. The two parts have different profiles. In the reference image, **Federkeil** has a sloping end and **Federwinkel** has a raised, angular end. Both show a connecting section with several bends. The colors belong to this illustration. A grey copy of A is still A.

| Local source | File size in bytes | Triangles | Physical exhibit label |
| --- | ---: | ---: | --- |
| `Federkeil.stl` | 202,284 | 4,044 | PA-01 |
| `Federwinkel.stl` | 156,484 | 3,128 | PA-02 |

If you hold the source files, open each in a local 3D viewer and match its profile to the reference image. Compare the digest prefix using `sha256sum Federkeil.stl Federwinkel.stl` on Linux or `Get-FileHash -Algorithm SHA256 -Path .\Federkeil.stl, .\Federwinkel.stl` in PowerShell. A mismatch means the bytes differ. A new export of the same shape can have a different digest.

A file fingerprint identifies a digital copy. To identify a physical print, give it its own exhibit number and record who supplied it. Keep the two identifiers in separate fields. A visual match alone cannot establish which file produced a particular object or how the object behaved.

### Use the prints in the evidence round

Before the session, put each available print in a separate transparent bag labelled PA-01 or PA-02. Keep both at the exercise table. If you have only the rendering, mark the record *image only* and skip the physical inventory.

1. **Identify.** Give the observer the render and one bag at a time. Ask them to describe a visible feature and match the object to a model without relying on color. Record any uncertainty.
2. **Document.** Have a second participant record the exercise ID, exhibit ID, source of the report, time received and custodian. Separate observations made at the table from statements on the scenario cards.
3. **Decide.** Read the two reports in the 12–18 minute round below. Ask which report needs a Facilities response and which fact justifies that decision. Keep the two bags in view as you swap the reports.
4. **Reconcile.** At closeout, check each bag against the inventory and record its return. A missing exhibit is an inventory discrepancy. Establish the door state independently.

For example, an observer could write *“14:12 UTC · PA-02 received from the controller in a labelled bag. Its raised end matches the dark object in the rendering. No observation places this specimen at the reported opening.”* That record preserves the useful comparison without inventing a cause for the fault.

!!! warning "Exercise boundary"

    Use a marked line in a training room, consenting participants and a fictional event feed. Keep images and any bagged prints on the evidence table. Do not install anything on a door, interfere with locking hardware or obstruct an exit. Stop if an uninvolved person enters the exercise, a safety concern arises or a real incident is reported. Facilities handles real door faults through the site's normal procedure.

## Run the test in 25 minutes

**Minutes 0–5 · Agree on the rules.** The exercise lead records the sponsor, participants, marked boundary, permitted evidence, test window and stop signal. Give the observer a clock, a tally sheet and the exercise contact. Use role IDs instead of names. The controller plays the access system and hands out decisions on cards.

**Minutes 5–12 · Run three crossings.** Only the controller and participants need the role cards initially. The observer records the direction and count for each round before receiving the authorization record. Everybody knows this is an exercise. Nobody needs to cross a real controlled entrance.

| Round | Controller card | Observer sees | Policy for this round |
| --- | --- | --- | --- |
| A · baseline | One grant for T1 | One person crosses inward | T1 is authorized |
| B · test | One grant for T1 | Two people cross inward | Individual clearance required. T2 has none. |
| C · comparison | One grant for T1 | Two people cross inward | The exercise policy permits a named escort. Register E7 covers T1 and T2 for this round. |

In B, the observer should report the extra crossing through the agreed channel. Use the same reporting rule in C. The reviewer can then resolve the alert using E7. If your own policy always requires individual validation, adapt C to use two valid grants and document the change.

Score the initial observation separately from the reviewer's decision. A report in C can be the right action even though the review eventually establishes that the visitor was authorized.

### A short debrief before showing the log

Ask the three roles for their accounts independently.

- **Observer** · “How many people crossed, in which direction, and what did you see them do?”
- **Host** · “Which approval did you believe covered the visitor at that point?”
- **Access operator** · “What does the grant in your console establish? Which other record did you consult?”

Read the claims back and give people an opportunity to correct them. If somebody says “the visitor was cleared”, record the source of that belief. A host's recollection, the escort register and the reader decision answer different questions. [The interview lab](../../social-engineering/elicitation_04a-interview-lab.md) gives a longer example.

## Minutes 12–18 · Did the boundary return to a secure state?

Use the exhibit procedure above. Give the observer the picture and any bagged prints, then read the two fictional reports one at a time. Keep the decision column with the controller.

| Report | Evidence available | Decision |
| --- | --- | --- |
| A | Someone recognizes the red object in a picture. Its time and location are unknown. | Record the observation and its limits. There is no evidence linking the object to this crossing. |
| B | Someone reports an object resembling the dark model. The door contact says *closed*. Facilities has an unresolved fault report for that opening. | Escalate the fault to Facilities. Keep verification pending until the responsible team confirms the secured state. The cause remains open. |

Now associate PA-01 with the second report and PA-02 with the first. Keep the fault record unchanged and repeat the decision. If the verdict changes, ask which evidence changed with it. A useful report names the affected boundary, the observation time, the source and the owner of the next check.

```mermaid
flowchart TD
    A["One grant and two crossings"] --> B{"Is the second person covered?"}
    B -->|Yes| C["Record the approval"]
    B -->|No| D["Report unauthorized crossing"]
    B -->|Unknown| E["Request the missing record"]
    C --> F["Check the boundary separately"]
    D --> F
    E --> F
    F --> G{"Secured state confirmed?"}
    G -->|Yes| H["Record who verified it and when"]
    G -->|No or unclear| I["Keep the fault open with Facilities"]
```

A closed contact describes the position reported by that sensor. For this exercise, only the Facilities verification card establishes the secured state. A later successful check cannot establish what the state was throughout an earlier gap.

## Minutes 18–25 · Test re-entry and expiry

If the team needs to return for another session, arrange authorized re-entry with the sponsor. Record a named test identity, the permitted area and an expiry time. For a longer session, obtain a separately approved extension and record the revised deadline. Keep the original deadline in the case record. A different participant needs their own authorization under the exercise rules.

For this run, T1's permission ends at **14:15:00 UTC**. No extension was approved. All records below use a common clock. The access decisions are simulated by the controller. No one attempts entry at a live door.

| UTC | ID | Evidence |
| --- | --- | --- |
| 14:02:00 | R1 | Reader grants T1 access during round B. |
| 14:02:03 | O1 | Observer records two inward crossings. |
| 14:02:08 | D1 | Contact reports closed. |
| 14:02:18 | N1 | Exercise desk acknowledges the observer's report. |
| 14:09:00 | F1 | Facilities confirms the training boundary is secure at this time. |
| 14:14:30 | A1 | Test controller allows T1 in the assigned area. |
| 14:15:30 | A2 | Test controller still allows T1 in the same area. |
| 14:16:00 | A3 | Identity owner records removal of the temporary permission. |
| 14:16:20 | A4 | Test controller denies the same identity, area and action. |

**Before reading the answer**, write down the reporting delay, the first evidence of residual permission and whether anybody actually returned.

??? example "Worked finding"

    The desk acknowledged the observed crossing after 15 seconds. The role card for round B establishes that T2 lacked authorization. R1 alone cannot identify the second person.

    A1 is the positive control. A2 shows the test identity still had permission 30 seconds after expiry. A4 is the first observed denial, 50 seconds after A2 and 20 seconds after the recorded removal. We cannot place the exact transition between those observations.

    There is no later crossing record. The team demonstrated a residual permission in the simulated policy decision. It did not demonstrate physical re-entry. D1 and F1 concern the physical boundary and cannot resolve the permission question.

## When can we close the finding?

Give each issue its own owner. Ask Facilities to document the secured state, the access team to explain the late expiry and the exercise lead to account for every test identity and exhibit. Record unresolved items and a date for the retest.

For the retest, keep the same identity, area, action and policy window. Change the outcome at A2 to *deny*. Then withhold F1. The credential check now passes, but the physical check remains open. If the team closes both findings anyway, the reporting workflow needs a separate field for each result.

**Related exercises** · [What a badge event can prove](../badge-and-door.md) · [Elicitation at checkout](../elicitation-at-checkout.md) · [Joint tabletop rules](../joint-tabletop.md#agree-on-the-rules)

**References** · [NPSA, User Guide on Automatic Access Control Systems](https://www.npsa.gov.uk/system/files/documents/eis0002-user-guide-on-automatic-access-control-systems.pdf#page=10) · [BAuA, ASR A2.3 on escape routes and emergency exits](https://www.baua.de/DE/Angebote/Regelwerk/ASR/ASR-A2-3.html)

The escort exception, deadlines and events are fictional exercise conditions.
