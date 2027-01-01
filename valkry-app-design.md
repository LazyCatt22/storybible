# Valkry — Visual and Interaction Specification

A design spec for a Valkry learning application. One published web page, phone-first,
five modes: reference, phrasebook, drills, grammar lessons, live conversation.

Everything here is buildable as written. Hex values, rem and pixel numbers, font stacks,
timing curves and the actual words shown on screen are all given. Where something is drawn
from the bible, the entry and thread are named. Where something is mine, §12 says so.

Source read: `story_mindmap.html` — `valkry`, `velakhar`, `marthar`, `vaeltharn`,
`lankary`, `boneSteel`, `firstOrder` through `ninthOrder`, `korven`, `leadership`,
`inquisition`; and `prompt-templates/locked-designs.md`. The page being replaced is
`valkry-speaker.html`, whose 119-entry dataset (spelling, IPA, respelling, meaning,
roots, register, source) is the reference mode's content and carries over whole.

---

## 1. The idea in one paragraph

This is a piece of kit, not a course. It is the thing a Velakhar is handed when they are
posted somewhere their Valkry has to be better than it is — a bone-white panel with a
lexicon cut into it, a few hundred lines worth knowing, and a sergeant on the other end of
it who will correct you and will not praise you. The surfaces are Bone Steel and Marlock
charcoal. The only colour is the oxblood of the chest emblem, and like the Inquisition's
seam it is not decoration but a light: dark when nothing is happening, lit when something
is. Rank is read off a chest emblem at distance in this order, and the interface works the
same way — every state is legible from arm's length as a mark that is either lit or not.
What is rejected: streaks, badges, mascots, levels, flame icons, "Great job!", confetti,
green checkmarks, hearts, gems, a cartoon owl and every other apparatus that rewards you
for returning. The Velakhar do not reward attendance. There is no celebration state in this
application at all: when you are right, the correction simply does not appear, and the
absence of it is the whole of the praise. What is also rejected is grimness as decoration —
the bible is explicit that civilian Velakhar life has warmth, markets, music and children,
so this is austere the way a well-made tool is austere, not oppressive. It should feel
issued, serious, and quietly good to hold.

---

## 2. Colour

Every colour comes off something the order wears or builds. Sources named per token.

Three ground tones, one ink ramp, one accent, one sacred mark, one steel, one progress
tone. Nine working colours. The order's own palette is this narrow; the application does
not get to be wider.

### 2.1 Provenance

| Token | From |
|---|---|
| `--bone-0` `--bone-1` `--inset` | Bone Steel — "matte white, not pristine bright white, a slightly warm matte tone", "slightly luminous", "hard-paneled" (`boneSteel` / Visual Quality). In dark mode these invert to the Marlock: "dark or charcoal colouring on the exposed frame" (`marthar` / Visual Identity), floored at Order IX's true black `#0E0E12` (`ninthOrder` / Identification). |
| `--ink-0` `--ink-1` `--ink-2` | Order IX true black `#0E0E12`, warmed; against it, Bone Steel as the dark-mode ink. |
| `--accent` | Oxblood. The Velakhar emblem is an "oxblood-red four-pointed compass-star in a ring"; the Vaeltharn palette is "white and oxblood red"; the Marthar wear "Velakhar emblem in red on the chest plate"; Order I's secondary is dark red. `locked-designs.md` fixes the behaviour: "oxblood is LIGHT, not lining — dark off-duty, LIT when active on a case." |
| `--seam-dark` | The same seam unlit. Decorative only; carries no meaning and is exempt from contrast minimums. |
| `--gold` | "Gold appearing only at the Halvethun's chain and on the most formal Temple objects" (`vaeltharn` / Visual Identity); one gold thread at the Korvuun-en's cuff; one gold thread on the Hand. Gold marks the sacred register and nothing else. |
| `--steel` | The Drennar Wreath — "thin metal sensor-halo… catches light" (`marthar` / Tech). Used for focus and for the Velakhar's own plate seam. |
| `--cloth-1` `--cloth-2` | The prayer-cloth: "recruit's cloth is white; veteran's is dark brown with old blood and use. Never washed." (`marthar` / Visual Identity). Carries learning progress. |
| `--rule` | Hairline panel seams. Structural, decorative, exempt. |

Gold is never a fill. Light-mode `--ink-0` on `--gold` is 2.47:1 and fails; gold appears
only as text, a hairline, or a 2px seam. This matches the source — gold in the order is a
thread and a chain, never a field.

### 2.2 Tokens

```css
:root{
  /* grounds — Bone Steel */
  --bone-0:#EDE8DE;        /* page */
  --bone-1:#F8F5EE;        /* plate, card, sheet */
  --inset:#DCD4C4;         /* recessed strip: literal gloss, your own plate, code */

  /* ink */
  --ink-0:#15151A;         /* Valkry; headings; anything load-carrying */
  --ink-1:#45423B;         /* Standard gloss; body prose */
  --ink-2:#605B52;         /* meta, roots, source lines, IPA */

  /* the seam */
  --accent:#7E1F1B;        /* oxblood, lit */
  --seam-dark:#C2A9A4;     /* oxblood, unlit — decorative */

  /* marks */
  --gold:#6E5110;          /* sacred register only */
  --steel:#2F3740;         /* focus ring; Velakhar plate seam */
  --cloth-1:#8A6B52;       /* marked once */
  --cloth-2:#5A3A26;       /* worn dark */

  /* structure */
  --rule:#CFC6B5;          /* hairlines, 1px */
}

@media (prefers-color-scheme: dark){
  :root{
    --bone-0:#101016;
    --bone-1:#1A1A22;
    --inset:#24242E;

    --ink-0:#ECE5D8;
    --ink-1:#B6AEA0;
    --ink-2:#9A9284;

    --accent:#E8766A;
    --seam-dark:#5A3238;

    --gold:#D9B45E;
    --steel:#AEB8C4;
    --cloth-1:#8A6A4C;
    --cloth-2:#B08763;

    --rule:#31313C;
  }
}
```

### 2.3 Contrast, measured

sRGB relative luminance, WCAG 2.x formula. Body text needs 4.5:1, large text (≥24px, or
≥18.66px bold) needs 3:1, meaningful non-text needs 3:1.

**Light**

| | on `--bone-0` | on `--bone-1` | on `--inset` |
|---|---|---|---|
| `--ink-0` | 14.90 | 16.71 | 12.35 |
| `--ink-1` | 8.21 | 9.20 | 6.80 |
| `--ink-2` | 5.52 | 6.19 | 4.58 |
| `--accent` | 8.19 | 9.19 | 6.79 |
| `--gold` | 6.04 | 6.77 | 5.01 |
| `--steel` | 9.88 | 11.08 | 8.19 |
| `--cloth-2` | 8.32 | 9.33 | 6.89 |
| `--cloth-1` | 3.99 | 4.48 | — |

**Dark**

| | on `--bone-0` | on `--bone-1` | on `--inset` |
|---|---|---|---|
| `--ink-0` | 15.14 | 13.80 | 12.27 |
| `--ink-1` | 8.62 | 7.86 | 6.99 |
| `--ink-2` | 6.16 | 5.61 | 4.99 |
| `--accent` | 6.53 | 5.95 | 5.29 |
| `--gold` | 9.61 | 8.76 | 7.78 |
| `--steel` | 9.44 | 8.60 | 7.65 |
| `--cloth-2` | 5.86 | 5.34 | 4.75 |
| `--cloth-1` | 3.83 | 3.50 | — |

Every text pair passes AA for body at every size. The thinnest margin is `--ink-2` on
`--inset` in light at 4.58, which is where the literal gloss sits; it passes, and nothing
smaller than 0.8125rem is ever set in it.

`--cloth-1` and `--cloth-2` are indicator bars, not text, and clear 3:1 on every ground
they appear on. `--cloth-1` is never placed on `--inset`.

Reversed fills: `--bone-1` on `--accent` is 9.19 in light; `--bone-0` on `--accent` is
6.53 in dark. The only filled-accent element in the application is the composer's send
control, and these are its two states.

`--rule` (1.39:1 light, 1.48:1 dark) and `--seam-dark` (2.03:1 light, 1.60:1 dark) are
below 3:1 deliberately. Neither carries information. A plate's identity is carried by its
position, its ground step and its lit seam, never by the hairline; the unlit seam is the
visible absence of the lit one, and the lit one is what is tested.

**No unmarked-progress colour exists.** A word you have not drilled shows no cloth bar at
all. A new prayer-cloth is white — it is the absence of marks — so the unlearned state is
rendered as absence, not as a faint tint, which also keeps every rendered indicator above
3:1.

**Forced colours.** Under `@media (forced-colors: active)`, drop all custom colour, set
`forced-color-adjust:auto`, and give every lit seam `background:Highlight` and every focus
ring `outline-color:Highlight`. The lit/unlit distinction must survive, because it is the
only state indicator in the application.

---

## 3. Type

Two families. One of them is the device's own.

```css
--font-valkry:
  "Spectral", "Iowan Old Style", "Palatino Linotype", Palatino,
  "Book Antiqua", Georgia, "Times New Roman", serif;

--font-standard:
  -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto,
  "Helvetica Neue", Arial, sans-serif;

--font-ipa:
  "Gentium Plus", "Charis SIL", "Doulos SIL", "Segoe UI",
  "Lucida Sans Unicode", Arial, sans-serif;
```

Spectral (Google Fonts, SIL OFL) is the one webfont: a screen-first serif with low stroke
contrast and firm, flat-cut serifs. Load weights 400, 500 and 600 only, Latin + Latin
Extended subset, `font-display:swap`, preloaded; the serif fallback chain above is close
enough in width that reflow is not visible.

`--font-ipa` is not a third family. It is `--font-standard` with phonetic-coverage
fallbacks prepended, because the transcriptions in the existing dataset use `ɣ`, `n̥`,
`θ`, `ʃ`, `ʊ`, `ɔ`, `ɛ`, `æ` and combining ring-below, and Helvetica Neue drops some of
them.

### 3.1 How Valkry is distinguished from Standard, on every screen

Four signals, always all four, never fewer. If the webfont fails to load, three still hold.

1. **Family.** Valkry is the serif. Standard is the device's own UI sans. Standard is the
   shared tongue of the galaxy and renders in the voice the phone already has; Valkry is a
   voice the device had to be given.
2. **Weight and tracking.** Valkry: 600 in light, 500 in dark (optical compensation for
   light-on-dark gain), `letter-spacing:0.01em`. Standard: 400, `letter-spacing:0`.
3. **Colour rank.** Valkry is always `--ink-0`. The Standard gloss beside it is always
   `--ink-1`. The language is never the quieter of the two things on screen.
4. **Position.** Valkry always occupies its own line, and always the first one. A gloss
   never shares a baseline with the Valkry it glosses, in any mode, at any width. This is
   the signal that survives everything else.

Three mandatory properties on anything marked `lang="x-valkry"`:

```css
[lang="x-valkry"]{
  font-family:var(--font-valkry);
  font-weight:600;
  letter-spacing:.01em;
  color:var(--ink-0);
  font-variant-ligatures:none;   /* th, kh, sh are digraphs; never ligate them */
  hyphens:none;                  /* the hyphen is semantic: Marthar-thuun, Lan-kar, Soren-en */
  overflow-wrap:normal;
  text-transform:none;           /* the carved register's caps are content, not styling */
}
@media (prefers-color-scheme:dark){ [lang="x-valkry"]{ font-weight:500 } }
```

Ligature suppression and hyphen suppression are not polish. `kh` is the rasp of *loch* and
`k`+`h` is not; a ligature that joins them hides a phoneme. And a line break inside
`Marthar-thuun` splits a rank into two words that do not exist.

### 3.2 Scale

Root 16px. Everything in rem.

| Token | rem / px | Line | Family | Use |
|---|---|---|---|---|
| `--t-display` | 1.5 / 24 | 1.2 | Standard 600 | Mode title, landing only |
| `--t-valkry-lead` | 1.375 / 22 | 1.3 | Valkry 600 | Valkry line in a conversation plate; lexicon headword |
| `--t-valkry-body` | 1.125 / 18 | 1.35 | Valkry 600 | Valkry in drill prompts, phrasebook rows, lesson examples |
| `--t-head` | 1.0625 / 17 | 1.3 | Standard 600 | Section heads |
| `--t-body` | 1 / 16 | 1.5 | Standard 400 | Idiomatic gloss; lesson prose; everything readable |
| `--t-sub` | 0.875 / 14 | 1.45 | Standard 400 | Roots, source line, meta |
| `--t-ipa` | 0.875 / 14 | 1.4 | IPA stack 400 | Transcription |
| `--t-literal` | 0.8125 / 13 | 1.35 | Standard 400 | Word-under-word literal gloss |
| `--t-micro` | 0.75 / 12 | 1.4 | Standard 600, `all-small-caps`, `.08em` | Register seals, field labels |

Valkry set inline inside a Standard sentence keeps `1em` — the same size as the prose
around it — and is told apart by family, weight and colour. It never changes size
mid-sentence.

Measure: Standard prose caps at `68ch`. Valkry lines do not wrap unless they must; a
conversation line longer than the column breaks at a space, never inside a word.

### 3.3 Spacing, radius, elevation

```css
--s-1:4px;  --s-2:8px;  --s-3:12px; --s-4:16px;
--s-5:20px; --s-6:24px; --s-7:32px; --s-8:40px; --s-9:48px;
--r-1:2px;  /* seals' inner frames, inset strips */
--r-2:4px;  /* plates, sheets, fields, buttons */
```

Nothing is a pill. Things are panels or seals. Bone Steel is "hard-paneled — holds clean
geometric panel lines"; the Order Marks are "circular struck seals". Rectangles get 2–4px.
Circles get `border-radius:50%` and are reserved for the seals: the five mode marks, the
speaker control, the reveal control, the register mark.

No box shadows anywhere, in either scheme. Elevation is carried by ground step and 1px
rule. These are matte materials.

---

## 4. Layout and navigation

### 4.1 The five modes

Left to right, fixed order, never reordered, never hidden:

**Words · Lines · Drill · Rules · Speak**

Reference, phrasebook, drills, grammar lessons, conversation. Labels are in Imperial
Standard, not Valkry, and that is deliberate: naming the navigation in Valkry would mean
coining Valkry words for *lexicon*, *drill* and *lesson*, and those words do not exist. The
bible's own open-items list says the biggest gaps are primitives that cannot be
compounded. Coining them is the author's to do, not the interface's.

### 4.2 Phone (< 600px) — the default target

```
┌──────────────────────────────┐
│ header 48px                  │  mode name (left) · Dark/Glossed toggle (right)
├──────────────────────────────┤
│                              │
│ scrolling content            │  16px side padding
│ max-width none               │
│                              │
├──────────────────────────────┤
│ composer (Speak only) 56px   │  sticky above the strip
├──────────────────────────────┤
│ rank strip 56px + safe area  │  five seals, fixed
└──────────────────────────────┘
```

```css
body{ padding-bottom:calc(56px + env(safe-area-inset-bottom)); }
.strip{ position:fixed; inset:auto 0 0 0; height:56px;
        padding-bottom:env(safe-area-inset-bottom);
        background:var(--bone-0); border-top:1px solid var(--rule); }
```

The rank strip is five equal cells. Each holds a 22px struck-seal glyph above a
`--t-micro` label. The whole cell is the target: `48px × 48px` minimum, which at five
across fits any phone from 320px up (320 ÷ 5 = 64px). The active cell's seal has a 2px
`--accent` seam on its ring and its label goes to `--ink-0`; inactive seals are `--ink-2`
with a `--seam-dark` seam. `aria-current="page"` on the active link.

Nothing else is ever fixed to the bottom. The composer is the only thing that stacks above
the strip, and only in Speak.

### 4.3 Never being lost

Five rules, in order of importance.

1. **The strip is present at every width and in every state.** It is never hidden on
   scroll, never replaced by a hamburger, never animated away. On phone all five labels are
   always shown as text — five words fit, so icons alone are never used.
2. **Each mode keeps its own scroll offset and its own filter state.** Leaving Words at
   row 40 with "verbs" filtered and coming back lands you at row 40 with "verbs" filtered.
3. **There is exactly one cross-mode gesture, and it is not navigation.** Any Valkry word,
   anywhere in the application — in a conversation plate, a drill prompt, a lesson example —
   is a tappable token. Tapping it opens the **word sheet**: a bottom sheet carrying the
   headword, IPA, respelling, meaning, roots, register seal, speaker control, and one link
   "Open in Words". The sheet is modal, dismisses by swipe-down, backdrop tap or Escape, and
   **does not change the active mode**. This is the mechanism that makes it safe to be
   curious mid-sentence.
4. **The sheet and any in-progress drill push a history entry.** The device back button and
   the browser back gesture close the sheet or leave the drill. They never exit the
   application from inside one.
5. **The header always names the current mode, in one word, and nothing nests under it.**
   There are no second-level headers. Depth in this application is exactly one screen plus
   one sheet.

### 4.4 Landing

**Words**, scrolled to top, search field present but not focused — raising the keyboard on
open is hostile on a phone.

Above the search field, one standing-order strip, `--t-body`, one line, tappable, routed to
Drill:

> **Eleven words are due this dekhnoth.** Drill them.

`dekhnoth` is canon — "a ten-night; the soldier's reckoning period" (`valkry` / Lexicon —
Core Nouns). It is the application's unit of time everywhere a period is named. When
nothing is due the strip does not appear; it is not replaced with encouragement.

No dashboard. No streak. No daily goal. No progress ring at the top of the application.

### 4.5 Tablet, 600–899px

Single column, `max-width:36rem`, centred. The rank strip stays bottom-fixed and centres to
the same 36rem — it does not migrate to the side at this width, because a control that
moves between 599px and 601px is exactly the thing that makes people feel lost on a
rotating tablet. The header gains the Words search field inline, so searching does not cost
a scroll.

### 4.6 Desktop, ≥ 900px

Two columns.

- **Left rail, 88px**, fixed, full height: the same five seals, now stacked vertically,
  top-aligned, label beneath each seal. Identical glyphs, identical order, identical lit-seam
  state. The bottom strip is removed at this breakpoint and only at this breakpoint.
- **Main column, `max-width:44rem`**, centred in the remaining space.

### 4.7 Wide desktop, ≥ 1200px — the margin

A third column, `18rem`, appears to the right of the main column, separated by a 1px
`--rule`.

In Speak and in Rules, the margin holds the **literal gloss permanently**. The
word-under-word apparatus that phones have to fold away is simply always open on a desk,
aligned to whichever plate is nearest the vertical centre of the viewport. Plates stay two
layers; the third lives in the margin, the way a glossed manuscript carries its apparatus
beside the text rather than inside it.

In Words, the margin holds the full entry for the selected row, so the word sheet is never
needed at this width.

---

## 5. The conversation screen

### 5.1 What it is

You write or speak Valkry. A Velakhar answers in Valkry. The partner is a **Sevkar** — a
squad sergeant, "addressed as *Sev* by squad members" (`marthar` / Ranks). You are junior
to them. They correct you and they do not congratulate you.

The register the partner must hold, which is as much a build instruction as the CSS:

- Short lines. Verb-final. Subject → Object → verb.
- No exclamation marks. No praise. No emoji. No "well done", no "nice try".
- Attested vocabulary only.
- **The partner may not coin Valkry words.** When the learner reaches for a word the
  language does not have — the bible names the gaps explicitly: *name*, *orphan*, *bone*,
  *hand*, *to speak*, *to carry*, *to see* — the partner answers in Standard and says so.
  The copy is fixed: **"There is no word for that. Not yet."** It does not improvise one, it
  does not offer a plausible compound, and it does not say which root it would build from.
  New Valkry is the author's to make, and a generative partner is the single most likely
  thing in this application to quietly put invented canon in front of him.
- The partner never sings and never writes `Vaelthuun` in full. Laymen and soldiers clip it
  to `Vael` (`valkry` / The Sacred Word). A Sevkar is a soldier.

### 5.2 The plate

Not a bubble. A **plate** — the order's panels are hard-edged and struck, and 4px radius
on a flat ground is the right shape for them.

Two kinds, told apart without colour:

**The Sevkar's plate** — flush to the left edge of the column, ground `--bone-1`, 1px
`--rule`, and a 3px `--steel` seam down its left edge. The Wreath catches light; so does
this.

**Your plate** — inset `32px` from the left, ground `--inset`, no border, and a 3px seam on
its left edge that is `--seam-dark` when the line was right and `--accent` when it was not.
Recessed and indented: yours is the thing being examined.

### 5.3 Four layers in one plate

The layers, in fixed vertical order, are: **Valkry · idiomatic · literal · correction**.
They never all render at full weight at once, and three devices stop the wall.

**First: the correction does not belong to the Sevkar's plate.** It appears only on your
own, and only when you were wrong. So the Sevkar's plate is at most three layers and yours
is at most three.

**Second: typographic rank is absolute.** Each layer is smaller, lighter and quieter than
the one above it, so the eye reads down a slope rather than across a block.

```
row 1   Valkry       1.375rem / 1.3   serif 600    --ink-0     always
row 2   idiomatic    1rem    / 1.5    sans  400    --ink-1     shown when Glossed
row 3   literal      0.8125rem/1.35   sans  400    --ink-2     on demand, in an --inset strip
margin  correction   0.875rem/1.45    sans  400    --ink-0 + --accent   only when wrong
```

**Third: a global reading state, taken from the bible's own description of how Valkry works
on the page** — "translation is per-chapter and optional. Usually glossed; sometimes left
dark to keep readers hungry" (`valkry` / On the Page). The header toggle has exactly these
two positions:

- **Glossed** — the default for a new learner. Row 1 and row 2 render. Row 3 folded.
- **Dark** — row 1 only. Everything else folded.

The toggle is a two-position segmented control, 44px tall, labelled **Dark · Glossed**,
persisted to `localStorage`. It governs every plate at once, including ones already on
screen. There is no per-mode override and no "auto".

### 5.4 Default and on demand

| | Dark | Glossed |
|---|---|---|
| Valkry line | shown | shown |
| Idiomatic | folded | shown |
| Literal, word-under-word | folded | folded |
| Correction (your plates only) | **shown** | **shown** |

Corrections never fold, in either state. An error does not get to stand uncorrected because
the reader is in a hungry mood.

**The reveal control** sits at the plate's bottom-right: a 44×44 target holding a 20px
struck-seal ring. It is a three-stop ladder, and the ring reports which stop you are on
without a label — the Order Mark principle, read at a glance:

- ring unlit — nothing revealed beyond the Valkry
- upper-right quadrant lit `--accent` — idiomatic shown
- full ring lit `--accent` — literal shown

Tapping advances one stop and wraps from full back to unlit. Tapping anywhere else on the
plate body does the same thing, so the whole plate is a 1-stop advance and the ring is the
state readout. Long-press is not used for anything.

### 5.5 The literal layer

Word-under-word, in real `<ruby>`, in a recessed strip:

```html
<p class="literal" hidden>
  <ruby lang="x-valkry">Du'<rt lang="en">we</rt></ruby>
  <ruby lang="x-valkry">marth<rt lang="en">the line</rt></ruby>
  <ruby lang="x-valkry">vesh<rt lang="en">guard</rt></ruby>
</p>
```

```css
.literal{
  margin:var(--s-3) 0 0; padding:var(--s-3);
  background:var(--inset); border-radius:var(--r-1);
  font-size:var(--t-literal); line-height:1.35; color:var(--ink-2);
  ruby-position:under; -webkit-ruby-position:after;
  display:flex; flex-wrap:wrap; column-gap:var(--s-3); row-gap:var(--s-4);
}
.literal rt{ font-family:var(--font-standard); font-weight:400; letter-spacing:0 }
.literal ruby{ font-size:var(--t-valkry-body) }
```

Flex with an explicit `row-gap` rather than normal inline flow, because ruby annotations
set under the line collide with the next line's ascenders otherwise. Where `ruby-position`
is unsupported the annotation renders above instead of below; that is acceptable and needs
no fallback branch.

The final word of every Valkry line is where the stress lands and where the meaning lands —
verb-final, final stress. The last `<ruby>` in the strip gets a 2px `--rule` underline
extending its full width. One mark, pointing at the thing the language is built around.

### 5.6 The correction

Hung on your own plate, below the Valkry, separated by an 8px gap and a 1px `--rule`. Three
parts and no more.

**The struck line.** The line reprinted, with the faulty token struck and the right one set
immediately after it:

```html
<p class="struck" lang="x-valkry">
  Ve' <s>vesh na</s> <ins>na vesh</ins>.
</p>
```

```css
.struck s{ text-decoration:line-through; text-decoration-color:var(--accent);
           text-decoration-thickness:1.5px; color:var(--ink-2) }
.struck ins{ text-decoration:none; color:var(--accent);
             border-bottom:1.5px solid var(--accent) }
```

Only the faulty span is struck — the transposed pair here, a single token where a single
token is wrong — never the whole line. The rest is left alone, because most of it was right
and saying so by omission is the register.

**One sentence of rule**, `--t-sub`, `--ink-1`, hard-capped at 90 characters, naming the
machinery and not apologising for it:

> The tense particle goes before the verb. `na vesh`, never `vesh na`.

**One control.** A 44px text button, `--accent`, labelled **Say it again.** It refills the
composer with the corrected line and places the cursor at the end. Not "Try again", not
"Retry", not "Practice this".

There is no third part. No "you're close!", no percentage score, no colour-coded accuracy
bar.

### 5.7 When the line was right

Nothing is added. The plate carries its seam in `--seam-dark`, the Sevkar answers, and the
conversation continues. No tick, no green, no sound, no haptic, no "Correct!".

The one place this is stated to the learner is a single line in the Speak mode's empty
state, so the absence is legible as a choice rather than a bug. See §9.

---

## 6. Speaking and listening

### 6.1 Capability probe, run once at boot

Both controls are built from the same rule: **a control that cannot work is not rendered.**
There are no disabled buttons in this application.

```js
// speech out
const canSpeak = await (async () => {
  if(!('speechSynthesis' in window)) return false;
  let v = speechSynthesis.getVoices();
  if(v.length) return true;
  return new Promise(r => {
    const t = setTimeout(() => r(speechSynthesis.getVoices().length > 0), 1500);
    speechSynthesis.addEventListener('voiceschanged', () => {
      clearTimeout(t); r(speechSynthesis.getVoices().length > 0);
    }, {once:true});
  });
})();

// speech in
const canHear = !!(window.SpeechRecognition || window.webkitSpeechRecognition);
```

`getVoices()` is empty on first call in Chromium and on some Android builds; the
`voiceschanged` wait with a 1500ms ceiling is required, not optional.

When `canSpeak` is false the speaker control is never inserted into the DOM, and the IPA
moves into the space it would have taken — the row stays balanced and no hole opens. When
`canHear` is false the composer's microphone control is never inserted and the text field
takes its width. Neither absence is explained unless the learner asks: the word sheet's
footer then reads, once, `--t-sub`, `--ink-2`:

> This device has no voice for it.

### 6.2 The speaker — three states

A 44×44 target holding a 24px struck-seal ring, `--ink-2`, with a 2px seam arc on the
ring's right side.

**Idle.** Seam is `--seam-dark`. Accessible name: *"Say vesh aloud"*.

**Speaking.** Seam lights to `--accent` and **advances around the ring** in proportion to
the utterance, driven by `SpeechSynthesisUtterance`'s `boundary` events where they fire and
by a linear estimate from `text.length / rate` where they do not. The ring does not spin,
pulse or breathe. `aria-pressed="true"`. Accessible name becomes *"Stop"*. A second tap
calls `speechSynthesis.cancel()`.

**Failed.** On the utterance's `error` event: seam returns to `--ink-2`, and a 1.5px
`--ink-2` hairline is drawn across the ring at 45°. One line appears beneath the row,
`--t-sub`, `--ink-2`:

> It would not say it. Read the transcription.

The strike clears on the next successful utterance. The control stays live — a failure is a
state, not a removal. Removal is only for the capability being absent at boot.

**Defaults, from the sound of the language.** Rate `0.75` (carried from
`valkry-speaker.html`), pitch `1.0`, no pitch contour. Valkry is "hard, consonant-led and
stopped — a language that does not sing"; a browser voice given its head will glide, and the
slow rate is what stops it. Rate is adjustable 0.3–1.1 in Words.

**The stress drill**, carried over whole from the existing page: an optional toggle that
re-utters the word with the final syllable lifted, because "stress falls on the FINAL
syllable… every sentence ends on a hard stressed beat — the signature of the language"
(`valkry` / Sound). It is the one thing a synthesiser can actually teach here, and it is
worth the control.

### 6.3 The microphone

Valkry is not a language any recogniser knows. The honest design consequence runs through
every part of this control.

Recognition runs with `lang` set to the device locale and
`interimResults:false`, `maxAlternatives:3`. The returned strings are treated as a
**phonetic reading of what you said, not a transcript**. Each alternative is normalised and
matched against the lexicon's respelling field (the `re:` values already in the dataset:
`kahr`, `khahr`, `nawth-khahr`) by Levenshtein distance over a collapsed consonant map.
Best match above threshold is offered; nothing is ever sent without your confirmation.

**Idle.** 44×44 seal at the composer's left, ring `--ink-2`, seam `--seam-dark`.
Accessible name: *"Speak your line"*.

**Recording.** Tap to start, tap to stop — not press-and-hold, which fails for long lines
and for anyone with a motor impairment. The ring's seam lights full `--accent` and the ring
fills with a live amplitude read from an `AnalyserNode`: a 2px `--accent` arc whose length
tracks RMS, updated on `requestAnimationFrame`. A `--t-micro` label appears beside the
composer: **Recording.** Auto-stop after 1.2s of silence or 20s hard, whichever first.

**Heard.** The composer fills with the best match and a `--t-sub` line sits above it:

> Heard as `vesh`. Change it if that is wrong.

The word *heard* is doing load-bearing work. The application never claims to have
understood Valkry, because it did not.

**Denied.** If the permission prompt is refused, the control is removed from the composer
for the rest of the session and the field expands into its place. One dismissible line
appears once, `--t-sub`, `--ink-2`:

> This device will not pass the microphone through. Type instead.

No disabled microphone icon is ever shown. A dead button in a sergeant's hands is worse
than no button.

---

## 7. Motion

Sparing, and specified by location. One shared easing, one shared duration scale.

```css
--ease:cubic-bezier(.2,.6,.2,1);
--d-fast:120ms;  --d-base:160ms;  --d-slow:200ms;
```

### Where motion is used — the complete list

1. **A plate arriving.** `opacity 0→1` plus `translateY(8px→0)`, `--d-base`, `--ease`. Only
   on entry. Nothing on exit; plates do not leave.
2. **The literal strip opening.** `grid-template-rows:0fr→1fr` plus `opacity`, `--d-fast`,
   `--ease`. No bounce, no overshoot.
3. **A seam lighting.** `background-color`, `--d-fast`, `linear`. Applies to the speaker,
   the microphone, the active mode seal and the reveal ring. No glow, no pulse, no halo.
4. **The speaker's progress arc** advancing around the ring during an utterance.
5. **The microphone's amplitude arc** during recording. This is the only continuously
   animating element in the application, and it exists because the level is a status that
   has to be live.
6. **Mode change.** The lit seam moves along the strip, `--d-slow`. The content does not
   slide — it cross-fades at `--d-fast`. Sliding panes behind a five-item strip is where a
   person loses track of which way is back.
7. **The word sheet.** Slides up `translateY(100%→0)`, `--d-slow`, `--ease`; backdrop
   `opacity`, `--d-fast`.

### Where motion is forbidden

- **No indefinite spinners.** Loading is a seam filling left to right, once. If it reaches
  the end before the answer arrives it holds lit and the word under it changes. See §8.
- **No spring, bounce or overshoot, anywhere, ever.** Valkry is a stopped language: closed
  syllables, content words landing on a consonant. Nothing in this interface rebounds.
- **No skeleton shimmer.** A pending plate is a static `--inset` block at the height of one
  line. Shimmer is a decorative animation pretending to be information.
- **No celebration.** No confetti, no streak flame, no level-up, no badge reveal, no
  success haptic, no success sound. There is no celebration state at all.
- **No parallax, no scroll-driven effects, no hover-lift on touch targets.**
- **No fake typewriter reveal.** Streamed text appears at the rate it streams. The
  application does not animate characters it already has.
- **No cross-fade on theme change.** Light/dark switches instantly.

### Reduced motion

```css
@media (prefers-reduced-motion:reduce){
  *,*::before,*::after{
    animation-duration:.01ms !important; animation-iteration-count:1 !important;
    transition-duration:.01ms !important; scroll-behavior:auto !important;
  }
}
```

Beyond the blanket rule, two specific substitutions:

- The microphone's amplitude arc stops animating. The ring sits statically full-lit
  `--accent` and the label **Recording.** is promoted from `--t-micro` to `--t-sub`, so the
  state is carried by text rather than by movement.
- The speaker's progress arc does not advance. The ring is lit for the duration and unlit
  after; the accessible name still changes to *"Stop"*.

Smooth scrolling is off under reduced motion; the sheet appears without the slide.

---

## 8. States

Real copy. Standard English, because the interface speaks Standard — but Standard as the
Velakhar speak it: flat, declarative, short. Attested Valkry appears only where the bible
attests it.

Every state block is the same shape: a Valkry line or a short Standard heading at
`--t-head`, one or two lines of `--t-body` in `--ink-1`, and at most one control. Never an
illustration. Never an exclamation mark.

### Empty — Words, search with no match

> **Nothing of that shape is written down.**
> One hundred and nineteen words are held here. Try fewer letters, or search the Standard
> meaning instead.

### Empty — Drill, nothing due

> ### Vesh.
> Nothing stands due. The next words come up in four nights.

`Vesh.` is attested: "I stand / I watch → Understood, I'm on it" (`valkry` / Lexicon —
Particles, Numbers, Set Phrases). It is the right word for a clear watch. Rendered in
`--font-valkry`, `--t-valkry-lead`, with its gloss beneath at `--t-sub`, `--ink-2`: *I
stand.*

### Empty — Lines, a filter with nothing in it

> **No lines are kept for that.**
> The phrasebook holds what the bible attests and nothing else. Nothing has been invented
> to fill the gap.

### Empty — Speak, first open

> ### Vael na vesh.
> *The Quiet is watching.*
>
> A Sevkar has the watch with you. Write a line in Valkry, or say one.
>
> They will answer in Valkry and correct what you get wrong. They will not tell you when
> you get it right — when nothing is corrected, nothing was wrong.

`Vael na vesh.` is attested as the high greeting, with the answer `Du' vesh.`
(`valkry` / Oaths, Greetings & Cant). The composer is pre-filled with nothing, but a
`--t-sub` hint under it reads: *The answer is* `Du' vesh.`

### Loading — anything fetched

Never a spinner. A 2px `--accent` seam fills left to right across the top of the pending
region over 900ms, then holds lit. Beneath it, one word at `--t-sub`, `--ink-2`:

> Holding.

If nothing has arrived after six seconds the word changes, once, and does not change again:

> Still holding.

### Offline

Replaces the composer in Speak; appears as a one-line bar under the header everywhere else.

> ### The route is cold.
> No answer from the other side. Words, Lines and Rules are already yours — they are held
> on this device. Drill keeps your count and sends it when the route opens.
>
> [ Try the route again ]

"The routes went cold" is the bible's own phrasing for how the region was sealed
(`velakhar` / The Abandonment). The copy also does the honest work of telling the learner
exactly which four-fifths of the application still function.

### Error — a request failed

> ### It broke.
> Not your line. Say it again.
>
> [ Say it again ]

`drath` is "to break — to lose the Quiet; to panic". The heading is in Standard rather than
Valkry because a bare `Drath.` reads as an imperative, which would invert it.

### Error — the partner returned nothing usable

> **The Sevkar did not answer.**
> Say it again, or write it another way.

### Streaming — the reply is still arriving

The Sevkar's plate renders immediately, empty, at the height of one line. The Valkry fills
in as it streams, in `--ink-0` at full weight from the first token — it is not greyed and
then darkened.

A 3px `--accent` seam runs the plate's left edge for the duration, replacing the usual
`--steel`. A `--t-micro` label sits above the plate, `--ink-2`:

> ANSWERING

**The gloss layers do not render until the Valkry line is complete.** A half-finished
verb-final sentence has not yet landed on its verb, and glossing it as it arrives would
teach the wrong shape. When the stream closes, rows 2 and 3 appear according to the current
reading state, with no animation beyond the standard reveal.

If the stream dies mid-line, the partial Valkry stays on the plate, the seam goes
`--ink-2`, and the label is replaced by:

> **It cut off.** [ Ask again ]

### Session end — the learner closes Speak after five or more exchanges

A final plate, from the Sevkar, not generated:

> ### Vael to vesh.
> *May the Quiet keep watch over you.*
>
> The answer is `Du' vesh.`

Attested parting blessing and its attested reply (`valkry` / Lexicon — Particles, Numbers,
Set Phrases). If the learner types `Du' vesh.` it is accepted and the conversation closes.
If they type anything else, the Sevkar does not correct it. Some things are not a drill.

---

## 9. Accessibility

Target: WCAG 2.1 AA, verified where it can be computed. §2.3 carries the colour maths.

### 9.1 Focus

```css
:focus{ outline:none }
:focus-visible{
  outline:2px solid var(--steel);
  outline-offset:2px;
  border-radius:var(--r-2);
}
```

`--steel` is 9.88:1 on `--bone-0`, 11.08:1 on `--bone-1` and 8.19:1 on `--inset` in light;
9.44 / 8.60 / 7.65 in dark. It clears 3:1 on every ground in the application, including the
recessed learner plate and the inside of the word sheet, which is why focus uses the Wreath
colour rather than the accent — the accent is a state, and a focus ring that borrows a
state colour makes "focused" and "speaking" look alike.

`outline:none` appears exactly once in the stylesheet, in the `:focus` rule above, and is
immediately re-established by `:focus-visible`. It appears nowhere else.

Focus order follows DOM order. The word sheet traps focus while open, returns focus to the
token that opened it on close, and closes on Escape. The composer is the first focusable
element in Speak after the header.

### 9.2 Touch targets

- Minimum **44×44 CSS px** for every interactive element, including the inline Valkry
  tokens inside a plate — these get `padding:2px 0` and a `::before` pseudo-element
  expanding the hit area vertically to 44px without disturbing the line box.
- **48×48** for the five mode cells and for the composer's send control.
- **8px minimum** between adjacent targets. The reveal ring sits 8px clear of the plate's
  padding box on every side.
- The strike-and-correction block contains exactly one target ("Say it again"), 44px tall,
  full remaining width — no ambiguity about what is tappable inside a correction.

### 9.3 A Valkry word with IPA beside it

The IPA must never be read out. VoiceOver renders `/ˈvɛʃ/` as "slash vesh slash" at best
and as a string of character names at worst, and NVDA with symbol level set high reads the
stress mark aloud. The transcription is for the eye.

```html
<div class="row">
  <span class="word" lang="x-valkry">vesh</span>
  <span class="ipa" aria-hidden="true">/ˈvɛʃ/</span>
  <span class="sr-only">
    Valkry word, vesh. Said: vesh, rhyming with fresh. Stress on the final syllable.
    Meaning: to keep watch, to guard, to stand.
  </span>
  <span class="mean" aria-hidden="true">to keep watch; to guard; to stand.</span>
</div>
```

```css
.sr-only{
  position:absolute; width:1px; height:1px; padding:0; margin:-1px;
  overflow:hidden; clip:rect(0 0 0 0); clip-path:inset(50%); white-space:nowrap; border:0;
}
```

The spoken form comes from the dataset's existing respelling field, not from the IPA. The
order is fixed and is the order the information is needed in: **what it is, how it is said,
where the stress falls, what it means.** The visible meaning is `aria-hidden` because the
`sr-only` text already carries it; it is not read twice.

For a multi-word line the same pattern applies at line level, with one `sr-only` block, not
one per token. Tokens inside a plate carry `role="button"` and an accessible name of
*"vesh — open word"*; they do not repeat the meaning.

Ruby in the literal strip: `<rt>` is announced inline by most screen readers and produces
"du we marth the line vesh guard", which is in fact the right reading of a literal gloss.
Leave it. Do not `aria-hidden` the `<rt>`.

### 9.4 Announcing a correction without re-reading the plate

The plate itself is `aria-live="off"`. Nothing about a plate is announced by virtue of
existing.

The correction lives in its own region, which contains **only the rule sentence** — not the
Valkry, not the struck line, not the plate:

```html
<p class="rule-note" role="status" aria-live="polite" aria-atomic="true">
  Correction. The tense particle goes before the verb. Say na vesh, not vesh na.
</p>
```

The struck line above it is `aria-hidden="true"`, because `<s>` and `<ins>` either announce
nothing useful or announce "deletion… insertion…" around tokens that mean nothing out of
context. The rule sentence says the same thing in one utterance.

The sentence is written so it survives being heard with no visual context: it names what
happened ("Correction."), states the rule, and gives the right form last, which is the part
worth remembering. It is capped at 90 characters so it is never truncated by a verbosity
setting.

### 9.5 Announcing a streamed answer

A streaming reply is **not** in a live region — a polite region updated per token produces
a stutter of partial words.

When the stream closes, a single separate `role="status"` region, visually hidden, is
written once:

```html
<p class="sr-only" role="status" aria-live="polite" aria-atomic="true">
  Answer. Vael na vesh. The Quiet is watching.
</p>
```

Valkry first, then the idiomatic gloss, regardless of the Dark/Glossed state — a screen
reader user in Dark mode still needs to know what was said, and the toggle is a visual
hunger device, not an accessibility setting.

Focus is not moved. The learner stays in the composer.

### 9.6 The rest

- `prefers-contrast:more` raises `--rule` to `--ink-2` and `--ink-2` to `--ink-1`, and
  thickens every seam from 2px to 3px.
- Everything is in rem; the layout survives 200% text zoom. At 200% the five mode labels
  shrink to `--t-micro` and truncate with an ellipsis; the 48px targets and the accessible
  names do not change.
- `<html lang="en">`. Valkry is marked `lang="x-valkry"` throughout — a private-use subtag,
  which is correct, and which also stops a screen reader attempting English phonics on it.
- The mode strip is a `<nav>` of links with `aria-current="page"`, not a tablist. Tab
  semantics would promise arrow-key navigation between panels that is wrong for five
  separate views.
- Headings run `h1` (application name, visually hidden) → `h2` (mode name in the header) →
  `h3` (sections within a mode). No level is skipped.
- A visible skip link, first in tab order: *"Skip to the conversation"* in Speak, *"Skip to
  the lexicon"* elsewhere.
- Form fields have real `<label>` elements, not placeholders. The composer's label is
  visually hidden and reads *"Write a line in Valkry"*; its placeholder is empty.

---

## 10. Mode contents, in brief

Enough to build from. The content itself is in `valkry-speaker.html`'s dataset and in the
`valkry` entry.

**Words.** Search plus two filters: kind (roots · verbs · particles · numbers · ranks ·
phrases · names) and register (plain · high · sacred). Each row: headword, IPA, meaning,
roots where the compound is attested, source line, speaker control, cloth bar. Sacred-register
rows carry a 2px `--gold` seam and a standing note — *Priest-only, and only in prayer.
Soldiers clip it to* `Vael`. High-register rows carry the note that `-eth` attaches here and
nowhere else. The page's two existing footnote sections — the readings the Sound thread does
not cover, and the places the written lexicon argues with its own sound laws — move into a
"Notes" section at the bottom of Words, unchanged.

**Lines.** The attested phrases, grouped by occasion: greeting and its answer, the high
greeting and its answer, parting, the one man's oath, the creed triad, the two Fall
inscriptions. Where the bible attests a reply, the reply is shown with the line — greeting
and acknowledgement are one system in this language and splitting them would be wrong.

**Drill.** Four types, each drilling something the grammar actually does:
particle placement (`du ve na sho nu ka`); verb-final order, by dragging the verb to the
end; final stress, by hearing a word and choosing the beat; and the doublet choice between
the high Valkar-descended word and the worn bound form (`vesh`/`sev-`, `khar`/`-har`,
`dren`/`drenn-`). Scheduling runs on `dekhnoth`: a word returns after 1 night, 3, 10 (one
dekhnoth), 30, then 100. Progress shows as the prayer-cloth bar — absent, `--cloth-1`,
`--cloth-2` — and as nothing else. No percentages, no streak, no XP.

**Rules.** One lesson per rule, in the order the bible's own Grammar thread gives them:
word order, particles, plural, tense, negation, question, `-eth`, the carved register,
the doublets, names as substrate ground, taking in a world. Each lesson is one screen: the
rule in two sentences, three attested examples, two drill items. Nothing is invented to
pad a lesson; where the bible marks something open, the lesson says so and stops.

**Speak.** §5.

---

## 11. Build notes

- One published page. No framework required; if one is used, the DOM shapes in §5 and §9
  are the contract.
- Words, Lines and Rules are fully static and must work with no network. Cache them on
  first load. Drill state is local and syncs opportunistically. Only Speak needs the
  network, and §8's offline copy says so plainly.
- One webfont (Spectral, three weights, Latin subset, preloaded, `font-display:swap`).
  Everything else is system.
- No analytics that gate the interface. No modal on first open — the Speak empty state in
  §8 is the entire onboarding.
- `<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">`
  for the safe-area insets.
- Respect `env(keyboard-inset-height)` where available so the composer is not covered on
  iOS; fall back to `visualViewport` resize handling.

---

## 12. What came from the bible and what did not

Stated plainly so nothing here is mistaken for canon.

**From the bible, cited above:** Bone Steel's matte warm white and hard panels; the Marlock
charcoal; oxblood as the order's single colour and the emblem's; gold as the Halvethun's
one chain and the Korvuun-en's one thread; the Drennar Wreath catching light; the
prayer-cloth going from white to dark with use; the Inquisition's seam being light and not
lining; rank being read off a chest emblem at distance; the Order Mark as a struck circular
seal; `dekhnoth` as the soldier's reckoning period; `Sevkar` and the address *Sev*;
glossed-versus-left-dark as the bible's own description of how Valkry sits on the page; the
stress on the final syllable; the hyphen being semantic; `kh` being a rasp distinct from
`k`+`h`; and every Valkry line quoted in the copy above, which is attested verbatim.

**Mine, and open to being thrown out:**

- Reading the prayer-cloth's white-to-dark wear as a progress indicator for drilled words.
  The cloth is canon; using it for this is a metaphor and nothing in the bible says a cloth
  darkens with study.
- The spaced-repetition interval ladder (1, 3, 10, 30, 100 nights). `dekhnoth` is canon;
  that schedule is arbitrary and chosen because it is a reasonable curve.
- Calling a message a *plate*, and the navigation a *rank strip*. Naming conventions for
  this document, not Velakhar terms.
- The reveal ring's three-stop quadrant readout. Derived from the Order Mark's "read at a
  glance" principle; the specific mechanism is invented.
- The desktop margin column holding the literal gloss permanently.
- All interface copy in §8 that is in Standard. The Valkry in it is attested; the English
  around it is written for this application.

**Deliberately not done:** no Valkry word was coined anywhere in this spec, in the
navigation labels, in the empty states or in the microcopy. The gaps the bible names —
*name*, *orphan*, *bone*, *hand*, *to speak*, *to carry*, *to see* — stay gaps, and §5.1
makes refusing to fill them a hard rule on the conversation partner, which is the one part
of this application capable of inventing canon at speed.
