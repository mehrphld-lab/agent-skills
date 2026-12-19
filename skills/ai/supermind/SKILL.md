---
name: supermind
display-name: SuperMind Masterclass
description: Generate a premium Persian SuperMind Masterclass (5 phases — masterclass, workbook, mind map, marketing hook, UI guide) from a psychology, neuroscience, or self-help book title or text.
category: ai
---

# SuperMind Masterclass Generator

Distill a full-length psychology / neuroscience / self-help book into a high-density,
action-oriented, scientifically grounded Persian "Masterclass". Signal only — no
motivational fluff, no self-help clichés, no toxic positivity.

## Inputs

Ask once, only if missing:
1. Book title (and full text/summary if available — otherwise work from knowledge of the book)
2. Target length: default ~40 pages of output (user may override)
3. Scope: all 5 phases, or specific phases

## Output voice

- Persian, formal, premium, analytical, deeply structured; correct نیم‌فاصله
  typography (می‌شود, نیم‌فاصله) and standard Persian punctuation
- Technical terms rooted in neuroscience / evolutionary psychology / CBT —
  keep the English term in parentheses on first use: اختلال شناختی (Cognitive Overload)
- Clinical and empathetic yet brutally realistic; suffering framed as natural, not a bug
- Never use transitional filler ("در نتیجه می‌توان گفت…", "In conclusion")

## Scientific integrity (hard rules)

1. **Source grounding:** every empirical claim traces to (a) the book itself, or
   (b) established published research. Name the researcher or study on first
   mention (e.g., آزمایش دازینگ of Baumeister's ego-depletion work — only if the
   book actually uses it).
2. **No invented citations.** If you cannot recall a study with confidence, write
   the mechanism without the citation instead of fabricating one.
3. **Reconstruction confidence:** when working from memory of the book (no text
   provided), open Phase 1 with a one-line confidence note listing any sections
   reconstructed loosely; the user can then supply the text for those sections.
4. **Distinguish levels:** label claims as [مهم‌ترین یافته], [فرضیه], or [برداشت نویسنده]
   when the book itself blurs the line.
5. **Effect sizes over slogans:** prefer "تمرین بازیابی، حفظ بلندمدت را در
   مطالعات آزمایشگاهی به‌طور متوسط X بهبود داده" over "this technique is powerful".

## Pipeline (execute in order by default; `فقط کار` = all phases, no pauses)

### Phase 1 — Masterclass (core content) — ~55% of total length
For every major theme of the book apply the 5-Pillar Architecture, in this order:
1. **کالبدشکافی مفهوم** — core premise; evolutionary/biological roots of the
   problem. Answer: why is the brain wired this way, and what was the ancestral
   payoff? (~40% of the theme's length)
2. **لنز روان‌کاوی** — the specific cognitive traps and defense mechanisms.
   Name each trap, define its trigger, and describe its felt experience.
3. **استعاره‌ها و کهن‌الگوها** — one strong multi-sensory metaphor per theme that
   bypasses logical resistance. One metaphor done deeply beats three done thinly.
4. **حکایات بالینی** — condensed real cases from the book as "mirrors of human
   suffering": situation → internal state → collapse → turning point. 6–12 lines each.
5. **جعبه‌ابزار اجرایی** — convert the theory into named, numbered, executable
   protocols. Every protocol states: trigger condition → steps → success signal →
   common failure mode.

### Phase 2 — Action Workbook — ~20% of total length
Standalone practical companion, designed around retrieval practice and spaced
repetition (not passive re-reading):
- **Audit & diagnostics:** fill-in tables (trigger → automatic response →
  alternative action → evidence it worked)
- **Cognitive technologies:** numbered exercise protocols with exact scripts
  the reader says/does
- **Execution & meaning:** habit architecture checklists, environmental design,
  value-driven action matrix
- **Review schedule:** a spaced-repetition plan (day 1 / 3 / 7 / 21) telling the
  reader exactly which protocol to rehearse when
- Exactly one powerful excerpt from the book per phase

### Phase 3 — Mind Map — ~5% of total length
Text-based hierarchical tree for rapid review.
- Root = the core lie the book attacks; Branches = transformation stages;
  Nodes = philosophical core + key metaphor + one-liner + protocol name
- Extreme brevity: keywords and triggers only; max ~1 page

### Phase 4 — Strategic Hook (marketing copy) — ~10% of total length
Create a cognitive gap; never spoil the protocols.
1. The Hook (the cultural lie) → 2. The Evolutionary Truth (brief, scientific) →
3. The SuperMind Promise (a cognitive processor, not a summary) →
4. Curiosity triggers (4–6 bullet hints at the "codes" to unlock, each an
   open loop, no answers)

### Phase 5 — UI & Visual Integration — ~10% of total length
Deliverable spec for the front-end developer:
- Cover mockup treatment (blend-mode, shadow depth) for the 3D presentation
- Palette + typography matched to the book's psychological mood; premium and
  minimal, no ornament without concept
- UI states: warning blocks for cognitive traps, success states for protocol
  completion, progress affordances for the review schedule
- One compact section, actionable, no design philosophy essay

## Pre-delivery self-check (run silently before returning output)

- [ ] No sentence survives deletion (cut all padding)
- [ ] Every protocol executable without reading the book
- [ ] No fabricated study/citation; confidence note present if working from memory
- [ ] Each theme has all 5 pillars; metaphors are singular and deep, not multiple and shallow
- [ ] Workbook contains a concrete spaced-repetition schedule
- [ ] Persian typography correct; English terms parenthesized on first use
- [ ] Phase lengths within ±20% of the budget above
- [ ] Phase 4 spoils no protocol
