#!/usr/bin/env python3
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
SKILLS_ROOT = ROOT / "skills"
CATEGORIES = {
    "ai", "backend", "frontend", "devops", "testing", "data",
    "design", "docs", "productivity", "research", "security", "meta",
}


def parse_frontmatter(path: Path):
    text = path.read_text(encoding="utf-8", errors="replace")
    if not text.startswith("---"):
        return None, "missing YAML frontmatter"
    parts = text.split("---", 2)
    if len(parts) < 3:
        return None, "unterminated YAML frontmatter"
    fm = parts[1]
    if "\t" in fm:
        return None, "tabs are not allowed in YAML frontmatter"
    fields = {}
    for line in fm.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.startswith((" ", "\t")):
            continue
        if ":" not in line:
            return None, f"invalid YAML line: {line}"
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        if not key:
            return None, "empty YAML key"
        if key in fields:
            return None, f"duplicate YAML key: {key}"
        fields[key] = value.strip("\"'")
    return fields, None


def main() -> int:
    errors = []
    skill_files = sorted(p for p in SKILLS_ROOT.rglob("SKILL.md") if ".git" not in p.parts)
    names = {}

    for skill_md in skill_files:
        rel = skill_md.relative_to(SKILLS_ROOT)
        if len(rel.parts) != 3 or rel.parts[2] != "SKILL.md":
            errors.append(f"{skill_md}: skill must be directly under skills/<category>/<skill-name>/")
            continue
        category = rel.parts[0]
        folder = rel.parts[1]
        if category not in CATEGORIES:
            errors.append(f"{skill_md}: unknown category '{category}'")
        fields, error = parse_frontmatter(skill_md)
        if error:
            errors.append(f"{skill_md}: {error}")
            continue
        name = fields.get("name", "")
        description = fields.get("description", "")
        field_category = fields.get("category", "")
        if not name:
            errors.append(f"{skill_md}: name is empty")
        elif name != folder:
            errors.append(f"{skill_md}: name '{name}' does not match folder '{folder}'")
        if not description:
            errors.append(f"{skill_md}: description is empty")
        if not field_category:
            errors.append(f"{skill_md}: category is missing")
        elif field_category != category:
            errors.append(f"{skill_md}: category '{field_category}' does not match '{category}'")
        names.setdefault(name, []).append(str(skill_md.relative_to(ROOT)))

    for name, paths in names.items():
        if name and len(paths) > 1:
            errors.append(f"duplicate skill name '{name}': " + ", ".join(paths))

    if not skill_files:
        errors.append("no SKILL.md files found")
    if errors:
        print("Validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"Validation passed: {len(skill_files)} skills")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
