---
name: mermaid
description: >
  Choose the best-fitting Mermaid diagram type for a request and write correct
  code for it, covering every stable (non-beta) Mermaid diagram type with
  per-type syntax references that match the official docs (v12.4.1).
  Covers flowchart, grid layout, sequence, class, state, ER, user journey, gantt,
  pie, quadrant chart, requirement, gitGraph, C4, mindmap, timeline, ZenUML,
  sankey, XY chart, block, packet, kanban, event modeling, treemap, Ishikawa
  (fishbone), and agentflow. Use this skill whenever you are about to write,
  edit, fix, or review a ```mermaid block or .mmd file, even when the user only
  asks to "draw", "diagram", "visualize", "chart", or "map out" something and
  does not name Mermaid, and whenever a Mermaid diagram fails to render.
  Triggers include "mermaid로", "머메이드", "다이어그램 그려줘", "시퀀스 다이어그램",
  "플로우차트", "ERD 그려줘", "간트 차트", "마인드맵", "mermaid syntax error",
  "draw a diagram", "make a flowchart", "sequence diagram", "gantt chart",
  "fix this mermaid". Do not use it to decide whether a visual is needed or
  which explanation format to use (visual-first-explanation decides that), or
  for Excalidraw/HTML/SVG diagrams (excalidraw-validated-diagram-generator).
---

# Mermaid

Write Mermaid that renders on the first try. Mermaid's parser is strict:
unknown words and misspellings break a diagram, while misspelled config keys
fail silently. Syntax also moves quickly (v11 added expanded flowchart shapes,
v12 changed default themes and layouts, several keywords dropped their `-beta`
suffix), so recalled syntax is often out of date or invented. The references in
this skill are distilled from the official docs and every example in them is
render-tested, so prefer them over memory.

## Workflow

1. **Pick the diagram type** as described in
   [Diagram selection](#diagram-selection), even when the user did not name
   one. If the user named a type, use it unless it cannot express the request;
   then say why you chose another.
2. **Read the matching reference** in `references/` before writing, even for
   familiar types. Read only the files you need.
3. **Check the target renderer.** GitHub, GitLab, Notion, Confluence, IDE
   previews, and static site generators often bundle an older Mermaid. Each
   reference's **Keyword** line records the minimum version and any legacy
   keyword (for example `xychart-beta` before `xychart`). When the target
   version is unknown or old, avoid features marked with a recent version, or
   use the legacy keyword. A diagram containing only `info` renders the
   running Mermaid version.
4. **Write the diagram** following the common rules below.
5. **Validate** when a shell is available (see [Validation](#validation)).
   Fix every failure before handing the diagram over. If validation is not
   possible, say so instead of implying the diagram was checked.

## Diagram selection

1. **Name the message before the type**: a sequence, a change of state, a
   structure, a quantity, a hierarchy, or a cause. Chart guides such as the
   FT Visual Vocabulary start from the message, not the chart.
2. **Prefer the specific type over flowchart.** A flowchart can imitate almost
   anything, so it is the usual wrong default: fishbones, journeys, and state
   machines redrawn as flowcharts lose their scores, states, or cause
   categories. Use flowchart when the message really is steps and decisions.
3. **Settle close calls with the pair that applies:**

   | If torn between | Ask | Then |
   |---|---|---|
   | flowchart / state | Are the boxes steps, or conditions one thing is in? | steps → flowchart, conditions → state |
   | flowchart / sequence | Is the point branching logic, or who calls whom in order? | logic → flowchart, calls → sequence |
   | class / ER | Code or domain design, or stored tables and keys? | design → class, storage → ER |
   | C4 / block / flowchart | Architecture at a named zoom level? Fixed placement needed? | zoom level → C4, placement → block, quick sketch → flowchart |
   | gantt / timeline | Do durations or dependencies matter? | yes → gantt, no → timeline |
   | mindmap / ishikawa | Is the root one problem with cause categories? | yes → ishikawa, else mindmap |
   | pie / XY bar / treemap | Share of a few parts, size comparison, or nested parts? | share → pie, compare → bar, nested → treemap |
   | XY bar / line | Categories or a continuous (time) axis? | categories → bar, time → line |
   | quadrant / XY chart | Classify items into four groups, or show a numeric relationship? | groups → quadrant, relationship → XY |

   Evidence and sources for each rule, more pairs (event modeling, agentflow,
   journey, kanban, requirement, sankey), and fallbacks for old renderers are
   in [diagram-selection.md](references/diagram-selection.md). Read it when
   the choice is still unclear or the best type cannot render on the target.
4. **Say which type you chose and why** in one line of the reply, so the user
   can redirect.

| Reader needs to see | Diagram | Keyword | Reference |
|---|---|---|---|
| Process, decision logic, dependency graph, general boxes and arrows | Flowchart | `flowchart` / `graph` | [flowchart.md](references/flowchart.md) |
| Deterministic row/column placement of nodes (layout mode for other diagrams) | Grid layout | `layout: grid` config | [grid-layout.md](references/grid-layout.md) |
| Messages between participants over time (API calls, protocols) | Sequence | `sequenceDiagram` | [sequence.md](references/sequence.md) |
| Same, written as code-like call nesting | ZenUML | `zenuml` | [zenuml.md](references/zenuml.md) |
| Types, members, inheritance, composition | Class | `classDiagram` | [class.md](references/class.md) |
| Lifecycle, state machine, transitions | State | `stateDiagram-v2` | [state.md](references/state.md) |
| Database tables and cardinality | Entity relationship | `erDiagram` | [er.md](references/er.md) |
| Requirements and what satisfies/verifies them | Requirement | `requirementDiagram` | [requirement.md](references/requirement.md) |
| Software architecture at context/container/component level | C4 | `C4Context` etc. | [c4.md](references/c4.md) |
| Blocks placed in explicit columns (system blocks, layouts) | Block | `block` | [block.md](references/block.md) |
| AI agent / automation workflows with triggers, tasks, connectors | Agentflow | `agentflow` | [agentflow.md](references/agentflow.md) |
| Event-sourced system design (commands, events, views over time) | Event modeling | `eventmodeling` | [event-modeling.md](references/event-modeling.md) |
| Branches, commits, merges, release flow | GitGraph | `gitGraph` | [gitgraph.md](references/gitgraph.md) |
| Scheduled tasks with dates, dependencies, milestones | Gantt | `gantt` | [gantt.md](references/gantt.md) |
| Chronological events or periods without exact dates | Timeline | `timeline` | [timeline.md](references/timeline.md) |
| User steps with satisfaction scores per actor | User journey | `journey` | [user-journey.md](references/user-journey.md) |
| Work items in status columns | Kanban | `kanban` | [kanban.md](references/kanban.md) |
| Hierarchical brainstorming around one root | Mindmap | `mindmap` | [mindmap.md](references/mindmap.md) |
| Causes grouped by category for one effect (fishbone, root cause) | Ishikawa | `ishikawa` | [ishikawa.md](references/ishikawa.md) |
| Parts of a whole (few categories) | Pie | `pie` | [pie.md](references/pie.md) |
| Items scored on two axes (priority, effort/impact) | Quadrant chart | `quadrantChart` | [quadrant-chart.md](references/quadrant-chart.md) |
| Flow quantities between stages (budget, traffic, energy) | Sankey | `sankey` | [sankey.md](references/sankey.md) |
| Bar and line series over categories or numbers | XY chart | `xychart` | [xy-chart.md](references/xy-chart.md) |
| Bit/byte layout of a protocol header or binary format | Packet | `packet` | [packet.md](references/packet.md) |
| Hierarchical proportions (nested sizes) | Treemap | `treemap` | [treemap.md](references/treemap.md) |

### Version-sensitive keywords

These keywords changed recently. When the host's Mermaid version is unknown,
the "safe" column renders on both older and current versions.

| Diagram | Current keyword | Safe on older hosts | Notes |
|---|---|---|---|
| Sankey | `sankey` (v11.10.0+) | `sankey-beta` (v10.3.0+) | `-beta` still accepted |
| XY chart | `xychart` (v11.10.0+) | `xychart-beta` (v10.6.0+) | `-beta` still accepted |
| Block | `block` (v11.10.0+) | `block-beta` (v10.8.0+) | `-beta` still accepted |
| Packet | `packet` (v11.9.0+) | `packet-beta` (v11.0.0+) | `-beta` still accepted |
| Treemap | `treemap-beta` / `treemap` | `treemap-beta` (v11.8.0+) | both spellings since first release |
| Ishikawa | `ishikawa` / `ishikawa-beta` | either (v11.13.0+) | not available before v11.13.0 |
| Event modeling | `eventmodeling` | — (v11.15.0+) | not available earlier |
| Agentflow | `agentflow` (v12.4.0+) | `agentflow-beta` (v12.0.0+) | docs page says v12.3.0; the parser says v12.4.0 |
| Grid layout | `layout: grid` (v12.3.0+) | — | not available before v12.3.0 |

Beta diagrams (Swimlanes, Use Case, Architecture, Radar, Venn, Wardley,
Cynefin, TreeView) are intentionally not covered: their syntax is still
changing. When a user explicitly asks for one, fetch the current page under
`https://mermaid.js.org/syntax/` instead of writing from memory, and tell the
user that the syntax is beta.

## Common rules

### Structure

```mermaid
---
title: Optional title
config:
  theme: neutral
---
flowchart LR
  %% A line comment. Do not put { } inside comments.
  accTitle: Checkout flow
  accDescr: Cart to payment to confirmation
  Cart --> Pay --> Done
```

- The first non-frontmatter line declares the diagram type. Nothing but
  frontmatter may come before it.
- Frontmatter is YAML between two `---` lines, and the opening `---` must be
  the very first line. Keys are case-sensitive and indentation must be
  consistent. A misspelled key is silently ignored; malformed YAML breaks the
  diagram.
- `%%` starts a line comment. Avoid `{` and `}` in comments: `%%{ ... }%%`
  is parsed as a directive.
- `accTitle:` and `accDescr:` (or `accDescr { multi-line }`) add accessible
  titles and descriptions; most diagram types accept them right after the
  keyword line.

### Configuration

- Put configuration under `config:` in frontmatter. `%%{init: {...}}%%`
  directives are deprecated since v10.5.0; use them only when the target
  renderer is older than that.
- Scope settings to a diagram type with its config key, which is not always
  the keyword: `flowchart`, `sequence`, `class`, `state`, `er`, `requirement`,
  `gantt`, `journey`, `pie`, `quadrantChart`, `xyChart`, `sankey`, `packet`,
  `block`, `gitGraph`, `mindmap`, `timeline`, `kanban`, `treemap`, and so on.
  Each reference lists its keys.

  ```yaml
  config:
    theme: base
    themeVariables:
      primaryColor: "#e8f0fe"
    flowchart:
      curve: linear
  ```

- **Themes:** `default`, `neutral` (good for print), `dark`, `forest`, `base`
  (the only one `themeVariables` can fully customize), plus `neo`, `neo-dark`,
  `redux`, `redux-dark`, `redux-color`, `redux-dark-color` on v12+.
- **Look:** `classic`, `handDrawn`, and `neo` (v12+). **Layout:** `dagre` or
  `elk`. Look and layout apply to flowchart, state, class, ER, requirement, and
  agentflow diagrams; mindmap has its own layouts.
- v12 changed defaults: flowchart, sequence, class, state, ER, requirement, and
  agentflow default to the `redux-color` theme and `neo` look, and flowcharts
  default to ELK layout. Every other type keeps `default` + `classic`. When the
  output must look the same across renderers of different versions, set
  `theme`, `look`, and `layout` explicitly.

### Text and escaping

- Quote labels that contain punctuation, brackets, or keywords:
  `A["Price (USD) / unit"]`.
- Use entity codes for characters the parser would otherwise consume:
  `#quot;`, `#35;` (`#`), `#59;` (`;`), `#lt;`, `#gt;`, or decimal codes such
  as `#9829;`.
- Markdown strings use a backtick inside quotes: ``A["`**bold** _italic_`"]``.
  Newlines inside a markdown string become line breaks; elsewhere use `<br>`.
- Lowercase `end` breaks flowcharts and sequence diagrams when used as a node
  or label. Capitalize it (`End`) or quote it.
- Keep ids simple (`[A-Za-z0-9_]`) and put display text in labels. Ids that
  start with `o` or `x` right after a flowchart link become circle or cross
  edges (`A---oB`).

### Delivering a diagram

- Inside Markdown, use a fenced block with the `mermaid` language tag.
- Keep a diagram focused: if it needs more than roughly 30 nodes or 20
  messages, split it by boundary or zoom level rather than shrinking text.
- If no Mermaid type can express the request (maps, free-form layouts, UI
  mockups) or the target cannot render any acceptable type, say so and use
  the fallbacks in [diagram-selection.md](references/diagram-selection.md).
- Do not rely on color alone to carry meaning; pair it with labels or line
  styles.
- When you change an existing diagram, keep its type, ids, and style
  conventions unless the user asked to change them.

## Validation

`scripts/validate_mermaid.py` renders each diagram with mermaid-cli (`mmdc`)
and reports `OK`/`FAIL` with the parser error. It accepts `.mmd` files and
Markdown files; for Markdown it checks every ```mermaid block.

```bash
# Validate a Markdown document or .mmd files
python3 <skill-dir>/scripts/validate_mermaid.py docs/design.md diagram.mmd

# Use a specific mmdc (for example one pinned to the target renderer's version)
MMDC="npx -y @mermaid-js/mermaid-cli@11.4.0" python3 <skill-dir>/scripts/validate_mermaid.py diagram.mmd
```

- It uses `mmdc` on `PATH`, else `npx -y @mermaid-js/mermaid-cli`. When mmdc
  cannot find its bundled headless browser, it falls back to a system
  Chrome/Chromium (override with `MMDC_BROWSER`).
- The Mermaid version bundled with mmdc decides what passes. A pass on the
  latest version does not prove the diagram renders on an older target, so
  pin `MMDC` to the target version when compatibility matters.
- To validate a snippet you are drafting, write it to a temporary `.mmd`
  file first.
- Put `<!-- mermaid-validate: skip -->` on the line directly above a fence to
  skip an intentionally invalid example.
- ZenUML renders under mermaid-cli, but it is an external plugin that many
  hosts do not load, so a pass does not mean the target host can show it; see
  [zenuml.md](references/zenuml.md).
- Rendering proves the syntax parses, not that the diagram is right. Read the
  diagram back against the request: every requested element present, edge
  directions correct, labels readable.
