#!/usr/bin/env python3
"""Audit [[wiki links]] in an Obsidian vault.

Indexes every note's basename, path suffix and frontmatter aliases; strips
fenced and inline code (so bash tests like [[ -f "$x" ]] are not mistaken for
links); then reports links that resolve to nothing.

Three buckets, because they need different fixes:
  unresolved  - no note matches; a note is genuinely missing
  fuzzy       - matches only after normalisation (.md suffix, ZWNJ, Arabic vs
                Persian letters, path prefix); the link is broken but the
                target exists -> fix the link, do not write a new note
  (resolved)  - silent

Usage:
    python3 link_audit.py [VAULT] [--only PATH ...] [--json] [--all] [--fuzzy]

    VAULT        vault root (default: current directory)
    --only PATH  audit just this file/folder (repeatable)
    --json       machine-readable output
    --all        also inspect code blocks (rarely wanted)
    --fuzzy      print fuzzy matches too (default: only counts)
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

FRONTMATTER = re.compile(r"\A---\n(.*?)\n---", re.S)
WIKILINK = re.compile(r"\[\[([^\]\n]+)\]\]")
FENCE = re.compile(r"^\s*(```|~~~).*?^\s*\1", re.S | re.M)
INLINE_CODE = re.compile(r"`[^`\n]*`")

# Persian/Arabic letters that are visually identical but different codepoints
CHAR_MAP = str.maketrans({
    "ي": "ی", "ك": "ک", "ۀ": "ه", "ة": "ه",
    "أ": "ا", "إ": "ا", "آ": "ا",
    "\u200c": "", "\u200d": "", "\u200e": "", "\u200f": "",
})


def normalise(text: str) -> str:
    """Case/unicode-insensitive comparison key."""
    text = unicodedata.normalize("NFC", text).translate(CHAR_MAP)
    text = text.casefold()
    text = re.sub(r"\.md$", "", text)
    text = re.sub(r"[_\-]+", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def parse_aliases(frontmatter: str) -> list[str]:
    """Handle both `aliases: [a, b]` and the YAML block-list form."""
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


class Index:
    def __init__(self) -> None:
        self.exact: dict[str, Path] = {}
        self.fuzzy: dict[str, Path] = {}
        self.paths: dict[str, Path] = {}

    def add(self, key: str, path: Path, vault: Path) -> None:
        self.exact.setdefault(key.casefold(), path)
        self.fuzzy.setdefault(normalise(key), path)

    def add_path(self, path: Path, vault: Path) -> None:
        rel = str(path.relative_to(vault)).casefold()
        self.paths[rel] = path
        self.paths[re.sub(r"\.md$", "", rel)] = path

    def resolve(self, target: str) -> tuple[str, Path | None]:
        key = target.casefold()
        if key in self.exact:
            return "exact", self.exact[key]
        if key in self.paths:
            return "exact", self.paths[key]
        if key.endswith(".md") and key[:-3] in self.exact:
            return "fuzzy", self.exact[key[:-3]]
        if key in self.paths:
            return "exact", self.paths[key]
        norm = normalise(target)
        if norm in self.fuzzy:
            return "fuzzy", self.fuzzy[norm]
        # path-qualified link: [[folder/note]] or [[folder/note.md]]
        if "/" in key:
            tail = re.sub(r"\.md$", "", key.rsplit("/", 1)[-1])
            if tail in self.exact:
                return "fuzzy", self.exact[tail]
            if normalise(tail) in self.fuzzy:
                return "fuzzy", self.fuzzy[normalise(tail)]
        return "missing", None


def build_index(vault: Path) -> tuple[Index, int]:
    index = Index()
    count = 0
    for path in vault.rglob("*.md"):
        if ".obsidian" in path.parts or ".trash" in path.parts:
            continue
        count += 1
        index.add(path.stem, path, vault)
        index.add_path(path, vault)
        text = path.read_text(encoding="utf-8", errors="replace")
        match = FRONTMATTER.match(text)
        if match:
            for alias in parse_aliases(match.group(1)):
                index.add(alias, path, vault)
    return index, count


def strip_code(text: str) -> str:
    text = FENCE.sub("", text)
    return INLINE_CODE.sub("", text)


def links_in(path: Path, keep_code: bool) -> list[str]:
    text = path.read_text(encoding="utf-8", errors="replace")
    if not keep_code:
        text = strip_code(text)
    found = []
    for raw in WIKILINK.findall(text):
        target = raw.split("|")[0].split("#")[0].split("^")[0].strip()
        if target:
            found.append(target)
    return found


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("vault", nargs="?", default=".")
    parser.add_argument("--only", action="append", default=[])
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--all", action="store_true", dest="keep_code")
    parser.add_argument("--fuzzy", action="store_true", help="list fuzzy matches")
    args = parser.parse_args()

    vault = Path(args.vault).expanduser().resolve()
    if not vault.is_dir():
        print(f"not a directory: {vault}", file=sys.stderr)
        return 2

    index, indexed = build_index(vault)

    if args.only:
        targets: list[Path] = []
        for item in args.only:
            candidate = (vault / item).expanduser()
            if candidate.is_dir():
                targets.extend(candidate.rglob("*.md"))
            elif candidate.is_file():
                targets.append(candidate)
            else:
                print(f"skip (not found): {item}", file=sys.stderr)
        targets = [p for p in targets if ".obsidian" not in p.parts]
    else:
        targets = [p for p in vault.rglob("*.md") if ".obsidian" not in p.parts]

    missing: dict[str, list[str]] = {}
    fuzzy: dict[str, list[dict[str, str]]] = {}

    for path in sorted(targets):
        for target in links_in(path, args.keep_code):
            kind, hit = index.resolve(target)
            rel = str(path.relative_to(vault))
            if kind == "missing":
                missing.setdefault(rel, [])
                if target not in missing[rel]:
                    missing[rel].append(target)
            elif kind == "fuzzy":
                fuzzy.setdefault(rel, [])
                entry = {"link": target, "resolves_to": str(hit.relative_to(vault))}
                if entry not in fuzzy[rel]:
                    fuzzy[rel].append(entry)

    missing = {k: sorted(v) for k, v in missing.items()}
    missing_total = sum(len(v) for v in missing.values())
    fuzzy_total = sum(len(v) for v in fuzzy.values())

    if args.json:
        print(json.dumps({
            "vault": str(vault),
            "notes_scanned": len(targets),
            "indexed": {"notes": indexed, "keys": len(index.exact)},
            "unresolved": missing,
            "fuzzy": fuzzy,
            "totals": {"unresolved": missing_total, "fuzzy": fuzzy_total},
        }, ensure_ascii=False, indent=2))
    else:
        print(f"vault: {vault}")
        print(f"notes scanned: {len(targets)}  (index: {indexed} notes, {len(index.exact)} keys)")
        print(f"unresolved: {missing_total} in {len(missing)} notes")
        print(f"fuzzy (target exists, link is broken): {fuzzy_total} in {len(fuzzy)} notes")
        if missing:
            print("\n-- unresolved --")
            for note, links in missing.items():
                print(f"\n  {note}")
                for link in links:
                    print(f"    - [[{link}]]")
        if args.fuzzy and fuzzy:
            print("\n-- fuzzy --")
            for note, entries in fuzzy.items():
                print(f"\n  {note}")
                for e in entries:
                    print(f"    ~ [[{e['link']}]] -> {e['resolves_to']}")

    return 0 if not missing and not fuzzy else 1


if __name__ == "__main__":
    raise SystemExit(main())
