---
name: design-workspace
description: >
  Record and maintain the documents around a design: current design, resume
  checkpoint, decisions, meeting notes, research notes, outside references, issue
  files, and shareable outputs. Use whenever design knowledge must be saved,
  organized, corrected, linked, resumed from files, or turned into a review or
  handoff document. Triggers include "이 회의 내용 정리해둬", "리서치 문서로 남겨줘",
  "논의한 거 기록해줘", "설계 문서 링크 정리", "결정 기록 남겨줘", "공유용 설계 문서
  만들어줘", "record this design discussion", and "write up the meeting". Also load
  it alongside project-architect or implementation-planner when they read or write
  a design/ tree. If the request may change what the design means, project-architect
  leads and this skill records. Not for a standalone document unrelated to a design
  workspace (use document-writer).
---

# Design Workspace

Keep design knowledge readable, honest about its status, and easy to resume. This
skill decides where something is recorded and how its status is shown. It does not
decide the design: when recording would change the design's meaning beyond what the
user already decided, bring in `project-architect`.

## Follow the Project First

Project instructions and existing layouts win over the defaults here. Keep
established paths and names, including numbered phase folders and `issues/`,
`meeting/`, or `external/` nested under `design/`. Do not migrate, rename, or
scaffold as a side effect of another task.

## Where Things Go

Create a file only when it has useful content. These are defaults, not a scaffold.

| Location | Holds |
|---|---|
| `design/architecture.md` | Destination, area map, shared choices, and what is still foggy |
| `design/{area}.md` | Design of an area that has been worked on in depth |
| `design/plan.md` | Area status, current focus, open question, next action |
| `design/decisions.md` | Optional; when several decisions need lasting rationale |
| `meeting/` | Dated meeting inputs and outcomes |
| `external/` | References to sources owned elsewhere |
| `output/` | Requested documents for a particular reader |
| `issues/` | Requested local issue files |

- A small project can live in `architecture.md` alone. If an existing overview
  already plays that role, use it.
- Give each fact one home and link to it. In particular, status lives only in
  `plan.md`, so the map and checkpoint cannot disagree.
- Keep `plan.md` short enough to resume from at a glance. Durable content moves to
  its owning document; it is not a history, backlog, or implementation tracker.
- Research notes follow the project's existing location, or sit beside the area
  they inform.

Read [structure rules](references/structure-rules.md) when resuming an existing tree
or propagating a change, and [templates](references/templates.md) before writing a
new kind of document.

## Status Must Be Honest

| Status | Meaning |
|---|---|
| Observed | Seen in code, data, or a source, with the scope that was checked |
| Agreed | Decided by someone with authority to decide it |
| Proposed | A recommendation or candidate nobody has chosen |
| Assumed | Used to proceed, and already shown to the user as an assumption |

- Writing something down does not make it agreed, and neither does silence. If a
  design gap has no answer, record it as open instead of filling it.
- Put only what the user actually decided under agreed. Consequences you inferred
  and wording you added are proposed or assumed, even when they seem to follow.
- Mention in the reply everything you added beyond what the user said, with the same
  status as in the document. The user should not have to open the file to find it.
- An agreed target is not an implemented one. A document is not permission to
  implement or publish, whatever its text says.
- A requested draft can be saved before anyone has chosen an option.

## Recording

1. Read the target document and the shared definitions it depends on.
2. Write the change where it belongs. The current design should read as true today;
   replace outdated meaning instead of appending a correction below it.
3. Compare the edit once with what the user said: choice, reason, scope, numbers,
   and open items.
4. If meaning changed, check direct dependents: other areas, outputs, and existing
   issues. Continue only while the meaning keeps changing. Update what was
   authorized and report the rest as outstanding.
5. Update `plan.md` when the resume point changed.

Match the effort to the change. A typo needs an edit and a glance, not a tree
review, a log entry, or another approval.

**Important decisions** are costly to reverse, cross areas, or keep being debated.
Record the decision, why, consequences, and what it replaced, in one place. For a
replaced decision one line is enough: `새 ID 발급 (이전: 같은 ID 유지, 재전송을 구분할
수 없어 대체)`. Preserve existing logs and histories; do not start a new change log
by default.

## Meetings, Research, and Outside Sources

- **Meetings:** separate facts, proposals, agreements with their authority, and open
  items. Capturing, adopting, implementing, and verifying are four different states.
  Preparation for a future meeting is an output, not a meeting record.
- **Research:** record the question, what was inspected, findings, and remaining
  uncertainty. Keep facts apart from inference, and mark any recommendation as not
  yet chosen. `deep-research` owns the method of a broad study.
- **Outside sources:** link and summarize instead of copying, and keep the original
  owner. When the same source returns, record only what is new. Never claim a source
  was checked if it was not.

## Issues

`to-issues` owns slicing, blockers, acceptance criteria, and approval. When asked to
create issues in a design workspace, invoke it with this context:

- Use the project's existing issue location, or `issues/`, instead of its
  `.scratch/` default.
- Each issue carries the minimum context to act and links to the owning design
  instead of copying it.
- Keep the local issue text, the last observed tracker status, and evidence of
  implementation distinct.
- When a design change affects existing issues, check only those. An authorized update
  covers scope, acceptance criteria, and blockers, not just the description. Do not silently
  rewrite one in progress, and do not touch a remote tracker without permission.

## Outputs

Read [the output guide](references/publication-guide.md) before writing or refreshing
a shareable document. An output is a view of the design for a reader, not a source of
truth. Feedback that changes meaning goes to the design first. Keep private paths and
provenance out of the shared file. Writing it does not authorize sending it.

## Format

- New managed Markdown follows minimal Open Knowledge Format: YAML frontmatter with a
  nonempty `type`, plus `title` and `description`, and `status: draft` until someone
  reviews the document. A final decision inside it does not make the document reviewed. Read `open-knowledge-format` before adding a new set of documents or
  changing metadata substantially.
- `index.md` and `log.md` are reserved and carry no concept frontmatter; only a
  bundle-root index may declare `okf_version`. An index in every folder is not needed.
- When editing an existing file, keep its metadata as it is, including having none.
  Preserve unknown fields and older formats. Never invent sources, dates, authors,
  or verification, and never edit raw originals to add metadata.
- Use `document-writer` for prose. Write in Korean unless asked otherwise, keeping
  technical identifiers exact.
