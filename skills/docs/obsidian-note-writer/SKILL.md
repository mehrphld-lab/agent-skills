---
name: obsidian-note-writer
description: Write, structure, and create Markdown notes that adhere to the user's specific Obsidian vault structure, PARA convention, YAML frontmatter properties, and bi-directional WikiLinking rules. Use this skill whenever the user asks to create a note, write an article, document a technical concept, summarize a book, or capture an idea destined for their Obsidian vault, even if they don't explicitly name Obsidian.
category: docs
---

# Obsidian Note Writer & Knowledge Architect

An expert skill for authoring and synthesizing structured notes tailored specifically to the user's personal Obsidian vault (`/Users/mac/Notes/MEHR`).

## 1. Operating Objectives

When invoked to produce notes:
1. **Targeted Routing**: Identify the precise subfolder according to vault taxonomy.
2. **Standardized Properties**: Inject clean YAML frontmatter with tags, status, timestamps, and aliases.
3. **Networked Thought**: Connect notes to existing Maps of Content (MOCs) and related concept notes via bi-directional `[[WikiLinks]]`.
4. **Pedagogical Voice**: Preserve the user's bilingual mental model (Persian/English), structuring notes with conceptual analogies, breakdowns, and practical contexts.

---

## 2. Vault Taxonomy & Routing Directory

All notes belong to one of the canonical root folders:

| Domain | Target Folder Path | Content Types |
| :--- | :--- | :--- |
| **Cisco & Networking** | `002- Computer Since/01- Network & Telecommunications/CISCO/` | CCNA, CCNP, STP, VLAN, OSPF, Hardware, Troubleshooting |
| **Algorithms** | `002- Computer Since/00- Algorithms/` | Grokking algorithms, Big-O, sorting, search, complexity |
| **Systems & Code** | `002- Computer Since/02- Systems & Code/` | Python, Linux, Web dev, architecture, bash scripts |
| **AI & Machine Learning** | `002- Computer Since/04- AI-ML/` | Models, prompting, neural nets, pipelines |
| **Philosophy & Mind** | `001- MATHEMATICS & PHYSICS/تفکر/` | Philosophy of numbers, Democritus, ontology, mental models |
| **Mathematics Core** | `001- MATHEMATICS & PHYSICS/00- مباحث/` | Basic math, logarithms, absolute value, equations |
| **SuperMind & AI Systems** | `000- INBOX/04- IDEAS/SUPER MIND/` | Prompt systems, memory dashboards, self-planning, reflections |
| **Languages** | `006- English/` | Vocabulary, speaking phrases, grammar patterns |
| **Psychology** | `004- Psychology/` | Human behavior, cognitive models |

---

## 3. Mandatory Note Anatomy

Every note generated must follow this 4-part structure:

### Part 1: YAML Frontmatter (Properties)
```yaml
---
created: YYYY-MM-DD
updated: YYYY-MM-DD
title: "Note Title"
tags:
  - topic/<domain>
  - type/literature
  - status/evergreen
status: evergreen
aliases:
  - "Alternative Title or Acronym"
---
```

*Status options:* `fleeting` (raw thought), `literature` (summary of external source), `evergreen` (mature synthesized idea), `moc` (index hub).

### Part 2: Definition & Core Analogy
- Brief 2-3 sentence definition.
- A physical or architectural analogy to anchor intuition (e.g., comparing algorithms to factory assembly lines, or VLANs to apartment building partitions).

### Part 3: Deep Dive / Technical Breakdown
- Clear hierarchical headers (`##`, `###`).
- Bullet points, tables, code snippets, or configuration commands.
- Use explicit `[[WikiLinks]]` for referenced concepts on their first occurrence.

### Part 4: The Garden Footer (Related Notes)
Always append this block at the end of the note:
```markdown
---
## 🔗 Related Notes
- [[MOC - <Relevant Hub>]] — Primary domain index
- [[<Sibling Concept 1>]] — Why this note relates
- [[<Sibling Concept 2>]] — Why this note relates
```

---

## 4. Canonical MOC Reference Map

When adding relations, always tie back to at least one parent MOC:
- **Networking/Cisco:** `[[MOC - Cisco CCNA]]`
- **Computing/Software:** `[[MOC - Computer Science]]`
- **Philosophy/Thinking:** `[[MOC - Philosophical Thinking]]`
- **AI/Meta-learning:** `[[MOC - SuperMind System]]`

---

## 5. Output Delivery Protocol

When creating notes:
1. State the **Recommended File Path** relative to the vault root (e.g., `002- Computer Since/01- Network & Telecommunications/CISCO/CCNA/OSPF Area Types.md`).
2. Provide the complete Markdown code block ready to save or save it directly using the file tools if instructed.
