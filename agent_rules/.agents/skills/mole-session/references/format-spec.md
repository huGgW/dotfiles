# mole.nvim session file format

Verified against zion-off/mole.nvim `main` at commit `62af211` (2026-03-03).
If the plugin changes, re-check the cited lines and update this file and
`scripts/mole_session.py` together.

## Contents

1. Discovery and naming
2. Header
3. Stop lines (what the parser accepts)
4. Path resolution
5. Inline note and signs
6. What mole appends
7. User-added notes (feedback input)
8. Pitfall summary
9. Optional: opening a session remotely

## 1. Discovery and naming

- `session_dir` default: `vim.fn.stdpath("data") .. "/mole"` (`config.lua`).
  Overridable in `setup()`.
- `:MoleResume` lists `session_dir/*.md` sorted by mtime, newest first
  (`picker.lua:4-6`), displayed as the file name without `.md`
  (`picker.lua:12`). The picker previews the file content.
- `:MoleStart` with `session_name` equal to an existing file resumes that file
  instead of creating one (`session.lua`, `start`).

## 2. Header

mole's default header (`config.lua`, `format.header`):

```markdown
# <title>

**File:** <absolute path of the session file>
**Started:** <YYYY-MM-DD HH:MM:SS>
**Project:** <cwd when the session started>

---
```

Only `**Project:**` is parsed: Lua pattern `%*%*Project:%*%* (.+)`, searched in
the first 20 buffer lines only (`window.lua:33-35`, `marks.lua:26-28`). The
capture runs to end of line, so trailing spaces become part of the path.

This skill adds `**Agent stops:** 1-N` to the header. mole ignores it; feedback
mode uses it.

## 3. Stop lines

Both `window.lua:8-20` and `marks.lua:7-17` run, per line:

1. `` `([^:]+):(%d+)-(%d+)` `` (range form), then if that fails
2. `` `([^:]+):(%d+)` `` (single-line form; end = start).

Consequences:

- Any line in the file is a candidate: title, headings, body, fenced code.
  There is no markdown awareness.
- `[^:]` also matches backticks and spaces, and Lua returns the leftmost
  match. ``x `Foo` y `a.go:3` `` yields the file ``Foo` y `a.go``. The
  location must be the first backtick on the line.
- The range pattern is tried on the whole line before the single pattern, so
  a later range wins over an earlier single location on the same line.
- Paths cannot contain `:`.

`]a` / `[a` move the panel cursor to the next/previous line where either
pattern matches (`window.lua`). `<CR>` / `gd` jump to the start line and warn
"Line N no longer exists" if the file is shorter (`window.lua:101`).

Canonical stop line, identical to mole's writer (`writer.lua`):

```markdown
1. **`path/to/file.go:42-67`** — one-line summary

   Optional continuation paragraphs, indented 3 spaces.
   ```go
   optional snippet, indented 3 spaces
   ```
```

The single-line form drops `-E`: ``1. **`file.go:42`** — summary``.
Without a note, the line ends after the closing `**`.

## 4. Path resolution

Panel jump (`window.lua`, `resolve_file`) and signs (`marks.lua:36-49`) both:

1. `fnamemodify(file, ":p")`: absolute paths stay as-is, `~` expands, relative
   paths resolve against **Neovim's current cwd**. Used if readable (or, for
   jumps, already loaded as a buffer).
2. Otherwise `<Project>/<file>`.

A relative path therefore silently prefers a same-named file under cwd. With
git worktrees, a cwd in the main checkout jumps into the wrong checkout. This
skill writes agent stops relative to `**Project:**` and assumes Neovim is
opened at that root (the user's workflow), which also matches how mole writes
the user's own notes.

Unresolved annotations are skipped for signs. The panel jump shows
"File not found".

## 5. Inline note and signs

- Note: Lua `` %— (.+)$ ``, i.e. the first ` — ` (space, U+2014, space) to end
  of line (`marks.lua:21`). An en dash or hyphen does not match.
- Signs and virtual text are applied only when `virtual_text = true` (default
  `false`). Text is `" [<index>] " .. strcharpart(note, 0, 38)`, or
  `" [<index>] mole"` without a note (`marks.lua:88`).
- `<index>` counts **resolved** annotations in file order (`parse_session`),
  not the markdown list number. A skipped or extra stop shifts every later
  sign. Indices above 99 show `>>` as the sign (`marks.lua:91`).
- Signs attach only where the annotation's absolute path equals the buffer
  name exactly. A file opened through a symlinked path gets no sign.
- Marks re-apply on every write of the session buffer (`BufWritePost`) and on
  `BufEnter`.

## 6. What mole appends

Written to the end of the file through the loaded buffer, then `silent write`:

- `:MoleResume`: `""`, `---`, `""`, `**Resumed:** <ts>`, `""`, `---`, `""`.
- `:MoleStop`, and automatically on `VimLeavePre` (`init.lua:12`):
  `""`, `---`, `""`, `**Ended:** <ts>`.
- Each `<leader>ma` note (section 7).

While a session is active the file is a loaded buffer. Editing the file on disk
then makes the buffer and disk diverge, and the next mole write either
overwrites the edit or stops on Neovim's "file changed" prompt.

## 7. User-added notes

`writer.lua`:

- Number: highest `^(%d+)%. %*%*`` ` line number in the buffer, plus 1. Only
  column-0 lines of exactly that shape count.
- Path: `fnamemodify(bufname, ":~:.")` (`init.lua:142`), relative to Neovim's
  cwd at the time, `~/...` outside cwd, or absolute.
- Empty note: `N. **`loc`**`. One-line note: `N. **`loc`** — note`. Multi-line
  note: `N. **`loc`**`, a blank line, then each line indented 3 spaces.
- Snippet mode (toggle with `<Tab>`, or `capture_mode = "snippet"`): a fenced
  block indented 3 spaces, language = the buffer's filetype.
- Each note is preceded by one blank line.

An item's body runs until the next column-0 item line, a `---` rule, or a mole
marker.

## 8. Pitfall summary

| Pitfall | Effect | Prevention |
|---|---|---|
| Backticked `x:N` outside stop lines | Extra stop, signs shift | Plain text for other locations |
| Inline code before the location | Stop unresolved | Location is the first backtick |
| Relative path + different cwd | Jumps into the wrong checkout | Open Neovim at `**Project:**` (worktree root for worktrees) |
| Stale line numbers | Wrong jump target | Generate right before review; verify lines |
| `-` or `–` instead of ` — ` | No note preview | U+2014 with spaces |
| Missing `**Project:**` in first 20 lines | Relative user notes may not resolve | Standard header |
| Editing during an active session | Lost edits or a prompt | Edit only after `:MoleStop` |

## 9. Optional: opening a session remotely

mole has no public resume-by-path API. This uses internals
(`session.resume(config, file_path)`, `require("mole").config`) and may break.
Use it only when the user asks and the server socket is known:

```bash
nvim --server "$NVIM_SOCKET" --remote-expr \
  "luaeval('require(\"mole.session\").resume(require(\"mole\").config, _A)', '/abs/path/session.md')"
```

Otherwise tell the user to run `:MoleResume`.
