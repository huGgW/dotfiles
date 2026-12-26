# Entity relationship diagram

**Keyword:** `erDiagram` · **Docs:** https://mermaid.js.org/syntax/entityRelationshipDiagram.html

Describe entities, their attributes and how many instances can participate in each relationship.

## When to use / When not to use

- Use for a logical domain model or a physical relational schema.
- Omit foreign key attributes if relationships already express the association and storage is undecided.
- For methods and inheritance, use a class diagram instead.

## Minimal example

```mermaid
erDiagram
    LIBRARY ||--o{ SHELF : contains
```

Each library contains zero or more shelves. Each shelf belongs to exactly one library.

## Syntax

### Entities and labels

Declare a standalone name or write the entire relationship:

```text
FIRST leftMarker connector rightMarker SECOND : label
```

Join symbolic markers and connector without spaces. Write **one** label from FIRST's perspective; quote phrases. There is no reverse label. Prefer singular nouns; uppercase is optional.

Names, relationship text and attributes support Unicode. Quote names containing spaces. Use Markdown inside quotes for emphasis. `id[Alias]` or `id["Display name"]` changes the displayed name, not the reference. Aliases follow entity naming rules.

```mermaid
erDiagram
    "Regional **library**"
    b["Book _edition_"] {
        string title
    }
    a[Author] {
        string name
    }
    a }|..|{ b : "contributes to"
    "서울 도서관"
```

### Crow's-foot cardinality

The marker next to an entity counts **that entity per one at the other end**. The outer character gives the maximum; the inner character gives the minimum. Word and numeric aliases work on either side.

| Count | Left | Right | Aliases |
|---|---|---|---|
| Zero or one | `\|o` | `o\|` | `one or zero`, `zero or one` |
| Exactly one | `\|\|` | `\|\|` | `only one`, `1` |
| Zero or more | `}o` | `o{` | `zero or more`, `zero or many`, `many(0)`, `0+` |
| One or more | `}\|` | `\|{` | `one or more`, `one or many`, `many(1)`, `1+` |

### Identification

| Connector | Alias | Meaning |
|---|---|---|
| `--` | `to` | Solid, identifying: the child depends on its parent for identity. |
| `..` | `optionally to` | Dashed, non-identifying: identities are independent. |

```mermaid
erDiagram
    LIBRARY only one to zero or more SHELF : contains
    MEMBER many(0) optionally to 0+ BOOK : recommends
```

### Attributes

Place one `type name` pair per line inside `{ ... }` after the entity. Append keys, then a quoted comment, if needed.

| Part | Rules |
|---|---|
| Type | Start with a letter; letters, digits, hyphens, underscores, parentheses and square brackets are allowed. No predefined type list. |
| Nullable type | Append `?` to the type, e.g. `date?` (v11.16.0+). |
| Name | Same basic form as a type; a leading `*` marks a primary key. |
| Keys | `PK` primary, `FK` foreign, `UK` unique. Separate multiple keys with commas. No Markdown or Unicode in keys. |
| Comment | Last on the line, in double quotes. No embedded double quotes. |

```mermaid
erDiagram
    BOOK {
        int *bookId
        string(13) isbn UK "No separators"
        string[] subjects
        date? published
    }
```

### Direction and grouping

Set `direction TB` (top to bottom), `BT` (bottom to top), `LR` (left to right) or `RL` (right to left) after the header or inside a subgraph.

**Subgraphs (v11.17.0+)** contain entities, relationships or nested subgraphs. Close each with `end`. A single word or quoted phrase is both ID and title; `subgraph id [Display title]` separates them. Relationships can connect groups to groups or entities in either direction.

```mermaid
erDiagram
    direction LR
    subgraph stock [Library stock]
        direction TB
        subgraph Catalog
            BOOK
        end
        BOOK ||--o{ COPY : has
    end
    subgraph "Loan desk"
        LOAN
    end
    stock ||..|| "Loan desk" : supplies
```

### Styles and classes

Separate CSS declarations with commas. Use spaces between dash lengths.

```text
style A,B fill:#eef,stroke:#456,color:#123,stroke-width:2px,stroke-dasharray:5 5
classDef default fill:#fff
classDef primary,secondary font-size:12pt
class A,B primary,secondary
A:::primary,secondary
```

Use a single ID or a comma list with `style` and `class`. `classDef` can define several classes together. Attach `:::className` directly to a standalone entity, before its attribute block, or at either end of a relationship. Explicit styles and classes override `default`.

## Configuration

Defaults below apply from v12.0.0. For the previous appearance:

```yaml
---
title: Library inventory
config:
  theme: default
  look: classic
  layout: dagre
---
```

| Key under `config` | Default | Effect |
|---|---|---|
| `theme` / `er.theme` | `redux-color` | Global or ER-specific palette. |
| `look` / `er.look` | `neo` | Global or ER-specific rendering style. |
| `layout` | `elk` | Top-level only. Use `dagre` for classic placement or grid layout for deterministic rows and columns. |

The same config keys can be passed to `mermaid.initialize()` for page-wide settings.

## Gotchas

- Once a relationship starts, both endpoints, the colon and label are required.
- `optionally to` changes identification, not the minimum count. Set zero with the endpoint marker.
- Refer to groups by ID, not display title. Repeat quotes around an ID containing spaces.
- On older hosts, flatten groups and move nullable information into attribute comments.

## Complete example

```mermaid
---
title: Library circulation
---
erDiagram
    direction LR
    BOOK {
        int id PK
        string isbn UK
    }
    COPY["Physical copy"] {
        int bookId PK, FK
        int serial PK "Unique within a book"
    }
    MEMBER {
        int id PK
        string email UK
    }
    LOAN {
        int id PK
        int memberId FK
        int bookId FK
        int serial FK
        date? returned
    }
    BOOK ||--o{ COPY : has
    MEMBER ||..o{ LOAN : takes
    COPY ||..o{ LOAN : "appears in"
    classDef default fill:#fff
    classDef stock stroke:#267,stroke-width:2px
    class BOOK,COPY stock
    style LOAN fill:#ffe
```
