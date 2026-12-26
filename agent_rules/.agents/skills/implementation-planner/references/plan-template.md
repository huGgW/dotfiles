# Plan Templates

Templates for `implementation-planner`. Content is Korean by default; IDs, paths,
and commands stay exact. Write "None" briefly for sections that do not apply.

## ID Scheme

| ID | Meaning | Scope |
|---|---|---|
| `D-n` | Decision; status `agreed` \| `assumption` \| `open` | per plan, never renumbered |
| `P-n` | Change (what / where / why) | per plan |
| `AC-n` | Observable acceptance criterion | per plan |
| `CK-n` | Check (command, cwd, required/optional, covers AC) | per plan |
| `PLAN-nnn` | Reviewer finding, stable across re-review | per review record |

Never reuse or renumber an ID after review starts; mark it `withdrawn` instead.
Coverage chain: every `P-n` is covered by at least one `AC-n`, and every `AC-n` by
at least one `CK-n` or an explicit "not mechanically verifiable" note.

## Discussion Notes (optional checkpoint)

Path: `.scratch/plans/<issue-id>.notes.md`. Written only when useful for
compaction recovery; overwritten in place, never appended. Not the plan, not
reviewed. Keep it to roughly one screen; if it grows, it is too detailed.

````markdown
# <issue-id> notes (checkpoint, not the plan)

## Big picture
<one-sentence goal + one small mermaid flow>

## D-n
- D-1 agreed: <one line>
- D-2 open: <one line>

## Next
- <area or question to resume with>
````

## Plan File

Path: `.scratch/plans/<issue-id>.md` (or the `design-workspace` `design/` tree).

````markdown
# <issue-id>: <short title>

## 1. 결론 / Goal
<One paragraph: what will change and the resulting behavior. Answer first.>

## 2. Non-goals / Excluded
- <explicitly excluded work>

## 3. Sources
| Source | Locator | Authority / trust note |
|---|---|---|
| <issue, doc, ADR, code area> | <URL, path, symbol> | <controlling | informative | stale | unverified> |

## 4. Decisions
| ID | Decision | Status | Basis |
|---|---|---|---|
| D-1 | <decision> | agreed | <user answer / source> |
| D-2 | <decision> | assumption | <why assumed; who can confirm> |

## 5. Design
<Mermaid flow, before/after, snippets. Only as detailed as the decisions require.>

## 6. Changes
### P-1 <title>
- What: <change>
- Where: <repo-relative path / symbol>
- Why: <decision or goal it serves (D-n)>

## 7. File boundary
| Path | Action |
|---|---|
| `src/main/.../Foo.java` | Modify |
| `src/main/.../Bar.java` | Create |
<Exact repo-relative paths. Globs only for generated output. This is the write
allowlist for implementation. Modify/Delete paths must exist today.>

## 8. Acceptance criteria
- AC-1 (P-1): <Given/When/Then or observable statement>

## 9. Checks
| ID | Command | cwd | Level | Covers |
|---|---|---|---|---|
| CK-1 | `<command>` | `<dir>` | required | AC-1 |

## 10. Remaining / post-deploy / open questions
- <deferred item, post-deploy observation, open question; or "None">
````

Zero-Decision self-check before review: leave no choice affecting the current
contract or a reachable, material risk to the implementer. Include rare but
credible paths to serious loss. Verified defaults that suffice need no `D-n`. Resolve each
`open` decision or list it in section 10 with its owner.

## Review Record File

Path: `.scratch/plans/<issue-id>.review.md` (same directory as the plan).

````markdown
# Review record: <issue-id>

- plan_path: <repo-relative path>
- plan_hash: sha256:<hash of the entire plan file at review time>
- tier: <small | normal | risky>
- round: <1 | 2>   # at most one re-review
- open_blockers: <count>

## Profiles
| Profile | Round | Completion | Reviewer id (if reported) | Plan hash |
|---|---|---|---|---|
| comprehension | 1 | COMPLETE | <id> | sha256:... |

## Findings
| ID | Profile | Severity | Title | Disposition | Evidence / user decision | Applied in hash |
|---|---|---|---|---|---|---|
| PLAN-001 | readiness | BLOCKER | <title> | accept | <fix summary> | sha256:... |
| PLAN-002 | critic | SHOULD | <title> | escalate | <user decision recorded> | n/a |

## Notes
<Anything unverified, deferred, or still awaiting a user decision. "None" if empty.>
````

A BLOCKER counts as open unless it is accepted and applied within a reviewed hash,
or disputed/escalated with a recorded user decision.

## Derived Views

Render from the plan file only. Rendering is not publishing.

### Field Mapping

| Plan section | Tracker comment view | Backpressure contract projection |
|---|---|---|
| 1 Goal | Conclusion | Goal |
| 2 Non-goals | Excluded | Scope (out of scope) |
| 3 Sources | (link only) | Authority (sources) |
| 4 Decisions (`agreed`) | (folded into structure) | Constraints |
| 4 Decisions (`assumption`/`open`) | Remaining items | not projected as constraints; listed as unresolved |
| 5 Design | Structure (mermaid/snippet) | not copied; referenced by plan path |
| 6 Changes `P-n` | Targets table | Accepted Plan (`P-n`) |
| 7 File boundary | Targets table | Scope (write allowlist) |
| 8 `AC-n` | Verification | Criteria (`AC-n`) |
| 9 `CK-n` | Verification | Checks (`CK-n`) |
| 10 Remaining | Remaining items | Out-of-scope / follow-ups |
| plan path, `plan_hash`, review record | footer line | Authority |

### Tracker Comment View

Korean, compact, visual-first.

````markdown
## 구현 계획: <title>
**결론**: <one-paragraph conclusion>

### 구조
<mermaid or snippet>

### 대상
| 경로 | 변경 | 내용 |
|---|---|---|

### 검증
| AC | 확인 방법 (CK) |
|---|---|

### 제외 / 남은 항목
- <excluded and remaining items>

_plan: <plan path> @ <plan_hash short>_
````

### Backpressure Contract Projection

Section names follow the `agentic-backpressure` contract template
(`references/backpressure-contract.md`); fill only the projected fields.

````markdown
## Goal And Scope
- Goal: <plan section 1>
- Scope / forbidden changes: <File boundary as exact paths marked
  Create|Modify|Delete; non-goals as forbidden changes>

## Accepted Plan And Constraints
- Authority: plan <plan path>; plan_hash sha256:<hash>; review record <path>
- P-1: <what / where>
- Constraints: D-1 <agreed decisions only>

## Criteria And Checks
- AC-1: <criterion>
- CK-1: `<command>`; cwd `<dir>`; required; covers AC-1
````

Only project from an approved plan whose `plan_hash` matches the review record. If
the plan changed after approval, re-review or re-approve before projecting.
