# XY chart

**Keyword:** `xychart` (v11.10.0+; use `xychart-beta` on v10.6.0–v11.9.x, still accepted as an alias) · **Since:** v10.6.0 · **Docs:** https://mermaid.js.org/syntax/xyChart.html

Plot bars, lines, or both against a categorical or numeric x-axis and a numeric y-axis.

## When to use / When not to use

- Use bars to compare categories and lines to show a trend across ordered observations.
- Combine series that share an x order and a y scale, such as actual and planned sales.
- Use a quadrant chart for independent labeled positions in a two-criterion matrix.

## Minimal example

```mermaid
xychart
    line [+1.3, .6, 2.4, -.34]
```

## Syntax

Only the keyword and a data series are required. The default orientation is vertical. Write `xychart horizontal` to rotate the presentation. A `title` stays above the chart in either orientation.

### Text and axes

Single words may be bare. Double-quote text containing spaces, including individual category names. Both axes are optional; Mermaid attempts to infer missing ranges.

| Statement | Effect |
| --- | --- |
| `title "Service latency"` | Set the chart title. |
| `x-axis [Mon, Tue, Wed]` | Categorical x-axis without a title. |
| `x-axis Region [West, "North East", South]` | Named categorical x-axis. |
| `x-axis "Elapsed minutes" 0 --> 60` | Numeric x-axis with explicit bounds. |
| `y-axis Seconds 0 --> 12.5` | Numeric y-axis with explicit bounds. |
| `y-axis "Requests per second"` | Set the y title and infer its range. |
| `%% Measured values` | Comment on its own line. |

### Series and legend

Write a comma-separated numeric array per series, in x order. Integers, signed values and decimals (including `.98` and `-.34`) are allowed. Repeat `bar` and `line` to combine plots.

| Form | Effect |
| --- | --- |
| `bar [15, 22, 31]` | Unnamed bars. |
| `line [15, 22, 31]` | Unnamed line. |
| `bar "Actual sales" [15, 22, 31]` | Named bar series. |
| `line "Target" [18, 24, 30]` | Named line series. |

From v11.17.0, named series appear automatically in the legend unless `showLegend` is false. Unnamed series are omitted from the legend, not the plot.

### Bar values and line annotations

- **Bars (v11.14.0+):** enable `showDataLabel` to print numeric values inside bars. Also set `showDataLabelOutsideBar` to move them outside.
- **Lines (v11.16.0+):** put a quoted annotation immediately after a number, before the next comma. Mix labeled and unlabeled points. Text uses the line color at a fixed 12px, above vertical points or to the right of horizontal points.

```mermaid
xychart horizontal
    x-axis Month [May, Jun, Jul]
    y-axis Subscribers
    line [25 "Launch", 48, 80 "Goal"]
```

## Configuration

Use `config.xyChart` for layout and `config.themeVariables.xyChart` for colors. Both keys have a capital **C**, unlike the diagram keyword.

| Key | Default | Effect |
| --- | --- | --- |
| `width`, `height` | `700`, `500` | Chart dimensions. |
| `titlePadding` | `10` | Vertical title spacing. |
| `titleFontSize` | `20` | Chart title size. |
| `showTitle` | `true` | Display chart title. |
| `showLegend` | `true` | Display legend for named series. |
| `legendFontSize` | `14` | Legend text size. |
| `legendPadding` | `10` | Space around legend. |
| `xAxis`, `yAxis` | AxisConfig | Independent nested settings below. |
| `chartOrientation` | `vertical` | `vertical` or `horizontal`. |
| `plotReservedSpacePercent` | `50` | Minimum percentage of chart space for plots. |
| `showDataLabel` | `false` | Display bar values. |
| `showDataLabelOutsideBar` | `false` | Move enabled values outside bars. |

### AxisConfig

Use these under either `xAxis` or `yAxis`, e.g. `config.xyChart.xAxis.labelFontSize`.

| Key | Default | Effect |
| --- | --- | --- |
| `showLabel` | `true` | Display tick values or category labels. |
| `labelFontSize` | `14` | Tick label size. |
| `labelPadding` | `5` | Vertical label spacing. |
| `showTitle` | `true` | Display axis title. |
| `titleFontSize` | `16` | Axis title size. |
| `titlePadding` | `5` | Vertical axis title spacing. |
| `showTick` | `true` | Draw ticks. |
| `tickLength` | `5` | Tick length. |
| `tickWidth` | `2` | Tick thickness. |
| `showAxisLine` | `true` | Draw axis line. |
| `axisLineWidth` | `2` | Axis line thickness. |
| `labelRotation` | `0` | Degrees of rotation, bottom x-axis only. |

### Theme variables

The page does not specify default colors. Supply `plotColorPalette` as a single comma-separated string, not a YAML array. Each plot takes the next color in declaration order, regardless of plot type.

| Key | Default | Effect |
| --- | --- | --- |
| `backgroundColor` | — | Chart background. |
| `titleColor` | — | Chart title. |
| `dataLabelColor` | — | Bar value text. |
| `legendTextColor` | — | Legend text. |
| `xAxisLabelColor`, `yAxisLabelColor` | — | Axis labels. |
| `xAxisTitleColor`, `yAxisTitleColor` | — | Axis titles. |
| `xAxisTickColor`, `yAxisTickColor` | — | Tick marks. |
| `xAxisLineColor`, `yAxisLineColor` | — | Axis lines. |
| `plotColorPalette` | — | Series colors, first plot first. |

## Gotchas

- The `-beta` suffix was dropped in v11.10.0 (changelog #6653). Hosts on v10.6.0–v11.9.x accept only `xychart-beta`, and anything older than v10.6.0 has no XY chart at all; v11.10.0+ accept both, so `xychart-beta` is the safe choice when the host version is unknown. Newer features such as the legend still need a recent version.
- The y-axis cannot be categorical. Keep one value per category in every series.
- A name before `[` identifies the series; text after a number labels one point. Bar plots accept point text but ignore it.

## Complete example

```mermaid
---
config:
  xyChart:
    width: 800
    height: 500
    showDataLabel: true
    showDataLabelOutsideBar: true
    xAxis:
      labelFontSize: 13
  themeVariables:
    xyChart:
      titleColor: "#153557"
      plotColorPalette: "#60a5fa, #953818"
---
xychart
    title "Weekly order volume"
    x-axis ["Week 1", "Week 2", "Week 3", "Week 4"]
    y-axis Orders 0 --> 150
    %% Actual orders and planned capacity
    bar "Orders received" [50, 68, 76, 98]
    line "Capacity" [80, 80, 110 "New shift", 110]
```
