# Design Guide

Criteria for judgment, not forms to fill in. Share the conclusion and the unclear
cases with the user, not the evaluation.

## Drawing Area Boundaries

| Ask | Suggests splitting | Suggests merging |
|---|---|---|
| Who changes this state? | Different owners | Both change the same state |
| Which rules must hold together? | A short mismatch is fine | They must always agree at once |
| Why would it change? | Different reasons | Almost always changes together |

Example, a webhook platform:

- Sending and retrying are one area: both decide whether a delivery is finished.
- Sending and history are two: history only reads results and may lag. Exchanging
  events in both directions does not make them one area.

Notes:

- Describe an area by what it is responsible for, not by its technology.
- Draw one level first. Split further only inside the area being deepened. Three to
  seven areas is common, not a target.
- Team and deployment boundaries matter when they are real constraints. Say so when
  one of them, not ownership, is the reason for a split.
- When two boundaries are both plausible, run the same scenarios through both and
  compare. Do not invent an alternative when one structure is clearly right.

## Is This a Shared Choice?

1. If areas decided this separately, could they end up incompatible? If not, leave
   it to the area or to implementation.
2. Does it depend on a fact nobody has checked? Research or prototype first.
3. Are there real trade-offs? If yes, ask the user. If the answer is obvious, list
   it as a visible assumption: unstated, each area may still choose differently.

| Example | Result |
|---|---|
| Whether a manual replay keeps the same `delivery_id` | Ask as a shared choice |
| Storing all timestamps in UTC | List as an assumption |
| How retry intervals are calculated | Leave to the sending area |

A choice inside one area that is expensive to reverse is not shared, but it is a
good reason to deepen that area early.

## Checking the Map with Scenarios

| Scenario | Example | Reveals |
|---|---|---|
| Normal | An order event reaches the seller | Missing responsibility |
| Failure | The seller received it but the response was lost | State with no clear owner |
| Likely change | A per-seller sending limit is added | A boundary that forces edits everywhere |

Pick scenarios likely to matter in this system. Include a rare case only when its
consequence would be serious and would change the structure.

## Shared Model and Contracts

Agree on the meaning of shared concepts, who creates and owns their identifiers and
state, the rules that must always hold, and what contracts promise. Give each
definition one home. Field lists, exact serialization, and method signatures can
wait unless they carry one of those promises.

## Is This Scope Ready?

Ask whether someone could implement the selected outcome without guessing a
requirement or shared contract. Readiness belongs to that scope, not the project.

| Concern | Enough when |
|---|---|
| Outcome | The observable result and exclusions are clear |
| Behavior | The main flow, important failures, and state owner are clear |
| Contracts | Shared meaning, compatibility, and error policy are clear where they matter |
| Dependencies | Real prerequisites and their owners are known |
| Verification | There is a way to show the result works |

Sort what remains unknown:

- **Blocks starting:** forces an implementer to invent a material rule. Resolve it,
  exclude it from scope, or make it a research outcome.
- **Decide while implementing:** private names, equivalent libraries, local
  structure.
- **Needed before release:** credentials, rollout approval, runbooks, migration
  windows. Record these without blocking safe development.
