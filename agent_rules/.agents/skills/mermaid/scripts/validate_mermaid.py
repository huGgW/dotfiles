#!/usr/bin/env python3
"""Validate Mermaid diagrams by rendering them with mermaid-cli (mmdc).

Accepts `.mmd` files and Markdown files. For Markdown, every fenced
```mermaid block is extracted and validated separately. A block preceded by an
HTML comment `<!-- mermaid-validate: skip -->` is skipped (use it for examples
that intentionally show broken syntax).

Exit status is 0 when every diagram renders, 1 otherwise.

Environment:
  MMDC           mmdc command to use (default: `mmdc` on PATH, else
                 `npx -y @mermaid-js/mermaid-cli`).
  MMDC_BROWSER   Chrome/Chromium executable for puppeteer. When unset and
                 mmdc cannot find its bundled headless browser, a system
                 Chrome/Chromium is used if one is found.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

FENCE_RE = re.compile(r"^(\s*)(`{3,}|~{3,})\s*mermaid\s*$")
SKIP_MARK = "mermaid-validate: skip"
SYSTEM_BROWSERS = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/usr/bin/google-chrome",
    "/usr/bin/chromium",
    "/usr/bin/chromium-browser",
]


def extract_blocks(path: Path) -> list[tuple[int, str, bool]]:
    """Return (start_line, source, skipped) for each mermaid block."""
    if path.suffix in {".mmd", ".mermaid"}:
        return [(1, path.read_text(encoding="utf-8"), False)]

    blocks: list[tuple[int, str, bool]] = []
    lines = path.read_text(encoding="utf-8").splitlines()
    i = 0
    while i < len(lines):
        match = FENCE_RE.match(lines[i])
        if not match:
            i += 1
            continue
        indent, fence = match.group(1), match.group(2)
        prev = next((l for l in reversed(lines[:i]) if l.strip()), "")
        skipped = SKIP_MARK in prev
        start = i + 1
        body: list[str] = []
        i += 1
        while i < len(lines) and not lines[i].strip().startswith(fence):
            line = lines[i]
            body.append(line[len(indent):] if line.startswith(indent) else line)
            i += 1
        blocks.append((start + 1, "\n".join(body) + "\n", skipped))
        i += 1
    return blocks


def mmdc_command() -> list[str]:
    if os.environ.get("MMDC"):
        return shlex.split(os.environ["MMDC"])
    if shutil.which("mmdc"):
        return ["mmdc"]
    return ["npx", "-y", "@mermaid-js/mermaid-cli"]


def puppeteer_config(tmp: Path, browser: str | None) -> Path | None:
    if not browser:
        return None
    config = tmp / "puppeteer.json"
    config.write_text(json.dumps({"executablePath": browser, "headless": "new"}))
    return config


def system_browser() -> str | None:
    return next((b for b in SYSTEM_BROWSERS if Path(b).exists()), None)


def render(cmd: list[str], source: str, tmp: Path, pconf: Path | None) -> str | None:
    """Render one diagram. Return None on success or the error text."""
    src = tmp / "diagram.mmd"
    src.write_text(source, encoding="utf-8")
    args = [*cmd, "-q", "-i", str(src), "-o", str(tmp / "diagram.svg")]
    if pconf:
        args += ["-p", str(pconf)]
    result = subprocess.run(args, capture_output=True, text=True)
    if result.returncode == 0:
        return None
    err = (result.stderr or result.stdout).strip()
    return "\n".join(err.splitlines()[:8])


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("paths", nargs="+", type=Path, help=".md or .mmd files")
    args = parser.parse_args()

    cmd = mmdc_command()
    failures = 0
    total = 0
    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        pconf = puppeteer_config(tmp, os.environ.get("MMDC_BROWSER"))
        for path in args.paths:
            for line, source, skipped in extract_blocks(path):
                label = f"{path}:{line}"
                if skipped:
                    print(f"SKIP {label}")
                    continue
                total += 1
                error = render(cmd, source, tmp, pconf)
                if error and pconf is None and "Could not find" in error:
                    # The bundled headless browser is missing or a different
                    # version; fall back to a system Chrome for the rest.
                    pconf = puppeteer_config(tmp, system_browser())
                    if pconf:
                        error = render(cmd, source, tmp, pconf)
                if error is None:
                    print(f"OK   {label}")
                else:
                    failures += 1
                    print(f"FAIL {label}\n{error}\n")
    print(f"\n{total - failures}/{total} diagrams rendered")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
