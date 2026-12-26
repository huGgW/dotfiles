# Pie chart

**Keyword:** `pie` · **Docs:** https://mermaid.js.org/syntax/pie.html

Show each category's share of a single total as a slice of a circle or ring.

## When to use / When not to use

- Use for a few mutually exclusive categories measured in the same unit.
- Prefer a treemap for nested categories or an XY bar chart for close comparisons.

## Minimal example

```mermaid
pie
    "Renewed" : 84
    "Expired" : 16
```

## Syntax

Start with `pie`, optionally followed by `showData`, then an optional title and one row per slice.

| Form | Meaning |
| --- | --- |
| `pie showData` | Append actual values to the legend labels. |
| `pie title Account status` | Put the title on the opening line. |
| `title Account status` | Alternatively put the title on its own line before the slices. |
| `"Trial accounts" : 12.75` | Double-quoted label, colon, positive number with at most two decimal places. |

Supply amounts, not strings containing a percent sign. The documented order is clockwise in declaration order.

## Configuration

Use `config.pie` in YAML frontmatter. The last three options require v11.16.0+.

| Key | Default | Effect |
| --- | --- | --- |
| `textPosition` | `0.75` | Label distance from center (`0`) to rim (`1`). |
| `donutHole` | `0` | Hole ratio from `0` (solid pie) to `0.9`. |
| `legendPosition` | `right` | `top`, `bottom`, `left`, `right`, or `center`. |
| `highlightSlice` | Not specified | Match a slice label or use `hover` for interactive highlighting. |

The example in the docs also sets a theme variable directly under `config.themeVariables`:

| Key | Default | Effect |
| --- | --- | --- |
| `pieOuterStrokeWidth` | Not specified | Outer outline width, e.g. `"5px"`. |

## Gotchas

- Omit zero amounts. The documented domain is strictly positive; negative numbers cause errors.
- Quote even one-word labels. Keep `showData` before `title`, not among the rows.
- For a static export, highlight by exact label rather than relying on hover.

## Complete example

```mermaid
---
config:
  pie:
    textPosition: 0.7
    donutHole: 0.35
    legendPosition: bottom
    highlightSlice: Storage
  themeVariables:
    pieOuterStrokeWidth: "2px"
---
pie showData
    title Monthly infrastructure spend in USD
    "Compute" : 920.50
    "Storage" : 375.25
    "Network traffic" : 142
```
