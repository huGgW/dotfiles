---
name: mole-session
description: >
  Write AI-authored code tours, review notes, walkthroughs, or call-flow traces
  into a mole.nvim session file (the Neovim plugin zion-off/mole.nvim) so the
  user can step through them in Neovim with `:MoleResume`, and read back the
  notes the user adds during that session (feedback mode). This skill owns
  only the session file format, path and line verification, linting, and the
  feedback round trip; the content comes from the caller or from another skill
  such as code-reviewer, pr-walkthrough, or a debugging trace. Use it whenever
  the user wants findings, stops, or a flow "in mole", even if they only say
  "nvim에서 따라가게". Triggers include "mole 세션으로 만들어줘", "mole에
  기록해줘", "mole에 넣어줘", "mole tour", "mole로 투어", "mole 피드백
  읽어줘", "mole에 남긴 메모 답해줘", "put this in mole", "make a mole
  session", "write this review as a mole tour", "read my mole notes". Do not
  use it to produce the review or walkthrough itself (use code-reviewer or
  pr-walkthrough first), to edit the user's Neovim config, or for generic
  Neovim plugin questions.
---

# mole session

mole.nvim keeps a markdown file per session. Every line that contains a
backticked `path:N` or `path:N-M` becomes a stop: in the side panel `<CR>` or
`gd` jumps to it and `]a` / `[a` move between stops, and with
`virtual_text = true` the code gets a numbered sign and an end-of-line note.
This skill writes such a file from content another step already produced, and
later reads back what the user annotated.

The parser is a handful of Lua patterns with no markdown awareness, so small
format slips fail silently: a stop that does not resolve just disappears, and
any stray `host:8080` in backticks becomes a bogus stop that shifts every sign
number after it. That is why this skill verifies everything against the
current files and runs a linter before handing the file over. The exact
parser rules, with source references, are in `references/format-spec.md`;
read it when a case is not covered here.

## Boundaries

- **Format only.** Take the stops, order, and wording from the caller or the
  content skill. Do not invent findings or rewrite their meaning; do shorten
  wording to fit the panel.
- **Local files only.** Write into the mole session directory (or a path the
  user names). Do not touch the user's Neovim config; suggest config changes
  in the report instead.
- **Do not open Neovim for the user** unless they ask. The remote-open trick
  in `references/format-spec.md` relies on mole internals.

## Write mode

### 1. Collect inputs

- **Title**: short, e.g. `Review: refund retry flow`.
- **Project root**: the absolute root of the checkout the stops point into
  (`git -C <dir> rev-parse --show-toplevel`). For a worktree this is the
  worktree, not the main checkout.
- **Stops**, in tour order: file, start line, optional end line, a one-line
  summary, optional short explanation, optional snippet. Optional `##` group
  headings (for example per layer) are fine.

### 2. Resolve the session directory

mole's default is `stdpath("data") .. "/mole"`, which is
`${XDG_DATA_HOME:-$HOME/.local/share}/${NVIM_APPNAME:-nvim}/mole`. Check the
user's Neovim config for a `session_dir` override
(`rg -n "session_dir" ~/.config/nvim` or the dotfiles copy). If the config
computes it in a way you cannot evaluate, ask. Create the directory if it does
not exist.

File name = session name in the `:MoleResume` picker, so make it descriptive
and unique: `<kind>-<topic>-<YYYYMMDD>.md`, e.g.
`review-refund-retry-20261207.md`. If the name exists, add a suffix instead of
overwriting; an existing file may hold the user's notes.

### 3. Verify every stop against the working tree

mole stores only line numbers: no extmarks, no anchoring. A file generated
from a stale diff points at the wrong lines. So, right before writing:

- Confirm each file exists under the project root and read the lines you cite.
- Pick the **start line** deliberately. Jumps and signs use only the start
  line; the end line is informational. Use the function signature, the
  changed line, or the condition that matters.
- Keep end ≤ file length and end ≥ start. Use the single-line form `path:N`
  when the range is one line.

### 4. Write the file

```markdown
# Review: refund retry flow

**File:** /Users/me/.local/share/nvim/mole/review-refund-retry-20261207.md
**Started:** 2026-12-07 14:05:00
**Project:** /Users/me/src/payments
**Agent stops:** 1-3

---

## Entry

1. **`api/refund.go:42-67`** — retry loop starts here

   The handler re-enqueues on 409 only; other errors fall through to the
   generic path in the worker.

2. **`worker/retry.go:18`** — backoff cap is 5 tries

## Persistence

3. **`store/refund.sql:9-14`** — status moves to FAILED
```

Rules, and why each matters:

- **Header in the first 20 lines.** mole reads `**Project:**` only there.
  Mirror mole's own header (`**File:**`, `**Started:**`, `**Project:**`, then
  `---`) and add `**Agent stops:** 1-N`, where N is the highest stop number
  you wrote. Feedback mode uses N to tell your stops from the user's notes,
  because mole numbers new notes as highest number + 1.
- **Project-root-relative paths in stops.** The user opens Neovim at the
  project root, so a relative path resolves the same way mole writes the
  user's own notes, and stays short enough for the 30%-wide panel. mole
  resolves a relative path against Neovim's cwd first and only then against
  `**Project:**`, so the tour is correct only when Neovim's cwd is the
  `**Project:**` root. For a worktree that means Neovim opened in the
  worktree, not the main checkout; say so in the report whenever the project
  is a worktree. No `./`, `../`, `~`, or absolute paths.
- **Stop line shape: `N. **`path:S-E`** — summary`** at column 0. This
  is mole's own writer format, and mole only counts lines of this shape when
  numbering the user's notes. Number stops 1..N in file order, even across
  `##` headings.
- **The location is the first backtick on the line.** The parser's
  `` `([^:]+): `` happily spans earlier backticks, so
  ``1. `Foo` in `a.go:3` `` resolves to a file named ``Foo` in `a.go``.
  Inline code after the location is fine.
- **Backticked `x:N` only on stop lines.** Anywhere else (title, body,
  headings, snippets) it becomes an extra stop. Write other locations as plain
  text, e.g. "retry.go line 30" or "see stop 2", and keep port numbers and
  `key:1` values out of backticks.
- **` — ` with U+2014 EM DASH and spaces on both sides.** That exact sequence
  marks the inline note; `-` or `–` hides the note. The first 38 characters
  show as end-of-line virtual text, so front-load the summary.
- **Short bodies.** The panel is 30% of the editor width with wrapping on.
  Keep the explanation to a few lines of indented continuation paragraphs
  (3 spaces). Mermaid does not render; use headings and prose. Snippets are
  rarely worth it because the jump already shows the code; if one helps,
  indent the fence under the item and lint it like everything else.

### 5. Lint

```bash
python3 <skill-dir>/scripts/mole_session.py check <session.md>
```

It applies mole's exact Lua patterns line by line and reports false stops,
unresolved paths, out-of-range lines, non-relative agent paths, missing or
mistyped dashes, numbering problems, and sign-number drift. Fix every error
and rerun until it exits 0. Treat warnings as questions: fix them unless you
can explain why they are fine.

### 6. Report

Give the session file path, the number of stops, and the next step:
"open Neovim at `<Project>`, run `:MoleResume`, and pick `<name>` (newest at
the top)". Mention, without pushing:

- Signs and end-of-line notes need `require("mole").setup({ virtual_text = true })`.
- If the code changes before the review, regenerate instead of editing line
  numbers by hand.
- While the session is active, notes added with `<leader>ma` go into the same
  file; ask for feedback mode afterwards.

## Feedback mode

Use this when the user asks you to read, answer, or act on what they wrote in
a mole session.

1. **Find the file.** Use the name the user gives, otherwise the newest `.md`
   in the session directory, and say which one you picked.
2. **Extract the user's items.**

   ```bash
   python3 <skill-dir>/scripts/mole_session.py feedback <session.md>
   ```

   It prints, as JSON, every item numbered above the `**Agent stops:**` range
   with its location, resolved path, note, and snippet, plus a session-state
   guess. Without an `**Agent stops:**` header (a session the user started),
   every item counts as the user's.
   User items carry paths relative to Neovim's cwd at the time (mole uses
   `:~:.`); the script resolves them against `**Project:**`. If that fails, ask
   where Neovim was opened.
3. **Read the code at each location** in the current working tree, then treat
   each item as a question or review comment.
4. **Answer in the chat by default**, keyed by item number ("#5 — …").
5. **Answer in the file only if the user asks.** First make sure the session is
   not active: if the script reports `possibly_active`, ask the user to run
   `:MoleStop` (or close Neovim) first. Otherwise mole's buffer and the disk
   file diverge, and mole's next write either overwrites your edits or stops
   on a "file changed" prompt. Then append an indented paragraph under the
   matching item, starting with `**Answer:**`. Never renumber, reorder, or
   rewrite the user's lines, and keep backticked `x:N` out of answers. Rerun
   `check` afterwards.

mole appends its own markers: `**Resumed:** <ts>` between `---` rules on each
resume, and `**Ended:** <ts>` on `:MoleStop` and when Neovim exits. They are
bookkeeping, not content; never delete them.

## Final checklist

- `**Project:**` and `**Agent stops:**` sit in the first 20 lines.
- Every agent stop path is relative to `**Project:**`, exists, and its start
  line is the line you mean in the current file.
- `mole_session.py check` exits 0.
- No existing session file was overwritten.
- The report names the file and the `:MoleResume` step.
