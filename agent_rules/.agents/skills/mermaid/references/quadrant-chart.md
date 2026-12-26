# Quadrant chart

**Keyword:** `quadrantChart` · **Docs:** https://mermaid.js.org/syntax/quadrantChart.html

Place labeled points on two normalized scales or draw a four-part decision matrix without points.

## When to use / When not to use

- Use when crossing two criteria produces four useful groups, such as effort versus impact.
- Prefer an XY chart for a numeric trend over time rather than a position in a matrix.

## Minimal example

```mermaid
quadrantChart
    Search: [0.25, 0.8]
```

## Syntax

### Title, axes, and regions

Place each declaration on its own line after `quadrantChart`. Multiword text may be unquoted; the docs also show quoted axis text such as `"Important ❤"`.

| Statement | Effect |
| --- | --- |
| `title Project choices` | Title above the chart. |
| `x-axis Easy --> Hard` | Left then right endpoint. `x-axis Easy` supplies only the left. |
| `y-axis Small --> Large` | Bottom then top endpoint. `y-axis Small` supplies only the bottom. |
| `quadrant-1 Plan` | Upper right. |
| `quadrant-2 Start now` | Upper left. |
| `quadrant-3 Batch` | Lower left. |
| `quadrant-4 Avoid` | Lower right. |

Without points, axis labels and quadrant text are centered in their respective regions. With points, quadrant headings move to the top, x labels start at the left of each half below the chart, and y labels start at the bottom of each half.

### Points and styling

Write `Label: [x, y]` with **both coordinates between 0 and 1 inclusive**. Higher x moves right; higher y moves up. The point is a circle with its label below.

```text
Export: [0.2, 0.7] radius: 8, color: #115599
Search:::priority: [0.3, 0.9]
Alerts:::priority: [0.6, 0.7] color: #006644
classDef priority color: #663399, radius: 9, stroke-color: #222222, stroke-width: 2px
```

Append direct properties after `]`, separated by commas. For reuse, insert `:::className` **before** the coordinate colon and define `classDef className` with the same property list. Direct properties override class properties, which override theme styling.

| Property | Effect |
| --- | --- |
| `color` | Circle fill, not the text color. |
| `radius` | Numeric circle radius. |
| `stroke-width` | Outline thickness, e.g. `2px`. |
| `stroke-color` | Outline color; also specify `stroke-width`. |

## Configuration

Nest layout keys under `config.quadrantChart`.

| Key | Default | Effect |
| --- | --- | --- |
| `chartWidth`, `chartHeight` | `500` each | Chart dimensions. |
| `titlePadding` | `10` | Vertical title spacing. |
| `titleFontSize` | `20` | Title text size. |
| `quadrantPadding` | `5` | Space around the four regions. |
| `quadrantTextTopPadding` | `5` | Inset for top-aligned headings. |
| `quadrantLabelFontSize` | `16` | Region heading size. |
| `quadrantInternalBorderStrokeWidth` | `1` | Divider thickness. |
| `quadrantExternalBorderStrokeWidth` | `2` | Frame thickness. |
| `xAxisLabelPadding` | `5` | Vertical spacing around x labels. |
| `xAxisLabelFontSize` | `16` | X label size. |
| `xAxisPosition` | `top` | `top` or `bottom`; points force `bottom`. |
| `yAxisLabelPadding` | `5` | Horizontal spacing around y labels. |
| `yAxisLabelFontSize` | `16` | Y label size. |
| `yAxisPosition` | `left` | `left` or `right`. |
| `pointTextPadding` | `5` | Gap between circle and label. |
| `pointLabelFontSize` | `12` | Point label size. |
| `pointRadius` | `5` | Default circle radius. |

### Theme variables

Set these directly under `config.themeVariables`. The page gives no default colors.

| Key | Default | Effect |
| --- | --- | --- |
| `quadrant1Fill`, `quadrant1TextFill` | — | Upper-right background and text. |
| `quadrant2Fill`, `quadrant2TextFill` | — | Upper-left background and text. |
| `quadrant3Fill`, `quadrant3TextFill` | — | Lower-left background and text. |
| `quadrant4Fill`, `quadrant4TextFill` | — | Lower-right background and text. |
| `quadrantPointFill`, `quadrantPointTextFill` | — | Point and point label. |
| `quadrantXAxisTextFill`, `quadrantYAxisTextFill` | — | X and y labels. |
| `quadrantInternalBorderStrokeFill` | — | Dividers. |
| `quadrantExternalBorderStrokeFill` | — | Outer frame. |
| `quadrantTitleFill` | — | Chart title. |

## Gotchas

- Axis text describes endpoints; it does not change the numeric domain. Convert 75% to `0.75`.
- The first y label is at the bottom, not the top. Quadrant numbering starts at the upper right and runs counterclockwise.
- Adding even one point changes label placement. Leave space for the point text below each circle.

## Complete example

```mermaid
---
config:
  quadrantChart:
    chartWidth: 620
    chartHeight: 480
    pointRadius: 6
  themeVariables:
    quadrant2Fill: "#dcfce7"
    quadrant2TextFill: "#14532d"
---
quadrantChart
    title Roadmap priorities
    x-axis Low effort --> High effort
    y-axis Low impact --> High impact
    quadrant-1 Plan
    quadrant-2 Start now
    quadrant-3 Batch
    quadrant-4 Defer
    Saved filters:::pilot: [0.2, 0.75]
    Offline mode:::pilot: [0.73, 0.68] radius: 10
    Icon refresh: [0.28, 0.22]
    Custom themes: [0.8, 0.32] color: #64748b
    classDef pilot color: #0284c7, radius: 8, stroke-width: 2px, stroke-color: #075985
```
