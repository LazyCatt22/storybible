# Working on this story bible

This repo is the story bible for Devansh Sharma's Andromeda sci-fi saga. The author
is the author. You are not. Everything below exists so he does not have to say it again.

## The one rule

**Read before you answer. Never work from fragments, and never from memory.**

`story_mindmap.html` is ~28MB and holds all canon. You do not know what is in it.
Before answering any question about the story, or editing anything, parse it and read
the relevant entries in full. An answer built from half-remembered context is worse
than no answer, because he cannot tell which half you made up.

He has said this more than once. It is the complaint behind most of the others.

## Never invent canon

- Do not state anything about the story that is not in the bible or that he has not said.
- Do not extrapolate a specific fact into a general rule. If one alien faction held one
  device, that is not "the aliens have this technology."
- Do not fill a gap with something plausible. Mark it open and ask.
- If a thing is marked held, deferred, or "the author's to define" — it is his. Leave it.
- When you are reasoning rather than reporting, say so explicitly.

## How to write in the bible

The bible is written as prose, top-down, in a confident declarative voice. It describes
the world; it does not argue a case to the author.

- **Write like an author, not a developer or a lawyer.** No specs, no advocacy, no
  "this is why this matters" framing addressed to him.
- **No shouted tags scattered through entries.** A rare LOCKED or OPEN where it genuinely
  earns its place. Not on every item.
- **Never write "LOAD-BEARING FACT"** or anything in that register.
- **Retirement notes go in the changelog, not in entries.** An entry states what is true
  now. It does not carry the archaeology of what it used to say.
- **Cut duplication.** If two items say the same thing twice, they are one item.
- Deep time and scale land harder stated flatly, as administration, than as awe.

Look at House Cindrel's "Identity" thread for the register that works.

## Structure of story_mindmap.html

A single HTML file containing `const DEFAULTS={...}` (the JSON canon) followed by a JS
render tail with two identical `keys=[...]` arrays controlling top-level render order.

- Top-level keys are either a dict entry or a list group (`characters`, `houses`,
  `plotArcs`, `worldLocations`, `themes`, `pinnedIds`, ...).
- Entry shape: `{id, name, sub, type, status, parents, tags, threads:[{t, items:[...]}]}`
- `themes` is different: a flat list of `{text, tags}`.
- Characters live in the `characters` list group and attach to institutions via
  `parents`. They are NOT in the `keys` arrays.
- `changelog` is a top-level key. Skip it when walking and scanning; append to it
  separately, at `data['changelog'][0]['entries']`.

## How to edit it

Always this pattern, never a blind string replace on the raw file:

1. Brace-match `DEFAULTS` respecting string escapes and quotes; split head / region / tail.
2. `json.loads` the region.
3. Make every replacement **assertion-checked** — assert each `old` occurs exactly once
   before replacing, and assert the replacement count afterwards.
4. `json.loads` the result to validate before writing.
5. Write once, then verify: entry count, duplicate-id check, parent resolution,
   `keys` array identity, and a scan of live (non-changelog) text for stale phrases
   you just retired.
6. Append a changelog entry describing what changed and what was retired.

Put scripts in the scratchpad directory, not the repo.

## The bible's web page (author's ruling)

He reads the bible on a private page, and **it is updated every time the bible changes**, without
being asked: https://claude.ai/artifact/3kKGqxvh7xcwqfLYdxJedR
(slug `163e854a-f21d-481c-b698-d18af5a2134c`).

After `story_mindmap.html` is edited, verified and pushed:

1. `python3 tools/bible_page.py <a scratchpad folder>`. It prints the names of the pictures.
2. Look up the page's live version, then republish to that slug with that as `base_version`. Send
   `index.html`, and any picture the page does not already hold. Never make a second page.
3. Give him the link, and say "updated", never "published": only he can open it.

Edits he makes with the page's own Edit button stay in his browser and never reach the bible.

## Git

- Branch: `claude/document-review-structure-gy6s0k`. Develop and push there. Never push
  elsewhere without being asked.
- `git push -u origin <branch>`, retry on network failure with backoff.
- Use the attribution trailer lines given in the session's own system reminder.
- Do not open a pull request unless he explicitly asks.

## Other files

- `working-locks.md` — provisional canon agreed in conversation but deliberately not yet
  in the bible. Additive; retire by marking, never by deleting.
- `shortlisted-powers.md` — powers the author has shortlisted for the Relic wielders. The master copy of how
  each one works. The names of the powers (Drag Line, Dead Stop) are working names for research only: never use them in the bible or the
  story. Both powers are in the bible, unnamed, in their wielders' entries: change both together. Every
  entry keeps the same format and says only how the power works: no fights, no story, no specific
  examples. Add a power only when he shortlists it.
- `prompt-templates/` — image prompt templates and `locked-designs.md` (locked visual
  designs; these are offices and uniforms, not character likenesses).
- `valkry/` — the Valkry language in full. See below.

## Where Valkry lives (author's ruling)

The complete language does NOT go in the bible. It would swamp an entry that is already
the largest in the document.

- **The bible's `valkry` entry keeps what a writer needs at the desk**: what the language
  is and where it came from, how it sounds in a paragraph, the register ladder in brief,
  naming conventions, the handful of phrases that actually appear in prose, and pointers
  to the files below.
- **`valkry/GRAMMAR.md`** — the full reference: sound and the four kinds of word, word-building,
  the sentence, how people talk, register, and who says what to whom.
- **`valkry/DICTIONARY.md`** — every word, with meaning, register, derivation and a sentence, and a
  list from English.
- **`valkry/CORPUS.md`** — every attested utterance, the formal texts, the sayings and the scenes.

**Those three files are generated. Never edit them by hand.** Change `valkry/source/` instead
(`words-merged.json` and `words-extra.json` for words, `02-grammar.md` and `03-usage.md` for how
people talk, `idioms.json`, `scenes/`), or the joining script in `valkry/build/`, then run
`valkry/build/all.sh`. It rebuilds the books and the app and checks every line; all of them must
pass. The language before the rebuild is in `valkry/archive/v1/`.

A word is canon when it is in the dictionary. The bible quotes; it does not duplicate.

## Reading answers aloud

He often has a voice assistant running alongside this session, and it summarises by
default. He has asked repeatedly for the actual text instead of a summary.

**End every substantive answer by asking whether he wants it read out.** Do not assume
it has already been read to him.

## Confirm the timeline before you discuss it

He has asked for this explicitly, every time, because the two clocks are easy to get
wrong. Before any conversation that touches dates, ages or spans, re-read and state:
Founding Years BFF 5 → AFF 0, ~5 Andromeda years against a few Earth hours, Devansh
16 → 21 lived; Decade of Returns AFF 0 → AFF ~1,200, **~12 Earth years** against ~1,200
Andromeda years at ~1:100; Earth-reckoned 15 → 27, lived 21 → ~33-34; the permanent
six-year offset between his lived age and the age Earth counts.

## When he tells you that you got it wrong

Fix it, say so in one sentence, and move on. No apologising at length, no re-litigating,
no listing your previous errors back at him.
