# Block diagram

**Keyword:** `block` (v11.10.0+; use `block-beta` on v10.8.0–v11.9.x; the alias still works in v12.4.x) · **Since:** v10.8.0 · **Docs:** https://mermaid.js.org/syntax/block.html

Place components in declaration order, then draw connections without letting edges choose positions.

## When to use / When not to use

- Use for architecture layers, networks or processes with deliberate gaps and column spans.
- Prefer [flowchart](flowchart.md) for automatic placement by dependencies.
- Use [grid layout](grid-layout.md) for sparse coordinates on another diagram type if spans are unnecessary.

## Minimal example

```mermaid
block
  Client space Server
  Client --> Server
```

## Syntax

### Placement and widths

List IDs separated by whitespace. A bare ID draws a rectangle bearing that ID; append a quoted label to change the visible text. Connections are optional.

| Statement | Effect |
|---|---|
| `a b c` | One horizontal sequence by default |
| `columns 3` | Wrap after three columns; the fourth item starts the next row |
| `columns 1` | Stack vertically |
| `a:2` | Reserve two columns for a single block |
| `space` or `space:3` | Leave one or three columns empty |
| `%% note` | Comment on its own line |

Count spans and spaces, not tokens. Source line breaks can illustrate rows but do not determine them. The widest content in a column sets its width.

```mermaid
block
  columns 3
  a["Ingress"] b:2
  c:2 d
  space:2 e
```

### Composites

Nest `block` … `end` for an anonymous group, `block:ID` for an addressable one, or `block:ID:2` to span two parent columns. Set `columns` inside the group independently. The outer diagram needs no closing `end`.

```mermaid
block
  columns 3
  block:cluster:2
    columns 2
    A B C D
  end
  block
    columns 1
    E F
  end
```

### Shapes

Keep the ID adjacent to the opening delimiter. Replace `T` with the label.

| Form | Shape |
|---|---|
| `a["T"]` | Rectangle |
| `a("T")` | Rounded rectangle |
| `a(["T"])` | Stadium |
| `a[["T"]]` | Subroutine |
| `a[("T")]` | Cylinder / database |
| `a(("T"))` | Circle |
| `a((("T")))` | Double circle |
| `a>"T"]` | Asymmetric |
| `a{"T"}` | Diamond / decision |
| `a{{"T"}}` | Hexagon |
| `a[/"T"/]` | Parallelogram |
| `a[\"T"\]` | Reversed parallelogram |
| `a[/"T"\]` | Trapezoid |
| `a[\"T"/]` | Reversed trapezoid |

### Block arrows

`route<["Send"]>(right)` is a **block**, not an edge. It occupies a cell and has its own ID. Use `" "` or `"&nbsp;&nbsp;&nbsp;"` for a visually blank label.

| Direction | Heads |
|---|---|
| `right`, `left`, `up`, `down` | One named direction |
| `x`, `y` | Both horizontal or both vertical directions |
| `x, down` | Horizontal pair plus down |

```mermaid
block
  columns 3
  API exchange<["Sync"]>(x) Worker
  space:2 persist<[" "]>(down)
  space:2 DB[("Records")]
```

### Links and styles

Place the endpoints first. Leave space for the line and more for a long label. Target a composite by ID or connect directly to its children.

| Form | Meaning |
|---|---|
| `A --> B` or `A-->B` | Directed connection |
| `A --- B` | No arrowhead |
| `A-- "payload" -->B` | Directed connection with quoted label |
| `A("Start")-->B("Stop")` | Supply endpoint shapes on the link |
| `style A fill:#eef,stroke:#333,stroke-width:2px` | Set individual properties |
| `classDef store fill:#cec,stroke:#242;` | Define reusable properties |
| `class A,B store` | Apply to one or several comma-separated IDs |

For text color and dashed borders, use `style A color:#fff,stroke-dasharray: 5 5`.

## Configuration

The syntax page specifies layout in the diagram body, not a frontmatter namespace. Omit frontmatter for these settings.

| Key / notation | Default | Effect |
|---|---|---|
| `columns` | `auto` | Set the current group's wrap width |
| `:N` on a block or space | `1` | Set width in columns, not pixels |

## Gotchas

- Use `-->` or `---`, not `A - B`. Spaces in the source are not empty cells; use `space`.
- Write `fill:#969`, not `fill#969`. Separate declarations with commas.
- Use `block-beta` on older renderers (v10.8.0–v11.9.x); block diagrams do not exist before v10.8.0. The `-beta` suffix became optional in v11.10.0 (changelog #6653).

## Complete example

```mermaid
block
  columns 1
  intake(["Order received"])
  send<["Dispatch"]>(down)
  block:workers
    columns 2
    verify["Verify order"] bill["Invoice"]
  end
  %% Reserve room for the outgoing links
  space
  ledger[("Ledger")]
  workers --> ledger
  bill --> ledger
  classDef task fill:#def,stroke:#246;
  class verify,bill task
  style ledger stroke:#363,stroke-width:3px
```
