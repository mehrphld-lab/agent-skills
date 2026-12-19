---
name: doc-structure-mindmap
description: Turn PDFs/docs into structured mind maps (Markdown + self-contained HTML) and restructure messy Markdown files in place. Use when asked to mind-map a book/PDF, extract key commands/tips, or clean up and structure a .md file.
metadata:
  version: 1.0.0
  origin: custom
category: docs
---

# Doc Structure Mindmap

Turn source documents into navigable knowledge: mind maps from PDFs, and clean structure for messy Markdown.

## When to Activate

- User points to a PDF/book (`~/Books/*.pdf`) and wants a mind map in `~/Documents/`
- User points to a messy `.md` file and wants better structure, saved in place
- User wants key commands, tricks, and tips extracted from a long document
- User wants an interactive HTML map (search, expand/collapse, print)

## Workflow A — PDF/Doc → Mind Map

### 1. Locate + inspect source
- Verify paths with `ls -lh <pdf> <outdir>`; check page count via `pdfinfo` or `pdftotext`.
- Extract text once: `pdftotext -layout <pdf> /tmp/<name>.txt`, then `wc -l` + `head` to confirm.
- Get the structure: read the Contents/TOC pages (usually first 5–10% of extracted text).

### 2. Sample load-bearing content
- Don't read all 166 pages into context. `grep`/slice key sections (tips chapters, execution order, security, advanced tricks).
- Identify 5–8 top-level branches (e.g. Querying / Joins / Writing / Schema / Functions / Safety).
- Collect concrete patterns: one-liner commands, pitfalls, dialect differences.

### 3. Write Markdown mind map
- Path: `~/Documents/<source>-mindmap.md`.
- Required sections:
  1. Title + source path + page/chapter count + date
  2. Usage note (Markmap-compatible)
  3. `mermaid mindmap` code block (one root, 5–8 branches)
  4. Hierarchical sections per branch with `code` patterns + Tip/Warn callouts
  5. Cheat-sheet table (Task → Pattern)
  6. Source map (PDF chapters → branches)
- Prefer explicit commands over prose. Keep file < ~15KB.

### 4. Write self-contained HTML map
- Path: `~/Documents/<source>-mindmap.html`. No CDN dependencies.
- Layout: header + toolbar (search input, Expand all, Collapse) + `<section class="branch">` per branch with nested `<details>` per topic.
- Features: search highlights + auto-opens matches, print CSS, `code`/`pre` styling.
- Verify: `python3 -c "import html.parser; ...feed(open(...).read())"` must print ok.

### 5. Verify
- `ls -lh ~/Documents/<source>-mindmap.*`, `wc -l` the `.md`, parse-check the `.html`.

## Workflow B — Restructure a .md File In Place

### 1. Read first
- Always `Read` the target file fully before editing. Note its language (e.g. Persian) and preserve it.

### 2. Restructure, don't rewrite meaning
- Add: `# Title`, `> intro quote`, `---` dividers.
- Group flat bullets into numbered sections with `##`/`###` (e.g. principles → question groups → template → checklist).
- Convert flat questions to `- [ ]` checklists; long prose to `| col | col |` tables where it aids scanning.
- Add a reusable template block (```markdown fenced) + a short quality checklist + one closing tip.
- Keep the user's original wording/ideas; only add scaffolding.

### 3. Save in place
- Overwrite the same file path via `Write` (allowed only after `Read`). Never create a copy unless asked.

## Conventions

- Outputs for Workflow A: paired `.md` + `.html` with matching basenames in `~/Documents/`.
- Outputs for Workflow B: in-place edit, no new files.
- Response style: short confirmation with file paths, sizes, and branch/section list. No fluff.

## Anti-Patterns

- Don't dump the whole PDF into context; sample TOC + tips sections.
- Don't create CDN-dependent HTML; must work offline from `file://`.
- Don't change the document's language or drop user content when restructuring.
- Don't create new files for Workflow B; edit in place.
