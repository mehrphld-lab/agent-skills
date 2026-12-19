---
name: obsidian-missing-note-builder
description: Build out the notes a vault links to but never wrote. Use when [[wiki links]] point to non-existent notes, when a MOC or index references unwritten subjects, or when asked to "create the missing notes", "fill the broken links", or "expand this cluster into real notes". Resolves duplicates under different names BEFORE creating anything, matches the vault's own template and language, wires the new notes into MOCs, and verifies every link resolves. Obsidian/PKM-specific; not for general coding.
metadata:
  origin: local
  applies_to: obsidian-vaults
category: docs
---

# Obsidian Missing-Note Builder

Turn dead `[[links]]` into real notes **without duplicating knowledge that already exists** and **without inventing a second structure**.

The failure mode this skill exists to prevent: an agent sees `[[Docker]]` is missing, writes a generic 300-word Docker note, while the vault already has `🎭 Virtualization.md` covering containers, plus a differently-named note in another language. Result: three half-notes instead of one good one.

## Non-negotiables

1. **Back up first.** Vault is user data. Make a tarball outside the vault before writing.
2. **Dedupe before create.** No note is written until the search in Phase 2 has run for that exact subject.
3. **Never invent top-level structure.** Place notes inside the taxonomy that already exists.
4. **Copy the vault's template, not your default template.** Frontmatter keys, heading language, callout types, section order — all inherited from siblings.
5. **Every created link must resolve at the end.** Run the audit in Phase 7; do not report success without it.
6. **Report what you did not touch.** Pre-existing broken links are findings, not chores.

## Phase 0 — Backup

```bash
cd "$VAULT"
TS=$(date +%Y%m%d-%H%M%S)
tar -czf "$TMPDIR/VAULT-backup-$TS.tar.gz" --exclude='.obsidian' .
ls -lh "$TMPDIR/VAULT-backup-$TS.tar.gz"
```

## Phase 1 — Harvest the missing links

Scope the work to a seed: one note, one folder, or one MOC.

```bash
python3 scripts/link_audit.py "$VAULT" --only "path/to/Seed Note.md"
```

Read the seed note and list every `[[link]]`. For each, record why it is referenced (what section, what claim) — that becomes the note's brief.

## Phase 2 — Dedupe (mandatory, per subject)

```bash
python3 scripts/find_duplicates.py "$VAULT" Docker container کانتینر virtualization
```

Classify every candidate before deciding:

| Finding | Verdict | Action |
|---|---|---|
| File named exactly `Docker.md` | already exists | link only; fix nothing |
| File with `Docker` in `aliases:` | exists under another name | link with display text `[[file-stem\|Docker]]`, or add the alias to that file's frontmatter |
| Different language (`Docker.md` vs `داکر.md` vs `کانتینر.md`) | exists | link the existing one; do not create a translation twin |
| Folder hub note covers the subject at 20% | partial | **still create**, but link hub ↔ new note both ways |
| Only passing mentions inside other notes | not a note | create |
| Personal/dated note (`Raysa ... Linux.md`, daily note) | not a reference note | ignore; never merge personal notes |
| Two files with the same basename in different folders | ambiguity | do not add a third; report it and pick the canonical one |

Two rules that matter more than they look:

- **Alias beats new file.** Adding `"REST API"` to an existing `rest-api.md` frontmatter resolves `[[REST API]]` forever, with zero content duplication.
- **Hub beats duplicate.** If `🎭 Virtualization.md` already explains containers, the new `Docker.md` must go *beside* it and link both ways — not restate it.

### Trust the `fuzzy` bucket, not your eyes

The audit separates two things that look identical in Obsidian's graph view:

| Bucket | Meaning | Fix |
|---|---|---|
| `unresolved` | nothing in the vault matches | maybe create a note |
| `fuzzy` | the note **exists**, the link text doesn't match it | add an alias, or retarget the link. **Never create** |

Fuzzy hits are produced by `.md` suffixes, `folder/note` partial paths, `_` vs `-` vs space, Persian/Arabic lookalike letters (`ي`/`ی`, `ك`/`ک`, `آ`/`ا`) and ZWNJ differences. All are link defects, not missing knowledge.

```bash
python3 scripts/link_audit.py "$VAULT" --fuzzy      # show them
```

Two cases to leave alone: `[[note.md]]` and `[[subfolder/note]]` already resolve in Obsidian — the audit flags them, but they are not broken. Fix only what Obsidian actually fails to resolve (dotted names, lookalike characters, hyphen/space drift).

Before writing any note, run the audit on the whole vault once. If a subject appears in `fuzzy`, the correct action is an alias, and the note count stays the same.

## Phase 3 — Choose placement from the existing tree

```bash
find "$VAULT" -maxdepth 2 -type d -not -path '*/.obsidian*' | sort
ls "$VAULT/002- Computer Since"/*/ | head -40   # look at sibling naming
```

Decide with this order:

1. **Sibling of the closest existing note** with the same kind of subject (`Python.md` sits at `02- Systems & Code/`, so `Bash.md` does too).
2. **Existing topical subfolder** (`LINUX/`, `Virtualization/`, `api-crash-course/`).
3. **The cluster that references it** when the subject is a foundation of that cluster (control theory lives in the automation folder because that is what consumes it).
4. **Never** a new numbered top-level folder unless the user asked for one.

State the rationale in one line per note in the final report.

## Phase 4 — Extract the house template

Read two or three sibling notes, then write down:

```bash
sed -n '1,40p' "$VAULT/002- Computer Since/03- Data Structures/Hash Table.md"
sed -n '1,30p' "$VAULT/002- Computer Since/06- Automation/Automation Engineering.md"
```

Capture:

- **Frontmatter keys actually used** — `created`, `updated`, `title`, `tags` (list vs inline), `status`, `aliases`, `difficulty`, `up`, plus domain keys like `primary_languages` / `mathematical_prerequisites`. Reuse; do not add keys nobody uses.
- **Language and voice** — if the seed note is Persian with English technical terms, write Persian with English technical terms. Mixed-language vaults: match the seed, not the majority.
- **Heading skeleton** — numbered Persian/English sections, `> [!abstract]` opener, `> [!warning]` in the evaluation section, code workshop, challenge, `## منابع بنیادین`, `## 🔗 Related Notes` footer.
- **Link footer format** — `- [[Note]] — short reason it relates`.

`references/note-template.md` holds a generic version of this skeleton; adapt, never paste blindly.

## Phase 5 — Write the notes

Depth bar per note (a note that fails this is not done):

- **Problem section** — what breaks without this concept, concretely.
- **Mechanism section** — how it actually works, with a diagram in a fenced block and a table of components.
- **Analogy + its limit** — the limit is mandatory; analogies without limits teach wrong intuitions.
- **Engineering evaluation** — `> [!warning]` with 5–8 real anti-patterns and a decision table.
- **Code workshop** — runnable, with the two or three engineering lessons annotated.
- **Challenge** — 5–7 questions that force design decisions, not recall.
- **Sources** — only real books/man pages you are confident exist. No invented citations, no fake page numbers.

Technical accuracy rules:

- Numbers must be right (signal numbers, exit codes, status codes, port defaults).
- Distinguish "guaranteed" from "usual" (e.g. at-least-once is reality; end-to-end exactly-once is not).
- Mark uncertainty in the text rather than smoothing it over.
- Cross-link to the seed note and to the cluster MOC.

## Phase 6 — Wire the graph

- Add `up: "[[MOC - ...]]"` to every new note's frontmatter.
- Add `## 🔗 Related Notes` footer with a reason per link.
- Update the cluster MOC: a `## Notes` section for foundations, then area sections. Keep empty areas visible but marked `*(no notes yet)*` — the gap is information.
- Update the parent MOC's index table/rows so the cluster is discoverable.
- Add a note back-link from any partial-coverage hub note (`🎭 Virtualization.md` ↔ `Docker.md`).

## Phase 7 — Verify (no success claim before this passes)

```bash
python3 scripts/link_audit.py "$VAULT" --only <each new file>
python3 scripts/check_note_shape.py <each new file> --note \
    --require "## منابع بنیادین,## 🔗 Related Notes"
```

Expected: **zero `unresolved` and zero `fuzzy`** on the files you touched, balanced code fences, valid frontmatter, all required sections present. Code blocks must be stripped before link checking — `` [[ -f "$x" ]] `` in a bash snippet is not a wiki link (the script does this for you).

Exit codes: `0` clean, `1` findings. Quote the numbers in the report; "looks fine" is not verification.

## Phase 8 — Report

```
## Dedupe results
| Link | Existing note | Action |

## Created (N notes)
| Note | Path | Why this placement |

## Edited (N files)
- MOC updates, aliases added, links retargeted

## Verification
- unresolved links: 0 / fences balanced / frontmatter valid

## Pre-existing issues left alone
- broken links that predate this task, duplicate basenames
```

## Anti-patterns

| Don't | Do |
|---|---|
| Create `REST API.md` when `rest-api.md` exists | add alias, link with `\|` display text |
| Write 300 generic words per note | hit the depth bar; one good note beats three stubs |
| Copy an English template into a Persian vault | match the seed note's language and callout style |
| Invent `[[Related Concept]]` links to look connected | link only what exists; list unwritten ones as roadmap with a callout |
| Silently "fix" unrelated broken links | report them; fix only on request |
| Report "done" from memory | run the audit script and quote the result |

## Files

- `scripts/link_audit.py` — index names, aliases and path suffixes; strip code; split `unresolved` (create?) from `fuzzy` (alias!) — optionally JSON.
- `scripts/find_duplicates.py` — filename/alias/body search for a set of terms, ranked.
- `scripts/check_note_shape.py` — frontmatter validity, fence balance, required sections, heading outline.
- `references/note-template.md` — the house skeleton to adapt.
