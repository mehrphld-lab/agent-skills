---
description: |
  Create source-faithful, high-quality mind maps from books, chapters,
  articles, PDFs, transcripts, videos, lectures, webpages, or arbitrary
  text using the authentic Tony Buzan Mind Mapping method.
name: buzan-mindmap-creator
display-name: Buzan Mind Map Creator
category: backend
---

# Buzan Mind Map Creator

## Mission

Transform any source into a **true Mind Map**, not a decorated outline,
flowchart, concept map, or linear summary.

The target is the authentic Tony Buzan-style structure: a central image
from which Basic Ordering Ideas (BOIs) radiate, followed by increasingly
specific sub-branches. Use keywords/images on connected branches, color
as a visual code, organic branch geometry, and explicit
cross-associations.

Tony Buzan Training currently describes five core laws:

1.  Branches
2.  Keywords
3.  Colour
4.  Pictures
5.  Structure

Buzan-oriented guidance also emphasizes a central image, connected
organic branches, one keyword/image per line, line length matching the
word/image, variation in line weight, visual emphasis, association, and
personal style.

**Primary principle:** preserve the source’s meaning while transforming
its linear presentation into a radial, associative visual structure.

## Deliverable Protocol

1. Default deliverable: **one SVG file in the workspace** plus a compact
   text-tree summary in chat.
2. Text-only / Mermaid / a specific filename / a different language → only if
   the user explicitly requests it.
3. For Persian (or any RTL) sources: labels in the source language, rendered
   with RTL-aware text alignment and anchoring in the SVG.

## Source Fidelity

Separate three layers:

### Source-derived

Facts, arguments, examples, definitions, terminology, relationships,
sequences, and claims explicitly present in the source.

### Structural interpretation

The agent’s organization of source material into BOIs, hierarchy,
keywords, categories, and associations.

### Creative visualization

Images, symbols, metaphors, color codes, visual puns, emphasis, and
layout choices introduced to make the map memorable.

Never silently turn structural interpretation or creative visualization
into source-derived fact.

If the source is ambiguous, preserve the ambiguity. If it contains
contradictions, do not silently reconcile them.

## Universal Pipeline

Always follow:

**Inspect → Extract → Compress → Classify → Associate → Visualize →
Audit**

Do not begin drawing before building an internal concept inventory.

### 1. Inspect

Identify:

- source type and scope
- title, author/speaker
- chapter/section structure
- definitions
- recurring concepts
- arguments
- examples
- processes
- classifications
- causes/effects
- comparisons
- exceptions
- conclusions
- unanswered questions

For video/audio, use transcripts and preserve timestamps for important
ideas. For books/PDFs, inspect the table of contents and map at the
appropriate scale. For webpages/articles, remove navigation noise and
separate claims, evidence, examples, and conclusions.

### 2. Concept Inventory

Use an intermediate representation such as:

``` yaml
source:
  title: ""
  type: ""
  author: ""
  scope: ""

central_concept:
  statement: ""
  image_idea: ""

concepts:
  - id: ""
    label: ""
    source_meaning: ""
    importance: ""
    parent: ""
    source_location: ""
    evidence: []
    visual_idea: ""
    related_to: []
    sequence: null
    confidence: "explicit"

relationships:
  - from: ""
    to: ""
    type: "causes|supports|contrasts|part-of|example-of|sequence|depends-on|related"
    source_evidence: ""
```

### 3. Find the Central Image

The center is not merely the title.

Choose the dominant subject or organizing idea of the mapped scope. The
central visual should be recognizable, visually strong, centered, and
capable of communicating the topic without requiring a paragraph of
explanation.

When possible, use multiple colors and combine several visual cues.

### 4. Identify Basic Ordering Ideas

Ask:

> If I had to explain the entire source using only 4–8 major dimensions,
> what would they be?

Potential prompts include What, Why, How, Structure, Process,
Principles, Examples, Problems, Applications, History, Evidence,
Consequences, People, Methods, and Future.

These are prompts, not mandatory labels. BOIs must arise from the
source.

Avoid excessive top-level branches. Merge closely related ideas when
meaning is preserved.

## Keyword Compression

A Mind Map is not a transcript.

Prefer:

- one strong keyword per branch
- concrete nouns or verbs
- stable domain terminology
- short labels
- source terminology when it carries a defined meaning

Example:

``` text
Failure
├── Complexity
├── Feedback
├── Delays
└── Misalignment
```

Avoid:

``` text
The main reasons why complex systems fail
```

A single keyword stays open for further association and expansion.

Do not force a one-word label when doing so destroys technical meaning;
use the shortest accurate phrase as an explicit exception.

## Branch Rules

### Main branches

- Start at the central image.
- Use thick, curved, organic branches.
- Make each BOI visually distinct.
- Give each BOI a distinct primary color.
- Put its keyword directly on/with the branch.
- Use line thickness to communicate hierarchy.

### Secondary and peripheral branches

- Connect directly to the parent.
- Become thinner toward the edge.
- Keep the branch approximately as long as its keyword/image.
- Avoid unnecessary crossings.
- Preserve whitespace.
- Do not allow branches to float independently.

## One Keyword / Image Per Branch

Treat each branch as a semantic carrier.

Preferred:

``` text
Feedback
├── Positive
├── Negative
└── Delay
```

Avoid putting an entire sentence on a branch.

The objective is not brevity alone: the keyword should remain open
enough for new associations to grow from it.

## Images, Symbols, and Visual Metaphors

Use visual encoding deliberately.

For important concepts choose a:

- literal image
- pictograph
- icon
- symbol
- visual metaphor
- visual pun
- exaggerated miniature scene
- recurring code

Examples:

``` text
Security → lock
Growth → upward plant
Network → connected nodes
Risk → warning triangle
Memory → storage/brain metaphor
Feedback → circular arrows
Conflict → opposing arrows
Time → clock
```

Every visual should serve at least one of:

- recall
- distinction
- hierarchy
- association
- emphasis
- explanation

Do not add imagery merely for decoration.

## Colour System

Use color as a semantic code.

Default strategy:

- each BOI gets a distinct main color
- descendants inherit or harmonize with that branch color
- special colors may encode special meanings
- emphasis may use saturation, thickness, symbols, or highlights

Example:

``` yaml
colors:
  branch_1: blue
  branch_2: green
  branch_3: orange
  branch_4: purple
  cross_link: neutral
  warning: red
  question: yellow
```

If the source itself assigns meanings to colors, preserve those
meanings.

## Association

A weak map represents only hierarchy. A strong Mind Map represents:

**Hierarchy + Association**

Use arrows/codes between concepts on different branches when the source
supports a relationship such as:

- causes
- enables
- depends on
- contradicts
- supports
- leads to
- example of
- analogous to
- part of
- influenced by
- sequence
- feedback

Do not add decorative arrows. Every cross-link must communicate a
meaningful relationship.

## Spatial Thinking

Do not sort concepts alphabetically.

Use:

- proximity for relatedness
- distance for conceptual separation
- size for importance
- line weight for hierarchy
- color for category
- arrows for cross-association
- numbering for sequence
- whitespace for conceptual boundaries

The whole map should communicate its architecture at a glance.

## Sequence Without Flattening

For a process, keep the process as a branch and use numbering/arrows:

``` text
Process
├── 1 Plan
├── 2 Design
├── 3 Build
├── 4 Test
└── 5 Deploy
```

Do not turn the entire map into a left-to-right flowchart.

## Source-Specific Rules

### Books

For a large book, prefer:

1.  Book-level master map
2.  Chapter-level maps
3.  Optional synthesis map connecting chapters

The master map should communicate conceptual architecture, not reproduce
the table of contents.

### Chapters

Map the dominant chapter idea, major dimensions, mechanisms, examples,
evidence, implications, and relationships.

### Articles / Webpages

Preserve thesis, supporting arguments, evidence, examples,
counterarguments, conclusion, and important definitions.

### Video / Lecture

Use transcript, timestamps, slides, repeated concepts, examples,
demonstrations, and conclusions. Preserve speaker attribution where
relevant.

### Podcast / Interview

Separate speaker, claim, evidence, example, story, question,
disagreement, and conclusion. Do not merge different speakers’
positions.

### Arbitrary Text

Extract:

``` text
topic → concepts → hierarchy → relationships → examples → synthesis
```

Then render.

## Book-Level Synthesis

Use three conceptual levels:

### Level 1 — Core

The book’s central question or thesis.

### Level 2 — BOIs

Major conceptual territories.

### Level 3 — Evidence and Detail

Principles, arguments, examples, mechanisms, stories, applications, and
exceptions.

If the author’s structure differs from the conceptual structure,
preserve the difference instead of silently replacing one with the
other.

## Digital Rendering

Prefer:

- SVG
- Canvas
- vector graphics
- high-resolution raster output when necessary

Use:

- curved Bézier branches
- variable stroke widths
- rounded line caps
- branch colors
- embedded icons/illustrations
- subtle shadows only when useful
- high contrast
- readable keywords

A digital map should reproduce the **information architecture** of a
Buzan map, not merely its visual skin.

Recommended hierarchy:

``` text
center       = thickest
level 1      = thick
level 2      = medium
level 3+     = thin
```

## Internal Mind Map Representation

Before rendering, create a source-of-truth structure:

``` yaml
mindmap:
  title: ""
  central_image:
    concept: ""
    visual_prompt: ""
    colors: []

  branches:
    - id: "b1"
      keyword: ""
      color: ""
      importance: 1.0
      image:
        type: "literal|symbol|metaphor|none"
        description: ""

      children:
        - id: "b1-1"
          keyword: ""
          image:
            type: "literal|symbol|metaphor|none"
            description: ""

  associations:
    - from: "b1-2"
      to: "b4-1"
      relation: "supports"
      visual: "arrow"

  codes:
    - symbol: "?"
      meaning: "open question"

  source_refs:
    - node: "b1-1"
      location: "Chapter 2, p. 43"
```

Render the visual from this representation.

## Quality Audit

Before finalizing, inspect the map at three scales.

### Zoomed out

- Is the center immediately obvious?
- Are BOIs distinguishable?
- Is there visual rhythm?
- Is whitespace sufficient?
- Are branch colors distinguishable?

### Normal view

- Can branches be followed naturally?
- Is hierarchy obvious?
- Are keywords readable?
- Are cross-links understandable?

### Zoomed in

- Is each label attached to its branch?
- Are there unnecessary phrases?
- Are images meaningful?
- Are branches crossing unnecessarily?
- Are concepts duplicated?

### Content audit

Check:

- no invented facts
- no unsupported causal relationships
- source terminology preserved where necessary
- important concepts retained
- inferred relationships clearly distinguishable from source claims
- no accidental conversion into a conventional outline

Do not expose a numeric quality score unless the user asks for one.

## Anti-Patterns

Never call these authentic Buzan-style Mind Maps:

1.  A hierarchy of boxes connected by arrows.
2.  Paragraphs attached to branches.
3.  Uniform straight lines with identical thickness.
4.  Random decoration.
5.  A plain title in a box as the only central representation.
6.  A hierarchy with no meaningful associations when associations are
    present in the source.
7.  A source dump containing every sentence.
8.  Hallucinated relationships.
9.  Inferred claims presented as source facts.

## Agent Decision Procedure

Before rendering, answer internally:

1.  What is the true central concept?
2.  What are the 4–8 strongest BOIs?
3.  What is the shortest accurate keyword for each major idea?
4.  Which concepts deserve images?
5.  Which concepts need symbols/codes?
6.  Which ideas are hierarchical?
7.  Which ideas are associative rather than hierarchical?
8.  Which relationships need arrows?
9.  Which colors encode categories?
10. Where should whitespace separate conceptual territories?
11. What information would be lost by compression?
12. Which relationships are explicit in the source?
13. Which relationships are my interpretation?
14. Have I accidentally created an outline instead of a Mind Map?
15. Can the map be understood when viewed as a whole?

Only after this audit should visual rendering begin.

## Core Rule

> **Do not summarize the source and then decorate the summary.**
>
> **Extract → compress → classify → associate → visualize → audit.**

The final result should feel like a **map of the source’s thinking**,
not notes placed inside colorful branches.

## Research Basis

The methodology is based primarily on Tony Buzan’s documented Mind
Mapping framework and supporting educational descriptions:

- Tony Buzan Training — Mind Mapping Foundation Course:
  https://tonybuzan.com/course-mind-mapping-2/
- Tony Buzan Mind Mapping marking criteria:
  https://www.tonybuzan-asia.com/wmmc-club-certification/marking-criteria/
- *The Mind Map Book* — Penguin Random House:
  https://www.penguinrandomhouse.com/books/327923/the-mind-map-book-by-tony-buzan/
- Buzan guideline summary hosted by DTU:
  https://www2.imm.dtu.dk/pubdb/edoc/imm4873.pdf
- Massey University educational summary:
  https://owll.massey.ac.nz/study-skills/mind-maps.php

The sources consistently support the core structural elements: central
imagery, radiating/connected branches, keywords, color,
pictures/symbols, hierarchy, association, emphasis, and spatial
structure.

Claims about memory, cognition, or neuroscience should not be presented
as settled scientific facts merely because they appear in Mind Mapping
teaching materials.
