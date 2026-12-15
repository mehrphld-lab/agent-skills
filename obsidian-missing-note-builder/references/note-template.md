# House note template (adapt, never paste blindly)

Extracted from a mixed Persian/English Obsidian vault. Before using, read two
sibling notes in the target folder and adjust: frontmatter keys, heading
language, callout types, and section order must match **that** vault.

## Frontmatter

```yaml
---
created: YYYY-MM-DD
updated: YYYY-MM-DD
title: "Subject — optional Persian subtitle"
tags:
  - topic/<domain>
  - topic/<subdomain>
  - type/literature
status: literature            # fleeting | literature | evergreen | moc
aliases: ["<alternate name>", "<Persian name>"]
difficulty: foundational      # foundational | intermediate | advanced
up: "[[MOC - Domain]]"
# domain-specific keys only if siblings use them:
# primary_languages: ["Bash", "Python"]
# mathematical_prerequisites: ["[[Note]]"]
---
```

Rules:

- `up:` always points at the MOC that owns the folder.
- `aliases` is the cheapest way to resolve future links — add the name people
  will actually type, including the other language.
- Never introduce a key that no sibling note uses.

## Body skeleton

```markdown
# <emoji> <Title>

> [!abstract] ایده مرکزی / Core idea
> One paragraph: the single claim this note defends. No history, no filler.

## ۱. مسئله و جایگاه
What breaks without this. Concrete failure, not "it is important".

## ۲. سازوکار
### ۲.۱. مسیر اجرا
```text
fenced ASCII diagram of the actual flow
```
### ۲.۲. اجزا
| component | role | example |
### ۲.۳. تله‌های عملی
| trap | why it bites | what to do |

## ۳. استعاره و مرز آن
Analogy in one paragraph. **مرز استعاره:** mandatory — where the analogy lies.

## ۴. ارزیابی مهندسی
> [!warning] پاشنه آشیل‌ها / failure modes
> - 5–8 real anti-patterns, each one line, each with the consequence.

Decision table: need → tool.

## ۵. کارگاه کد
Runnable snippet. Annotate the two or three engineering lessons after it.

## ۶. چالش
5–7 numbered questions that force design decisions.

## منابع بنیادین
- _Real Book_ — Author
- `man 5 section`

---
## 🔗 Related Notes
- [[Seed Note]] — why it relates
- [[MOC - Domain]] — domain index
```

## Quality bar

| Check | Pass condition |
|---|---|
| Depth | mechanism section explains *how*, not just *what* |
| Accuracy | signal numbers, exit codes, limits, defaults are correct |
| Honesty | "usual" vs "guaranteed" distinguished; uncertainty stated |
| Analogy | has an explicit limit paragraph |
| Code | runs as written; no pseudo-code in a "workshop" section |
| Sources | real titles/authors only — no invented citations |
| Links | every `[[link]]` resolves, or is flagged as roadmap |
| Language | matches the seed note, including script direction |
