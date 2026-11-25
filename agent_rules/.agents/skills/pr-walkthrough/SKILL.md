---
name: pr-walkthrough
description: >
  Give a read-only, visual-first structural walkthrough of a pull request,
  commit range, or checked-out change BEFORE the reviewer reads the diff:
  how the change flows through the system's layers, what is new versus changed
  versus reused, why it changed, how state and failure paths move, and where to
  look first. Use this skill whenever the user wants to understand or orient on
  a PR or commits before reviewing, even if they do not say "walkthrough".
  Triggers include "walkthrough", "워크스루", "PR 흐름 설명", "플로우 중심으로",
  "어디부터 보면 돼", "주요 로직 파악", "리뷰 전에 전체 구조", "visual first하게
  PR 설명", "이후 커밋 흐름", "explain this PR", "PR overview before review".
  Do not use it to produce review findings or approval verdicts (use
  code-reviewer), to post PR comments, to triage existing review feedback
  (use pr-feedback), or to write a PR description (use pr-description).
---

# PR Walkthrough

Give the reviewer a map of the change before they open the diff. A good
walkthrough lets them answer, without reading code yet:

- What does this change do to system behavior, in one sentence?
- Which layers and components does it pass through, and which of those are
  new, changed, or merely reused?
- Why was each new or changed piece needed, and what existing alternative was
  passed over?
- How do persisted state and failure paths move?
- In what order should I read the files, and what should I check in each?

Reviewers repeatedly lose time on the same gaps: they cannot tell existing
behavior from new behavior ("was this already there?"), they do not see why a
piece was added ("why not reuse the existing job?"), and they cannot see what
happens to records and statuses. Design every walkthrough to close those gaps
first. A flow diagram alone is not enough.

## Boundaries

- **Explanation, not review.** Do not emit findings, severities, or approval
  verdicts. Turn concerns into questions the reviewer checks during the diff
  read, each with an evidence pointer. If the user later asks for a review,
  hand off to `code-reviewer` and pass along the walkthrough's facts as context.
- **Chat output by default.** Answer in the conversation. Produce an HTML or
  Markdown document only when the user asks for one; then follow
  `document-writer` (and `diagram-design` or Excalidraw skills when requested)
  using the same content structure.
- **Read-only.** Do not switch branches, reset, stash, or edit the working tree.
  Do not run commands that log in, refresh credentials, or open auth browsers.
  Query a database only when the user asks, and only with read-only queries.
- **No external writes.** Posting or editing PR comments is out of scope. If
  the user later asks for a comment, treat it as a separate step and confirm
  whether to create a new comment or edit an existing one.
- **User decisions are inputs.** When the user states a policy decision
  ("A/B migration blocks all refunds"), use it as a requirement to trace
  against. Do not reopen it.

## Workflow

### 1. Pin the subject

Resolve exactly what is being walked through before reading code:

- PR: base ref and head SHA (for example `gh pr view <n> --json
  baseRefName,baseRefOid,headRefOid,title,body,files`), plus the merge base.
- Commit range: `<from>..HEAD` on the current checkout, or the PR head if the
  local checkout lacks the latest commits.
- Check that the local checkout matches the head you intend to describe. If it
  does not, say so and describe the pinned head rather than silently mixing the
  two.

Compare against the merge base so base-only changes are not attributed to the
PR. Watch for a wrong base (for example a PR targeting a feature branch rather
than `exp`).

### 2. Classify the changed files

Sort every changed file into one of these groups:

- **Core:** behavior, persistence, or contract changes.
- **Supporting:** wiring, DTOs, configuration, migrations.
- **Skipped by default:** tests, generated code, formatting-only edits, minor
  renames.

Mention skipped files in a single line so the reviewer knows they exist. Do not
explain tests unless the user asks.

### 3. Trace the structure end to end

Start from each entry point (resource/API, scheduled job, consumer, admin
action) and follow the call path through the project's layers down to
persistence and external systems. Default to the **whole flow** of the change
across layers. The point is to show the structure: which layer owns which step,
and whether each step lands at the right layer. Narrow to a sub-flow only when
the user names one.

Tag every node on the path:

| Tag | Meaning | How to establish it |
|---|---|---|
| `[신규]` / new | Does not exist at the merge base | Missing in `git show <base>:<path>`, or a symbol added in the diff |
| `[변경]` / changed | Exists at base, and its behavior changes in this diff | The diff touches its logic |
| `[재사용]` / reused | Exists at base, unchanged, possibly newly called | Present at base and untouched by the diff |

A newly *called* existing method is `[재사용]`. Only its call site is new. Keep
that distinction visible, because it tells the reviewer what to skip.

When a step resembles an existing mechanism (an earlier job, calculator,
exception, or settlement routine), name that mechanism and say whether the PR
reuses it, duplicates it, or deliberately diverges from it.

For project-specific layer names, policy sources, and domain lenses, read the
matching file under `references/`:

- `references/ch-dropwizard.md`: ch-dropwizard (Process / Behavior /
  InternalBehavior / DAO layering, Billing edition27, policy source authority).

### 4. Collect the "why"

Read the PR body, linked issue, commit messages, and the policy sources named
in the project reference. Treat these as rationale claims, not proof. Record
the source of each reason. If no reason is found, say so ("근거 미기재") rather
than inventing one.

### 5. Compose the walkthrough

Use the output structure below. Include only the sections that have content for
this change. A refactor with no state change has no state section. Keep it
compact: the reviewer reads this right before the diff, not instead of it.

For larger changes, run the structure trace and the policy lookup as parallel
read-only subagents when available, then reconcile. Read the key locations
yourself before stating them as facts.

## Output structure

Write in the user's language. Keep identifiers, paths, and code in English.
Follow `visual-first-explanation`: show the shape first, then use words only
for what the visual cannot carry.

```markdown
**기준:** PR #<n> `<base>@<sha7>…<head sha7>` · checkout 일치 여부 · 제외: 테스트 N개, 마이너 N개
**결론:** <이 변경이 시스템 동작을 어떻게 바꾸는지 한 문장>

| 구분 | Before | After |
|---|---|---|
| <동작 단위> | ... | ... |

### 1. 전체 구조 흐름
<Mermaid flowchart: entry points → layers → persistence/external.
 Node labels carry [신규]/[변경]/[재사용]; style reused nodes muted via classDef.>
→ <takeaway: what to notice in this diagram>

### 2. 읽는 순서
| # | 위치 (file::method, 링크) | 태그 | 확인할 것 |
|---|---|---|---|
| 1 | ... | 신규 | <한 줄 질문> |
| – | 재사용 N곳 (`A`, `B`) | 재사용 | 시그니처·호출 맥락만 확인 |

### 3. 상태·데이터 변화            (only when persisted state changes)
<state transition diagram per entity, plus a field before/after table.
 List unchanged-but-relevant fields as "유지". Separate new records from mutated ones.>

### 4. 경계와 실패 경로            (only with transactions, external calls, async, or retries)
<sequence diagram for transaction/lock boundaries, and/or:>
| 결과 | 처리 | 남는 상태 |
|---|---|---|
Separate the normal (synchronous) path from recovery/background paths.

### 5. 새로 추가된 구성요소         (only when new types/exceptions/limits/overloads/DTOs/config appear)
| 구성요소 | 추가 이유 (출처) | 기존 대안 | 판단 |
|---|---|---|---|
| `NewXException` | ... | `BillExistingException` | 대체 가능 / 불가 조건: ... |

### 6. 정책 대조                   (only when behavior encodes business policy)
| 동작 | 근거 | 등급 |
|---|---|---|
| ... | <doc path@sha / thread / user decision> | 명시 · 미기재 · 접근 불가 |

### 7. 다른 진입 경로              (only when the change must apply or block everywhere)
| 요구사항 | 경로 | 처리 위치 | 커버 여부 |
|---|---|---|---|

### 용어                          (only for non-obvious identifiers such as `current`, `crossing`)

### diff 볼 때 확인할 질문
1. <evidence-pointed question, 3–5 items>

**근거·한계:** <what was traced vs inferred; tests not run; sources not accessible>
```

## Writing rules

- **Mark certainty.** Distinguish observed facts (with `path:line` or doc
  reference), inferences (state the condition they depend on), and unverified
  items. Do not inflate failure likelihood. If a risk needs a process crash
  between two statements, say that condition plainly.
- **Rule before example.** For calculations and case matrices, state the general
  rule, then a condition table, then one concrete numeric example (for example
  "budget 25, unit price 10 → 2 units, shortfall 5").
- **Show deltas, not just end states.** When something "looks the same as
  before", show base versus head side by side for that spot.
- **Origin on demand.** When the user asks whether something was pre-existing,
  or who added it and when, answer from evidence: the base SHA location,
  `git log -S`/`git blame` with commit and author. Do not answer from memory of
  the diff.
- **Name things by responsibility.** If a new name does not match the layer or
  owning domain (for example a Post-side publishing flow named as a generic
  Billing pre-charge), point it out as a question in section 5 or in the
  closing questions.
- **One fact, one place.** Do not narrate a diagram node by node. Put each fact
  in the table or diagram that owns it.

## Follow-up turns

Walkthroughs usually continue as a conversation. On follow-ups:

- Answer the specific question with the smallest visual that settles it (a
  before/after snippet, one state diagram, one table).
- If the answer corrects the earlier walkthrough (a step you tagged `[변경]` was
  actually `[재사용]`), say so explicitly and restate the corrected tag.
- When the user moves from understanding to judging ("is this the right
  design?"), give the trade-off with evidence, still without verdicts, unless
  they ask for a code review.
