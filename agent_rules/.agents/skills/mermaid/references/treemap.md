# Treemap diagram

**Keyword:** `treemap-beta` (alias `treemap`; the parser has matched both since the first release) · **Since:** v11.8.0 · **Docs:** https://mermaid.js.org/syntax/treemap.html

Compare parts of a hierarchy using nested rectangles sized by numeric value.

## When to use / When not to use

- Use for spending by department and project, or storage by folder and file.
- Prefer a pie chart for one level of proportions or a Sankey diagram for transfers.
- Avoid negative quantities, very deep nesting, and many tiny leaves whose labels need to stay readable.

## Minimal example

```mermaid
treemap-beta
"Storage"
    "Logs": 30
    "Backups": 70
```

## Syntax

Start with `treemap-beta`. Write one node per line; indentation, not an arrow or brace, establishes parentage.

| Form | Meaning |
| --- | --- |
| `"Department"` | Section with children on more deeply indented lines. |
| `"Payroll": 12500` | Leaf with a numeric weight. |
| `"Operations":::focus` | Assign a class to a section. |
| `"Hosting": 400:::focus` | Assign a class after a leaf's value. |

Use spaces or tabs consistently. Align siblings, indent to nest a subsection, and dedent to leave it. Multiple top-level sections are allowed.

### Shared styles

Define a class on an unindented line after the tree. Follow the name with comma-separated properties and end with a semicolon.

```text
classDef focus fill:#f96,color:blue,stroke:#333,stroke-width:2px;
```

| Property | Effect |
| --- | --- |
| `fill` | Rectangle background. |
| `color` | Text color. |
| `stroke` | Border color. |
| `stroke-width` | Border thickness. |

## Configuration

Set `config.theme` (for example, `forest`) for the overall theme. The page specifies no treemap-specific `themeVariables`. Nest the following options under `config.treemap`.

| Key | Default | Effect |
| --- | --- | --- |
| `useMaxWidth` | `true` | Scale to fill the available width. |
| `padding` | `10` | Gap between nodes. |
| `diagramPadding` | `8` | Space outside the entire tree. |
| `showValues` | `true` | Display numeric values. |
| `nodeWidth` | `100` | Node width. |
| `nodeHeight` | `40` | Node height. |
| `borderWidth` | `1` | Border thickness. |
| `valueFontSize` | `12` | Value text size. |
| `labelFontSize` | `14` | Label text size. |
| `valueFormat` | `','` | Number display pattern. |

### Value formatting

Quote the format in YAML. The page describes [D3 format specifiers](https://github.com/d3/d3-format#locale_format) plus special currency forms. Keep the input numeric, e.g. `0.35` for a 35% share.

| Pattern | Display |
| --- | --- |
| `,` | Group thousands. |
| `$` | Prefix with a dollar sign. |
| `.1f` | One decimal place. |
| `.1%` | Percentage with one decimal place. |
| `$0,0` | Dollars with grouped thousands. |
| `$.2f` | Dollars with two decimal places. |
| `$,.2f` | Dollars with grouped thousands and two decimal places. |

## Gotchas

- The syntax page uses only `treemap-beta`, but the parser detects any line starting with `treemap`, so both spellings work from v11.8.0 (verified in the published v11.9.0 and v12.4.1 bundles). Prefer `treemap-beta` for the widest compatibility.
- Do not give a section a colon and total. The colon introduces a leaf. Keep all labels double-quoted.
- The page's percentage example uses `$.1%`, unlike its pattern list. Use the listed `.1%` for a plain percentage.

## Complete example

```mermaid
---
config:
  theme: forest
  treemap:
    diagramPadding: 16
    showValues: true
    valueFormat: '$0,0'
---
treemap-beta
"Engineering"
    "Infrastructure":::review
        "Hosting": 32000
        "Storage": 18000
    "Tools": 14000
"Support"
    "Training": 12000:::review
    "Licenses": 24000

classDef review fill:#ffdf99,color:#222,stroke:#854000,stroke-width:2px;
```
