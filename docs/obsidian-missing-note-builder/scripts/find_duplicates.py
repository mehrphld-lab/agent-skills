#!/usr/bin/env python3
"""Find notes that already cover a subject under a different name.

Run this BEFORE creating any note. It answers three questions per term:
  1. does a file name match?
  2. does a frontmatter alias match?
  3. how often is the term mentioned inside other notes (and where)?

Usage:
    python3 find_duplicates.py [VAULT] TERM [TERM ...] [--min-hits N] [--json]

    VAULT        vault root (default: current directory)
    TERM         subject words to search (any language: English, Persian, ...)
    --min-hits   body mentions needed to list a file (default 2)
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

FRONTMATTER = re.compile(r"\A---\n(.*?)\n---", re.S)


def parse_aliases(frontmatter: str) -> list[str]:
    aliases: list[str] = []
    inline = re.search(r"^aliases:\s*\[(.*?)\]\s*$", frontmatter, re.M)
    if inline:
        for item in inline.group(1).split(","):
            item = item.strip().strip("\"'")
            if item:
                aliases.append(item)
        return aliases
    block = re.search(r"^aliases:\s*$\n((?:[ \t]+-.*\n?)+)", frontmatter, re.M)
    if block:
        for line in block.group(1).splitlines():
            item = line.strip().lstrip("-").strip().strip("\"'")
            if item:
                aliases.append(item)
    return aliases


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("vault", nargs="?", default=".")
    parser.add_argument("terms", nargs="+")
    parser.add_argument("--min-hits", type=int, default=2)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    vault = Path(args.vault).expanduser().resolve()
    if not vault.is_dir():
        print(f"not a directory: {vault}", file=sys.stderr)
        return 2

    terms = [t.lower() for t in args.terms]
    notes = [p for p in vault.rglob("*.md") if ".obsidian" not in p.parts]

    results = {
        "filename_matches": {},   # term -> [paths]
        "alias_matches": {},      # term -> [{alias, path}]
        "body_matches": {},       # term -> [{path, hits}]
    }

    for term in terms:
        results["filename_matches"][term] = [
            str(p.relative_to(vault)) for p in notes if term in p.stem.lower()
        ]
        results["alias_matches"][term] = []
        results["body_matches"][term] = []

    for path in notes:
        text = path.read_text(encoding="utf-8", errors="replace")
        lowered = text.lower()
        match = FRONTMATTER.match(text)
        aliases = parse_aliases(match.group(1)) if match else []

        for term in terms:
            for alias in aliases:
                if term in alias.lower():
                    results["alias_matches"][term].append(
                        {"alias": alias, "path": str(path.relative_to(vault))}
                    )
            hits = lowered.count(term)
            if hits >= args.min_hits:
                results["body_matches"][term].append(
                    {"path": str(path.relative_to(vault)), "hits": hits}
                )

    for term in terms:
        results["body_matches"][term].sort(key=lambda r: -r["hits"])

    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
        return 0

    for term in terms:
        print(f"\n=== {term} ===")

        files = results["filename_matches"][term]
        print("  filename:" + (" (none)" if not files else ""))
        for f in files:
            print(f"    ✓ {f}")

        aliases = results["alias_matches"][term]
        print("  alias:" + (" (none)" if not aliases else ""))
        for a in aliases:
            print(f"    ✓ \"{a['alias']}\" -> {a['path']}")

        bodies = results["body_matches"][term][:10]
        print(f"  mentioned in body (>= {args.min_hits} hits):" + (" (none)" if not bodies else ""))
        for b in bodies:
            print(f"    · {b['hits']:3d}× {b['path']}")

    print("\nDecision reminder:")
    print("  filename/alias hit  → link it, or add the missing alias. Do NOT create.")
    print("  hub note covers 20% → create beside it, link both ways.")
    print("  only body mentions  → create.")
    print("  personal/dated note → ignore.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
