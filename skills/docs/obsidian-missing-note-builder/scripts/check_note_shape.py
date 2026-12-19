#!/usr/bin/env python3
"""Check that a markdown file matches the vault's structural contract.

Two modes:

  document mode (default)
      * code fences balanced
      * frontmatter, if present, is structurally sane
      * required sections present (--require)
      * prints the heading outline (--outline)
    Use for SKILL.md, MOCs, reference docs.

  note mode (--note)
      * everything above, plus
      * frontmatter is mandatory
      * created / updated / title are present
    Use for vault notes before reporting them as done.

Usage:
    python3 check_note_shape.py FILE.md [FILE.md ...] \
        [--note] [--require "## منابع بنیادین,## 🔗 Related Notes"] [--outline]

Exit code 0 = all checks pass, 1 = at least one failure.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)
KEY_LINE = re.compile(r"^\s*[A-Za-z_][\w-]*:")      # allows nested maps
LIST_LINE = re.compile(r"^\s*- ")                    # allows nested lists
REQUIRED_NOTE_KEYS = ("created", "updated", "title")


def check_frontmatter(text: str, require_block: bool) -> tuple[list[str], list[str]]:
    problems: list[str] = []
    keys: list[str] = []

    match = FRONTMATTER.match(text)
    if not match:
        if require_block:
            problems.append("no frontmatter block at top of file")
        return problems, keys

    block = match.group(1)
    if "\t" in block:
        problems.append("frontmatter contains a tab character")

    for number, line in enumerate(block.splitlines(), 1):
        if not line.strip():
            continue
        if KEY_LINE.match(line):
            keys.append(line.split(":", 1)[0].strip())
            continue
        if LIST_LINE.match(line):
            continue
        problems.append(f"frontmatter line {number} is neither key nor list item: {line[:50]!r}")

    if require_block:
        for key in REQUIRED_NOTE_KEYS:
            if key not in keys:
                problems.append(f"missing recommended key: {key}")

    return problems, keys


def check_fences(text: str) -> list[str]:
    fences = len(re.findall(r"^\s*```", text, re.M))
    if fences % 2:
        return [f"unbalanced code fences ({fences} found)"]
    return []


def outline(text: str) -> list[str]:
    body = FRONTMATTER.sub("", text)
    return [line for line in body.splitlines() if re.match(r"^#{1,3} ", line)]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("files", nargs="+")
    parser.add_argument("--note", action="store_true",
                        help="vault-note mode: frontmatter and created/updated/title required")
    parser.add_argument("--require", default="",
                        help="comma-separated headings that must appear verbatim")
    parser.add_argument("--outline", action="store_true", help="print heading outline")
    args = parser.parse_args()

    required = [item.strip() for item in args.require.split(",") if item.strip()]
    failed = False

    for item in args.files:
        path = Path(item).expanduser()
        if not path.is_file():
            print(f"✗ {item}: not a file")
            failed = True
            continue

        text = path.read_text(encoding="utf-8", errors="replace")
        problems, keys = check_frontmatter(text, require_block=args.note)
        problems += check_fences(text)
        problems += [f"missing required section: {h}" for h in required if h not in text]

        label = "note" if args.note else "doc"
        if problems:
            failed = True
            print(f"✗ {path.name} ({label})")
            for problem in problems:
                print(f"    - {problem}")
        else:
            suffix = f"  (keys: {', '.join(keys)})" if keys else ""
            print(f"✓ {path.name} ({label}){suffix}")

        if args.outline:
            for heading in outline(text):
                print(f"      {heading}")

    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
