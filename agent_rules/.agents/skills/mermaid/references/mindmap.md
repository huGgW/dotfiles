# Mindmap

**Keyword:** `mindmap` (experimental icon syntax) · **Docs:** https://mermaid.js.org/syntax/mindmap.html

Build a hierarchy of ideas around a single root using an indented outline.

## When to use / When not to use

- Break a topic into branches, subtopics and examples.
- Use a flowchart for arbitrary cross-links or an Ishikawa diagram for causes of one effect.

## Minimal example

```mermaid
mindmap
  Product
    Research
      Interviews
      Surveys
    Delivery
```

## Syntax

### Indentation

Write one root after `mindmap`, then indent each child farther than its
parent. Align siblings. Dedent to return to a previous level. The root can
start at the left margin; there is no fixed number of spaces per level.

When indentation falls between earlier levels, Mermaid searches backward
for the nearest preceding node indented less than the new node:

```text
mindmap
Root
    A
        B
      C
```

Here `C` and `B` both belong to `A`. Align them explicitly instead of relying
on this recovery rule.

### Shapes

Use plain text for the default shape. For another shape put an ID immediately
before the delimiters and the display label inside.

| Shape | Node line |
| --- | --- |
| Default | `Ideas` |
| Square | `a[Ideas]` |
| Rounded square | `b(Ideas)` |
| Circle | `c((Ideas))` |
| Bang | `d))Ideas((` |
| Cloud | `e)Ideas(` |
| Hexagon | `f{{Ideas}}` |

### Labels and Markdown strings

Use `<br>` or `<br/>` for a manual break in a traditional label.
For a Markdown string, enclose the text in backticks inside double quotes.
Use `**bold**`, `*italics*`, Unicode and literal newlines. Long Markdown
strings wrap automatically.

```mermaid
mindmap
  topic["`**Reading**
list 📚`"]
    one["`Read *before* the workshop`"]
    two[Optional<br/>background]
```

### Icons and CSS classes

Put the annotation immediately after the node on its own line at the same
indentation. These examples require assets supplied by the host.

```text
mindmap
  Library
    Books
    ::icon(fa fa-book)
    Risks
    ::icon(mdi mdi-skull-outline)
    deadline[Due today]
    :::urgent large
```

| Annotation | Requirement |
| --- | --- |
| `::icon(font classes)` | The site loads the icon font and styles, e.g. Font Awesome 5 or Material Design Icons. Experimental. |
| `:::class1 class2` | The site defines the CSS classes. Separate names with spaces. |

## Configuration

| Key under `config` | Default | Effect |
| --- | --- | --- |
| `mindmap.colorBy` | `branch` | Each top-level branch passes its color to descendants. `depth` (v12.2.0+) shares colors across branches by level. |
| `layout` | Not specified | `tidy-tree` selects the registered Tidy Tree layout. |
| `theme` | Not specified here | Use `base` to customize level colors. |
| `themeVariables.git0` / `gitBranchLabel0` | Theme | Classic root background / label, subject to theme exceptions below. |
| `themeVariables.cScale1` … `cScale11` | Theme | Backgrounds at depths 1–11, cycling through those eleven slots thereafter. |
| `themeVariables.cScaleLabel1` … `cScaleLabel11` | Theme | Matching label colors. |
| `themeVariables.cScaleLabel0` | Theme | Root label for the neo look, with exceptions below. |
| `themeVariables.useGradient` | Theme | Set `false` in the neo look to reveal depth backgrounds where supported. |

Depth counts parent-child links, not spaces. The root is depth 0. In the
classic look, edges use their child's `cScale` color. With redux themes,
classic HTML labels use `nodeBorder` for the root.

### Neo look exceptions

- Gradients replace all node backgrounds with `mainBkg`. They are enabled
  by default in `base`, `dark`, `forest`, `neo`, `neo-dark` and `neutral`.
- Even with gradients off, `neutral`, `redux` and `redux-dark` use `mainBkg`
  and a shared label color below the root.
- The root label uses `cScaleLabel1` in `neutral` and `nodeBorder` in redux
  themes. Edges retain depth colors except in `neo-dark` and redux themes.

### Layout selection

For fixed row and column placement see [grid layout](https://mermaid.js.org/syntax/grid-layout.html).
For a tree, the host must [register Tidy Tree](https://mermaid.js.org/config/tidy-tree)
before using this frontmatter:

```text
---
config:
  layout: tidy-tree
---
mindmap
  Release
    Build
    Test
```

## Gotchas

- Bang and cloud use **reversed** parentheses. Do not assume all flowchart shapes work.
- An annotation decorates the previous node; do not indent it as a new child.
- Color by branch on older hosts. `depth` changes color grouping, not the theme itself.

## Complete example

```mermaid
---
config:
  theme: base
  mindmap:
    colorBy: depth
  themeVariables:
    git0: '#213547'
    gitBranchLabel0: '#ffffff'
    cScale1: '#c7e7ff'
    cScaleLabel1: '#102d42'
    cScale2: '#fff1c7'
    cScaleLabel2: '#452d10'
---
mindmap
  release((Release readiness))
    qa{{Verification}}
      tests[Regression suite]
      risk))Open defects((
    support(Operations)
      guide["`Update **on-call** guide`"]
      ideas)Future improvements(
```
