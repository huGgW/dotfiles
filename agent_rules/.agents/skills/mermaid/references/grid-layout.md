# Grid layout

**Keyword:** `layout: grid` (configuration, not a diagram declaration) · **Since:** v12.3.0 · **Docs:** https://mermaid.js.org/syntax/grid-layout.html

Place items on ordered tracks independently of edge direction, fixing both axes, one axis or neither.

## When to use / When not to use

- Use for deliberate row and column alignment, including local grids inside groups.
- Keep the original layout when dependencies should drive placement.
- Use [block](block.md) for column spans. Grid has no spanning, absolute positioning, manual waypoints or track-level alignment.

## Minimal example

```mermaid
---
config:
  layout: grid
---
flowchart TB
  A@{ row: 1, column: 1 } --> B@{ row: 1, column: 2 }
```

## Syntax

### Choose the host diagram

Keep its normal keyword, nodes, relationships and labels. Set `config.layout` to `grid`, not `config.grid.layout`. All eight types support `config.grid.placements` and automatic placement.

| Host | Example declaration | Inline placement |
|---|---|---|
| Flowchart | `flowchart TB` | Yes |
| Agentflow | `agentflow` or `agentflow-beta` | Yes |
| State | `stateDiagram-v2` | No |
| Class | `classDiagram` | No |
| Entity relationship | `erDiagram` | No |
| Requirement | `requirementDiagram` | No |
| Use case | `usecase-beta` | No |
| Mindmap | `mindmap` | No |

### Coordinates and inline metadata

On flowchart and agentflow nodes or expanded groups, attach placement fields to the ID. Combine with ordinary metadata, e.g. `run["Run"]@{ shape: tool, row: 0, column: 2 }` in agentflow.

| Field | Values | Scope |
|---|---|---|
| `row` | Safe integer | Smaller values above larger ones |
| `column` | Safe integer | Smaller values to the left |
| `horizontalAlign` | `left`, `center`, `right` | Individual item |
| `verticalAlign` | `top`, `center`, `bottom` | Entire cell stack |

Tracks are ordinal, not physical distances. Rows `1` and `100` are adjacent if no occupied row lies between. A lone item at `(-5, 0)` looks like one at `(1, 1)`. Direction (`TB`, `BT`, `LR`, `RL`) never rotates or mirrors the grid.

Groups are computed inside out. Place the group among its siblings; place each child relative to its **immediate** parent, not the diagram root.

### Placement map

Use authored IDs for flowchart, agentflow, ER and mindmap; otherwise use IDs emitted for layout. Inline metadata overrides a map entry **field by field**.

```mermaid
---
config:
  layout: grid
  grid:
    columnGap: 150
    placements:
      Draft: { row: 1, column: 1 }
      Review: { row: 1, column: 2 }
      Approved: { row: 2, column: 2 }
---
stateDiagram-v2
  Draft --> Review
  Review --> Draft : revise
  Review --> Approved
```

For repeated authored IDs, provide an array in source order. One object places only the first occurrence. Missing entries fall back to automatic placement; surplus entries and unknown IDs produce console warnings and are ignored.

```mermaid
---
config:
  layout: grid
  grid:
    placements:
      service:
        - { row: 1, column: 1 }
        - { row: 1, column: 2 }
---
mindmap
  root((Platform))
    service[Search]
    service[Billing]
    service[Queue]
```

### Automatic placement and stacking

Apply these rules independently in each group. Omitted axes start at `1`, even when explicit coordinates are negative. Use `0` or negative values to put headers above or left of automatic items.

| Supplied coordinates | Placement |
|---|---|
| Both | Reserve first; siblings sharing explicit coordinates stack vertically in declaration order |
| Row only | First free column in that row |
| Column only | First free row in that column |
| Neither | Scan across each row, using positive `grid.columns` or `ceil(sqrt(itemCount))` columns |

Resolve `verticalAlign` identically for all members of a stack, including inherited defaults. Horizontal alignment can differ. For another arrangement within a cell, put a nested subgraph there.

```mermaid
---
config:
  layout: grid
  grid:
    verticalAlign: bottom
    cellGap: 12
---
flowchart TB
  A["API"]@{ row: 1, column: 1, horizontalAlign: left }
  B["Background jobs"]@{ row: 1, column: 1, horizontalAlign: right }
  C["Database"]@{ row: 1 }
  A --> C
  B --> C
```

### Routes, curves and crossings

After placement, horizontal and vertical segments avoid measured nodes, unrelated groups and titles. They may traverse unused cell space or cross group boundaries. Parallel and reverse edges try to use separate ports and lanes; nested routes may share corridors.

Labels come later. If a bounded detour is impossible, a line may cross another label. Use `linear` or `rounded` to preserve the computed corridor. Other [flowchart curves](flowchart.md), including `basis`, `cardinal`, `catmullRom` and `step`, interpolate points without another obstacle check.

| `lineHops` value | Crossing appearance |
|---|---|
| `arc` | Bridge over the other line |
| `gap` | Break in the line |
| `false` | Plain intersection |

Hops do not move nodes or change routing, corner radii or arrow offsets. They shrink or disappear near tight bends and endpoints. Smoothing curves such as `basis` remain unchanged.

## Configuration

Set these keys under `config.grid`, alongside top-level `config.layout: grid` as shown above. `lineHops` may also be set through a directive or `mermaid.initialize()`.

| Key | Default | Effect |
|---|---|---|
| `placements` | `{}` | ID to placement object or ordered array |
| `columns` | `0` | Automatic column count; positive value fixes scan width |
| `rowGap` | `50` | Space between occupied rows |
| `columnGap` | `50` | Space between occupied columns |
| `cellGap` | `20` | Space between stacked items |
| `containerPadding` | `20` | Minimum group inset |
| `titleGap` | `8` | Space between group title and child grid |
| `horizontalAlign` | `center` | Default item alignment |
| `verticalAlign` | `center` | Default stack alignment |
| `curve` | `rounded` | Render the routed points |
| `edgeCornerRadius` | `5` | Rounded only; capped by adjacent segment lengths |
| `lineHops` | `arc` | Crossing treatment |

## Gotchas

- `GRID_INVALID_COORDINATE`: use safe integers in inline data, frontmatter, directives and initialized config. Numeric `1.0` works; strings such as `"1"`, fractions, `null`, non-finite and unsafe numbers fail without coercion. Omit a field to request automatic placement.
- In grid flowcharts an unknown inline key such as `column 2` warns but parses. Use `column: 2` or the column may be chosen automatically.
- Map keys starting with `__` are stripped recursively. Use inline coordinates where supported; otherwise rename the ID.
- `GRID_CELL_ALIGNMENT_CONFLICT`: reconcile vertical alignment across the stack.
- `GRID_ROUTE_NOT_FOUND`: no route around geometry. Move obstacles or increase gaps rather than changing the curve alone.

## Complete example

```mermaid
---
config:
  layout: grid
  grid:
    columnGap: 110
    rowGap: 60
    curve: rounded
    edgeCornerRadius: 10
    lineHops: gap
    placements:
      intake: { row: 1, column: 1 }
      queue: { row: 1, column: 2 }
      worker: { row: 2, column: 2 }
---
flowchart LR
  subgraph intake["Intake"]
    web["Web"]@{ row: 1, column: 1 }
    batch["Batch"]@{ row: 2, column: 1 }
  end
  queue["Work queue"]
  worker["Processor"]
  web --> queue
  batch --> queue
  queue --> worker
```
