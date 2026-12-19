#!/usr/bin/env python3
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parent.parent
CATEGORIES = [
    "dev",
    "ai",
    "design",
    "docs",
    "data",
    "research",
    "productivity",
    "meta",
    "security",
    "operations",
]


def parse_skill(path: Path) -> tuple[str, str]:
    text = path.read_text(encoding="utf-8", errors="replace")
    name = path.parent.name
    description = ""

    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) >= 3:
            frontmatter = parts[1]
            name_match = re.search(r"^name:\s*(.+?)\s*$", frontmatter, re.M | re.I)
            desc_match = re.search(
                r"^description:\s*(.*?)(?=\n[A-Za-z][\w-]*:|\Z)",
                frontmatter,
                re.M | re.S | re.I,
            )
            if name_match:
                name = name_match.group(1).strip().strip("\"'")
            if desc_match:
                description = " ".join(desc_match.group(1).strip().split())

    if not description:
        description = "Frontmatter missing or incomplete."
    return name, description


def one_line(text: str, limit: int = 180) -> str:
    text = " ".join(text.split()).replace("|", "\\|")
    if len(text) <= limit:
        return text
    return text[: limit - 1].rstrip() + "..."


def skill_rows(category: str) -> list[tuple[str, str, str]]:
    rows = []
    category_dir = ROOT / category
    for path in sorted(category_dir.rglob("SKILL.md")):
        if ".git" in path.parts:
            continue
        name, description = parse_skill(path)
        display_path = path.relative_to(ROOT).as_posix()
        rows.append((name, one_line(description), display_path))
    return rows


def main() -> None:
    counts = {category: len(skill_rows(category)) for category in CATEGORIES}

    lines = [
        "# Agent Skills",
        "",
        "This repository contains a curated, domain-organized collection of agent skills.",
        "Each skill is a folder or submodule containing a `SKILL.md` entry point plus any",
        "scripts, references, or assets required by that skill.",
        "",
        "## Repository structure",
        "",
        "```text",
        "skills/",
    ]
    for category in CATEGORIES:
        lines.append(f"├── {category}/  ({counts[category]} skills)")
    lines.append("```")
    lines.extend(["", "## Skills index", ""])

    for category in CATEGORIES:
        rows = skill_rows(category)
        lines.extend(
            [
                f"### {category}",
                "",
                "| Skill | Description | Path |",
                "|---|---|---|",
            ]
        )
        for name, description, path in rows:
            lines.append(f"| {name.replace('|', '\\|')} | {description} | `{path}` |")
        lines.append("")

    lines.extend(
        [
            "## Usage",
            "",
            "Open or load a skill from its `SKILL.md` path using the agent tool or skill",
            "loader that you use. The repository does not include a common installer; for",
            "example:",
            "",
            "```text",
            "Load: dev/rust-patterns/SKILL.md",
            "```",
            "",
            "Repository entries that are Git submodules must be initialized and updated",
            "before their nested skill files are available.",
            "",
            "## Skill anatomy",
            "",
            "A skill directory is expected to contain:",
            "",
            "```text",
            "skill-name/",
            "├── SKILL.md",
            "├── scripts/       optional",
            "├── references/    optional",
            "└── assets/        optional",
            "```",
            "",
            "`SKILL.md` should start with YAML frontmatter containing at least:",
            "",
            "```yaml",
            "---",
            "name: skill-name",
            "description: One-line description of what the skill does.",
            "---",
            "```",
            "",
            "## Contributing and maintenance",
            "",
            "- Place each skill in exactly one primary domain category.",
            "- Use lowercase kebab-case for skill and category directory names.",
            "- Preserve existing names and assets unless a move breaks a relative reference.",
            "- Keep `SKILL.md` frontmatter intact and add it when a skill is missing it.",
            "- Update the index by running:",
            "",
            "```bash",
            "python3 scripts/generate-index.py",
            "```",
            "",
            "The generator scans every `SKILL.md` and rebuilds the category tables from",
            "frontmatter. Commit the generated `README.md` together with skill moves or",
            "frontmatter updates.",
            "",
        ]
    )

    (ROOT / "README.md").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
