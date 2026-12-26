# Class diagrams

**Keyword:** `classDiagram` · **Docs:** <https://mermaid.js.org/syntax/classDiagram.html>

Describe static types, their members and the relationships between instances.

## When to use / When not to use

- Use for domain models, interfaces, ownership and type hierarchies.
- Prefer `erDiagram` for database keys and tables, or `sequenceDiagram` for runtime calls.

## Minimal example

```mermaid
classDiagram
    class Invoice {
        +String number
        +total() Money
    }
    Invoice "1" *-- "1..*" LineItem : contains
```

## Syntax

### Declarations, labels and direction

Use `class ID` or introduce both endpoints in a relation. IDs accept letters
and digits (including Unicode), underscores and dashes. Set a display label
with `class ID["Label"]` or surround a special name with backticks on **every**
use. Set layout direction with a separate statement such as `direction RL`
for right-to-left.

```mermaid
classDiagram
    direction RL
    class Cart["Shopping cart"]
    class `Item #1`
    Cart --> `Item #1`
```

### Members

The compartments are name/annotation, attributes, then operations. Use
`ID : member` per line or one member per line inside `class ID { ... }`.
Parentheses identify a method; without them the member is a field. Put a
space after `)` before an optional return type.

| Marker | Position | Meaning | Example |
| --- | --- | --- | --- |
| `+` | Prefix | Public | `+save()` |
| `-` | Prefix | Private | `-String token` |
| `#` | Prefix | Protected | `#validate() bool` |
| `~` | Prefix | Package/internal | `~reset()` |
| `*` | Suffix | Abstract method | `read()*`, `read() int*` |
| `$` | Suffix | Static method or field | `open()$`, `open() File$`, `int count$` |

Visibility is optional. Place classifiers at the very end, after any return type.

### Generics

Wrap the type argument in tildes in declarations, fields, parameters and
results. Nest by closing each pair separately. Outside the declaration, refer
to a generic class by its base ID.

```mermaid
classDiagram
    class Buffer~T~ {
        -List~T~ items
        +append(List~T~ batch)
        +read() List~T~
    }
    Buffer : +pages() List~List~T~~
    Stream --> Buffer
```

### Relationships

Write `A operator B : optional label`. Reverse the end marker to change which
class plays which role.

| Relationship | Operator | Reverse | Read the first form as |
| --- | --- | --- | --- |
| Inheritance | `<\|--` | `--\|>` | B extends A |
| Composition | `*--` | `--*` | A owns its part B |
| Aggregation | `o--` | `--o` | A groups B |
| Association | `-->` | `<--` | A knows B |
| Solid link | `--` | same | A and B are linked |
| Dependency | `..>` | `<..` | A depends on B |
| Realization | `..\|>` | `<\|..` | A implements B |
| Dashed link | `..` | same | A and B have a dashed connection |

For two-ended relations put markers on both sides of `--` or `..`. Choose
from `<|` / `|>` (triangle), `*`, `o`, `<` / `>` as appropriate for the end.
The documented two-triangle example is `Animal <|--|> Zebra`.

### Multiplicity

Place a quoted count beside the class it counts, on either or both sides of
the operator. For example, `Company "0..1" --> "1..*" Employee : employs`
means each employee has at most one company and each company has employees.

| Count | Meaning |
| --- | --- |
| `1` | Exactly one |
| `0..1` | Optional single |
| `1..*` | At least one |
| `*` | Many |
| `n` | Exactly n, where n > 1 |
| `0..n` | At most n |
| `1..n` | One through n |

Free text such as `Galaxy --> "many" Star : contains` is also possible.

### Annotations and lollipop interfaces

Use `<<Interface>>`, `<<Abstract>>`, `<<Service>>` or `<<Enumeration>>` as
metadata. Put the marker inline, before an already declared ID on a separate
line, or inside the body. Write enumeration values like fields.

```mermaid
classDiagram
    class Reader <<interface>>
    class Source
    <<Abstract>> Source
    class Format {
        <<enumeration>>
        CSV
        JSON
    }
    Source ..|> Reader
    Source --> Format
```

For a single-use interface, the `()` end names the interface. Each lollipop
is unique; do not route several edges to it. Use an annotated class for a
shared interface.

```mermaid
classDiagram
    Input ()-- Parser
    Parser --() Output
```

### Namespaces

Group declarations inside `namespace ID { ... }`. Add relations outside
using class IDs. **v11.15.0+** adds display labels (`namespace ID["Name"]`),
syntactic nesting and dotted paths. The ID remains the internal name.
`namespace A.B.C` creates missing parents `A` and `A.B`; the two nesting
styles can be combined.

```mermaid
classDiagram
    namespace Platform {
        namespace Auth["Identity service"] {
            class Login
        }
        class Gateway
    }
    namespace Storage.Primary {
        class Accounts
    }
    Gateway --> Login
    Login --> Accounts
```

### Notes and comments

Use `note "General text"` or `note for ID "Specific text"`; use `\n` for
line breaks (the docs also show `<br>`). A `%%` comment occupies its own
line and hides everything through the newline.

### Interactions

After all declarations, put one action per line. These are alternative forms:

```text
link Report "https://example.org/report" "Open report"
click Report href "https://example.org/report" "Open report"
callback Report "inspectReport" "Inspect"
click Report call inspectReport() "Inspect"
```

URLs open in a new tab. The host must supply the JavaScript callback, which
receives the node ID. The final quoted tooltip is optional; style it through
`.mermaidTooltip`. URL links and tooltips require **v0.5.2+**. Interactions
are disabled with `securityLevel: 'strict'`; only a trusted host should opt
into `mermaid.initialize({ startOnLoad: true, securityLevel: 'loose' })`.

### Styling

Use `style ID` for one node. For reuse, declare `classDef name` followed by
comma-separated CSS properties; multiple style names can share a definition.
Define `default` first to style all nodes, then override. Apply styles with
`cssClass "ID" name`, `cssClass "ID1,ID2" name` or `class ID:::name` with
or without a body.

```mermaid
classDiagram
    classDef default fill:#fff,stroke:#333
    classDef input fill:#eef
    classDef worker fill:#def
    class Parser:::worker {
        +parse()
    }
    File --> Parser
    Parser --> Record
    cssClass "File,Record" input
    style Record fill:#eef,stroke:#446,stroke-width:2px,color:#112,stroke-dasharray:5 5
```

Host CSS can also define the style, e.g. `.worker > * > g { fill: #def; }`
with `class Parser:::worker`. Notes and namespaces take themes, not individual styles.

## Configuration

| Key under `config` | Default | Effect |
| --- | --- | --- |
| `class.hideEmptyMembersBox` | `false` | Set `true` to suppress empty member compartments |
| `class.hierarchicalNamespaces` | `true` | Nest each segment; `false` flattens explicitly declared namespaces into fully qualified boxes, skips implicit parents and moves their classes to the nearest declared namespace |
| `theme` or `class.theme` | `redux-color` (v12.0.0+) | Global or class-only palette |
| `look` or `class.look` | `neo` (v12.0.0+) | Global or class-only appearance |
| `layout` | ELK (v12.0.0+) | Global engine; use `dagre` for previous layout |

```mermaid
---
title: Compact model
config:
  theme: default
  look: classic
  layout: dagre
  class:
    hideEmptyMembersBox: true
    hierarchicalNamespaces: false
---
classDiagram
    namespace Sales.Orders {
        class Order
    }
```

Explicit options win. A host can use `mermaid.initialize({ layout: 'dagre', class: { theme: 'default', look: 'classic' } })`.
For fixed rows and columns see [grid layout](https://mermaid.js.org/syntax/grid-layout.html).

## Gotchas

- Generic arguments containing commas are unsupported. `Buffer~A~` and
  `Buffer~B~` cannot be distinct classes because both have ID `Buffer`.
- Attach `:::` on a class declaration, never on a relation statement.
- Use `cssClass` for style assignment; `class` declares a UML class.
- Omit trailing semicolons on `cssClass` lines; the renderer rejected one before `style`.
- The documented `classDef first,second font-size:12pt;` pattern failed at
  the hyphen in `font-size` in v12.4.1 testing. Prefer one definition and
  assign it to several IDs with `cssClass`.

## Complete example

```mermaid
classDiagram
    %% Billing keeps an immutable invoice snapshot
    note "Amounts use the invoice currency"
    namespace Billing {
        class Invoice {
            -String number
            +total() Money
        }
        class Charge {
            +Money amount
        }
        class TaxPolicy {
            <<interface>>
            +tax(Money base) Money
        }
        class LocalTax
    }
    Invoice "1" *-- "1..*" Charge : includes
    Invoice ..> TaxPolicy : calculates tax
    LocalTax ..|> TaxPolicy
    note for Invoice "One currency per invoice"
    classDef contract fill:#def,stroke:#457
    cssClass "TaxPolicy" contract
```
