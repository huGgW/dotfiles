# Sequence diagrams

**Keyword:** `sequenceDiagram` · **Docs:** <https://mermaid.js.org/syntax/sequenceDiagram.html>

Show who sends each message, in what order, and under which conditions.

## Contents

- [When to use / When not to use](#when-to-use--when-not-to-use) · [Minimal example](#minimal-example)
- [Syntax](#syntax): [Participants](#participants-symbols-and-aliases) · [Boxes](#boxes) · [Lifecycle](#creation-and-destruction-v1030)
- [Arrows](#messages-and-arrows) · [Activations](#activations) · [Notes](#notes-line-breaks-and-comments) · [Fragments](#fragments-and-highlighting)
- [Numbering](#numbering) · [Menus](#actor-menus) · [Styling](#styling)
- [Configuration](#configuration) · [Gotchas](#gotchas) · [Complete example](#complete-example)

## When to use / When not to use

- Use for request/response protocols, asynchronous events and concurrent interactions.
- Use `stateDiagram-v2` for the lifecycle of one entity, or `zenuml` for call-stack notation on compatible hosts.

## Minimal example

```mermaid
sequenceDiagram
    Client->>API: Fetch profile
    API-->>Client: Profile
```

## Syntax

### Participants, symbols and aliases

Participants appear from left to right in first-use order. Declare them first
to override message order. `participant ID` draws a rectangle; `actor ID`
draws a person. Reference the ID, not its label, in subsequent statements.

| Form | Use |
| --- | --- |
| `actor C as Customer` | External alias |
| `participant UI@{ "type": "boundary" }` | Symbol from a JSON object attached to the ID |
| `participant UI@{ "type": "boundary" } as Web app` | Symbol plus external alias |
| `actor DB@{ "type": "database", "alias": "User store" }` | Inline alias; both keywords accept the object |

External `as` overrides `"alias"` if both occur. The documented `"type"` values:

| Value | Represents |
| --- | --- |
| `boundary` | Interface to another system or user |
| `control` | Coordinator |
| `entity` | Domain object |
| `database` | Database |
| `collections` | Collection |
| `queue` | Message queue |

### Boxes

Wrap declarations in `box` … `end` to group lifelines vertically. Both color
and description are optional; color comes first. Use a named color, `rgb(...)`,
`rgba(...)`, `hsl(...)` or `hsla(...)`. The default is transparent. Write
`box transparent Aqua` to use a color name as the label.

```mermaid
sequenceDiagram
    actor C as Customer
    box rgb(220,235,250) Checkout
        participant UI@{ "type": "boundary" } as Web<br/>app
        participant S@{ "type": "control", "alias": "Orders" }
    end
    participant DB@{ "type": "database" }
    C->>UI: Submit
    UI->>S: Create order
    S->>DB: Insert
```

### Creation and destruction (v10.3.0+)

Place the directive immediately before the relevant message. Create only
its **recipient**, with `create participant ID` or `create actor ID` and
optional `as Label`. `destroy ID` may target the sender or receiver.

```mermaid
sequenceDiagram
    participant Pool
    create participant W as Worker
    Pool->>W: Start
    create actor R as Reviewer
    W->>R: Request review
    destroy R
    R-->>W: Approved
    destroy W
    Pool-xW: Retire
```

### Messages and arrows

Write `Sender->>Receiver: Message`. Repeat the ID for a self-message.
The second dash changes a solid line to a dotted line.

| End shape | Solid | Dotted |
| --- | --- | --- |
| No head | `->` | `-->` |
| Arrowhead | `->>` | `-->>` |
| Both ends (v11.0.0+) | `<<->>` | `<<-->>` |
| Cross | `-x` | `--x` |
| Open arrow (async) | `-)` | `--)` |

Half-arrows **v11.12.3+** (backslashes are literal):

| Half-head | Solid | Dotted |
| --- | --- | --- |
| Top | `-\|\` | `--\|\` |
| Bottom | `-\|/` | `--\|/` |
| Reverse top | `/\|-` | `/\|--` |
| Reverse bottom (as documented) | `\\-` | `\\--` |
| Top stick | `-\\` | `--\\` |
| Bottom stick | `-//` | `--//` |
| Reverse top stick | `//-` | `//--` |
| Reverse bottom stick | `\\-` | `\\--` |

The source lists identical reverse-bottom tokens for both shapes. Do not
rely on those rows to distinguish the two.

For **central lifeline connections (v11.12.3+)**, place `()` between the
arrow and the endpoint at either or both sides:

```mermaid
sequenceDiagram
    A->>()B: Central destination
    A()->>B: Central source
    B()->>()A: Both
```

### Activations

Use `activate ID` and `deactivate ID` on their own lines. Alternatively
append `+` to the arrow to activate its **receiver** or `-` to deactivate
its **sender**. Activations on one lifeline stack; close each one.

```mermaid
sequenceDiagram
    App->>Service: Process
    activate Service
    Service->>+Service: Validate
    Service-->>-Service: Valid
    Service-->>App: Accepted
    deactivate Service
```

### Notes, line breaks and comments

Use `Note right of A: text`, `Note left of A: text`, `Note over A: text`
or span two endpoints with `Note over A,B: text`. Use `<br/>` in messages
and notes; participant names need an alias for a line break. Put `%%` on
its own comment line; everything after it through the newline is ignored.

```mermaid
sequenceDiagram
    participant A as Mobile<br/>client
    %% The client generates the ID
    A->>B: Create order<br/>Request #35;42
    Note over A,B: Keep the same ID<br/>when retrying
    Note left of B: Reject duplicates
```

### Fragments and highlighting

Each opener, branch separator and closing `end` belongs on its own line.
Write messages inside each branch. Close inner blocks before outer blocks.

| Opener | Branches | Meaning |
| --- | --- | --- |
| `loop Every minute` | None | Repeat the body |
| `alt Cache hit` | `else Cache miss` | Choose a path |
| `opt Debug enabled` | None | Conditional with no alternative |
| `par Read profile` | `and Read settings` for each additional path | Concurrent work; can nest |
| `critical Reserve seat` | Zero or more `option Timeout` clauses | Required work with conditional handling; can nest |
| `break Invalid request` | None | Stop the interaction under a condition |
| `rect rgb(220,240,255)` | None | Highlight a time interval; also `rgba(0,0,255,.1)`; can nest |

```mermaid
sequenceDiagram
    loop While jobs remain
        Worker->>Queue: Claim next
        break Lease expired
            Worker->>Worker: Stop processing
        end
        rect rgba(0,100,200,.1)
            critical Save result
                Worker->>DB: Commit
            option Timeout
                Worker->>Queue: Release job
            option Invalid record
                Worker->>Queue: Reject job
            end
        end
    end
```

### Numbering

Add `autonumber` before the messages to number arrows. **v11.15.0+** accepts
`autonumber start increment`; each number supports up to two decimal places.
For site-wide numbering use `mermaid.initialize({ sequence: { showSequenceNumbers: true } })`.

```mermaid
sequenceDiagram
    autonumber 1.25 0.25
    Client->>Server: Connect
    Server-->>Client: Ready
```

### Actor menus

Repeat `link ID: Label @ URL` for individual menu items, or supply a JSON
object of label-to-URL pairs with `links ID:`. These are host interactions.

```text
sequenceDiagram
    participant API
    participant DB
    link API: Status @ https://example.org/status
    link API: Docs @ https://example.org/docs
    links DB: {"Metrics": "https://example.org/db", "Wiki": "https://example.org/wiki"}
    API->>DB: Read
```

### Styling

Use the host stylesheet, not a flowchart `classDef`. For example:

```css
.actor { fill: #eef; stroke: #557; }
text.actor { fill: black; stroke: none; }
.messageLine0 { stroke-width: 1.5; }
```

| Selector | Target |
| --- | --- |
| `.actor`, `.actor-top`, `.actor-bottom` | Participant box, top and bottom symbols |
| `text.actor`, `text.actor-box`, `text.actor-man` | All actor labels, box labels, person labels |
| `.actor-line` | Lifeline |
| `.messageLine0`, `.messageLine1`, `#arrowhead` | Solid messages, dotted messages, arrow marker |
| `.messageText` | Message labels |
| `.labelBox`, `.labelText` | Loop tab and its label |
| `.loopText`, `.loopLine` | Loop content text and frame |
| `.note`, `.noteText` | Note box and text |

## Configuration

```mermaid
---
config:
  theme: default
  look: classic
  sequence:
    mirrorActors: true
    messageMargin: 35
    showSequenceNumbers: true
---
sequenceDiagram
    Reader->>Library: Borrow
    Library-->>Reader: Due date
```

Use `config.sequence` for the following keys. `theme` and `look` can also
be global as above. The syntax page additionally shows `mermaid.sequenceConfig`
as an object or JSON string, and a CLI JSON configuration file.

| Key | Documented default | Effect |
| --- | --- | --- |
| `theme` | `redux-color` (v12.0.0+) | Palette; `default` restores the previous theme |
| `look` | `neo` (v12.0.0+) | Appearance; `classic` restores the previous look |
| `showSequenceNumbers` | Not stated | Number message arrows |
| `mirrorActors` | `false` | Repeat participants below the diagram |
| `bottomMarginAdj` | `1` | Adjust lower edge to avoid clipping thick borders |
| `diagramMarginX` | Not stated | Horizontal margin (example: `50`) |
| `diagramMarginY` | Not stated | Vertical margin (example: `10`) |
| `boxTextMargin` | Not stated | Box text spacing (example: `5`) |
| `noteMargin` | Not stated | Note spacing (example: `10`) |
| `messageMargin` | Not stated | Message spacing (example: `35`) |
| `actorFontSize` | `14` | Actor label size |
| `actorFontFamily` | `"Open Sans", sans-serif` | Actor typeface |
| `actorFontWeight` | Unclear | Actor text weight |
| `noteFontSize` | `14` | Note size |
| `noteFontFamily` | `"trebuchet ms", verdana, arial` | Note typeface |
| `noteFontWeight` | Unclear | Note text weight |
| `noteAlign` | `center` | Note text alignment |
| `messageFontSize` | `16` | Message size |
| `messageFontFamily` | `"trebuchet ms", verdana, arial` | Message typeface |
| `messageFontWeight` | Unclear | Message text weight |

The source repeats family strings in the weight rows; do not use them as weights.

## Gotchas

- Bare `end` can close a block unintentionally. In labels use `(end)`,
  `"end"`, `{end}` or `[end]` instead.
- A semicolon separates statements like a newline. Encode a literal one as
  `#59;`. Use decimal `#35;` for `#`, `#9829;` for a heart or named `#infin;`.
- Hex colors are unsupported in `box`: `#` can start a comment. Use RGB instead.
- Check host versions before relying on half-arrows, central connections or custom numbering.

## Complete example

```mermaid
sequenceDiagram
    autonumber
    actor Buyer
    participant API as Checkout
    participant Stock
    participant Pay
    participant Events@{ "type": "queue" }
    Buyer->>+API: Submit cart
    par Inventory
        API->>Stock: Check quantities
        Stock-->>API: Availability
    and Payment
        API->>Pay: Validate token
        Pay-->>API: Token status
    end
    alt Available and valid
        API->>Stock: Reserve items
        API-)Events: Order accepted
        opt Receipt requested
            API-)Events: Email receipt
        end
    else Cannot fulfill
        Note over Buyer,API: No reservation made
    end
    API-->>-Buyer: Order status
```
