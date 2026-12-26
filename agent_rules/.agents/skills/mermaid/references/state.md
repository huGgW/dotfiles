# State diagrams

**Keyword:** `stateDiagram-v2` (legacy renderer: `stateDiagram`) · **Docs:** <https://mermaid.js.org/syntax/stateDiagram.html>

Model the states a system can occupy and the events that change them.

## When to use / When not to use

- Use for finite lifecycles, guarded transitions or concurrent modes of one system.
- Use `sequenceDiagram` for messages between participants, or a flowchart for procedural steps rather than states.

## Minimal example

```mermaid
stateDiagram-v2
    [*] --> Draft
    Draft --> Published: approve
    Published --> [*]
```

## Syntax

### IDs, descriptions and transitions

| Form | Effect |
| --- | --- |
| `Idle` | Declare a state using its ID alone |
| `state "Waiting for input" as Idle` | Give a short ID to a multiword description |
| `Idle : Waiting for input` | Supply a description separately, even after first use |
| `Idle --> Busy` | Transition; creates any undeclared endpoints |
| `Busy --> Idle : completed` | Label the transition after a colon |
| `[*] --> Idle` | Initial transition |
| `Busy --> [*]` | Final transition |

Use the ID, not the multiword label, in later transitions, notes and styles.
The direction of the arrow determines the meaning of `[*]`.

### Composite states

Write `state ID { ... }` with its own states and transitions. Nest further
blocks as needed. Set a composite's description separately. Connect sibling
composites by their IDs, not by drawing edges between their internal states.

```mermaid
stateDiagram-v2
    [*] --> Import
    Import: Import records
    state Import {
        [*] --> Parse
        state Parse {
            [*] --> Decode
            Decode --> [*]
        }
        Parse --> Validate
        Validate --> [*]
    }
    Import --> Export
    state Export {
        [*] --> Write
        Write --> [*]
    }
    Export --> [*]
```

### Decisions and synchronization

| Declaration | Connections |
| --- | --- |
| `state route <<choice>>` | Enter a decision; label each alternative outgoing edge with its condition |
| `state split <<fork>>` | Enter once and start multiple parallel paths |
| `state sync <<join>>` | Bring parallel paths together before continuing |

```mermaid
stateDiagram-v2
    state split <<fork>>
    state sync <<join>>
    [*] --> split
    split --> Build
    split --> Test
    Build --> sync
    Test --> sync
    sync --> Publish
    Publish --> [*]
```

### Concurrent regions and direction

For independent state machines active at the same time, put `--` on its own
line between regions inside a composite. Give each region its own entry.
Use `direction LR` for left-to-right or `direction TB` for top-to-bottom.
A nested block can declare direction locally.

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Online
    state Online {
        direction TB
        [*] --> Muted
        Muted --> Live: unmute
        Live --> Muted: mute
        --
        [*] --> Hidden
        Hidden --> Visible: camera on
        Visible --> Hidden: camera off
    }
    Online --> [*]: disconnect
```

### Notes, comments and accessibility

Use `note left of ID : text` or `note right of ID : text`. For multiple lines,
omit the colon and finish with `end note`. `%%` comments run to the newline
and can stand alone or follow a statement. Supply an accessible title and
description with `accTitle:` and `accDescr:`; frontmatter `title` names the diagram.

```mermaid
stateDiagram-v2
    accTitle: Review queue
    accDescr: New submissions wait until a reviewer takes ownership.
    %% Assignment is manual
    [*] --> Queued
    Queued --> Assigned %% reviewer accepts
    note left of Queued : No owner yet
    note right of Assigned
        Notify the submitter
        and record the owner.
    end note
```

### Named styles

`classDef name property:value,property:value` defines CSS properties; a trailing
semicolon is optional. Apply with `class ID name`, `class A,B name` or attach
`:::name` to an endpoint in a transition. Repeat assignments to combine styles.

```mermaid
stateDiagram-v2
    classDef waiting font-style:italic;
    classDef urgent fill:#fee,color:#500,font-weight:bold,stroke-width:2px,stroke:#900
    [*] --> Queued
    Queued --> Overdue:::urgent
    Overdue --> Escalated
    class Queued,Overdue waiting
    class Escalated urgent
```

## Configuration

| Key under `config` | Default (v12.0.0+) | Effect |
| --- | --- | --- |
| `theme` or `state.theme` | `redux-color` | Global or state-only palette |
| `look` or `state.look` | `neo` | Global or state-only appearance |
| `layout` | ELK | Global layout engine; `dagre` restores the older layout |

```mermaid
---
title: Publication
config:
  theme: default
  look: classic
  layout: dagre
---
stateDiagram-v2
    Draft --> Published
```

Explicit settings override defaults. For host-wide initialization use
`mermaid.initialize({ layout: 'dagre', state: { theme: 'default', look: 'classic' } })`.
For fixed rows and columns see [grid layout](https://mermaid.js.org/syntax/grid-layout.html).

## Gotchas

- A transition between internal states of different composites is unsupported.
- The style section mentions start/end shorthand but explicitly excludes
  `[*]`, composite states and their contents from `classDef` support. Style
  the adjacent ordinary state instead, as in `[*] --> Ready:::waiting`.
- Keep `--` separate from `-->`: the former divides regions, not transitions.

## Complete example

```mermaid
stateDiagram-v2
    direction LR
    accTitle: Article review
    accDescr: A submitted article returns for edits or is published after review.
    classDef success fill:#def7e5,stroke:#165
    state "Author edits" as Draft
    state decision <<choice>>
    [*] --> Draft
    Draft --> Review: submit
    state Review {
        [*] --> Screening
        Screening --> Editing
        Editing --> [*]
    }
    Review --> decision: report ready
    decision --> Draft: changes requested
    decision --> Published:::success: approved
    note right of Published : Notify subscribers
    Published --> [*]
```
