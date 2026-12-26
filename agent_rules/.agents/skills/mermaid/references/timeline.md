# Timeline

**Keyword:** `timeline` · **Docs:** https://mermaid.js.org/syntax/timeline.html

Place one or more events at each named period in a chronology.

## When to use / When not to use

- Summarize milestones, releases or historical eras in order.
- Use Gantt when elapsed time, overlap or scheduling dependencies matter.

## Minimal example

```mermaid
timeline
    title Service launch
    January : Private preview
    March : Public signup : First paid account
```

## Syntax

### Header and order

| Header | Direction |
| --- | --- |
| `timeline` | Left to right, the default. |
| `timeline LR` | Explicit left to right (v11.14.0+). |
| `timeline TD` | Top down (v11.14.0+). |

Put the optional `title` followed by its text on a line after the header.
Write periods in display order. In the default direction the first period
appears on the left and events within a period run from top to bottom.

### Periods and events

Both fields are plain text. Dates, numbers and phase names work as labels.
Use a colon before each event. Continue a period by starting another line
with a colon instead of repeating the period label.

```text
Discovery : Interview customers
Prototype : Build mockup : Run usability tests
Pilot     : Invite partners
          : Collect feedback
          : Revise onboarding
```

The inline and continuation forms can be mixed within a period.
Long period and event labels wrap automatically. Insert `<br>` to choose a
break explicitly; the documentation also shows it in section headings.

### Sections and colors

`section Name` groups all following periods up to the next `section`.
Sections appear in source order. With no headings, periods belong to the default section.

| Grouping | Color behavior |
| --- | --- |
| Explicit sections | Each section shares a palette across its periods and events. |
| No sections | Each period and its events get their own palette by default. |
| No sections, `disableMulticolor: true` | All periods and events use one palette. |

## Configuration

Use YAML frontmatter, host initialization (`mermaid.initialize`) or directives.

| Key under `config` | Default | Effect |
| --- | --- | --- |
| `timeline.disableMulticolor` | `false` | Disable per-period coloring when no sections are defined. |
| `theme` | `redux-color` per the timeline guide | Choose the starting palette. |
| `themeVariables.cScale0` … `cScale11` | Theme | Backgrounds in section or period order, starting at index 0. |
| `themeVariables.cScaleLabel0` … `cScaleLabel11` | Theme | Corresponding foreground colors. |

The 12 color slots cycle after the twelfth section. Override matching
background and label indices together for contrast.

Documented themes: `redux-color`, `redux-dark-color`, `redux`, `redux-dark`,
`default`, `neutral`, `dark`, `forest`, `neo`, `neo-dark`, `base`.

```mermaid
---
config:
  theme: base
  timeline:
    disableMulticolor: true
  themeVariables:
    cScale0: '#173854'
    cScaleLabel0: '#ffffff'
---
timeline
    Preview : Invite testers
    Release : Open registration
```

## Gotchas

- Do not rely on date sorting. The renderer uses the order you write.
- Keep colons for event separators. A continuation belongs to the preceding period.
- Use `disableMulticolor` as in the configuration examples, not the prose spelling `disableMultiColor`.
- For hosts before v11.14.0 omit direction tokens, even `LR`.

## Complete example

```mermaid
timeline TD
    title Regional rollout
    section Pilot
        Week 1 : Invite two stores : Train staff
        Week 2 : Review support<br>requests
               : Fix receipt printing
    section General availability
        April : Enable all stores
              : Publish support guide
        May : Retire old checkout
```
