# Flowchart

**Keyword:** `flowchart` (alias `graph`; legacy `flowchart-elk` still works) · **Docs:** https://mermaid.js.org/syntax/flowchart.html

Connect named nodes and groups to express processes, choices, dependencies and feedback loops.

## Contents

- [When to use / When not to use](#when-to-use--when-not-to-use) · [Minimal example](#minimal-example)
- [Syntax](#syntax) · [Classic shapes](#classic-shapes) · [Expanded shapes](#expanded-shapes-v1130-syntax) · [Icons and images](#icons-and-images-v1130)
- [Links](#links-and-minimum-lengths) · [Edge IDs and motion](#edge-ids-curves-and-motion) · [Subgraphs](#subgraphs)
- [Styling](#styling-and-classes) · [Interaction](#click-interaction) · [Configuration](#configuration) · [Gotchas](#gotchas) · [Complete example](#complete-example)

## When to use / When not to use

- Use for branching workflows and directed or undirected relationships.
- Prefer [agentflow](agentflow.md) for agent contracts and tools.
- For prescribed rows and columns use [grid layout](grid-layout.md); for column spans use [block](block.md).

## Minimal example

```mermaid
flowchart LR
  Start --> valid{Valid?}
  valid -->|Yes| Save
  valid -->|No| Reject
```

## Syntax

### Header, IDs and labels

Follow `flowchart` or `graph` with a direction: `TB` or `TD` down, `BT` up, `LR` right, `RL` left. An optional frontmatter `title` goes beside `config`, not inside it.

- `A` is a rectangle displaying its ID. `A[Read order]` changes the text. Reuse `A` on later edges; the last explicit label wins.
- Semicolons are optional after v0.2.16. Use a new line per statement. Put `%%` comments on their own line; the rest of that line is ignored.
- Quote Unicode and syntax-sensitive text: `A["Review (♥)"]`. Use decimal entities (`#35;` for a hash, `#9829;` for a heart) or HTML names such as `#quot;` for an embedded quote.
- Markdown strings wrap text in backticks inside double quotes. Use `**bold**`, `*italic*` or `_italic_` in nodes, edges and group titles. Use literal newlines instead of traditional `<br>` breaks. Long Markdown wraps automatically unless `markdownAutoWrap: false`.

```mermaid
---
title: Review queue
config:
  htmlLabels: false
---
flowchart LR
  subgraph "`**Review**`"
    A["`Read *all*
    comments`"] -- "`**then**`" --> B["Reply (optional)"]
  end
```

### Classic shapes

| Syntax | Shape |
|---|---|
| `A[T]` | Rectangle |
| `A(T)` | Rounded rectangle |
| `A([T])` | Stadium |
| `A[[T]]` | Subroutine |
| `A[(T)]` | Cylinder |
| `A((T))` | Circle |
| `A>T]` | Asymmetric; no mirror form |
| `A{T}` | Diamond / rhombus |
| `A{{T}}` | Hexagon |
| `A[/T/]` | Parallelogram |
| `A[\T\]` | Opposite parallelogram |
| `A[/T\]` | Trapezoid |
| `A[\T/]` | Inverted trapezoid |
| `A(((T)))` | Double circle |

### Expanded shapes (v11.3.0+ syntax)

`A@{ shape: rect }` is equivalent to `A`. Add `label` to override the ID. Use a short name or an alias, not the human-readable shape name. The list reflects the current table, not a guarantee every shape shipped in v11.3.0.

```mermaid
flowchart LR
  form@{ shape: manual-input, label: "Address" }
  pack@{ shape: docs, label: "Shipping papers" }
  form --> pack
```

| Shape | Short name | Other aliases | Meaning |
|---|---|---|---|
| Bang | `bang` | — | Bang |
| Browser | `browser` | — | Browser |
| Bucket | `bucket` | — | Bucket |
| Notched Rectangle | `notch-rect` | `card`, `notched-rectangle` | Card |
| Cloud | `cloud` | — | Cloud |
| Hourglass | `hourglass` | `collate` | Collate |
| Lightning Bolt | `bolt` | `com-link`, `lightning-bolt` | Com Link |
| Curly Brace | `brace` | `brace-l`, `comment` | Comment |
| Curly Brace | `brace-r` | — | Comment Right |
| Curly Braces | `braces` | — | Comment with braces on both sides |
| Console (terminal window) | `console` | — | Console |
| Lean Right | `lean-r` | `in-out`, `lean-right` | Data Input/Output |
| Lean Left | `lean-l` | `lean-left`, `out-in` | Data Input/Output |
| Data Store | `datastore` | `data-store` | Data Store |
| Cylinder | `cyl` | `cylinder`, `database`, `db` | Database |
| Diamond | `diam` | `decision`, `diamond`, `question` | Decision |
| Half-Rounded Rectangle | `delay` | `half-rounded-rectangle` | Delay |
| Horizontal Cylinder | `h-cyl` | `das`, `horizontal-cylinder` | Direct Access Storage |
| Lined Cylinder | `lin-cyl` | `disk`, `lined-cylinder` | Disk Storage |
| Curved Trapezoid | `curv-trap` | `curved-trapezoid`, `display` | Display |
| Divided Rectangle | `div-rect` | `div-proc`, `divided-process`, `divided-rectangle` | Divided Process |
| Document | `doc` | `document` | Document |
| Rounded Rectangle | `rounded` | `event` | Event |
| Triangle | `tri` | `extract`, `triangle` | Extract |
| Folder | `folder` | `directory` | Folder |
| Filled Rectangle | `fork` | `join` | Fork/Join |
| Window Pane | `win-pane` | `internal-storage`, `window-pane` | Internal Storage |
| Filled Circle | `f-circ` | `filled-circle`, `junction` | Junction |
| Lined Document | `lin-doc` | `lined-document` | Lined Document |
| Lined Rectangle | `lin-rect` | `lin-proc`, `lined-process`, `lined-rectangle`, `shaded-process` | Lined/Shaded Process |
| Trapezoidal Pentagon | `notch-pent` | `loop-limit`, `notched-pentagon` | Loop Limit |
| Flipped Triangle | `flip-tri` | `flipped-triangle`, `manual-file` | Manual File |
| Sloped Rectangle | `sl-rect` | `manual-input`, `sloped-rectangle` | Manual Input |
| Trapezoid Base Top | `trap-t` | `inv-trapezoid`, `manual`, `trapezoid-top` | Manual Operation |
| Stacked Document | `docs` | `documents`, `st-doc`, `stacked-document` | Multi-Document |
| Stacked Rectangle | `st-rect` | `processes`, `procs`, `stacked-rectangle` | Multi-Process |
| Odd | `odd` | — | Odd |
| Flag | `flag` | `paper-tape` | Paper Tape |
| Person | `person` | — | Person |
| Hexagon | `hex` | `hexagon`, `prepare` | Prepare Conditional |
| Trapezoid Base Bottom | `trap-b` | `priority`, `trapezoid`, `trapezoid-bottom` | Priority Action |
| Rectangle | `rect` | `proc`, `process`, `rectangle` | Process |
| Circle | `circle` | `circ` | Start |
| Small Circle | `sm-circ` | `small-circle`, `start` | Start |
| Double Circle | `dbl-circ` | `double-circle` | Stop |
| Framed Circle | `fr-circ` | `framed-circle`, `stop` | Stop |
| Bow Tie Rectangle | `bow-rect` | `bow-tie-rectangle`, `stored-data` | Stored Data |
| Framed Rectangle | `fr-rect` | `framed-rectangle`, `subproc`, `subprocess`, `subroutine` | Subprocess |
| Crossed Circle | `cross-circ` | `crossed-circle`, `summary` | Summary |
| Tagged Document | `tag-doc` | `tagged-document` | Tagged Document |
| Tagged Rectangle | `tag-rect` | `tag-proc`, `tagged-process`, `tagged-rectangle` | Tagged Process |
| Stadium | `stadium` | `pill`, `terminal` | Terminal Point |
| Text Block | `text` | — | Text Block |

### Icons and images (v11.3.0+)

Use `icon` or `img` directly. Supply a registered icon pack or an accessible image URL.

```text
flowchart LR
  U@{ icon: "fa:user", form: "circle", label: "Owner", pos: "t", h: 60 }
  P@{ img: "https://example.com/photo.png", label: "Photo", pos: "b", h: 80, constraint: "on" }
  U --> P
```

| Key | Meaning and default |
|---|---|
| `label`, `pos` | Optional caption; bottom `b` unless top `t` |
| `form` | Icon background: none unless `square`, `circle` or `rounded` |
| `h` | Icon height (minimum and default `48`); image defaults to natural height |
| `w` | Image width; natural by default |
| `constraint` | Image `"off"` by default; `"on"` constrains node size and computes width from height to preserve aspect ratio |

Font Awesome inside labels is a separate form: `A["fa:fa-camera-retro Photo"]`. Registered Font Awesome packs (v11.7.0+) support `fa`, `fab`, `fas`, `far`, `fal`, `fad`. Without packs, load Font Awesome CSS on the page. Custom kit icons need the corresponding imported kit and `fak:fa-custom-icon-name` (paid feature).

### Links and minimum lengths

Extra characters request a minimum rank span, not a fixed distance. Layout may lengthen links further. Extend the **right** half of a split label: `A -- No ----> B`.

| Link | 1 rank | 2 ranks | 3 ranks |
|---|---|---|---|
| Open | `---` | `----` | `-----` |
| Arrow | `-->` | `--->` | `---->` |
| Thick | `===` | `====` | `=====` |
| Thick arrow | `==>` | `===>` | `====>` |
| Dotted | `-.-` | `-..-` | `-...-` |
| Dotted arrow | `-.->` | `-..->` | `-...->` |

| Additional operator | Use |
|---|---|
| `~~~` | Invisible layout constraint |
| `--o`, `--x` | Circle or cross at destination |
| `o--o`, `x--x`, `<-->` | Circles, crosses or arrows at both ends |
| `A --> B --> C` | Chain links |
| `A --> B & C --> D` | Fan out then join |
| `A & B --> C & D` | All four source-target pairs |

Place text after an operator between pipes or split the link around the label. A space between a node and operator is optional; keep pipe labels adjacent to the operator.

```mermaid
flowchart LR
  A ---|peer| B
  B -- mirror --- C
  A -->|submit| D
  D -- accepted --> E
  D -. retry .-> A
  E == publish ==> F
```

### Edge IDs, curves and motion

Prefix the operator with `id@`, then address that ID later. Since v11.10.0 an edge's `curve` overrides `flowchart.curve`; last change wins. Choose `basis`, `bumpX`, `bumpY`, `cardinal`, `catmullRom`, `linear`, `monotoneX`, `monotoneY`, `natural`, `step`, `stepAfter` or `stepBefore`.

```mermaid
flowchart LR
  A first@==> B
  B second@--> C
  C third@--> D
  first@{ animate: true }
  second@{ animation: slow, curve: linear }
  classDef moving stroke-dasharray:9\,5,stroke-dashoffset:900,animation:dash 25s linear infinite;
  class third moving
```

- `animate: true` moves dashes. `animation: fast` or `animation: slow` also enables motion. For CSS animation, assign a class to the edge ID as above. Escape literal commas as `\,` in CSS values.
- **v12.3.0+**: `step: 1`, `step: 2`, … loop a traveling dot and thicker highlight in ascending order. Equal numbers play together. Only positive integers count; omitted or invalid steps leave ordinary edges. Dash motion can coexist with steps.
- Reduced-motion preferences suppress the dot and highlight. Enable `stepNumbers` to preserve order for static reading and print. Badges scale with the diagram; disable `useMaxWidth` to keep full size. Restyle `.edge-step-highlight` and `.edge-step-badge` through `themeCSS`.

### Subgraphs

Use `subgraph Title` or `subgraph id [Visible title]` through `end`. Nest groups and connect group IDs or individual members. A local `direction` uses the same codes as the header.

```mermaid
flowchart LR
  subgraph review [Review team]
    direction TB
    A --> B
  end
  subgraph build [Build system]
    C --> D
  end
  Request --> review --> build
  build@{ view: collapsed }
```

A connection between an internal node and the outside forces the group to inherit parent direction. Link to the group ID instead to preserve its local direction.

Since v11.17.0, `view: collapsed` shows the title as one node, drops internal edges and redirects boundary edges to the outermost collapsed ancestor. Omit metadata or set `view: expanded` for normal rendering.

### Styling and classes

```mermaid
flowchart LR
  A:::source & B:::source --> C --> D
  style D fill:#eef,stroke:#336,stroke-width:2px,color:#113,stroke-dasharray:5 5
  classDef default fill:#eee
  classDef source,output font-size:12pt;
  classDef important fill:#fed,stroke:#730;
  class C,D important
  linkStyle default stroke:#556
  linkStyle 0,1 stroke:#050,stroke-width:3px,color:green;
```

- `style ID` sets comma-separated CSS properties. `classDef` defines one or several named classes; `default` supplies fallback styling. Apply with `class A name`, `class A,B name` or inline `A:::name`.
- `linkStyle` addresses links by **zero-based declaration order**, not node or edge ID. `linkStyle 3` means the fourth link. Use a comma list or `default` for all.
- Prefer `classDef` to external CSS: SVG-scoped `!important` rules can override page styles. If unavoidable, external overrides need `!important` on every property.

### Click interaction

Only use in a trusted host that enables `securityLevel: loose`; `strict` disables interaction. The host defines the JavaScript callback (for example on `window`) receiving the node ID. URL links and tooltips require v0.5.2+.

```text
flowchart LR
  A --> B --> C --> D
  click A inspect "Inspect A"
  click B call inspect() "Inspect B"
  click C "https://example.com" _self
  click D href "https://example.com/help" "Help" _blank
```

Tooltips are optional double-quoted strings styled by `.mermaidTooltip`. Put targets last: `_self`, `_blank`, `_parent` or `_top`. The target-specific docs say same window by default; supply an explicit target when it matters.

## Configuration

```mermaid
---
config:
  theme: default
  look: classic
  layout: dagre
  flowchart:
    curve: stepBefore
    stepNumbers: true
    stepDuration: 0.5
---
flowchart LR
  Client request@--> API
  API response@--> Client
  request@{ step: 1 }
  response@{ step: 2 }
```

| Key under `config` | Default | Effect |
|---|---|---|
| `theme` or `flowchart.theme` | `redux-color` (v12+) | Palette; `default` for previous appearance |
| `look` or `flowchart.look` | `neo` (v12+) | Drawing style; `classic` for old look |
| `layout` | `elk` (v12+) | Bundled ELK; use `dagre` for old placement or `grid` for fixed tracks (v12.3.0+) |
| `htmlLabels` | Not specified | Toggle HTML label rendering |
| `markdownAutoWrap` | `true` | Wrap long Markdown labels |
| `flowchart.curve` | Not specified | Diagram-wide edge interpolation |
| `flowchart.useMaxWidth` | Not specified | Scale to fit container |
| `flowchart.stepNumbers` | `false` | Show static numbered badges (v12.3.0+) |
| `flowchart.stepDuration` | `1` | Seconds per animation step (v12.3.0+) |
| `themeCSS` | Not specified | Extra CSS, including step selectors |

Use `mermaid.initialize()` for page-wide defaults (`startOnLoad: true` for automatic startup). Scope `theme` and `look` under `flowchart` to affect only this type; `layout` stays top-level. The width example uses `width` via `mermaid.flowchartConfig` (object or JSON string) or CLI JSON; quote percentage strings such as `"100%"`.

## Gotchas

- Reserve lowercase `end` for closing groups. Use `End` or `END` for a node.
- `A---oB` and `A---xB` create circle and cross endpoints. Write `A--- ops`, `A--- xray` or capitalize the first letter of the destination ID.
- Keep IDs attached to their labels (`A[Text]`). Quote punctuation instead of relying on parser context.
- A trailing `#556;` in a `linkStyle` can parse as a decimal entity. Omit the semicolon after a final hex color.
- v12 removed `defaultRenderer` from flowchart, class and state configuration. Use top-level `layout`; `flowchart-elk` is redundant.

## Complete example

```mermaid
---
title: Order intake
config:
  flowchart:
    stepNumbers: true
---
flowchart LR
  form@{ shape: manual-input, label: "Order form" }
  subgraph checks [Validation]
    direction TB
    parse[Parse request] --> valid{In stock?}
  end
  form submit@--> parse
  valid -- No --> reject([Notify customer])
  valid persist@-->|Yes| db[(Orders)]
  db -. event .-> queue[Dispatch queue]:::async
  %% Only number the successful path
  submit@{ step: 1 }
  persist@{ step: 2, curve: linear }
  classDef async fill:#def,stroke:#246
  style reject fill:#fee,stroke:#933
```
