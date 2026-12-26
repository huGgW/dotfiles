---
name: implementation-planner
description: >
  Use to turn one issue or bounded scope into an agreed, reviewed implementation
  plan through user discussion before any code is written. Triggers include
  "구현 계획 세워줘", "이슈 구현 계획", "상세 설계", "이 이슈 계획 잡아줘",
  "plan this issue", "implementation plan for <ticket>", and "design this change
  before we implement". Gathers sources with trust caveats, keeps the chat as the
  primary channel (big picture first, then a visual explanation of each area
  before its questions), runs frontier decision rounds with a running D-n list,
  may save brief discussion checkpoints for compaction, writes one plan
  file after convergence, has fresh-context Goldfish reviewers check it through
  `plan-reviewer`, and renders tracker and backpressure views without posting
  them. Not for whole-project architecture (use `project-architect`), reviewing an
  existing plan only (use `plan-reviewer`), or implementing an approved plan (use
  `code-development` or `agentic-backpressure`).
---

# Implementation Planner

## Purpose and Boundaries

Produce one **approved plan file** for a bounded scope that a cold implementer can
execute without making design decisions. The plan is a reviewed artifact, not an
authorization to implement, publish, or commit.

Idea source: the Elephant/Goldfish model (google/elephant-goldfish-model,
Apache-2.0). This skill is independently worded.

- **Elephant** = this main session. It holds the conversation, investigates,
  discusses with the user, and drafts the plan.
- **Goldfish** = a fresh, read-only reviewer subagent that sees only artifact
  paths, never the conversation. It exposes unstated assumptions, drift from
  sources, and gaps a cold implementer would hit.
- Finding facts (code, tickets, docs) is the agent's job. Decisions belong to the
  user; recommendations are labeled as recommendations until agreed.
- The **chat is the primary channel**. Files exist for implementation handoff,
  review, and recovery after compaction; they never replace explanation in chat.
- Out of scope: whole-project architecture (`project-architect`), reviewing an
  existing plan only (`plan-reviewer`), slicing into issues (`to-issues`),
  implementation (`code-development`, `agentic-backpressure`), and any write to a
  tracker, branch, or PR.

## Chat-First Communication

The user follows and shapes the design in the chat thread. Every explanation uses
`visual-first-explanation` (mermaid flow, before/after, comparison table, short
snippet; prose only where a visual cannot carry the point). Use three layers:

| Layer | When | Shows |
|---|---|---|
| **Big picture** | First discussion round; whenever the overall structure changes materially; right after the plan file is written; before approval | Goal in one sentence, end-to-end flow, map of touched areas, decision map (which `D-n` sits in which area, status) |
| **Area zoom** | Before asking questions about a specific area, or when the user asks about one | Where the area sits in the big picture, current → proposed, options table with a recommendation, the questions for that area |
| **Delta** | After review fixes, plan edits, or a changed decision | Only what changed, visually, with affected `D-n`/`P-n` |

- Never answer with "see the plan file" in place of an explanation. A file path
  may accompany the chat explanation, not substitute for it.
- Keep each response scoped to one layer and one area; split a turn rather than
  cramming several areas into one visual.
- When rendering from the plan file (after it exists), render from the file, not
  from memory of the chat.

## Flow

### 1. Intake

1. Bind the issue or scope. If the target is ambiguous, ask one focused question.
2. Build a **source + trust map**: each source (issue, design docs, ADRs, code
   areas) with locator and authority. Read durable trust notes from a project or
   design `AGENTS.md` when one exists; do not ask the user to retype them.
3. Dispatch parallel read-only exploration, one lane per code area, asking for
   paths, line ranges, and findings. Read only the key locations yourself.
4. Record conflicts between sources as open decisions. Do not pick for the user.

For changes to an existing UI, inspect the current screen when accessible and
compare it with the components that render it. Base the proposal on the existing
information hierarchy, interactions, and visual conventions. Unless a redesign
is requested, show the smallest change that meets the goal. If the screen is
unavailable, label code-based assumptions and note what needs visual confirmation.

### 2. Propose and discuss (chat)

- Open the first round with the **big picture** (see Chat-First Communication),
  including the source + trust map conflicts as open decisions. Ask only
  questions that shape the overall direction in this round.
- Later rounds go area by area: **area zoom** first, then that area's questions.
  If the user asks about an area out of order, answer with an area zoom before
  continuing the frontier.
- Re-show the big picture when an agreed decision changes the overall structure.
- End each round with **frontier decision questions** using `grilling`. If it is
  unavailable, run built-in frontier rounds: ask every decision whose
  prerequisites are already settled, numbered, each with a recommended answer,
  worded so that "yes" accepts the recommendation.
- Keep a short running `D-n` list (`agreed` | `assumption` | `open`) at the end of
  every round so earlier agreements are not lost.
- Do not create the plan file during discussion. Shape the approach by
  `code-development` sections 4-5 (smallest safe solution, surgical changes);
  reference them, do not restate them.
- **Optional checkpoint.** When it helps survive compaction, save a brief notes
  file at a natural point: after a batch of decisions is agreed, before switching
  to another area, or when the conversation has grown long. It is not required
  every round. Keep it small and cheap (see the template): overwrite, do not
  append; no prose explanations; spend discussion time on the discussion. It is
  not the plan, is never reviewed, and is never pointed to instead of explaining
  in chat. On resume after compaction, read it, then re-show the big picture.

### 3. Converge and write

When the frontier is empty (no decision whose prerequisites are settled remains
unasked), write the plan file using
[the plan template](references/plan-template.md).

- Default path `.scratch/plans/<issue-id>.md`; use the `design/` tree instead if a
  `design-workspace` tree exists, following that skill for placement. Promote to `docs/designs/` only on request.
- Content defaults to Korean; identifiers (`D-n`, `P-n`, `AC-n`, `CK-n`, paths)
  stay exact.
- Apply the **Zero-Decision Rule**: ask or record a `D-n` only for unresolved
  choices (schema, API shape or path, dependency, ownership, edge cases)
  that affect the current contract or a reachable, material risk.
  Include rare but credible paths to serious loss. When verified defaults
  suffice, no question or `D-n` is needed.
- Small scope: keep sections short and write "None" for sections that do not apply.
  Do not pad.
- After writing, show the **big picture** in chat, rendered from the plan file:
  flow, File boundary as a targets table, `AC-n` list, and any `assumption`/`open`
  decisions, with the plan path. Then start the review.

### 4. Goldfish review

Choose the tier from the plan, then run its profiles through `plan-reviewer`.

| Tier | When | Profiles |
|---|---|---|
| small | about <= 3 production files and no public contract, schema, migration, concurrency, security, or billing/money-integrity change | `readiness` |
| normal | everything else | `comprehension` + `readiness` |
| risky | migration, concurrency, public API, data loss, security, billing/money integrity, production risk | `comprehension` + `readiness` + `critic` |

- Run profiles of the round in parallel as **separate fresh read-only subagents**.
- Pass only: repository root, plan path, source paths for the profile, the
  profile name, prior findings (or none), and expected plan path + sha256.
  `comprehension` gets the plan path alone. Never pass the conversation or your
  own paraphrase of the plan or sources.
- If the host cannot start fresh-context subagents, stop and say so. Do not review
  in-context and call it Goldfish review.
- Never resume a reviewer; every round uses new ones.
- Reviewers report; they do not edit and do not approve.

### 5. Resolve

Assign each finding a disposition: `accept` | `dispute` | `defer` | `escalate`.

- `accept`: fix the plan. Comprehension gaps are fixed or escalated, never disputed.
- `dispute`: needs evidence a reviewer could read (file/symbol, or a decision
  recorded in the plan or sources). "This was intentional" is not evidence.
- `escalate`: the reviewer is probably wrong but the evidence lives only in the
  conversation, team convention, or somewhere it cannot read. The user decides.
  Do not add context to the plan merely to satisfy a reviewer.
- `defer`: valid but intentionally postponed; record the reason in the plan's
  remaining items.
- After applying accepted fixes, run **at most one** fresh re-review for the
  affected profiles on the new plan sha256, passing prior findings. Residual
  issues go to the user.
- Write the review record file (see the template): plan path, `plan_hash`, tier,
  profiles with completion status, reviewer IDs when the host reports them,
  findings with dispositions, open BLOCKER count.
- Present to the user only what changed (**delta**) and what needs their
  decision, not the full reviewer reports. Show each finding that needs a user
  decision with an **area zoom** of the affected part, not a bare finding ID.

### 6. Approve and render

1. Ask for approval with the final **big picture** in chat (rendered from the
   plan file) plus the plan path and `plan_hash`. The user approves the plan.
   Approval of a changed hash requires re-approval.
2. Render the two views from the plan file (template defines the mapping):
   tracker comment view and backpressure contract projection. Show them or save
   them under `.scratch/plans/`; do not post, commit, or write
   `.opencode/BACKPRESSURE.md` unless separately authorized.
3. Handoff, as a pointer only:
   - `agentic-backpressure`: project the contract from the plan file and record
     plan path + `plan_hash` + review record path.
   - `code-development`: an approved plan file satisfies its plan gate.

## Rules

- No implementation, branch, commit, or external write happens in this skill.
- The plan file is the single source for views; never re-summarize from chat.
- The chat carries the explanation; files carry the record. A file path never
  replaces a chat explanation.
- The File boundary lists exact repo-relative paths (`Create`/`Modify`/`Delete`);
  it becomes the implementation write allowlist.
- Any edit to the plan changes `plan_hash`; review evidence applies to the
  reviewed hash only.
- Verification choice may use an available verification-planning capability when
  the project has one; it is not required.
- Report honestly: state which profiles ran, their completion, open BLOCKERs, and
  any decision still `assumption` or `open`.
