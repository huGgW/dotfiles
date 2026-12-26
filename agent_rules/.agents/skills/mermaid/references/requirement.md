# Requirement diagram

**Keyword:** `requirementDiagram` · **Docs:** https://mermaid.js.org/syntax/requirementDiagram.html

Trace SysML v1.6 requirements to other requirements, implementation elements and verification evidence.

## When to use / When not to use

- Use to show which component satisfies a requirement and which test verifies it.
- Use for decomposition, risk and verification planning.
- For the order of calls during a test, use a sequence diagram instead.

## Minimal example

```mermaid
requirementDiagram
    requirement receipt {
        id: 1
        text: "Provide a receipt after payment."
        risk: medium
        verifymethod: test
    }
    element checkout {
        type: service
    }
    checkout - satisfies -> receipt
```

## Syntax

### Requirements

Start with a requirement kind and a name. Put fields on separate lines in braces. The name identifies the node in relationships; `id` is the requirement identifier shown inside it.

```text
kind name {
    id: "identifier"
    text: "statement"
    risk: high
    verifymethod: inspection
}
```

| Kind | Use for |
|---|---|
| `requirement` | General obligation |
| `functionalRequirement` | Behavior the system must provide |
| `interfaceRequirement` | Contract at a system boundary |
| `performanceRequirement` | Measurable performance target |
| `physicalRequirement` | Physical property or limitation |
| `designConstraint` | Restriction on the solution |

| Field | Values |
|---|---|
| `id` | User text, e.g. `1.2.1` or `"PAY-7"` |
| `text` | User text describing the obligation |
| `risk` | `low`, `medium`, `high` |
| `verifymethod` | `analysis`, `inspection`, `test`, `demonstration` |

### Elements

Use `element` for a document, service, simulation, test suite or other artifact. The name, `type` and `docref` are user-defined, not enumerations. The examples also use `docRef`. Omit the reference if unnecessary; an empty body is also shown in the syntax guide.

```text
element receipt_spec {
    type: "design document"
    docref: "specs/receipt"
}
```

### Quoting and Markdown

User-defined values can be bare or double-quoted. Quote prose, especially if it contains grammar keywords. Inside quotes, use `**bold**`, `__bold__` or `*italic*` in names, requirement text and other user fields such as document references.

```mermaid
requirementDiagram
    interfaceRequirement "__Receipt format__" {
        id: "PAY-7"
        text: "Include **currency** and *total* in the response."
        risk: low
        verifymethod: inspection
    }
```

### Relationships

Connect previously named requirements or elements. Both forms below mean the same thing. Mermaid displays the relationship keyword as the edge label.

```text
source - satisfies -> destination
destination <- satisfies - source
```

| Keyword | Read from source to destination |
|---|---|
| `contains` | Parent includes a child requirement. |
| `copies` | Source copies the destination. |
| `derives` | Source derives from the destination. |
| `satisfies` | Implementation fulfills an obligation. |
| `verifies` | Evidence checks an obligation. |
| `refines` | Source adds detail to the destination. |
| `traces` | Source has a traceability link to the destination. |

### Direction

Put `direction LR` after the header to arrange nodes left to right. Other values: `RL` right to left, `TB` top to bottom (default), `BT` bottom to top. Layout direction does not change the meaning of arrows.

### Styles and classes

Use comma-separated CSS declarations for requirements and elements. Define `default` first for all nodes, then override specific properties.

```text
classDef default fill:#fff,stroke:#333,stroke-width:1px
classDef critical fill:#fea,stroke-width:3px
classDef emphasis font-weight:bold
class receipt,checkout critical,emphasis
style receipt,checkout color:green,stroke:#064
```

`class` accepts lists of node and class names. `:::` assigns one or more classes to **one** node, either during declaration (`requirement receipt:::critical {`) or later (`checkout:::critical,emphasis`).

## Configuration

The v12.0.0+ defaults can be overridden in frontmatter. To restore the older rendering:

```yaml
---
config:
  theme: default
  look: classic
  layout: dagre
---
```

| Key under `config` | Default | Effect |
|---|---|---|
| `theme` / `requirement.theme` | `redux-color` | Global or requirement-specific colors. |
| `look` / `requirement.look` | `neo` | Global or requirement-specific appearance. |
| `layout` | `elk` | Top-level engine only. Choose `dagre` for classic layout or grid layout for fixed rows and columns. |

Use the same keys in `mermaid.initialize()` for page-wide settings.

## Gotchas

- A keyword inside unquoted user text can trigger a parse failure. Quote the value, not the field name.
- Use `verifymethod`, not a phrase such as `verification method`. A method is a field; `verifies` is an edge.
- Do not reference a node by its `id:` value. Keep names short and distinct.
- Reversing the arrow notation also requires exchanging the endpoints to preserve meaning.

## Complete example

```mermaid
requirementDiagram
    direction LR
    requirement payment {
        id: "PAY-1"
        text: "Confirm successful payments."
        risk: high
        verifymethod: demonstration
    }
    performanceRequirement latency:::critical {
        id: "PAY-1.1"
        text: "Return the receipt within **two seconds**."
        risk: high
        verifymethod: test
    }
    element checkout {
        type: service
    }
    element load_suite {
        type: "performance test suite"
        docRef: "tests/checkout/latency"
    }
    payment - contains -> latency
    checkout - satisfies -> latency
    latency <- verifies - load_suite
    classDef default fill:#fff,stroke:#345
    classDef critical stroke:#b42,stroke-width:3px
    classDef artifact fill:#def
    class checkout,load_suite artifact
    style load_suite color:#124
```
