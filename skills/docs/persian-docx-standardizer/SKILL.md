---
name: persian-docx-standardizer
description: Standardize Persian RTL .docx files to SuperMind house style (Parastoo 13pt, true RTL, Persian-digit numbering). Use for audit-fix-verify of Persian Word docs with python-docx.
category: docs
---

# persian-docx-standardizer

## Description
Standardize Persian (RTL) `.docx` files to the SuperMind house style: Parastoo 13pt, true RTL paragraphs, Persian-digit numbering at line start, `()` subtitles (never `«»`), sentence-final punctuation. Includes the audit → fix → verify pipeline with python-docx and every gotcha discovered while standardizing `gem-outs/`.

## [Base Rules] (from `standardization.md`)
1. **Font:** Parastoo, **size 13pt** (`Pt(13)` = `w:val="26"` + `w:szCs`), for body AND tables. Code blocks stay `Consolas` + LTR.
2. **Direction & alignment:** every Persian paragraph RTL; body `JUSTIFY`/`RIGHT`, page-1 cover block `CENTER`.
3. **Numbering:** number FIRST, Persian digits — `۵) جعبه‌ابزار اجرایی، (...)`, `۱) کالبدشکافی مفهوم — ...`. Never number-last (`... ۵)`), never `۵) — ... — «...»`.
4. **Subtitles in parens, not guillemets:** `۵) جعبه‌ابزار اجرایی، (دیوارِ میان زخم و هویت)`. Body-text `«quotes»` are legitimate — only fix subtitle-pattern `— «X» —`.
5. **Punctuation at sentence end** (`.` `،` `؛` `:` `؟` `!` on the left in RTL). Leading `.` / `»` / unbalanced `«»` = defect.
6. **Persian digits** in Persian text: `گام 1:` → `گام ۱:`, `روز 12` → `روز ۱۲`, `قدم 2` → `قدم ۲`. Never touch filenames, CSS numbers, code.

## [Pipeline]

### 0. BACKUP FIRST (mandatory)
Copy every target file to `<name>.bak-<date>.docx` before any write. Overwriting in place without backup caused irreversible run-level formatting loss once — never again.

### 1. Audit (read-only, python-docx)
For each file report: paragraph/table counts, fonts+_pt sizes_ in use, paragraphs missing `<w:bidi/>`, and pattern hits:
- `r'جعبه‌ابزار اجرایی\s*—\s*«'` (wrong subtitle style)
- `r'گام [0-9]'`, `r'قدم [0-9]'` (Latin digits)
- `[۱۲۳۴۵]\)\u200c` (stray ZWNJ), trailing-number `r'[۰۱۲۳۴۵۶۷۸۹]\)\s*$'` not at line start
- leading punctuation `r'^[.،؛:؟!»,)\]]'` (skip code blocks)
- quote balance via **stack scan** (`«` push / `»` pop; report close-before-open and nonzero depth). NOTE: naive regex `»[^«»]*«` false-positives on every `«A» و «B»` pair — do NOT use it.

### 2. Fix
- **Code-block detection** (skip these for font/bidi/digit/text fixes; force LTR + LEFT): text starts with `.`, ```` ``` ````, `mindmap`, `root((`, or contains `mix-blend-mode`, `trap-callout`, `protocol-done`, `book-cover`, or runs already `Consolas`.
- **RTL markup — exact form matters:** paragraph direction MUST be valueless `<w:bidi/>` (as the generator emits). `<w:bidi w:val="1"/>` is rejected by strict readers → whole paragraph flips LTR (dots jump to line start, quotes scramble). Normalize via oxml: delete the `w:val` attribute, do not recreate the element.
- Add run-level `<w:rtl/>` to every Persian run missing it (matches original runs carrying `<w:rtl/>` + `<w:lang w:bidi="fa-IR"/>`).
- Set `Normal` style + every Persian run to Parastoo: `ascii/hAnsi/cs` rFonts, `sz` + `szCs` = 26.
- Body paragraphs with `alignment=None` → `RIGHT` for headings (`بخش…`, `گام…`, `۱)`–`۵)` leads, `مقدمه…`), else `JUSTIFY`. Keep existing `CENTER` (covers, quotes).
- Text fixes (Persian paras only): `۴)\u200c`→`۴)`; `r'۵\)\s*جعبه‌ابزار اجرایی\s*—\s*«(.+?)»\s*—?'`→`r'۵) جعبه‌ابزار اجرایی، (\1)'`; bare `۵) جعبه‌ابزار اجرایی، TITLE$`→ wrap TITLE in parens; Latin→Persian digits in `گام/قدم/روز N`; collapse 2+ spaces; strip trailing whitespace.
- **Run-preservation warning:** `p.text = new` collapses all runs (kills bold/italic/color/size variety). After any rewrite, restore convention bold: full-bold for `۵)`/section headings; lead-bold split (`۱۲۳۴) Title — ` + body, `گام ۱:` + body) via `p.add_run()`. Re-apply `set_run_font` + `<w:rtl/>` to new runs.

### 3. Verify (must all pass)
- Re-open every file (corruption check).
- 0 non-Parastoo / non-13pt runs (excluding code); tables included.
- 0 `<w:bidi>` elements carrying `w:val`; 0 Persian paras/cells missing `<w:bidi/>`.
- 0 leading-punctuation hits; stack-based quote scan clean; toolbox-guillemet / latin-digit / zwnj / trailing-number patterns all `OK`.
- Page-1 paragraph still `CENTER`.

## [Hard Lessons]
- `w:val="1"` on OnOff elements is NOT equivalent to valueless in strict Word builds — always emit `<w:bidi/>`.
- Never `p.text=`-rewrite without re-applying run formatting; prefer per-run edits when formatting matters.
- Appending `»` after `.rstrip()`-ed text ending in `.` yields `..»` — append `»` only.
- Parent-dir same-named files may be different versions, NOT backups — confirm identity before treating anything as a restore source.
