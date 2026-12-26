# Gantt

**Keyword:** `gantt` · **Docs:** https://mermaid.js.org/syntax/gantt.html

Schedule work as horizontal bars against time, with dependencies, nonworking days and checkpoints.

## Contents

- [Minimal example](#minimal-example) · [Task metadata](#task-metadata) · [Durations](#durations)
- [Exclusions and weekends](#exclusions-and-weekends) · [Markers](#milestones-vertical-lines-and-today)
- [Input dates](#input-dates-dateformat) · [Axis labels](#axis-labels-axisformat) · [Ticks](#axis-ticks-tickinterval-and-weekday-v1030)
- [Interaction](#interaction) · [Styling](#styling) · [Configuration](#configuration)
- [Gotchas](#gotchas) · [Complete example](#complete-example)

## When to use / When not to use

- Show how long tasks take, which overlap and what must finish before others start.
- Use a timeline for ordered events without durations, or Kanban for current status by stage.

## Minimal example

```mermaid
gantt
    title Publish a guide
    section Editorial
    Draft :draft, 2026-03-02, 3d
    Review :after draft, 2d
```

## Syntax

### Chart structure

Start with `gantt`. Put chart-wide settings above the task rows.

| Statement | Meaning |
| --- | --- |
| `title Release plan` | Optional chart heading. Overrides a frontmatter `title`. |
| `section Engineering` | Group subsequent rows until another section. A section requires a name. |
| `%% Review window` | Comment on its own line. Everything through the newline is ignored. |
| `Build :active, build, 2026-03-02, 3d` | Task title, colon, comma-separated metadata. |

### Task metadata

Put optional tags **first**, separated by commas. Then count the remaining
fields to determine their meaning.

| Tag | Meaning |
| --- | --- |
| `done` | Completed work |
| `active` | Work in progress |
| `crit` | Critical work; can combine with `done` or `active` |
| `milestone` | Single instant instead of a normal bar |

| Fields after tags | Interpretation | Example |
| --- | --- | --- |
| One | End only; start at preceding task's end | `Review :2d` |
| Two | Start, end | `Review :after draft, 2d` |
| Three | Referenceable ID, start, end | `Review :crit, active, rev, after draft, 2d` |

The same start and end choices apply with or without an ID:

| Position | Form | Interpretation |
| --- | --- | --- |
| Start | `2026-03-02` | Explicit date/time parsed with `dateFormat`. |
| Start | `after draft` | Start when `draft` ends. |
| Start | `after draft design` | Start at the **latest end** among all listed IDs. |
| End | `2026-03-06` | Explicit date/time parsed with `dateFormat`. |
| End | `3d` | Add this much working time to the start. |
| End | `until launch` | End at the **start** of a task or milestone (v10.9.0+). |

Separate multiple IDs with spaces, not commas. The guide also shows
`until b c` but does not define how multiple target dates are resolved.
Use one target for predictable scheduling. The guide demonstrates both
previously declared targets and a later milestone for `until`.

```mermaid
gantt
    Draft copy :done, copy, 2026-03-02, 2d
    Design :crit, active, art, 2026-03-02, 3d
    Assemble :build, after copy art, 1d
    Launch :milestone, launch, 2026-03-10, 0d
    Monitor preview :after build, until launch
```

### Durations

Append a case-sensitive unit to a number. Decimals such as `1.5d` work.

| Unit | Example | Unit | Example |
| --- | --- | --- | --- |
| Milliseconds | `500ms` | Seconds | `30s` |
| Minutes | `30m` | Hours | `4h` |
| Days | `3d` | Weeks | `2w` |
| Months | `1M` | Years | `1y` |

Invalid tokens such as `3dX` are ignored and can produce zero-duration tasks.

### Exclusions and weekends

Use `excludes` to mark nonworking days and omit them from duration calculations.
Space-separate entries. Repeated lines accumulate, so comments can explain groups.

```mermaid
gantt
    dateFormat YYYY-MM-DD
    excludes weekends
    weekend friday
    %% Office closure
    excludes 2026-03-09 2026-03-10
    Install equipment :2026-03-04, 5d
    Inspect :1d
```

| Statement | Effect |
| --- | --- |
| `excludes 2026-03-09` | Skip a specific date. The guide specifies `YYYY-MM-DD` and also shows dates matching a custom `DD-MM-YYYY` input format. |
| `excludes sunday` | Skip a named day of the week. |
| `excludes weekends` | Skip both weekend days. `weekdays` is not accepted. |
| `weekend saturday` | Saturday–Sunday weekend (default; configurable v11.0.0+). |
| `weekend friday` | Friday–Saturday weekend (v11.0.0+). |

An excluded day inside a duration extends the bar to the right rather than
cutting a hole in it. Excluded days between consecutive tasks can appear
as blank space before the next task. The guide does not document `includes`.

### Milestones, vertical lines and today

| Row or statement | Effect |
| --- | --- |
| `Approval :milestone, signoff, 09:00, 0m` | Place a milestone at exactly 09:00 with `dateFormat HH:mm`. |
| `Approval :milestone, signoff, 09:00, 4m` | Position at start + half the duration, here 09:02. |
| `Deadline :vert, cutoff, 09:30, 2m` | Draw a chart-wide vertical reference at the supplied date without a task row. |
| `todayMarker off` | Hide the current-date line. |
| `todayMarker stroke-width:5px,stroke:#0f0,opacity:0.5` | Style the current-date line with comma-separated CSS declarations. |

```mermaid
gantt
    dateFormat HH:mm
    axisFormat %H:%M
    todayMarker off
    Start :milestone, start, 09:00, 0m
    Migration :move, 09:00, 45m
    Cutoff :vert, cutoff, 09:30, 2m
    Verify :after move, 15m
```

### Input dates: `dateFormat`

Default `YYYY-MM-DD`. Match the input string, including punctuation.
For example, `dateFormat DD-MM-YYYY` reads `24-03-2026`.

| Token | Input |
| --- | --- |
| `YYYY`, `YY` | Four- or two-digit year |
| `Q` | Quarter 1–4; selects its first month |
| `M`, `MM` | Month number 1–12 |
| `MMM`, `MMMM` | Short or full month name in the configured Day.js locale |
| `D`, `DD` | Day of month 1–31 |
| `Do` | Ordinal day, e.g. `21st` |
| `DDD`, `DDDD` | Day of year |
| `X`, `x` | Unix timestamp in seconds (possibly fractional) or milliseconds, respectively |
| `H`, `HH` | Hour 0–23 |
| `h`, `hh` | Hour 1–12 with `a` or `A` |
| `a`, `A` | `am`/`pm` or `AM`/`PM` |
| `m`, `mm` | Minute 0–59 |
| `s`, `ss` | Second 0–59 |
| `S`, `SS`, `SSS` | Tenths, hundredths or thousandths of a second |
| `Z`, `ZZ` | UTC offset, e.g. `+12:00`, `+1200` or `Z` |

### Axis labels: `axisFormat`

Output uses percent tokens, **not** input tokens. The default date appearance
is year-month-day; write `axisFormat %Y-%m-%d` to request it explicitly.

| Token | Output |
| --- | --- |
| `%a`, `%A` | Short / full weekday name |
| `%b`, `%B` | Short / full month name |
| `%c` | Date and time: `%a %b %e %H:%M:%S %Y` |
| `%d`, `%e` | Day of month, zero- / space-padded (`%e` equals `%_d`) |
| `%H`, `%I` | Hour, 00–23 / 01–12 |
| `%j` | Day of year, 001–366 |
| `%m`, `%M` | Month 01–12 / minute 00–59 |
| `%L` | Milliseconds 000–999 |
| `%p` | AM or PM |
| `%S` | Seconds 00–61 |
| `%U`, `%W` | Week 00–53, starting Sunday / Monday |
| `%w` | Weekday 0–6, Sunday = 0 |
| `%x`, `%X` | Date `%m/%d/%Y` / time `%H:%M:%S` |
| `%y`, `%Y` | Two-digit / full year |
| `%Z` | Zone offset such as `-0700` |
| `%%` | Literal percent sign within the format |

The guide's numeric bar-chart example pairs `dateFormat X` with
`axisFormat %s` and rows like `Open issues :0, 71` to plot values from zero.
`%s` appears in that example, not in its output-token table.

### Axis ticks: `tickInterval` and `weekday` (v10.3.0+)

Ticks are automatic unless specified. Use a positive integer without leading
zeros followed immediately by a singular unit.

| Statement | Meaning |
| --- | --- |
| `tickInterval 500millisecond` | Every 500 milliseconds (v10.3.0+) |
| `tickInterval 5second` | Every five seconds (v10.3.0+) |
| `tickInterval 15minute` | Every 15 minutes |
| `tickInterval 2hour` | Every two hours |
| `tickInterval 1day` | Daily |
| `tickInterval 1week` | Weekly |
| `tickInterval 3month` | Every three months |
| `weekday sunday` | Anchor week intervals on Sunday (default). |
| `weekday monday` | Anchor week intervals on Monday; use a weekday name. |

### Interaction

Bind `click` to a task ID after declaring the task. The host must permit
interaction (`securityLevel: loose`); `strict` disables it. Links open in
the current tab. Callbacks must exist on the embedding page.

```text
gantt
    Build :build, 2026-03-02, 2d
    Review :review, after build, 1d
    Ship :ship, after review, 1d
    click build href "https://example.org/build"
    click review call showReview("editorial", "copy")
    click ship call showTask()
```

With no explicit arguments `showTask()` receives the task ID.

### Styling

Use CSS in the host or `config.themeCSS` in frontmatter. Target a task by
ID, e.g. `#build { fill: CadetBlue; }`, or use these renderer selectors:

| Selector | Target |
| --- | --- |
| `.grid .tick` | Grid lines |
| `.grid path` | Grid border |
| `.taskText` | Text inside a bar |
| `.taskTextOutsideRight` | Overflow label to the right |
| `.taskTextOutsideLeft` | Overflow label to the left |

For the current date use `todayMarker` as above.

## Configuration

Put diagram settings under `config.gantt`. The guide also describes a host
`mermaid.ganttConfig` object or JSON string. A dash means the guide gives
no default; sample values are not necessarily defaults.

| Key | Default | Effect |
| --- | --- | --- |
| `titleTopMargin` | — | Space above title |
| `barHeight` | — | Bar height |
| `barGap` | — | Gap between activities |
| `topPadding` | — | Space separating chart from title and axis |
| `rightPadding`, `leftPadding` | — | Space on either side for section names |
| `gridLineStartPadding` | — | Vertical start of grid lines |
| `fontSize`, `sectionFontSize` | — | General and section text sizes |
| `numberSectionStyles` | — | Number of alternating section styles |
| `useWidth` | — | Chart width, e.g. `400` |
| `axisFormat` | Year-month-day | Axis label format |
| `tickInterval` | Automatic | Tick spacing |
| `weekday` | `sunday` | Week interval anchor |
| `topAxis` | — | `true` adds date labels above the chart |
| `displayMode` | — | `compact` allows multiple tasks per row; also supported at frontmatter root |
| `bottomMarginAdj` | `1` | Adjust lower boundary to avoid clipping wide borders |
| `mirrorActor` | `false` | Listed for mirroring actors below a diagram; no Gantt actor syntax is described. |

See the frontmatter in the complete example. Use `#` for YAML comments.

## Gotchas

- Use `after`, not the isolated `later` wording in the guide. An ID needs
  **three** non-tag fields; `id, 2d` would be interpreted as start and end.
- `m` means minutes, `M` months. Tick units use full words, not duration
  suffixes. `year` and `decade` tick intervals can be silently ignored.
- `weekday` controls weekly ticks; `weekend` sets which days `excludes weekends` skips.
- Put comments on separate lines even though one source sample shows trailing comments.
- `vert` has its own documented section but an older sample calls it unofficial.
  No minimum version is supplied. Check support on the target host.

## Complete example

```mermaid
---
displayMode: compact
config:
  themeCSS: '#build { fill: CadetBlue; }'
  gantt:
    topAxis: true
    numberSectionStyles: 2
    rightPadding: 60
---
gantt
    title Storefront rollout
    dateFormat YYYY-MM-DD
    axisFormat %b %d
    tickInterval 1week
    weekday monday
    excludes weekends
    todayMarker off
    section Preparation
    %% Copy and design run in parallel
    Copy :done, copy, 2026-03-02, 3d
    Design :crit, active, art, 2026-03-02, 5d
    section Delivery
    Build :crit, build, after copy art, 4d
    Release :milestone, launch, 2026-03-23, 0d
    Acceptance tests :after build, until launch
    Monitor :after launch, 2d
```
