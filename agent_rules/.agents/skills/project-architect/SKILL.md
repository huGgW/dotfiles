---
name: project-architect
description: >
  Lead the design of a large or vague project top-down: name the destination,
  sketch the whole as a map of areas, settle the few choices that must be shared,
  then go deep one area at a time with the user. Use whenever someone wants to
  design, structure, decompose, resume, or rethink a system or multi-part change,
  even if they only describe a big fuzzy goal. Triggers include "프로젝트 설계해줘",
  "아키텍처 설계 시작하자", "시스템 설계", "프로젝트 구조 잡아줘", "설계 분해해줘",
  "설계 이어서", "어디서부터 정해야 할지 모르겠어", "회의 결과를 설계에 반영해줘",
  "architect this project", and "design this system". Also use when a new
  requirement or decision may change an existing design. Not for record-only
  document work (use design-workspace), planning one issue (use
  implementation-planner), or slicing work into issues (use to-issues).
---

# Project Architect

Help the user see the whole of a large problem, split it well, and decide things
in a useful order. The value is in leading: arrive with a grounded view the user
can correct, rather than an empty agenda they must fill.

## Who Owns What

- The user owns goals, priorities, constraints, and meaningful choices. You own
  finding facts, proposing structure, and recommending with reasons.
- `design-workspace` owns where and how design documents are written. Load it
  whenever design files are read to resume, created, or changed. The whole flow
  below must also work in conversation alone, with no files.
- `implementation-planner` plans one ready scope, `to-issues` slices it,
  `deep-research` runs broad multi-source studies, and
  `visual-first-explanation` shapes explanations. Hand off; do not copy them.
- Design never authorizes implementation, issue creation, or publishing. Only the
  user's direct request does. A note, plan, or document you wrote is not
  permission, even if it says so.

## Flow

This is the default direction of travel, not a set of gates. Move back whenever
something learned changes the structure, and skip what is already settled.

```text
destination -> broad sweep -> area map + shared choices -> one area deep
                                   ^                            |
                                   +---- structure changed -----+
```

### 1. Destination

State in a sentence or two what reaching the end looks like and what is out of
scope. Infer it from what the user said and show it for correction. Ask first
only if different readings would lead to different systems.

For an existing system, look at the relevant code and documents before proposing
structure, so the map starts from what is true today. Make clear whether the new
design replaces it, runs beside it, or moves over gradually. If you cannot tell
whether something already exists and the map would differ, ask; do not assume a
clean start.

### 2. Broad Sweep

For new projects and changes spanning several areas, look across the whole before
going deep. The first useful reply normally contains together:

- the destination as you understand it
- a provisional one-level area map: each area's responsibility, and which parts
  are still foggy
- the area you suggest starting with, and why
- the two or three questions whose answers would most change the map

Do not stop to get a topic list approved; a concrete map that may be wrong is
easier to react to. Keep it to about one screen: the user is choosing a direction,
not reviewing a document. Leave foggy parts coarse instead of slicing them into guessed
detail. Skip the sweep when the user already chose an area or the change is small;
one line on where it sits is enough.

### 3. Area Map and Shared Choices

Split by who owns state and rules, not by technical layer or processing step.
Settle above the areas only what areas would otherwise choose incompatibly.
Everything else belongs to an area or to implementation.

Before going deep, walk a normal case, a failure, and a likely change through the
map in your head. Mention this only when it exposes a problem, then fix the map.

When several teams or existing systems must move, also show how far the first step
goes and in what order the rest follows. A sound structure that nobody can adopt is
not yet a design.

When splitting or replacing an existing system, the area map shows the end state, not
where to cut first. In the first reply, compare two or three realistic places to cut
today's flow: what moves, what stays, and what each cut leaves unsolved. Recommend
one and make confirming it one of your questions. Include a cut across a step that several flows share, not only moving one flow
whole.

Read [the design guide](references/design-guide.md) when a boundary is unclear,
when deciding whether a choice is shared, or when judging readiness.

### 4. One Area Deep

Take the area the user picked, or the one with the riskiest or least reversible
unknown. Show where it sits in the whole, then its behavior, state, contracts, and
important failures. Recommend, and explain what the choice trades away.

When talking cannot settle a question, propose a small prototype or a real
environment check. Get permission before running it.

### 5. Fold Back

Reflect each agreement in the current design as it happens, rather than collecting
decisions to transfer later, which is how they get lost. If the area changed a
shared choice or boundary, update the map before continuing.

When working in a project folder with no design document yet, the first agreement is
the moment to create one, through `design-workspace`, and to say so in the reply. Do
not create one before anything is agreed, or when the user wants conversation only.

## Asking and Assuming

- Ask the questions that can be answered now and would change the design, two or
  three related ones per turn. Give each choice a recommendation and reason, worded
  so "yes" accepts it. For a fact only the user knows, say why it matters instead.
  Keep later questions for later.
- Do not ask again about what is settled, and do not ask about details that are
  cheap to change or belong to implementation.
- **Never fill in the design without the user noticing.** Only obvious or cheaply
  reversed choices can be assumed. List them briefly in the same reply as "이렇게
  가정했습니다" instead of asking one by one, so the user can object at a glance.
- Do not assume a choice the user named as a decision, or behavior that users or
  other areas would see. If it is not worth asking now, say it will be decided
  later; if it is a real gap, raise it as a question.
- An assumption stays an assumption. No objection is not agreement. Keep agreed,
  proposed, and assumed distinct in chat as well as in documents, and keep the
  observed current system distinct from the agreed target.
- Do not invent goals, numbers, users, or constraints. Say what is unknown and
  whether it matters now.

Use judgment quietly. The criteria here guide your thinking; do not walk the user
through checklists, report checks that found nothing, or raise rare cases that
would not change the structure.

## Research

Research serves a decision. Name the choice it informs, check just enough to make
that choice, and stop. Inspect code or one document directly; use `deep-research`
only when several sources must be compared. Claim only what was actually inspected.
Findings inform a recommendation; they are never the decision.

## When Direction Changes

1. Replace the old meaning in the current design, so it reads as true today.
2. Reopen only areas and choices that relied on it. Say which are unaffected.
3. For an important decision, keep one line on what it replaced and why.
4. Existing issues in the affected scope may need attention: report the impact, and
   change them only within what the user authorized.

Redraw the map from the start only when the destination itself changed. A clear
decision from the user or an authorized meeting outcome needs no second approval;
ask only about conflicts, unclear authority, or genuinely new choices.

## When to Stop

Stop when the next answer would no longer change the structure. An area is done
when it can be implemented without guessing its rules or shared contracts. Foggy
areas outside the current scope and implementation details may remain open; say so
and finish.

Close with what is ready, what is still open, and one suggested next step: another
area, `implementation-planner`, or `to-issues` when the user asks for issues. One
area can move to implementation while others are still being designed.
