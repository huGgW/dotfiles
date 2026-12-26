#!/usr/bin/env python3
"""Lint and read mole.nvim session files.

Subcommands:
  check FILE     Lint a session file against mole's parser rules.
                 Exit 0 = no errors, 1 = errors found, 2 = unreadable input.
  feedback FILE  Print the user's notes (items numbered above the
                 "**Agent stops:** 1-N" header range) as JSON.

The regexes mirror the Lua patterns in mole.nvim (see
references/format-spec.md). Keep them in sync with the plugin source.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

# window.lua / marks.lua parse_location: range form first, then single form.
# Lua's %d is ASCII-only, so use [0-9] rather than \d.
RANGE_RE = re.compile(r"`([^:]+):([0-9]+)-([0-9]+)`")
SINGLE_RE = re.compile(r"`([^:]+):([0-9]+)`")
# marks.lua extract_inline_note: " %— (.+)$" (U+2014 EM DASH).
NOTE_RE = re.compile(" — (.+)$")
# window.lua / marks.lua read_project_dir, first 20 lines only.
PROJECT_RE = re.compile(r"\*\*Project:\*\* (.+)")
HEADER_SCAN_LINES = 20
# Added by this skill; mole ignores it.
AGENT_RE = re.compile(r"^\*\*Agent stops:\*\* ([0-9]+)\s*[-–]\s*([0-9]+)\s*$")
# writer.lua next_annotation_number counts lines matching "^(%d+)%. %*%*`".
WRITER_ITEM_RE = re.compile(r"^([0-9]+)\. \*\*`")
# Canonical stop line as written by mole's writer.
CANON_RE = re.compile(r"^([0-9]+)\. \*\*`([^`]*)`\*\*(.*)$")
MARKER_RE = re.compile(r"^\*\*(Resumed|Ended):\*\* ")
FILE_RE = re.compile(r"^\*\*File:\*\* (.+)$")
RULE_RE = re.compile(r"^-{3,}\s*$")
FENCE_RE = re.compile(r"^\s*(```|~~~)")


@dataclass
class Location:
    path: str
    start: int
    end: int
    text: str  # the backticked span the parser matched, without backticks


def parse_location(line: str) -> Location | None:
    """Return what mole would parse from this line, or None."""
    m = RANGE_RE.search(line)
    if m:
        return Location(m.group(1), int(m.group(2)), int(m.group(3)), m.group(0)[1:-1])
    m = SINGLE_RE.search(line)
    if m:
        n = int(m.group(2))
        return Location(m.group(1), n, n, m.group(0)[1:-1])
    return None


@dataclass
class Header:
    project: str | None = None
    project_line: int | None = None
    agent_range: tuple[int, int] | None = None
    file_value: str | None = None


def read_header(lines: list[str]) -> Header:
    h = Header()
    for i, line in enumerate(lines[:HEADER_SCAN_LINES], start=1):
        if h.project is None:
            m = PROJECT_RE.search(line)
            if m:
                h.project, h.project_line = m.group(1), i
        if h.agent_range is None:
            m = AGENT_RE.match(line)
            if m:
                h.agent_range = (int(m.group(1)), int(m.group(2)))
        if h.file_value is None:
            m = FILE_RE.match(line)
            if m:
                h.file_value = m.group(1).strip()
    return h


def resolve(path: str, project: str | None) -> str | None:
    """Mirror mole's resolution, minus Neovim's cwd (unknown here).

    Absolute and ~ paths are checked as-is; relative paths are checked
    against **Project:**.
    """
    expanded = os.path.expanduser(path)
    if os.path.isabs(expanded):
        return expanded if os.path.isfile(expanded) else None
    if project:
        candidate = os.path.normpath(os.path.join(project, expanded))
        if os.path.isfile(candidate):
            return candidate
    return None


def count_lines(path: str) -> int:
    with open(path, "rb") as f:
        data = f.read()
    if not data:
        return 1  # Neovim shows one empty line for an empty file
    return len(data.splitlines())


@dataclass
class Report:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    stops: int = 0
    user_items: int = 0

    def error(self, lineno: int | None, msg: str) -> None:
        self.errors.append(f"L{lineno}: {msg}" if lineno else msg)

    def warn(self, lineno: int | None, msg: str) -> None:
        self.warnings.append(f"L{lineno}: {msg}" if lineno else msg)


def check(session: Path) -> Report:
    r = Report()
    lines = session.read_text(encoding="utf-8").splitlines()
    h = read_header(lines)

    project = h.project
    if project is None:
        r.error(None, f"no '**Project:** <abs path>' line in the first {HEADER_SCAN_LINES} lines")
    else:
        if project != project.rstrip():
            r.error(h.project_line, "trailing whitespace after the Project path (mole keeps it)")
            project = project.rstrip()
        if not os.path.isabs(project):
            r.error(h.project_line, f"Project path is not absolute: {project!r}")
        elif not os.path.isdir(project):
            r.error(h.project_line, f"Project directory does not exist: {project}")

    agent_max = None
    if h.agent_range is None:
        r.error(None, f"no '**Agent stops:** 1-N' line in the first {HEADER_SCAN_LINES} lines")
    else:
        lo, hi = h.agent_range
        if lo != 1 or hi < 1:
            r.error(None, f"Agent stops range should be 1-N, got {lo}-{hi}")
        agent_max = hi

    if h.file_value and os.path.abspath(os.path.expanduser(h.file_value)) != str(session.resolve()):
        r.warn(None, f"**File:** says {h.file_value}, but this file is {session.resolve()}")

    seen_numbers: dict[int, int] = {}
    sign_index = 0
    in_fence = False

    for lineno, line in enumerate(lines, start=1):
        if FENCE_RE.match(line):
            in_fence = not in_fence
            continue

        loc = parse_location(line)
        canon = CANON_RE.match(line)

        if WRITER_ITEM_RE.match(line) and not loc:
            r.error(lineno, "numbered item has no parsable location (path with ':' or bad line number?)")
            continue
        if not loc:
            continue

        resolved = resolve(loc.path, project)
        if resolved:
            sign_index += 1  # mole numbers signs by resolved annotations, in order

        where = " inside a code block" if in_fence else ""
        if not canon:
            r.error(
                lineno,
                f"false stop{where}: mole parses `{loc.text}` here. Only stop lines may "
                "contain a backticked path:N; write other locations as plain text",
            )
            continue
        if canon.group(2) != loc.text:
            r.error(
                lineno,
                f"mole parses `{loc.text}`, not the stop location `{canon.group(2)}`. "
                "Keep the location the first backtick and remove backticked path:N from the note",
            )
            continue

        n = int(canon.group(1))
        is_agent = agent_max is None or n <= agent_max
        if is_agent:
            r.stops += 1
        else:
            r.user_items += 1

        if n in seen_numbers:
            r.error(lineno, f"item number {n} already used on L{seen_numbers[n]}")
        seen_numbers[n] = lineno

        if is_agent:
            p = loc.path
            if os.path.isabs(p) or p.startswith("~"):
                r.error(lineno, f"agent stop path must be relative to Project: {p}")
            elif p.startswith("./") or p == ".." or p.startswith("../") or "/../" in p:
                r.error(lineno, f"agent stop path must be a plain Project-relative path (no ./ or ..): {p}")

        if not resolved:
            msg = f"file does not resolve: {loc.path}"
            if is_agent:
                r.error(lineno, msg)
            else:
                r.warn(lineno, msg + " (user note; relative to Neovim's cwd at the time)")
        else:
            total = count_lines(resolved)
            if loc.start < 1:
                r.error(lineno, f"start line {loc.start} < 1")
            elif loc.start > total:
                r.error(lineno, f"start line {loc.start} > file length {total}")
            if loc.end < loc.start:
                r.error(lineno, f"end line {loc.end} < start line {loc.start}")
            elif loc.end > total:
                r.error(lineno, f"end line {loc.end} > file length {total}")
            if is_agent and sign_index != n:
                r.warn(lineno, f"item {n} will get sign [{sign_index}]; an earlier stop is missing or extra")

        rest = canon.group(3)
        if NOTE_RE.search(line) is None:
            if re.match(r"^\s*[-–]\s", rest):
                r.error(lineno, "note separator must be ' — ' (U+2014 EM DASH with spaces)")
            elif is_agent:
                r.warn(lineno, "no inline note; the sign will show only '[n] mole'")

    if agent_max is not None:
        agent_numbers = sorted(n for n in seen_numbers if n <= agent_max)
        expected = list(range(1, agent_max + 1))
        if agent_numbers != expected:
            missing = sorted(set(expected) - set(agent_numbers))
            r.error(None, f"Agent stops header says 1-{agent_max}, but stops {missing} are missing")
    if r.stops == 0:
        r.error(None, "no stops found")
    return r


def session_state(lines: list[str]) -> str:
    last = None
    for line in lines:
        m = MARKER_RE.match(line)
        if m:
            last = m.group(1)
    if last == "Resumed":
        return "possibly_active"  # resumed with no later Ended (or Neovim crashed)
    if last == "Ended":
        return "ended"
    return "never_opened"


def feedback(session: Path) -> dict:
    lines = session.read_text(encoding="utf-8").splitlines()
    h = read_header(lines)
    project = h.project.rstrip() if h.project else None
    agent_max = h.agent_range[1] if h.agent_range else 0

    items = []
    current = None

    def close(item):
        if item is None:
            return
        body = item.pop("_body")
        while body and not body[-1].strip():
            body.pop()
        note_lines, snippet_lines, in_fence = [], [], False
        for raw in body:
            text = raw[3:] if raw.startswith("   ") else raw.lstrip()
            if FENCE_RE.match(text):
                in_fence = not in_fence
                continue
            (snippet_lines if in_fence else note_lines).append(text)
        while note_lines and not note_lines[0].strip():
            note_lines.pop(0)
        full_note = "\n".join(([item["inline_note"]] if item["inline_note"] else []) + note_lines).strip()
        item["note"] = full_note
        item["snippet"] = "\n".join(snippet_lines) if snippet_lines else None
        item["answered"] = "**Answer:**" in full_note
        items.append(item)

    for lineno, line in enumerate(lines, start=1):
        canon = CANON_RE.match(line)
        if canon:
            close(current)
            current = None
            n = int(canon.group(1))
            if n <= agent_max:
                continue
            loc = parse_location(line)
            note = NOTE_RE.search(line)
            current = {
                "number": n,
                "line": lineno,
                "location": loc.text if loc else canon.group(2),
                "path": loc.path if loc else None,
                "start": loc.start if loc else None,
                "end": loc.end if loc else None,
                "resolved_path": resolve(loc.path, project) if loc else None,
                "inline_note": note.group(1) if note else None,
                "_body": [],
            }
            continue
        if current is not None:
            if RULE_RE.match(line) or MARKER_RE.match(line) or line.startswith("#"):
                close(current)
                current = None
            else:
                current["_body"].append(line)
    close(current)

    for item in items:
        item.pop("inline_note", None)

    return {
        "session": str(session.resolve()),
        "project": project,
        "agent_stops": h.agent_range[1] if h.agent_range else None,
        "state": session_state(lines),
        "items": items,
        "notes": (
            []
            if h.agent_range
            else ["no '**Agent stops:**' header: every item is treated as a user note"]
        ),
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check", help="lint a session file")
    c.add_argument("file", type=Path)
    c.add_argument("--json", action="store_true", help="machine-readable output")
    f = sub.add_parser("feedback", help="print user notes as JSON")
    f.add_argument("file", type=Path)
    args = ap.parse_args(argv)

    if not args.file.is_file():
        print(f"not a file: {args.file}", file=sys.stderr)
        return 2

    if args.cmd == "feedback":
        print(json.dumps(feedback(args.file), ensure_ascii=False, indent=2))
        return 0

    r = check(args.file)
    if args.json:
        print(json.dumps(r.__dict__, ensure_ascii=False, indent=2))
    else:
        for e in r.errors:
            print(f"ERROR   {e}")
        for w in r.warnings:
            print(f"WARNING {w}")
        status = "FAIL" if r.errors else "OK"
        print(
            f"{status}: {r.stops} agent stops, {r.user_items} user items, "
            f"{len(r.errors)} errors, {len(r.warnings)} warnings"
        )
    return 1 if r.errors else 0


if __name__ == "__main__":
    sys.exit(main())
