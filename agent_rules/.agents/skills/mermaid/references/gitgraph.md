# Git graph

**Keyword:** `gitGraph` (also shown as `gitGraph:`) · **Docs:** https://mermaid.js.org/syntax/gitgraph.html

Describe a Git history by writing the operations that build its branches, commits and tags.

## When to use / When not to use

- Use for branching strategies, release merges or backports.
- Use a flowchart for decisions about when to merge, or a timeline for dated milestones without commit ancestry.

## Minimal example

```mermaid
gitGraph
    commit
    branch feature
    commit
    checkout main
    merge feature
```

## Syntax

Read commands in source order. The initial current branch is `main` unless renamed in configuration. Track the current branch after every command.

### Commits

`commit` adds a commit to the current branch. Combine any of the following attributes on the same line:

| Attribute | Default | Effect |
|---|---|---|
| `id: "fix"` | Unique random ID | Stable identifier usable by later commands. |
| `type: NORMAL` | `NORMAL` | Solid circle. |
| `type: REVERSE` | — | Crossed solid circle to emphasize a reversal. |
| `type: HIGHLIGHT` | — | Filled rectangle for emphasis. |
| `tag: "v1.2"` | No tag | Adds a release or other annotation. |

```mermaid
gitGraph
    commit id: "base"
    commit id: "candidate" type: HIGHLIGHT tag: "rc1"
    commit id: "rollback" type: REVERSE
```

### Branch creation and switching

| Statement | Effect |
|---|---|
| `branch docs` | Create a unique branch from the current head **and switch to it**. |
| `branch docs order: 2` | Also assign a positive display order. |
| `checkout docs` | Select an existing branch. |
| `switch docs` | Same as `checkout docs`. |

Quote a branch name that could be parsed as a keyword. For example:

```mermaid
gitGraph
    commit id: "start"
    branch "cherry-pick"
    commit id: "work"
    switch main
    commit id: "other"
    checkout "cherry-pick"
    commit id: "finish"
```

### Branch ordering

Lane order is separate from command order. Apply these rules in sequence:

1. The root is first when `mainBranchOrder` is `0` (default).
2. Branches without `order` appear in declaration order.
3. Explicitly ordered branches appear by increasing number. A root with a positive `mainBranchOrder` participates here.

For example, with `mainBranchOrder: 2`, these declarations produce `docs`, `fixes`, `main`, `release`:

```text
branch release order: 3
branch docs
branch fixes order: 1
```

Set an order for every branch to control all lanes. Switch back to the intended parent before creating siblings.

### Merging

`merge source` joins the named branch head with the current head. The **current** branch receives a new merge commit and remains selected. A merge normally draws a filled double circle. Override its ID, tag or shape independently using the same attributes as `commit`.

```mermaid
gitGraph LR:
    commit id: "start"
    branch patch
    commit id: "fix"
    checkout main
    commit id: "docs"
    merge patch id: "ship" tag: "v1.1" type: HIGHLIGHT
```

### Cherry-picking

`cherry-pick id: "fix"` creates a new commit on the current branch, marked with a cherry and a tag identifying the source. Here `id` **selects** an existing commit rather than naming the new one.

- The source must exist on another branch and must not already be on the current branch.
- The receiving branch needs at least one commit before the pick.
- For a merge commit, add `parent: "id"` naming an **immediate** parent. A branch name or a more distant ancestor is not a substitute.

```mermaid
gitGraph TB:
    commit id: "base"
    branch stable
    commit id: "prepare"
    switch main
    commit id: "fix"
    checkout stable
    cherry-pick id: "fix"
```

### Orientation and timing

Put the orientation on the header, including its trailing colon.

| Header | Timeline | Branches | Version |
|---|---|---|---|
| `gitGraph` or `gitGraph LR:` | Left to right (default) | Stacked | Explicit orientation v10.3.0+ |
| `gitGraph TB:` | Top to bottom | Side by side | v10.3.0+ |
| `gitGraph BT:` | Bottom to top | Side by side | v11.0.0+ |

By default earlier commands appear earlier along the timeline. With `parallelCommits: true` (v10.8.0+), commits at equal distance from a shared parent can align even if written at different times.

## Configuration

Put graph options under `config.gitGraph`. `theme` and `themeVariables` are siblings of `gitGraph`. `title` sits outside `config`.

```yaml
---
title: Patch history
config:
  theme: base
  gitGraph:
    mainBranchName: trunk
    mainBranchOrder: 2
    rotateCommitLabel: false
    parallelCommits: true
  themeVariables:
    git0: '#23527c'
    gitBranchLabel0: '#ffffff'
    gitInv0: '#f6b73c'
    commitLabelFontSize: '16px'
---
```

| `gitGraph` key | Default | Effect |
|---|---|---|
| `mainBranchName` | `main` | Root branch name; use the replacement in commands too. |
| `mainBranchOrder` | `0` | Root lane order. |
| `showBranches` | `true` | Set `false` to hide branch names and lines. |
| `showCommitLabel` | `true` | Set `false` to hide commit labels. |
| `rotateCommitLabel` | `true` | Rotate labels 45° below commits; `false` centers short labels horizontally. |
| `parallelCommits` | `false` | Align by distance rather than insertion time (v10.8.0+). |

### Themes and variables

Select a theme through frontmatter, a directive or `mermaid.initialize()`. Choices: `redux-color` (default), `redux-dark-color`, `redux`, `redux-dark`, `default`, `neutral`, `dark`, `forest`, `neo`, `neo-dark`, `base`. The examples also use global `config.logLevel: 'debug'` for diagnostics.

All variable defaults come from the selected theme. Branch slots repeat every eight branches: the ninth reuses slot 0, the tenth slot 1. Use literal numbered keys, not a range.

| `themeVariables` key | Effect |
|---|---|
| `git0` … `git7` | Branch colors, starting at the first branch. |
| `gitBranchLabel0` … `gitBranchLabel7` | Corresponding branch label text colors. |
| `gitInv0` … `gitInv7` | Corresponding highlighted commit colors. |
| `commitLabelColor`, `commitLabelBackground` | Commit label text and background. |
| `commitLabelFontSize` | Commit label size, e.g. `'16px'`. |
| `tagLabelColor`, `tagLabelBackground`, `tagLabelBorder` | Tag text, background and border colors. |
| `tagLabelFontSize` | Tag label size, e.g. `'14px'`. |

## Gotchas

- Do not recreate the initial branch. `checkout`, `switch` and `merge` require existing branch names; merging a branch into itself fails.
- Use double quotes for IDs, tags and keyword-like branch names; leave `NORMAL`, `REVERSE` and `HIGHLIGHT` unquoted. A marker changes appearance, not Git contents.
- Use explicit IDs for commits you plan to reference. A merge pick without a valid parent fails.
- `order` does not change ancestry. `branch` switches immediately, so consecutive declarations do not automatically fork from the root.

## Complete example

The release branch takes a tested merge from trunk. The merge parents are `docs` and `patch`; the backport names `docs` as its parent.

```mermaid
---
title: Backport a reviewed fix
config:
  gitGraph:
    mainBranchName: trunk
    rotateCommitLabel: false
---
gitGraph BT:
    commit id: "base" tag: "v2.0"
    branch stable order: 2
    commit id: "prep"
    checkout trunk
    branch fix order: 1
    commit id: "patch" type: HIGHLIGHT
    switch trunk
    commit id: "docs"
    merge fix id: "reviewed" tag: "rc1"
    checkout stable
    cherry-pick id: "reviewed" parent: "docs"
    commit id: "ship" tag: "v2.0.1"
```
