# User Journey

**Keyword:** `journey` · **Docs:** https://mermaid.js.org/syntax/userJourney.html

Show who participates in each step of a workflow and how satisfying that step is.

## When to use / When not to use

- Map a current or proposed experience to locate frustrating steps.
- Use a flowchart for branching paths or a sequence diagram for messages between participants.

## Minimal example

```mermaid
journey
    title Book a visit
    section Scheduling
        Choose a time: 4: Patient
        Confirm booking: 5: Patient, Receptionist
```

## Syntax

Start with `journey`. Write the steps in the order the user experiences them.

| Line | Meaning |
| --- | --- |
| `title Book a visit` | Name the overall journey. |
| `section Scheduling` | Start a phase of the task. Repeat for each new phase. |
| `Choose a time: 4: Patient` | Add a task with one score and one actor. |
| `Confirm booking: 5: Patient, Receptionist` | Add a task shared by multiple actors. |

### Task fields

```text
Task name: score: actor one, actor two
```

1. Describe the action before the first colon.
2. Put a numeric satisfaction score from **1 through 5** between the colons.
3. List participants after the second colon. Separate names with commas.

Use the same actor name throughout the journey. Indent tasks under each `section`
for readability and start the next phase with another `section` line.

## Gotchas

- A task has one score, not a score per actor. If two people have different
  experiences, describe their respective actions on separate lines.
- Reserve colons for task fields and commas in the actor list for separating names.
- Use `journey`, not the documentation filename `userJourney`, as the header.

## Complete example

```mermaid
journey
    title Return a damaged order
    section Request a return
        Find receipt: 2: Customer
        Upload photos: 3: Customer
        Approve return: 4: Support agent
    section Send the parcel
        Print label: 1: Customer
        Hand over parcel: 5: Customer, Courier
    section Receive refund
        Verify delivery: 4: Support agent
        Confirm refund: 5: Customer, Support agent
```
