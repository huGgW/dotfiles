# Ishikawa

**Keyword:** `ishikawa` (alias: `ishikawa-beta`; both accepted since the first release) · **Since:** v11.13.0 (docs say v11.12.3) · **Docs:** https://mermaid.js.org/syntax/ishikawa.html

Arrange possible causes of one problem as branches along a fishbone spine.

## When to use / When not to use

- Group hypotheses by category and break broad causes down into specific ones.
- Use a timeline for the sequence of an incident, or a mindmap for a hierarchy without a single effect.

## Minimal example

```mermaid
ishikawa
    Late delivery
    Dispatch
        Missed pickup
    Transit
        Road closure
```

## Syntax

Write one label per line after `ishikawa`. Position and relative indentation
give each line its role.

| Position | Role |
| --- | --- |
| First content line | The effect or problem at the head of the fish. |
| Subsequent lines aligned with the problem | Main causes or categories branching from the spine. |
| More deeply indented lines | Causes within the preceding category. |
| Another indentation level | More specific causes under a nested category. |

For example, these lines inside a diagram put two causes under `Packaging`
and a third under `Labeling`:

```text
    Warehouse
        Packaging
            Wrong box size
            Missing padding
        Labeling
            Printer offline
```

## Gotchas

- The docs page only shows `ishikawa-beta`, but the published parser has
  accepted both `ishikawa` and `ishikawa-beta` since the diagram first shipped
  (changelog: v11.13.0, #7387; the page header says v11.12.3). Hosts older
  than v11.13.0 cannot render either keyword.
- The problem itself is the first label, not a `title` statement.
- Align sibling causes. Dedent to the main category level to start a new bone.

## Complete example

```mermaid
ishikawa
    Slow checkout
    Client
        Large product images
        Repeated address validation
    Backend
        Database
            Missing order index
            Lock contention
        Pricing
            Repeated discount lookups
    External services
        Payment provider timeout
        Slow shipping quotes
```
