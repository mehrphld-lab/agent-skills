---
name: elevenlabs-audio-tags
display-name: ElevenLabs Audio Tags Director
description: Direct Eleven v3 / v4 / v4 Turbo TTS performance with Audio Tags — emotions, delivery, pacing, reactions, accents, SFX, dialogue. Use when writing TTS scripts, enhancing narration, audiobooks, voice agents, or debugging tags read aloud.
category: frontend
---

# ElevenLabs Audio Tags — Skill

## [Core Rule]
Audio Tags are short directions in `square brackets` placed inline where delivery should change.
They are **performed, not spoken** — only on `eleven_v3`, `eleven_v3_conversational`, `eleven_v4`, `eleven_v4_turbo`.
On `eleven_flash_v2_5`, `eleven_turbo_v2_5`, `eleven_multilingual_v2` they are **read aloud** — strip before fallback.

Syntax:
```text
[whispers] Don't move, it's right behind you.
[proud] I've cooked for a decade. I know how to boil an egg. [startled] What's that burning smell?
[whispering, playful] Come closer, I have a secret.
```

Rules:
1. Lowercase, plain language inside brackets. `[excited]`, not `(excited)` or `{excited}`.
2. Place tag **before** the clause it affects. Emotion carries forward until next tag.
3. One tag per clause. New tag = delivery shift.
4. Combine with comma for layering: `[tense, cautious]`, `[whispering, fearful]`.
5. Pair with punctuation for prosody: `...` pause, `—` beat, CAPS emphasis.
6. Match tag to voice character. Soft voice won't `[shouts]` well. Test per voice.

## [1. Emotion Tags — Full v4 Range]

High energy:
`[excited]` `[playful]` `[amazed]` `[powerful]` `[proud]` `[optimistic]` `[startled]`

Heated:
`[mad]` `[aggressive]` `[bitter]` `[critical]` `[repelled]`

Tense:
`[anxious]` `[stressed]` `[scared]` `[threatened]` `[vulnerable]` `[confused]` `[busy]`

Low energy:
`[tired]` `[bored]` `[distant]` `[despair]` `[let down]`

Calm / reflective:
`[peaceful]` `[content]` `[curious]` `[thoughtful]` `[trusting]`

Extended / free-form (all valid — v4 understands natural language):
`[happy]` `[sad]` `[angry]` `[annoyed]` `[appalled]` `[surprised]` `[frustrated]` `[sorrowful]` `[calm]`
`[nervous]` `[jittery]` `[intrigued]` `[smug]` `[puzzled]` `[disgusted]` `[frazzled]` `[hopeful]` `[triumphant]`
`[mischievous]` `[mischievously]` `[sarcastic]` `[sarcastically]` `[cheerfully]` `[flatly]` `[deadpan]` `[playfully]`
`[dramatic]` `[crying]` `[resigned tone]` `[sympathetic]` `[reassuring]` `[questioning]` `[repelled]`
`[warmly]` `[delighted]` `[impressed]` `[sheepishly]` `[alarmed]` `[curiously]` `[excitedly]`

Example arc:
```text
[jittery] Okay, final question, we're tied. [intrigued] Which planet has most moons?
[smug] Easy. Saturn. [puzzled] Wait, why is Priya shaking her head? [frazzled] Pick one!
[triumphant] YES! Saturn! We won! [mischievous] Priya, you owe me a drink.
```

## [2. Delivery & Volume Tags]
`[whispers]` `[whispering]` `[shouts]` `[shouting]` `[softly]` `[quietly]` `[loudly]`
`[hushed]` `[barely audible]` `[booming]` `[low, threatening]` `[low, gravelly voice]`
`[Low, steady voice, restrained urgency]` `[Quietly, with controlled fear]`

```text
[hushed] Eighteenth hole. One putt to win. [barely audible] He's lining it up...
[booming] IT'S IN! HE'S DONE IT!
```

## [3. Pacing Tags]
`[slowly]` `[rushed]` `[pause]` `[short pause]` `[long pause]` `[drawn out]`
`[speedy]` `[snappy]` `[pauses]` `[hesitates]` `[stammers]` `[fast-paced]`
`[slow and suspenseful]` `[speeding up]` `[starting calm, then losing patience]`

Punctuation backup (no SSML in v3/v4):
- `...` = trailing / hesitant pause
- line break = longer beat
- `-` / `—` = short pause / interruption
- CAPS = emphasis: `I want it right NOW.`

```text
[slowly] Ten... nine... eight... [rushed] Wait, hold the countdown!
[long pause] [drawn out] Okaaay, thank you. [excited] Resume! [speedy] Three... two... one...
```

## [4. Human Reaction Tags]
`[laughs]` `[laughs harder]` `[starts laughing]` `[laughing hysterically]` `[chuckles]` `[light chuckle]`
`[giggles]` `[wheezing]` `[sighs]` `[frustrated sigh]` `[sigh of relief]` `[exhales]` `[exhales sharply]`
`[inhales deeply]` `[gasps]` `[happy gasp]` `[clears throat]` `[crying]` `[starts crying]`
`[swallows]` `[gulps]` `[snorts]` `[coughs]`

```text
[clears throat] Hi, I'm the best man. [laughs] Well, the only man Tom could find.
[sighs] When Tom told me about Adam, I thought, no way he's real. [gasps] Is that the cake?
[starts crying] I've never seen him this happy. [laughs] Okay, I'm fine. To Tom and Adam!
```

## [5. Accent & Character Tags]
Accents (experimental — test per voice):
`[British accent]` `[French accent]` `[strong French accent]` `[Australian accent]`
`[Irish accent]` `[strong Scottish accent]` `[Southern US accent]` `[strong Russian accent]`
`[strong X accent]` (replace X)

Characters / styles:
`[pirate voice]` `[evil scientist voice]` `[childlike tone]` `[deep voice]` `[robotic voice]`
`[fantasy narrator]` `[sci-fi AI voice]` `[classic film noir]` `[matter-of-fact]` `[whiny]`
`[like a sports commentator, speeding up]` `[a tired detective who has heard it all before]`

```text
[British accent] Mind the gap. Lovely weather. [excited] Next, Dublin!
[Irish accent] Grand day for it! [Australian accent] G'day! Watch out for seagulls.
[pirate voice] Arg, now the high seas, where the treasure begins!
```

## [6. Sound Effect Tags]
`[gunshot]` `[applause]` `[clapping]` `[explosion]` `[thunder rumbling]` `[footsteps]`
`[many footsteps]` `[door creaking]` `[fire crackling]` `[owl hooting]` `[twig snapping]`
`[zipper opening]` `[dog barking]`

Be explicit to avoid voice/SFX confusion: prefer `[low, gravelly voice]` over ambiguous phrasing.
For dedicated SFX, use ElevenLabs Text-to-Sound, don't overload TTS.

```text
[owl hooting] [nervous] Did you hear that? [gulp] Just an owl, right?
[twig snapping] [scared] Something's walking around the tent. [dog barking]
[laughs] Biscuit! You scared me. [sighs] Fine, sleep in here too.
```

## [7. Unique / Experimental]
`[sings]` `[singing quickly]` `[woo]` `[fart]`
Less consistent across voices. Test before production.

## [8. Dialogue & Multi-speaker]
Assign distinct voices per Speaker in Library / API `Text to Dialogue`.
Use turn-taking tags for natural flow:

`[interrupting]` `[overlapping]` `[cuts in]` `[interjecting]` `[jumping in]` `[starting to speak]`

```text
Speaker 1: [excitedly] Sam! Tried the new v4?
Speaker 2: [curiously] Just got it! Listen — [whispers] like this!
Speaker 1: [starting to speak] So I was thinking we could—
Speaker 2: [jumping in] —test timing features?
Speaker 1: [interrupting, then stopping abruptly] Bug! ...Did I cut you off again?
Speaker 2: [sighing] Yes, but honestly? This is fun.
```

## [9. Write Your Own Tags]
No fixed list. Combine or describe:

- Combine: `[tense, cautious]` `[whispering, fearful]` `[nervous, trying to sound confident]`
- Manner: `[like a sports commentator, speeding up]`
- Situation: `[out of breath after running up the stairs]`
- Character: `[a tired detective who has heard it all before]`
- Shift: `[starting calm, then losing patience]`
- Scene: `[hushed and reverent, like a nature documentary narrator]`

Full scene example (v4 loves context, up to 10k chars):
```text
[Low, steady voice, restrained urgency] Keep the lantern covered. If they see the light, they will know.
[Quietly, with controlled fear] I heard them at the bridge. Not soldiers. Something else.
[Voice rising into firm resolve] Then we do not stop. We reach the tower before sunrise.
```

## [10. API Usage]
```python
from elevenlabs import ElevenLabs
client = ElevenLabs()
audio = client.text_to_speech.convert(
    voice_id="21m00Tcm4TlvDq8ikWAM",
    text="[whispers] I never knew it could be this way. [excited] But we did it!",
    model_id="eleven_v4",  # or eleven_v4_turbo, eleven_v3
)
```
- Same text works via UI and API (`Create speech`, `Stream speech`, `Text to Dialogue`).
- Lower `stability` = wider emotional range (Creative/Natural > Robust).
- v4 Turbo (`eleven_v4_turbo`) = realtime + tags, ~low latency.

Voice-agent system-prompt pattern (limit 1-3 tags/answer):
```text
Your voice performs audio tags in [brackets] before words they change.
Use 1-3 per answer: [whispers], [excited], [curious], [laughs], [sighs], [gasps]
Never put spoken words inside brackets. Use ... for pause.
```
Strip for fallback / transcripts: `text.replace(/\[[^\]]*\]\s*/g, '')`
Hold back unclosed `[` in streaming — tag may arrive split as `[whis` + `pers]`.

## [11. Pronunciation & Normalization (v4)]
IPA (v4 native, no XML): `"/ˌbaɪoʊˈkemɪstri/"` wrapped in slashes.
```python
text='The term "/ˌbaɪoʊˈkemɪstri/" refers to chemical processes.'
```
v2 phoneme (flash only): `<phoneme alphabet="cmu-arpabet" ph="M AE1 D IH0 S AH0 N">Madison</phoneme>`
Alias / dictionary (PLS file): `<grapheme>UN</grapheme> -> <alias>United Nations</alias>`

Normalize for TTS (LLM pre-pass):
`$42.50` → `forty-two dollars and fifty cents`, `555-555-5555` → `five five five, five five five...`,
`Dr.` → `Doctor`, `100km` → `one hundred kilometers`, URLs spelled out.

Speed setting: `1.0` default, range `0.7–1.2` (UI + API voice_settings).

## [12. Troubleshooting]
- Tag read aloud? → Check model is v3/v4 (not v2.5), brackets are `[]`, regenerate line.
- No effect? → Voice mismatch (soft voice + `[shouts]`). Swap to neighboring emotion (`[let down]` vs `[despair]`), or pick voice with that delivery in training data.
- Blurred performance? → Too many tags on same clause. One tag per clause.
- Overacting (agents)? → Cap tags, list allowed tags explicitly, else LLM invents `[with a warm smile]`.
- Pauses unstable? → Prefer `...` + `[pause]` over `<break>` (unsupported in v3/v4).
- SFX vs voice confusion? → Make voice tags explicit: `[low, gravelly voice]`.

## [13. Supermind Customization — Audiobook / Persian Long-form]
Use for SuperMind masterclasses, Persian narration, Old-Man-and-Sea style books:

1. **Narration base:** Keep narrator neutral `[peaceful]` / `[thoughtful]`, reserve strong emotions for dialogue. Prevents listener fatigue over 40+ min.
2. **Persian + tags:** Tags stay in English brackets even in Persian text. v3 supports 70+ langs incl. Persian:
   ```text
   [softly] دریا آرام بود. پیرمرد به افق نگاه کرد... [sighs] هنوز ماهی نیامده بود.
   ```
3. **Long-form chunking:** 800–1500 chars per generation, full scene context per chunk, same `voice_id` + same model (`eleven_v4`). Re-use 1-2 tags per paragraph max.
4. **Character consistency:** Define cast header per chapter, e.g. `Santiago: [low, gravelly voice] [thoughtful]`, `Boy: [excited] [high energy]`, then reuse verbatim.
5. **Enhance workflow:** Draft clean Persian → click Enhance / LLM pass to insert tags → human review (never auto-publish tags; remove `[standing]`, `[grinning]`, `[music]`-type non-auditory tags).
6. **QA:** Listen at 1x for pacing, check `[pause]` vs `...` renders, strip tags from Telegram captions / transcripts.

Sources: ElevenLabs Best Practices, v3 AudioTags 101, v4 Audio Tags list (2026-09-30), Emotional TTS v4 guide.
