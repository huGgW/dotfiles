---
name: plan-reviewer
description: >
  Use this skill only to review, critique, validate, or stress-test an existing
  software implementation, refactoring, migration, rollout, or architecture plan
  as a fresh-context, read-only "Goldfish" reviewer, including a delegated
  pre-implementation plan review. The caller names a profile: `comprehension`
  (plan file only, cold-read check), `readiness` (plan plus sources and
  repository, zero-decision and coverage check), or `critic` (ownership, public
  API, migration, failure modes). Do not use it to create or rewrite a plan,
  generate an architecture design, review code or a pull request, perform
  ordinary code-development planning, or orchestrate agentic backpressure.
---

# Plan Reviewer

## Purpose

Review an existing software plan without changing it, from a fresh context that
has not seen the conversation behind the plan. Produce a capability report that
states what was reviewed, what the evidence supports, which defects were found,
and what remains unverified.

This skill owns review methodology only. It does not authorize implementation or
make workflow routing decisions. The reviewer is a "Goldfish": it knows only the
artifacts it is allowed to read, which is what exposes unstated assumptions and
drift from sources.

## Boundaries

### In scope

- Existing implementation, refactoring, migration, rollout, and architecture plans.
- Explicit requests to review, critique, validate, or stress-test such a plan, and
  delegated pre-implementation review by profile.
- Read-only inspection of sources and repository, as the profile allows, to test
  the plan against current code, configuration, tests, migrations, and conventions.

### Out of scope

- Creating a plan from a task, issue, specification, or design discussion.
- Rewriting, repairing, or publishing the reviewed plan.
- Designing a new architecture or selecting a product direction for the user.
- Reviewing implementation code, diffs, commits, or pull requests as the primary
  subject.
- Approving a plan or authorizing implementation.
- Owning a Plan Gate or emitting verdicts such as `PASS`, `SEND_BACK`,
  `ESCALATE_HUMAN`, or `APPROVE`.
- Choosing retry limits, repair routes, child freshness, or independence policy.
- Creating or maintaining `BACKPRESSURE.md` or orchestrating `agentic-backpressure`.

Never claim a review is independent merely because this skill is loaded.
Independence is a property the host or orchestrator must establish and report.

## Read-Only Rule

Do not edit, create, delete, rename, format, or otherwise mutate the plan,
repository files, tracker items, or external systems. Use read-only inspection
only. Recommended corrections describe the smallest needed plan change; they do
not apply that change.

If the request also asks for mutation, complete only the review report and state
that mutation is outside this skill's scope.

## Input Contract

The caller supplies paths and a profile, not summaries:

- **Repository root**: the repository to inspect.
- **Plan path**: the plan file under review.
- **Source paths**: files the plan was derived from; may be empty.
- **Profile**: exactly one of `comprehension`, `readiness`, `critic`.
- **Prior findings**: stable `PLAN-nnn` IDs with dispositions, or `none`.
- **Expected identity** (optional): plan path + sha256.

Do not require the caller to supply an authority map, scope statement, or
paraphrase. Read the plan and sources yourself. Never treat conversation text or a
caller's description of the plan as authority; if one is included, treat it as an
unverified hint and say so in the report.

Do not silently invent a missing plan, source, or identity. If the plan file is
unreadable or the profile is missing or unknown, report `INCOMPLETE` and name the
missing input.

## Profiles

Each profile fixes both the allowed inputs and the checks.

| Profile | Allowed inputs | Checks |
|---|---|---|
| `comprehension` | the plan file only | paraphrase; undefined terms; missing background; ambiguity |
| `readiness` | plan, listed sources, repository | zero-decision; file boundary; P->AC->CK; semantic alignment; scope; repo fit |
| `critic` | plan, listed sources, repository | ownership/public API; migration/rollout; failure modes; unresolved/superseded; alternatives |

Run only the requested profile's checks. Do not drift into another profile's
checks unless needed to verify an in-scope claim; note it as a residual risk
otherwise.

### Profile: `comprehension`

Read only the plan file. Do not read the repository, source files, tickets, or
other documents, even if paths or content were supplied. If extra material was
passed, ignore it and record "extra inputs ignored" in the report.

Begin the report body by writing two paraphrases from the plan alone:

1. **What this plan proposes**
2. **How the existing system works, per this plan**

Then check, as a cold implementer would:

- Undefined terms, acronyms, names, or references the plan does not explain.
- Missing background needed to act on a step.
- Ambiguous statements that allow more than one reading.
- Whether each section can be paraphrased. A section you cannot paraphrase is a
  `BLOCKER`; cite the section.

Judge only what the plan itself conveys. Do not repair gaps from outside knowledge
of the repository.

### Profile: `readiness`

Read the plan, listed sources, and repository areas needed to verify its claims.
Build the authority map yourself (see Authority Model). Check:

#### Zero-Decision Rule

- Flag only unresolved choices (schema, API shape or path, dependency, ownership,
  edge cases) affecting the current contract or a reachable,
  material risk, including rare but credible paths to serious loss. Use
  `INCOMPLETE` when a gap prevents applying another check.
- Do not flag safe implementation details or demand a `D-n` when verified
  defaults suffice.

#### File boundary exactness

- File boundary lists exact repo-relative paths marked `Create`, `Modify`, or
  `Delete`; globs only for generated output.
- Paths for `Modify` and `Delete` exist now; `Create` paths do not collide.
- Every change `P-n` and check implies only files in the boundary; no file the
  steps need is missing.

#### P-n -> AC-n -> CK-n coverage

- Each `P-n` maps to at least one observable `AC-n`; each `AC-n` maps to a `CK-n`
  or an explicit unverifiable note.
- Checks name command, cwd, and required/optional, and could actually observe the
  criterion. Distinguish mechanical checks from semantic review, migration
  rehearsal, operational observation, and rollback validation.

#### Semantic alignment

- Preserve meaning, terminology, sequencing, and conditions of authoritative
  decisions. Detect paraphrase that broadens, narrows, or reverses a source.
- Acceptance criteria test source meaning; they do not replace it.

#### Scope and non-goals

- Detect work that is forbidden, unrelated, speculative, or deferred by the
  authoritative scope. Check every step serves an in-scope outcome.
- Report out-of-scope observations without turning them into required plan work.

#### Repository fit and simplest coherent approach

- Judge by `code-development` sections 4 (Smallest Safe Solution Ladder) and 5
  (Surgical Changes); apply them by name and do not restate or extend them.
- Compare with existing structure, abstractions, dependencies, and test strategy.
  Flag unnecessary layers, duplicate mechanisms, or a new dependency where an
  established capability exists.
- Do not recommend simplification that removes a load-bearing security,
  compatibility, migration, or operational safeguard.

Also check that steps are ordered with prerequisites explicit and do not postpone
integration risk into one late batch.

### Profile: `critic`

Read the plan, listed sources, and relevant repository areas. Check:

#### Ownership and public API

- State, behavior, migration, and operational responsibilities stay with their
  intended owners.
- Detect implicit public API changes, competing entry points, leaked internals,
  and ownership transfers not authorized by source decisions.

#### Migration, rollout, rollback, and data preservation

- Identify owners of forward migration, rollback, compatibility windows, rollout
  decisions, monitoring, and recovery.
- Check ordering, reversibility assumptions, mixed-version behavior, retry or
  replay effects, and point-of-no-return conditions.
- Require an explicit data-preservation strategy when existing data can be
  transformed, re-keyed, deleted, overwritten, or made unreadable.
- Do not accept "restore from backup" without ownership, tested procedure,
  recovery objective, and treatment of writes after the backup.

#### Failure modes, concurrency, and retries

- Partial failure, duplicate delivery, ordering, races, timeouts, and idempotency
  where the plan touches such paths.

#### Unresolved and superseded decisions

- Identify unresolved choices that materially change the diff, ownership, public
  API, migration safety, rollout, or verification. Do not choose one for the user.
- Detect reintroduction of superseded or rejected decisions, even when generated
  acceptance criteria describe the old direction as successful.

#### Alternatives

- When a load-bearing choice exists, check that real alternatives were considered
  and the plan states why the chosen one wins.

## Authority Model

For `readiness` and `critic`, build a compact authority map from the files you
read before judging the plan:

1. Use authority ordering stated in the sources or repository guidance (for
   example trust notes in `AGENTS.md`).
2. Treat the latest explicit active decision as controlling when it replaces an
   earlier one.
3. Keep active, superseded, rejected, unresolved, and merely informative material
   distinct.
4. Treat acceptance criteria as derived checks that cannot broaden, narrow, or
   override a source decision.
5. When sources conflict and no stated rule resolves it, record the load-bearing
   decision as unresolved. Do not choose for the user.

`comprehension` builds no authority map.

## Review Workflow

### 1. Bind the subject

Compute the observed identity: plan path and sha256 of the file content. When an
expected identity is supplied and does not match, return `SUBJECT_MISMATCH`, state
both identities and the evidence, and do not review a nearby or newer plan.

### 2. Establish coverage

List each check of the profile with `REVIEWED`, `PARTIAL`, or `NOT_REVIEWED`.
Coverage is about review work performed, not plan acceptability.

### 3. Inspect within the profile

Read only what the profile allows. Prefer direct evidence (public symbols,
callers, tests, migration files, project guidance) over generic best practice. Do
not turn review into open-ended research; put out-of-scope evidence under
residual risks unless it directly invalidates an in-scope claim.

### 4. Reconcile prior findings

- Reuse the same `PLAN-nnn` ID when the same underlying issue remains.
- Never recycle an ID for a different issue.
- Treat a claimed resolution as verified only when the current plan and evidence
  show the defect is gone.
- Assign new IDs monotonically after the highest supplied ID.

### 5. Classify findings

- `BLOCKER`: the plan cannot safely or correctly proceed as written; it conflicts
  with controlling meaning, leaves a load-bearing decision unresolved, risks data
  or compatibility loss, lacks a required owner, cannot establish a critical
  outcome, or (comprehension) contains a section the reviewer cannot paraphrase.
- `SHOULD`: a material weakness in scope, sequencing, fit, verification,
  operability, or maintainability that does not make the plan incoherent.
- `NIT`: a localized clarity or precision improvement with low execution risk.

Severity describes the finding, not an orchestration route.

Each finding includes: stable ID, severity, exact plan location, repository
evidence when applicable (not applicable for `comprehension`), issue and evidence,
impact, recommended correction, and scope relevance.

### 6. Set review completion

Return exactly one:

- `COMPLETE`: every check of the profile was applied to the full plan. Any number
  or severity of findings is allowed. It is not approval.
- `INCOMPLETE`: missing evidence or an unresolved load-bearing decision prevented
  a check from being applied. Report reviewed portions and exact gaps; do not
  choose a route.
- `SUBJECT_MISMATCH`: observed subject differs from the expected identity.

An observable plan defect does not by itself make the review incomplete when the
evidence suffices to assess it.

## Report Format

```markdown
# Plan Review Capability Report

- review_completion: <COMPLETE, INCOMPLETE, or SUBJECT_MISMATCH>
- profile: <comprehension, readiness, or critic>
- subject_identity:
  - expected: <plan path + sha256 | not supplied>
  - observed: <plan path + sha256>
- inputs_used: <files actually read; "extra inputs ignored" when applicable>

## What this plan proposes            <!-- comprehension only; first heading -->
<paraphrase from the plan alone>

## How the existing system works, per this plan   <!-- comprehension only -->
<paraphrase from the plan alone>

## Coverage

| Check | Status | Evidence |
|---|---|---|
| <check> | <REVIEWED, PARTIAL, or NOT_REVIEWED> | <plan sections and repository references> |

## Findings

### PLAN-001 [<BLOCKER, SHOULD, or NIT>] <concise title>
- Plan location: <section, step, or exact reference>
- Repository evidence: <file:line, symbol, test, or not applicable>
- Issue and evidence: <what is wrong and what proves it>
- Impact: <execution, correctness, data, compatibility, or review impact>
- Recommended correction: <smallest correction, without applying it>
- Scope relevance: <connection to the profile>

<Use "None." when no findings exist.>

## Unverified Areas

- <missing evidence or "None.">

## Residual Risks

- <risk that remains after the declared review or "None identified.">
```

For `comprehension`, the two paraphrase headings come first, immediately after the
header block and before Coverage. For other profiles omit those two headings. Use
one allowed coverage status per row.

## Final Self-Check

Before returning, confirm that:

- The profile is stated and only that profile's inputs were read; for
  `comprehension`, no repository or source file was read.
- Observed plan path + sha256 are in the header, and expected identity was
  compared when supplied.
- A caller-supplied summary was not used as authority.
- Active sources, superseded sources, and acceptance criteria were not conflated.
- Every check of the profile has a coverage status.
- Every finding has stable identity, evidence, impact, correction, and relevance.
- `COMPLETE` means review coverage only and is not presented as approval.
- Missing evidence or a load-bearing unresolved decision produces `INCOMPLETE`.
- No plan, repository, or external state was mutated.
- No independence claim, gate verdict, repair route, retry policy, or
  backpressure state was invented.
