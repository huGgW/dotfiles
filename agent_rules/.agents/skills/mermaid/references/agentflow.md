# Agentflow

**Keyword:** `agentflow` (v12.4.0+; use `agentflow-beta` on v12.0.0–v12.3.x) · **Since:** v12.0.0 · **Docs:** https://mermaid.js.org/syntax/agentflow.html

Describe agent responsibilities, tool contracts, shared references and control or failure paths.

## When to use / When not to use

- Use when it matters which agent runs a task, which connector a tool uses or what data it returns.
- Use [flowchart](flowchart.md) for ordinary processes without agent-specific semantics.
- For fixed positions, keep agentflow and select [grid layout](grid-layout.md).

## Minimal example

```mermaid
agentflow LR
  flow audit["Reviewer"]
    diff["Patch"]@{ shape: input }
    inspect["Review changes"]@{ shape: task }
    diff --> inspect
  end
```

## Syntax

### Header and nodes

Optionally follow the keyword with `TB` or `TD` (down), `BT` (up), `LR` (right) or `RL` (left). Use `id`, `id["Visible name"]` or `id["Visible name"]@{ shape: task }`. Reuse IDs in links.

| Shape alias | Underlying shape | Meaning |
|---|---|---|
| `task` | `roundedRect` | Work performed by an agent |
| `tool` | `subroutine` | Callable function or API |
| `input` | `lean-right` | Incoming data |
| `decision` | `diamond` | Branch |
| `refdoc` | `lin-doc` | Consulted material |
| `action` | `hexagon` | Side effect such as writing a record |

Canonical Mermaid shape names are also allowed; see the [flowchart shape list](flowchart.md).

### Edges

| Operator | Semantic | Use |
|---|---|---|
| `a --> b` | `sequence` | Pass control or data |
| `a -.- b` | `reference` | Consult b without handing off control |
| `a --x b` | `failure` | Follow a's failure path |

Chain sequences (`a --> b --> c`) or insert a label inside the arrow:

```mermaid
agentflow TB
  ready["Ready?"]@{ shape: decision }
  send["Send"]@{ shape: action }
  edit["Revise"]@{ shape: task }
  rules["Policy"]@{ shape: refdoc }
  ready -- yes --> send
  ready -- no --> edit
  edit -.- rules
  send --x edit
```

### Ownership and summaries

- `flow id["Title"]` … `end` creates a container. Nest as deeply as needed. Link flows directly by ID, e.g. `researcher --> writer`.
- Referencing a node inside a flow can bring it into that flow. Declare shared nodes inside `global` … `end` to force top-level ownership even when referenced from nested flows.
- `global` may appear anywhere, even inside a flow. It has no ID, title, metadata or visible box.
- After `end`, use `id@{ view: collapsed }` to replace contents with one summary. Boundary-crossing links reconnect to that summary.

```mermaid
agentflow TB
  global
    handbook["Handbook"]@{ shape: refdoc }
  end
  flow team["Support"]
    flow triage["Triage"]
      sort["Classify"]@{ shape: task }
      sort -.- handbook
    end
    flow reply["Responder"]
      draft["Draft answer"]@{ shape: task }
      draft -.- handbook
    end
    triage --> reply
  end
  triage@{ view: collapsed }
```

### YAML metadata

Attach `@{ ... }` to a node, edge or container ID. Use comma-separated inline fields or one field per line. Quote contract strings containing punctuation.

```text
reviewer@{ model: "review-model", instruction: "Check all citations." }
lookup@{
  shape: tool
  params: "key :: String"
  returns: "Article"
  retry: 2
}
```

| Renderer key | Target | Effect |
|---|---|---|
| `shape` | Node | Choose geometry |
| `label`, `labelType` | Node | Override text and parsing mode |
| `view` | Flow | Fold with `collapsed` |
| `algorithm` | Flow | Choose an ELK algorithm for this container |
| `curve`, `animate`, `animation` | Edge | Select interpolation and motion |

Other keys are data for consumers, not instructions for Mermaid to execute. These conventions are optional:

| Key | Target | Content |
|---|---|---|
| `description` | Any | Explanation |
| `instruction`, `model` | Agent or flow | Standing prompt and model identifier |
| `params`, `returns` | Tool or container | Input and output contracts |
| `value`, `example` | Input | Actual or illustrative value |
| `connectorRef` | Tool or action | External capability |

### Connectors

Declare the system, describe it separately, then reference it from a capability user. A reference can be a bare ID, `connector.capability` or a URL. Dotted references and URLs are opaque strings.

```text
connector catalog["Catalog API"]
catalog@{ protocol: "http", endpoint: "https://example.com/catalog" }
find["find_item"]@{ shape: tool, connectorRef: "catalog.search" }
```

## Configuration

```mermaid
---
config:
  layout: elk
  agentflow:
    nodeSpacing: 70
    rankSpacing: 80
---
agentflow TB
  flow tools["Utilities"]
    readDoc["Read"]@{ shape: tool }
    indexDoc["Index"]@{ shape: tool }
  end
  tools@{ algorithm: "elk.rectpacking" }
```

| Key under `config` | Default | Effect |
|---|---|---|
| `agentflow.titleTopMargin` | `25` | Margin above title |
| `agentflow.diagramPadding` | `8` | Outer padding in pixels |
| `agentflow.nodeSpacing` | `50` | Same-level separation |
| `agentflow.rankSpacing` | `50` | Separation between levels |
| `agentflow.useMaxWidth` | `true` | Fit available width |
| `theme` or `agentflow.theme` | `redux-color` | Use `default` for the previous palette |
| `look` or `agentflow.look` | `neo` | Use `classic` for previous appearance |
| `layout` | `elk` | Any registered engine; `dagre` for previous layout, `grid` for fixed tracks |

These defaults apply from v12.0.0. In `mermaid.initialize()`, scope theme and look with `agentflow` to avoid changing other diagram types. Layout stays top-level and applies page-wide when initialized there. The container outline uses theme variable `flowContainerStroke`, falling back to `secondaryBorderColor`; other parts use standard node, edge and cluster variables.

## Gotchas

- The syntax page says v12.3.0, but the published parser and changelog (#8834) put `agentflow` in v12.4.0. `agentflow-beta` remains an alias.
- Do not replace `flow` with flowchart's `subgraph`.
- Unknown metadata survives, except `__proto__`, `constructor` and `prototype`, removed recursively.
- Rendering does not prove workflow validity. The diagram DB's `getDiagnostics()` reports source-located warnings for unresolved references, misplaced keys, invalid containment and missing capabilities without blocking rendering.
- `getSemanticModel()` excludes presentation keys `view`, `class`, `style`, `icon`, `img`, `w`, `h`.

## Complete example

```mermaid
agentflow TB
  connector archive["Article archive"]
  global
    policy["Citation rules"]@{ shape: refdoc }
  end
  flow editor["Editorial team"]
    flow researcher["Researcher"]
      topic["Topic"]@{ shape: input, example: "Transit" }
      find["Search archive"]@{ shape: tool, connectorRef: "archive.search", params: "topic :: String", returns: "Sources" }
      topic --> find
    end
    researcher@{ instruction: "Collect primary sources." }
    flow writer["Writer"]
      draft["Draft article"]@{ shape: task }
      draft -.- policy
      ready["Citations complete?"]@{ shape: decision }
      draft --> ready
      ready -- no --> draft
    end
    researcher --> writer
  end
  publish["Publish"]@{ shape: action }
  ready -- yes --> publish
```
