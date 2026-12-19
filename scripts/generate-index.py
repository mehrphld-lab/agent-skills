#!/usr/bin/env python3
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
SKILLS_ROOT = ROOT / "skills"
CATEGORIES = [
    "ai", "backend", "frontend", "devops", "testing", "data",
    "design", "docs", "productivity", "research", "security", "meta",
]
START = "<!-- SKILLS-INDEX:START -->"
END = "<!-- SKILLS-INDEX:END -->"


def parse_frontmatter(path: Path) -> tuple[str, str, str]:
    text = path.read_text(encoding="utf-8", errors="replace")
    name = path.parent.name
    description = ""
    category = ""
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) >= 3:
            for line in parts[1].splitlines():
                if ":" not in line:
                    continue
                key, value = line.split(":", 1)
                value = value.strip().strip("\"'")
                if key.strip() == "name":
                    name = value
                elif key.strip() == "description":
                    description = value
                elif key.strip() == "category":
                    category = value
    return name, description or "Description unavailable.", category


def one_line(text: str, limit: int = 180) -> str:
    text = " ".join(text.split()).replace("|", "\\|")
    return text if len(text) <= limit else text[:limit - 1].rstrip() + "..."


def build_index() -> str:
    lines = [START]
    for category in CATEGORIES:
        lines.extend([f"### {category}", "", "| Skill | Description | Path |", "|---|---|---|"])
        skill_dir = SKILLS_ROOT / category
        rows = []
        if skill_dir.exists():
            for skill_md in sorted(skill_dir.glob("*/SKILL.md")):
                name, description, _ = parse_frontmatter(skill_md)
                path = skill_md.relative_to(ROOT).as_posix()
                rows.append((name, one_line(description), path))
        for name, description, path in rows:
            lines.append(f"| {name.replace('|', '\\|')} | {description} | `{path}` |")
        lines.append("")
    lines.append(END)
    return "\n".join(lines).rstrip()


def main() -> int:
    check = "--check" in sys.argv
    if not README.exists():
        print("README.md not found", file=sys.stderr)
        return 2
    current = README.read_text(encoding="utf-8")
    if START not in current or END not in current:
        print("README skill-index markers not found", file=sys.stderr)
        return 2
    before, separator, rest = current.partition(START)
    _, end_separator, after = rest.partition(END)
    if not separator or not end_separator:
        print("README skill-index markers are malformed", file=sys.stderr)
        return 2
    generated = build_index()
    updated = before + generated + after
    if check:
        if updated != current:
            print("README skills index is out of date", file=sys.stderr)
            return 1
        print("README skills index is up to date")
        return 0
    if updated != current:
        README.write_text(updated, encoding="utf-8")
        print("README skills index regenerated")
    else:
        print("README skills index unchanged")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
