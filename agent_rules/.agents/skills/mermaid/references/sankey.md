# Sankey diagram

**Keyword:** `sankey` (v11.10.0+; use `sankey-beta` on older versions, still accepted as an alias) · **Since:** v10.3.0 · **Docs:** https://mermaid.js.org/syntax/sankey.html

Represent quantities moving between nodes with links whose widths encode the amounts.

## When to use / When not to use

- Use to trace a resource as sources merge or split across destinations.
- Prefer a flowchart for decisions without quantities or a treemap for nested totals without transfers.

## Minimal example

```mermaid
sankey
Solar,Grid,45
Wind,Grid,55
```

## Syntax

Put `sankey` on its own line, followed by CSV records. A record creates one directed link. Reuse the same node name to connect stages.

| Column | Content | Example |
| --- | --- | --- |
| 1 | Source node | `Power grid` |
| 2 | Target node | `Rail` |
| 3 | Numeric flow amount | `104.453` |

### CSV rules

Use [RFC 4180](https://www.ietf.org/rfc/rfc4180.txt) quoting. Mermaid requires exactly three columns but allows completely empty lines between records.

| Need | Write |
| --- | --- |
| Column reminder, not a data row | `%% source,target,value` |
| Spaces or apostrophes | `Farm waste,City's grid,20` |
| Comma in a field | `Grid,"Heating, homes",12` |
| Literal double quote | `Grid,"District ""East""",8` |

Quote the **whole field**, not the entire record. Double each embedded `"` inside the quoted field. Separate groups with a blank line, not `,,`.

## Configuration

Use `config.sankey` in YAML or the `sankey` object passed to `mermaid.initialize`. No separate Sankey theme variables are listed. A dash means the page gives no default.

| Key | Default | Effect |
| --- | --- | --- |
| `width` | — | Diagram width; the docs illustrate `800`. |
| `height` | — | Diagram height; the docs illustrate `400`. |
| `showValues` | — | Toggle node values. |
| `linkColor` | — | `source` or `target` uses that endpoint's color; `gradient` blends both; a hex string sets one fixed color. |
| `nodeAlignment` | — | Choose `justify`, `center`, `left`, or `right`. |

### Additional options (v11.15.0+)

| Key | Default | Effect |
| --- | --- | --- |
| `labelStyle` | `legacy` | `legacy` places plain text by x-coordinate; `outlined` adds a background stroke and places text by layer relative to the center. |
| `nodeWidth` | `10` | Rectangle width in pixels. |
| `nodePadding` | `12` | Vertical gap between nodes in pixels. |
| `nodeColors` | Default palette | Map node names to CSS colors: hex, `rgb()`, `hsl()`, or named colors. Unlisted nodes retain palette colors. |

## Gotchas

- The `-beta` suffix was dropped in v11.10.0 (changelog #6653). Hosts on v10.3.0–v11.9.x accept only `sankey-beta`; v11.10.0+ accept both, so `sankey-beta` is the safe choice when the host version is unknown.
- Node names must be ASCII. Korean, accented Latin (`café`), and other
  non-ASCII text fail to parse even inside double quotes (verified on
  v12.4.1). Use ASCII names such as `Search` or `Signup`, and give the
  translations in a table or sentence next to the diagram.
- Do not paste a bare header. Use `%%` for the comment and keep units out of the numeric field.
- Avoid thousands separators in values: `1,000` introduces an extra column. Quote YAML hex colors so `#` does not start a comment.

## Complete example

```mermaid
---
config:
  sankey:
    width: 800
    height: 400
    showValues: true
    nodeAlignment: left
    linkColor: gradient
    labelStyle: outlined
    nodeWidth: 16
    nodePadding: 20
    nodeColors:
      Grid: "#306090"
      Solar: orange
---
sankey

%% source,target,value
Solar,Grid,72.5
Wind,Grid,27.5

Grid,"Heating, homes",48
Grid,"Depot ""North""",32
Grid,Rail,20
```
