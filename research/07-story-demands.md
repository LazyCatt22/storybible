# 07 — What the Story Demands of Valkry

A measurement, not a proposal. Nothing here changes the bible, the language files, or
anything else. Where a demand is stated, the entry and thread it comes from is named.
Where I am reasoning rather than reporting, it says so.

**Sources read in full:** `story_mindmap.html` — the `DEFAULTS` region brace-matched,
`json.loads`'d, and every top-level key and list group walked except `changelog`
(555 KB of live canon across 53 keys: `characters`, `houses`, `plotArcs`,
`worldLocations`, `themes`, `glossary`, `openItems`, `pinnedIds`, the four pillars, the
nine Orders, and the places, concepts and factions). Plus `valkry/GRAMMAR.md`,
`valkry/DICTIONARY.md`, `valkry/CORPUS.md`, and the language-bearing sections of
`working-locks.md`.

**The two clocks, stated before anything below touches a span.** Founding Years
BFF 5 → AFF 0, ~5 Andromeda years against a few Earth hours, Devansh 16 → 21 lived.
Decade of Returns AFF 0 → AFF ~1,200, ~12 Earth years against ~1,200 Andromeda years at
~1:100; Earth-reckoned 15 → 27, lived 21 → ~33-34; the permanent six-year offset between
his lived age and the age Earth counts.

---

## 0. One correction to the brief, first, because everything in Part 4 depends on it

The brief asks for the thirty-one attested utterances. The corpus's Part One claims
thirty-one and describes itself as "every utterance the bible records, which is the
ground truth and does not change."

It is not. I checked every string in the list against the live bible text and against
the changelog.

**Fourteen of the thirty-one are not in the bible anywhere.** The nine grammar drills
and five verb drills — `du kar`, `ve korth`, `na korth`, `sho korth`, `nu korth`,
`To na drath ka?`, `ve dren`, `sho dren`, `nu dren`, `ve drok`, `sho drok`, and the two
derived spoken forms `Du' te vael, du' te vesh.` and `Du' te dren, du' te sevh.` — appear
in neither the live entries nor the changelog. They were coined inside the language
files and then listed as ground truth.

**Three sentences that are in the bible are missing from the list.** The `valkry`
entry's Register Ladder thread, under "Three mouths, one question," prints:

> A Vaelkar: **Vael na vesh. Du' thar sevh.** · A Sevkar: **Vesh.** ·
> A Tharen: **Ve' na vesh. Du' kar na vesh.**

`Du' thar sevh.`, `Ve' na vesh.` and `Du' kar na vesh.` are attested canon and the corpus
does not record them. Worse, GRAMMAR 4.7 ("Three lines") rewrites the same scene with
different sentences — `Vaeleth khar na vesh. Vael la ha thar dalth.` for the Vaelkar and
`Da ve' du kar na vesh ho.` for the Tharen — without saying it is a substitution.

**And one of the three does not mean what the bible says it means.** The bible glosses
`Du' kar na vesh.` as "Our soldiers are watching." Under GRAMMAR 3.7 a possessor needs
`da`, and under 3.9 a plural needs `du`. The string as printed parses as *we / soldier /
NOW / watch*. The validator passes it — it checks structure, not sense — but it passes it
as a different sentence. The gloss requires `Da du' kar na vesh.` or `Da du' du kar na
vesh.`, both of which the checker also passes.

So the real count of what the bible holds is **twenty-one distinct items, fifteen of them
clauses.** Those are the things a rebuild may not break. The other fourteen are the
language files' own work and can be revised like anything else in them.

---

## 1. Every Velakhar-facing scene the bible implies

Built from the entries, not from imagination. Organised by where in the saga it sits.

### 1a. Book One — and the finding that matters most

**Book One contains almost no Velakhar-facing scene at all.**

`kidnap-arc` / Emotional Spine: "The first half of the book keeps both groups AWAY from
the major factions — no Velakhar, no Imperium of consequence. Pirates, raiders, frontier
settlements, ordinary scum and squalor of the galactic edge." Group A is stranded on
Ossarai-Vhen and "are NOT taken by the Velakhar; through the first half they stay away
from the major factions entirely" (Group A thread). Group B falls in with "a frontier
rebel fragment (small group, not Velakhar)" (Group B thread). Devansh is "stranded on an
uncharted planet throughout" and the climax is the wizard-aliens, who are explicitly not
the Choir (`aliens` / What They Actually Are).

The Velakhar enter Book One exactly once, as a mystery layer: "Velakhar's certainty about
the Quiet Lord another" (`kidnap-arc` / Tone and Texture). That is rumour reaching
refugees, not speech in a room.

The consequence for the language is large and should be stated plainly: **Book One needs
Valkry to exist and barely to be heard.** Whatever Valkry appears is a name, a creed
overheard, a carved line on a wall somebody else built. The twenty-one attested items
already over-serve that requirement by a wide margin.

### 1b. The Marthar and the Fall (`marthar` / The Fall)

The richest designed scene-set in the bible, and almost all of it is wordless.

- **The Silence Hall.** A pilgrim walks through the spray, chooses a carved seat bearing
  a dead soldier's name, and holds absolute silence for hours, days, sometimes a week.
  "NO PRIEST. NO INSTRUCTION."
- **Emerging.** "the squad meets them with prayer-cloths. The Vaelkar greets them at the
  basin edge. The pilgrim has BEEN WITH THE DEAD."
- **The Alignment.** Twice a Therrad year at most, the two statues appear to bow over
  twenty minutes and look down at the pilgrims. "Every pilgrim present during this window
  is SEEN by the dead. The most important moment in any Velakhar soldier's life that is
  not combat or death."
- **The Mirror Pool,** and the Marthar saying that goes with it: *"you stand in the same
  water the dead stand in."* In English. It is the only Velakhar proverb in the bible and
  it has no Valkry behind it.
- **The two inscriptions,** `DU VAEL, DU VESH` and `DU DREN, DU SEVH`, carved by the
  shadow army during Devansh's visit — the only Valkry outside the `valkry` entry.

### 1c. The Marthar in the field (`marthar` / Ranks, Tech, Visual Identity)

- **Donning a refit Marlock.** "The inner plate against the new soldier's chest is
  engraved with the names of every prior wearer … The names are read by the soldier in
  the moment of donning. The dead are inside the armor."
- **A squad under Bondsense,** moving "as one organism," where the language's job is to be
  unnecessary.
- **The Drathskar.** A squad's discipline starting to break under sustained psychic
  attack; the Sevkar triggers the pulse, which "signals embedded Vaelkar for immediate
  religious attention." A scene of breaking, a word for breaking, and a call for a priest.
- **A sergeant and a recruit.** The rank ladder specifies the address rules precisely —
  `Sev` for the sergeant, never for a `Sevthuun`; the Drennar's survivorship bar.
- **The prayer-cloth,** accumulating names in fine red script, never washed, buried with
  the soldier.
- **A Lock assigned,** with "soldier's name engraved on the stock in their own hand on the
  day of assignment," and veterans who "speak of their Lock the way a horseman speaks of
  his horse."

### 1d. The Vaeltharn (`vaeltharn`, `velakhar` / Their Religion)

- **The korth** — the pyre, performed by a priest, described by a soldier.
- **The sekh** — putting down the risen tainted dead. `ordren`.
- **Sarnvesh** — the daily recitation of dead names. "Children learn names of dead before
  most other things."
- **Marriage and birth rites,** performed by Acolytes, including the real decision about
  which `gansarn` a marriage keeps (GRAMMAR 4.12; Halix Drath took his wife's).
- **A Vaelkar writing the red script down his own robe,** one line per rite attended, in
  ink "mixed with a drop of the priest's own blood and a drop from the prayer-cloths of
  the dead they have attended."
- **The mask,** engraved inside against the lips with the name of the priest's first dead:
  "When the Vaelkar speaks through the mask, they are speaking through that name."
- **The black thread,** woven with hairs from a Choir-touched corpse. "A Vaelkar found
  without the thread, or refusing to take one, is removed from service."
- **The Halvethun's confirmation rite on Halven** — mechanics pending design in the bible.
- **The blood-rite** that creates Lan-kary, at an Order's home world, and the consecration
  at which Saa gives a Lan-kar a name that is not a Velakhar name.
- **Temple schools:** novices taken into custody in childhood, observed, returned to
  civilian life or directed to Marthar or Korven service if they show no vocation.

### 1e. The Kharvurn (`kharvurn`, `renn-vesari-olethan`)

- **A bridge under damage.** Written out in CORPUS 8 and marked partial.
- **Void-burial aboard ship,** by a Vaelkar who is "PART OF THE CREW, not visiting
  priests," who "eat with sailors, marry crewmen who fall in love during the tour."
- **Renn attending the funerals of his dead** and "never delegat[ing] the duty."
- **Renn giving an order that will kill some of his crew** — one of the named moments the
  performance cracks.
- **A ship's private name.** "He has never named her aloud to anyone, but he calls her
  something when no one is on the bridge with him."
- **Returning from a four-year tour** to a civilization that has moved on — "Sailors who
  left planetside friends find them years older, married, or dead." The bible calls this
  "the Kharvurn's most defining lived condition," and the Valkry for it is one set phrase:
  `Sho vad.`, which GRAMMAR 4.8 notes "carries a weight here it does not carry ashore,
  because *until you come again* on a four-year tour is an estimate and everyone on the
  dock knows it."
- **A Sevthuunvurn refusing a Lan-kar's order** because it endangers the ship "beyond
  reason" (`kharvurn` / The Lan-kary Fleet). "In theory … in practice this almost never
  happens."

### 1f. Governance — the Sevhar and the Dukhar

This is where the heaviest demands sit, and they are the demands the language was
explicitly designed not to meet. See Part 6.

- **Sevhar sessions.** Four pillar-heads. The defining tension is Vaeltharn against
  Leadership. Halix Drath "votes with the Halvethun on religious-civic questions … with
  Theven Maad on competence-based military questions … with neither on questions touching
  the Lan-kary. The other three pillar-heads find him difficult to predict. He likes it
  that way." `valkry` / The Register Ladder places the high register here: "It lives in
  the oath, the Temple, the law and the Sevhar chamber."
- **The Dukhar floor.** "Senators speak in full — real, open debate and real speeches"
  (`dukhar` / Sessions & Politics). Weekly, daily in crisis. Core against Frontier across
  a 60% weighted bar "tuned so that neither the Core bloc nor the Frontier bloc reaches
  60% alone — passing anything forces a deal across the two."
- **The blood-veto,** and the Sevhar's war-emergency override that bypasses it. The
  working-locks set-piece: "when the Sevhar invokes emergency power, the Marthar-thuun
  stands and the hall goes still while the senate is overruled to its face."
- **The Recitation of the Dead** opening each session — "worlds and fallen since the last
  session. The casualty list is the shadow-agenda."
- **A world joining the banner** — the covenant sworn, its marker raised in ceremony, its
  senators seated in shadow until it climbs to Full.
- **A world falling** — its marker shrouded, its senators' seats darkened.
- **The empty seat of the Quiet Lord.** "Every law for a thousand years passed beneath it;
  the day he appears, the room detonates."
- **The floor's sound:** "senators speak in their own Valkry registers/accents (high-Valkar
  vs absorbed-substrate), so origin and class are audible in the room."

### 1g. The Inquisition (`inquisition`)

Fully designed, and the dictionary states outright that none of it has a Valkry name.

- **An Enforcer detaining a suspect** with the silencer, capture-first, "because a dead
  heretic cannot recant, cannot be tried, and cannot give up the cell."
- **A Judge trying and sentencing on the spot,** up to death, with no appeal, through a
  half-visor with a bare jaw "because the sentence is spoken by a visible mouth."
- **An interrogation** of a Voice-tainted cultist, and the decision between containment
  and execution: "the mad and the infectious are ended, the salvageable are broken and
  returned to the faith."
- **A name rendering red in the Register** while its owner watches.
- **A seal applied** — "travel revoked, standing and tithe suspended, records quarantined,
  gates and accounts frozen … To be sealed is to become a locked door in your own life."
- **A lit oxblood seam in a corridor:** "A lit Inquisitor in your corridor is a case
  already open."
- **The jurisdiction fight** with the Leadership's Enforcement Arm: "when a rebel governor
  falls, is he a HERETIC … or a CRIMINAL …? That jurisdiction fight is the order's
  Temple-vs-Leadership war made concrete, case by case."

### 1h. Screening, xenophobia, the outsider

- **The long question** (`velakhar` / Xenophobia): "time, observation, interviews,
  willingness to kill the applicant if any answer is suspicious." GRAMMAR 4.14's last
  entry says what it actually tests: "The long question is not primarily a language test,
  and the people who fail it at this level are not told what they said."
- **A first meeting with an outsider** (GRAMMAR 4.9, Outsiders): conducted in Imperial
  Standard. "There is no honorific, and the absence is the system … Warmth, when it comes,
  is not a word. It is the moment a Velakhar stops using Standard with you."
- **Alien conscripts in Marthar units** (`marthar` / Authority & Selection) — "Slow-burn
  political bomb within the Marthar. Deeply contested." A Velakhar giving an order to an
  alien soldier, with `nukhar` the only word the language has for what the alien is.
- **Velakhar smugglers tolerated rather than executed** (working-locks 3) — "a huge
  cultural shift from where the order was 400 years ago."

### 1i. Named characters, named private scenes

- **Halix Drath talking to his droid.** "He calls it TESS — short for Tessen, his dead
  wife. He has never said this aloud to anyone. The droid does not know it is named for
  her." And from Bearing: "Talks to the droid in his quarters."
- **Halix and Vesren** communicating "through the order's secure encrypted channels": "He
  cannot promote or favor her without scandal; she cannot acknowledge him as father in any
  official context."
- **Halix refusing the Marlock-grade leg for the fourth time.**
- **Theven Maad** visiting her youngest son's marker on his death-day every year. He died
  at sixteen of augmentation failure.
- **Theven Maad demanding Devansh accept his role.** "she would know it is partly theater
  but demands it anyway because twelve hundred years of survival rests on the theater."
  This is the single most charged Velakhar-to-Devansh exchange anywhere in the bible.
- **Senior Marthar officers leaving the room when Devansh's eyes darken** (`devansh` /
  The Black Liquid).
- **Maugrath before his Order.** CORPUS 10, marked partial, and the thing missing is the
  word for the men he is addressing.
- **A Lan-kar listening to the Halvethun** "as one listens to a respected elder" and
  deciding for himself.

---

## 2. What each scene needs, and whether the language can do it

The corpus already scored its own fourteen texts. This scores the scene-types the brief
names, against the bible's own instances, which are not always the corpus's.

| Scene | Bible instance | What it needs | Verdict |
|---|---|---|---|
| **A burial** | `vaeltharn` / Ranks; `marthar` / The Fall; the carved seats | The pyre verb, the name, the carrying, the petition, the tense claim over the dead | **Partial.** CORPUS 3 is complete as a `korth`. But `tor`, `geld` and `drenharn` exist with no rite attached, and nothing states which dead are burned and which are buried. Three scene-types hang on a ruling the bible has not made. |
| **An interrogation** | `inquisition` / The Judge-Inquisitor; the long question | Pressing, contradiction, accusation, how-do-you-know, sentence | **Partial, and unnamed.** The evidentials (`ho`/`vo`/`ko`) make "how do you know" a grammatical event rather than a question, which is the best machinery in the language for this scene. But `ke` asks only *which*, never *why* in the abstract; there is no modal, no degree; and every rank in the room — Enforcer, Judge-Inquisitor, Head Judge, the Hand — has an Imperial Standard name and no Valkry word. |
| **A child corrected by a parent** | `velakhar` / Society; the family lexicon is complete | Address downward, prohibition, manner, repetition | **Partial.** `telk`, `mern`, `gorn`, `ta`, `mo`, `nu` are all there; CORPUS 13 writes the catechism. Correction needs *again*, *properly*, *slower* — there are no adverbs of manner and no word for repetition (GRAMMAR 3.6; CORPUS Part Four #5). |
| **An order refused** | `kharvurn` / The Lan-kary Fleet — a captain refusing a Lan-kar | A refusal with standing, and the reason | **Partial.** `Nek.` is the flat refusal — and note it is a dictionary set phrase, not attested in the bible. `Nu ta skar` lifts an order. But the named instance requires "endanger[ing] the ship beyond reason," which is a degree claim, and degree does not exist. |
| **A betrayal** | `gandrath` is "the apex of the insult-set"; `Nhar to vesh.` | Oath-break, abandonment, the unforgivable thing said | **Possible, and richly.** `gandrath`, `gan dralk`, `heshkar`, `saldkar`, `nuvesh`, `nusarn`, `nukend`, `nhargan`, and the blessing inverted. The best-served dramatic beat in the whole language. |
| **A first meeting with an outsider** | GRAMMAR 4.9, Outsiders; `velakhar` / Xenophobia | Distance, and then its withdrawal | **Possible by withholding.** The bible rules the scene is conducted in Imperial Standard. Valkry's only job is to be the thing not being spoken, and the moment it is. |
| **Two soldiers bored on a wall** | `marthar`; CORPUS 1 and 9 cover challenge and grief, not boredom | Small talk, complaint, a joke, weather, food | **Partial by design.** `dolth`, `nulth`, `thulk`, `sulk`, `surk`, `gald`, `sulth`, `thand`, `vorn` are all present. What is absent is degree and exaggeration, which is what a complaint and a joke are made of — GRAMMAR 3.6: "Intensity is the clause said again, which among these people is already an event." The honest reading is that the register which serves this scene is cant plus Standard, which 4.5 already specifies. |
| **Someone lying** | `inquisition`; `halix-drath` / The Secret — thirty years of it | Evasion the reader can catch | **Possible, and it is one of the language's real achievements.** `do` "is the one construction in the language that can be used dishonestly" (3.14) because it removes the actor and cannot put him back; `vo` "is the one said carefully" (3.13); a report with no evidential "is a report nobody is standing behind." A Velakhar lie is visible in the grammar. |
| **Someone in love** | GRAMMAR 4.13; `velakhar` / Emotional Dampening — "Love their comrades intensely but do not say so" | The thing not said, and the frame spent instead | **Possible.** `kernsevh` exists and is not said; `Ve' to vesh.` is spent three times in a life. Note a drift, though: working-locks 3 has ordinary Velakhar "increasingly marry … sometimes for love as well as institutional continuity," and the lexicon has not registered that softening. |
| **Someone dying** | `vaeltharn`; `marthar`; CORPUS 14 | The name asked for, the breath, the handover from soldier to priest | **Possible.** `Eth na skar.` and `Sa nu dren.` carry it, and `Ve' to vesh.` is the third of the three times. |
| **A world falling** | working-locks 13 — the marker shrouded, the seats darkened | A rite for the loss of a world | **Partial.** `drenvhen` names it. There is no rite, no formula, and no ceremony text. |
| **A homecoming after four years** | `kharvurn` / Visual Identity, Culture & Life Aboard | Greeting people who have aged past you | **Partial.** `Sho vad.` covers the parting. The return has nothing — no formula for arrival, and no way to say *you have changed* without comparison. |

---

## 3. The perspective characters

The bible answers this more clearly than it looks, and the answer splits into three modes,
not two.

**Mode one — opaque and atmospheric. This is Book One, and it is the whole of Book One.**
`kidnap-arc` / Emotional Spine: "Book One belongs to Alia — she is the reader's door into
Andromeda. Devansh already carries the myth; Alia carries nothing. Everything the reader
learns about the wider setting arrives filtered through her fear, her ignorance, her small
daily terror at not knowing the rules of the place she is trapped inside." The captives
"speak languages no one in Andromeda recognizes" and Group B "pick up enough language to
communicate eventually" — and that language is Imperial Standard, because their rebels are
"not Velakhar." Group A never meets the order at all.

So the Book One requirement is: a name, a creed reported at second hand, a line carved on
a wall. Nothing parsed, nothing glossed. The twenty-one attested items already carry this
with room to spare. **The language does not need to grow at all for the book that is
currently being written.**

A second constraint sits underneath it. Alia's writing rules
(`alia` / The Voice Around Her) bar "dreams, visions, premonitions, memory-flashes,
whispers, and any sense of familiarity or recognition … WHILE she must stay anonymous."
Her POV cannot be given access to anything. She cannot recognise a word.

**Mode two — carrying meaning sentence by sentence.** This is the Decade of Returns
spin-off ("Devansh and Saa, the creation and development of the Velakhar … A political and
adventure drama" — `decade-of-returns`), and the Velakhar civil war arc, and whatever
Velakhar-internal material Book Two carries. The bible has already written four Velakhar
characters as interiorities, which is what a POV is:

- **Halix Drath.** Hard-cluster stratum by name (4.11: "fast, fused, subject-dropped, no
  genitive, no ornament"). His public vocabulary is one word. His secret is that he is the
  one man who answered `Vesh ka?` falsely for thirty years, and the language's commonest
  question is the exact question he cannot answer. *(That alignment between the lexicon and
  the character is my reading, not a statement in the bible.)* What a Halix POV would
  demand is a private register, for a man talking to a machine named for a dead wife — and
  the language has none. GRAMMAR 4.13: "what a man calls his dead when he is alone … exist
  and none of them is said."
- **Renn Vesari Olethan.** The opposite case, and the useful one. "LOUD. TALKATIVE.
  AUDACIOUS … makes jokes that older officers find undignified, swears in Standard and in
  three frontier dialects." The language cannot be loud — no intensifier, no degree, no
  manner adverb. Renn's performance is structurally a *Standard* performance, and the files
  already imply it (4.8, the Kharvurn officer who "carries Imperial naval usage home").
  **Renn is the character who proves the language is right to stay short: his register
  lives outside it, and that is characterisation rather than a gap.**
- **Theven Maad.** Her register is already specified to the particle (4.8: "The subject is
  always spoken … the Leadership leads with its face uncovered because it signs for what it
  decides, and the grammar does the same"). Nothing is needed.
- **Vesren Drath.** "pending. Major story-arc character," in the Inquisition's investigative
  wing. A Vesren POV is the single most blocked scene-set in the bible, because the
  Inquisition has no Valkry at all.
- **Maugrath.** No interiority yet; origin "deliberately TBD." A Maugrath POV cannot open
  until the Lan-kary address gap is closed — he has no word for his own men, and is himself
  "addressed by name alone … In the third person the order says *the Lan-kar* and means the
  office more than the man."

**Mode three, which nobody has named, and which the story can actually afford.** GRAMMAR
4.14 — "How an outsider sounds" — is written as an outsider's POV document and is the most
novel-ready section in the whole build. The bible supports the character: Imperial
intelligence has been assembling the Velakhar picture for ~200 years (`velakhar` / How the
Empire Found Out), and "Even well-trained Imperial spies miss register cues a native
catches" (`velakhar` / Language and Culture). **A POV who is learning Valkry lets opacity
and legibility be the same build** — the reader learns at the character's rate, and every
error in 4.14 is a scene. The order of failure is already written: the voice, then the
classifier, then the verb in the middle, then the missing evidential, then the soft catch,
then `-eth` on everything, then the carved form aloud, then the held vowel, and finally
`Nhar to vesh.`, "which a learner working from a word list can assemble in his second week
with no idea what he has built."

**And the question the bible does not answer at all: does Devansh speak Valkry?** Nothing
in his entry, in `velakhar`, in `lankary` or in the `valkry` entry says. What is there is
oblique — he learned "languages he had to learn" during the Decade of Returns
(`devansh` / Exploration), and Saa carries "Languages" in the Archive (`saa` /
Capabilities). This decides whether the Quiet Lord's scenes are in Valkry or in Standard,
whether Theven Maad's demand is made in the language that was built around him, and
whether the creed addressed to him with `mo` is a thing he understands when he hears it.
It is the largest open question the language has, and it is the author's.

---

## 4. The attested corpus, and what each item locks

What the bible actually holds. Any rebuild must still produce all of it.

### The fifteen attested clauses

| | Locks |
|---|---|
| **Du' gan, du' vesh, du' korth.** | Three clauses, no conjunction, subject repeated in each. The only model of joining in the language (3.12). Also the drill chant, the catechism, the oath's close, and the Lan-kar's address to his Order. Structurally load-bearing: remove it and subordination has no precedent. |
| **Ve' gan.** | The 1sg pronoun `ve'` ending on the catch; the one man's oath against the creed's many. |
| **Du' marth vesh.** | The core sentence. Subject, object, verb; the verb last and stressed. `marth` as a free noun; `du'` as 1pl. |
| **Vael to vesh.** | A timeless clause with no particle on the verb reads as a wish. `to` is the pronoun *you* in the object slot — not a preposition, whatever it looks like. The whole of how Valkry blesses. |
| **Vael na vesh.** | The same clause plus `na`, and the difference between a wish and a report is one particle. |
| **Du' vesh.** | The reply to the blessing; the thank-you slot; subject plus bare verb. |
| **Du' thar sevh.** | *(Missing from the corpus's list.)* The common verb `sevh` against the high `vesh`, in the Vaelkar's mouth; `thar` as object. |
| **Ve' na vesh.** | *(Missing from the corpus's list.)* The administrator states the subject where a soldier drops it. |
| **Du' kar na vesh.** | *(Missing from the corpus's list, and the gloss does not follow from the string — see Part 0.)* As printed it locks the Tharen's doubled subject; as glossed it would require `da`. |
| **Vesh ka?** | `ka` closes every question and nothing follows it. The only attested question in the bible — the whole interrogative system rests on this one token. Greeting and discipline check as one utterance. |
| **Vesh.** | A bare verb is a complete utterance. Subject dropped. Acknowledgement, answer, and the highest praise one soldier gives another, all the same word. |
| **Sho vad.** | Future plus subject-drop, and not an order, because there is no `ta` on it. |
| **Sho drath.** | The same shape as a warning rather than an instruction. |
| **Nhar to vesh.** | The blessing frame with one substitution. Locks the frame at exactly three fillers, and locks that the substitution is catastrophic. |
| **Ordren!** | A bare noun thrown at a person is naming, not predication, and takes no particle. Licenses the entire bare-noun alarm class of soldiers' cant. |

### The carved, the sacred, and the cited forms

| | Locks |
|---|---|
| **DU VAEL, DU VESH** (left statue, `marthar`) | The carved hand: no apostrophe, no `te`, no particles, and therefore no tense, no negation and no evidence. It can state what a thing is and nothing else. |
| **DU DREN, DU SEVH** (right statue, `marthar`) | The same, plus the `vesh`/`sevh` pairing across the two halves of one creed. |
| **DU VAEL** (cited alone, `valkry` / How It Sounds) | "The carved hand drops the mark and keeps the sound." |
| **Vaeleth khar** | The old genitive `-eth`, taking the stress, on ancient high words only; inflected word first, head second. And the origin of `Velakhar` by wear, which nobody in the order can hear. |
| **Ossarai-Vhen** | The classifier after a substrate name. Names are substrate ground and exempt from the content-word rules. The oldest ground never takes it. |
| **Vaelthuun** | The one word permitted a held vowel, and only in a priest's mouth at prayer. Laymen clip it to `Vael`. |
| **Vael** | The only `ae` in the language. The clipping is reverence. |
| **Sev** (`marthar` and `kharvurn` ranks) | Clipping to the first syllable with the stress kept; available to `Sevkar` and `Sevvurn`, never to `Sevthuun`. |
| **Marthuun** = mar-THUN, **Korvuun** = kor-VUN (`valkry` / The Sacred Word) | The clipping law on `-uun` everywhere in the language, which is what makes the held `Vaelthuun` an offence rather than a variant. |

### The lexical items the bible cites with glosses

`korth`, `sekh`, `nugan`, `drenvad`, `dekhnoth`, `rulth`, `thar`, `hekh`, `ordren`,
`Drathskar`, `Drevhar`, `Nothkhar`, `Kharvurn`, `Dukhar`, `vhen`, `Lan-kary`, `drenkhar`,
`nharvhen`, `drenvhen`, `huln`, `veln`, `vurn`, `-eth`, `-y`, plus the whole rank ladders
of the Marthar, the Kharvurn and the Vaeltharn. All are in the dictionary and consistent
with it.

---

## 5. Where the language is load-bearing for plot or theme

Seven places. For each: what the language must do for the beat to land.

**The sacred word, and the heresy of holding it.** `valkry` / The Sacred Word:
"The heresy is holding the word, not saying it. A layman who says Vaelthuun with a clipped
vowel has said it correctly and done nothing wrong. A layman who holds it is making melody
of the holy name, which is doing with his mouth the very thing the enemy does."

What this needs is small and genuinely unmet: **a prose convention for the held vowel.**
The distinction between `Vael`, clipped `Vaelthuun` and held `Vaelthuun` is the whole
heresy, and on a printed page with no audio the three are currently two strings. The files
give the phonology (1.3, the clipping law; the one `ae`; the tone that "has never been
fixed" and is the author's). They do not give the typographic or narrative device that
shows a reader which one is in a character's mouth. Every Inquisition heresy scene, and
GRAMMAR 4.14's "the held vowel on the holy name," depends on it.

**The name, and what it is to lose it.** `nakh` against `sarn` is called "the sharpest
register pair in the language" (4.12) — what you are called against what is carried,
engraved and recited. "You cannot be struck out of a `nakh` — `nusarn`, the nameless, uses
the high word, because only the carried name can be taken away." The Inquisition's Register
holds both halves in one object: "the CONDEMNED render in oxblood-RED, the honored dead
render in pale WHITE, so the book shows its two halves at a single glance." To be
`sarnkorth`'d into the Register is honour or erasure depending on the colour, and the
language has one word for the act.

What this needs: `-eth` on `sarn`. CORPUS Part Four #7 flags it — `sarn`, `harn`, `lekh`,
`dorn`, `gath`, `kherth`, `molk` and `vorth` are marked high and no ruling reaches them,
and *"`sarneth` — of the name — is the one the liturgy wants first."* The recitation, the
burial, and the catechism all reach for it.

*A resonance the bible does not state and I am not building on:* Alia's memory was scoured
and she "is anonymous, including to herself." In Velakhar terms she is `nusarn`, and no
character in the galaxy will ever apply the word to her.

**The creed.** `Du' gan, du' vesh, du' korth.` It is simultaneously the oath, the chant,
the catechism's first answer, the Lan-kar's close, and — structurally — the language's only
model for putting two thoughts together. GRAMMAR 3.12: "The creed is the model and it is
the only model." A rebuild that changes how clauses join changes the creed, and the creed
is said by a trillion people daily.

**The thing one Velakhar can say to another that ends everything.** `Nhar to vesh.` Three
demands, and only the third is unmet. The blessing must be established and said often
enough that the substitution is audible. The frame must hold exactly three fillers and no
more, so the reader can feel the third slot before it arrives. And the scene GRAMMAR 4.14
names — a learner assembling it from a word list "with no idea what he has built" — is the
single best Imperial-spy scene available anywhere in the files, and nothing in the bible
has been built to receive it.

**`Vesh.`** GRAMMAR 4.13: "every hello in this language asks whether a man has broken yet,
and they have been saying it to each other for twelve hundred years and have stopped
hearing it." It is greeting, acknowledgement, answer, and the only praise that exists.
Load-bearing because the order's most famous soldier has been answering it falsely for
thirty years.

**`drath`, and the emotional field.** GRAMMAR 4.10: "The only high word in the whole
emotional field is `drath`, which names the failure to contain one. A people who flatten
the emotional life from childhood kept the Valkar word for breaking and borrowed every word
for what breaks them." And `rulth`, anger, opens on a rolled `r`, so it is audibly foreign
every time it is said.

This carries three things at once. The Drathskar is the institution built around the word.
The Velakhar's entire dampening doctrine is `Ve' ve' sevh.` — *I hold myself* — in three
words (3.14). And Fear's specific handle on Devansh is "anger and loss of control. Rage is
how a careful man goes over his own ceiling without deciding to" (`entities`). The
Velakhar's `drath` and Devansh's ceiling are the same idea expressed in two unconnected
power systems, which is the kind of rhyme the bible's craft note wants — "the feeling comes
from confident omission, not from clues."

**The buried thread.** `Valkry` is `Valkar` plus the collective; `Velakhar` is `Vaeleth
khar` worn down. "These people speak a tongue whose own name says whose it is, and they
read their own name as Kin of the Quiet and say it a hundred times a day" (GRAMMAR 4.13,
writer's note). House Valkar is still standing in the Imperium — one of the two semi-core
Houses (`glossary` / Great Houses) — so the reveal is physically reachable: a Velakhar and
a Valkar in the same room. This is the bible's theme "The past is buried through myth,
censorship, and politics — hidden from the people, then returns" made into a word.

The demand is precise: **the derivation must be audible to a reader who is told, and
inaudible to every character.** The files meet it (H10; the wear of `Vaeleth khar`). The
only thing a rebuild must not do is make the derivation *obvious*, because "it is a gap
already filled by a plausible wrong answer, which is the most durable way for anything to
stay hidden."

---

## 6. What the story needs and the language cannot do, ranked by how much story is blocked

### 1. Argument. The Dukhar floor and the Sevhar chamber.

**The scene that cannot be written:** a Ward-tier senator from a bleeding frontier world
rising to oppose a war-tax that will take her world's sons, answered across the floor by a
Core senator, over a 60% weighted bar tuned so that neither bloc passes anything alone —
and then the Marthar-thuun standing, and the senate being overruled to its face.

The bible commits to this at length. `dukhar` / Sessions & Politics: "Senators speak in
full — real, open debate and real speeches." Weekly; daily in crisis. working-locks 13 is
explicit: "The 'silent senate' / flat, un-musical oratory idea is KILLED. Senators speak
normally and give real, **heartfelt speeches** (the book will have big emotional speeches
on this floor). No style constraint on Velakhar political speech." And the set-piece list
wants origin and class audible in the room: "senators speak in their own Valkry
registers/accents."

The language is built on the opposite premise, and says so. GRAMMAR 3.12: "**But** does not
exist … A concessive is a device for arguing a case, and these people do not argue cases."
There is no conjunction. There is no comparative and no superlative (3.6). There is no
purpose clause — `go` gives the reason a thing happened and nothing gives the reason a
thing is being done (CORPUS Part Four #3). There are no adjectives. There is no modal.
There is no abstraction: "Valkry still cannot ask any of these in the abstract. It asks
*which thing*, *which ground*, *which road*, and the assumption underneath — that the set
of possibilities is already known and agreed — is the assumption the whole culture runs on"
(3.11).

**This is not a gap in the language. It is a collision between the language's design thesis
and the bible's governance entry, and only the author can settle it.** Two settlements are
visible in the existing canon and they are mutually exclusive:

- *The floor runs in Imperial Standard.* GRAMMAR 4.8 already rules this for the Leadership:
  "Standard is the pillar's working language, because the administration runs across
  hundreds of worlds that do not all speak Valkry. Valkry comes out for ceremony and for
  pressure. When a Tharen drops into Valkry mid-session, the room knows something has
  stopped being negotiable." Under this reading the Dukhar's speeches are in Standard, the
  Recitation of the Dead and the oaths are in Valkry, and the code-switch *is* the drama.
  Nothing needs building. The working-locks set-piece about audible registers survives as
  accent rather than as grammar.
- *The floor runs in Valkry.* Then the language needs an argumentative layer it was
  designed to refuse: adversatives, purpose, degree, and a way to concede.

The first costs nothing and is already written. The second costs the thesis. I am not
recommending either; I am recording that the files currently assert both.

### 2. Capacity and permission. *Can*, *may*, *able to*.

Ruled out on purpose: "There is no word for *can* either. Ability and permission are not
things this language discusses" (3.4). CORPUS ranks it first among its own shortfalls.

**The scene that cannot be written:** a Kharvurn bridge after damage, where the engineer
cannot say the drive will not answer and the captain cannot ask whether she can still fight
the ship. The captain in question is Renn, whose entire characterisation is attempting what
other officers will not (`renn` / Tactical Mind) at a casualty rate the order "has not
decided how to feel about." The refusal the bible designs — a Sevthuunvurn declining a
Lan-kar's order because it endangers the ship "beyond reason" — needs both a modal and a
degree, and has neither.

The irony is worth naming. The question this civilisation has asked for twenty-five
centuries is *can we hold*. The language made it a greeting and never made it a question.

### 3. Degree and measure.

No comparative, no superlative, no intensifier, no interrogative for *how much* or *how
many*, and counting that stops at `dekh-dekh`, ten tens (3.9: "Past a hundred the language
stops").

**Scenes blocked:** every damage report, every casualty return, every triage decision,
every threat assessment, the Dukhar's 60% of a weighted vote, the Register, the Marthar's
readiness reporting. A civilisation with ~80 billion under arms, a fleet of 1,500–2,500
hulls and 5 billion residents inside one megastructure cannot, in its own tongue, say how
many.

This one is partly answerable without touching the thesis: the numbers in every one of
those scenes are Imperial Standard numbers already, on Imperial Standard instruments, in a
bureaucracy that runs in Standard. But somebody has to rule that, because at the moment
4.5's "Standard hardware" rule covers gear-names and not quantities.

### 4. The names of two whole institutions.

The dictionary states it outright: "the **Leadership**, the **Enforcement Arm**, and the
**Inquisition** with all four of its ranks" have Imperial Standard names and no Valkry word
behind them. Also **Novice** and **Acolyte** — two of the Vaeltharn's five tiers. The bible
flags both gaps in its own open items (`vaeltharn`: "The native Valkry word for the
Drevathar's Council … May want a more formal title for state usage"; `leadership`: "A
native Valkry term for the enforcement arm … deserves a real name"; `valkry` / Open:
"Valkry names for the Inquisition, held until it is settled whether the heresy-hunting
agency in Halix Drath's entry and the Inquisition are one body or two").

**The scene that cannot be written:** a Judge passing a death sentence on the spot, through
a bare jaw, with no appeal, while an Enforcer stands behind him — the bible's single most
theatrical institution, fully designed down to the lit seam in the corridor, and not one
participant can be named in the language of the people being judged. Vesren Drath is a
"major story-arc character" inside it.

Note the one blocker is a bible decision, not a linguistic one: whether the heresy-hunting
agency and the Inquisition are one body or two. Until that is settled the names cannot be
coined, which the `valkry` entry already says.

### 5. The Lan-kary have no word for each other.

"The Lan-kary stand outside the ladder. A Lan-kar is addressed by name alone … A Lan-kary
is addressed by his Order rather than by himself" (4.9). CORPUS 10 is marked partial for
exactly this: "a Lan-kar can name the whole body and cannot name the nine in front of him."

Ninety thousand augmented soldiers in nine Orders, each with its own home world, internal
structure and culture — all "pending" in the bible. The address follows the Order structure
and cannot precede it.

### 6. Purpose.

An army issues more purposes than causes. "Hold the gate so the column can pass" has no
shape. Four of the corpus's fourteen texts were bitten by it.

### 7. `tor` against `korth`.

The language has a pyre-rite, a dug grave, a verb for digging and a word for carried bones,
and nothing says which dead get which. Three funerary scene-types hang on it: the pyre, the
burial, and `drenharn` — "the bones of the dead; what is carried when a body cannot be."
The Fall's carved seats, the prayer-cloth buried with its soldier, and the Register all
touch it. This is a bible ruling, not a language one.

### 8. Formulae.

A letter has no opening and no close but the blessing. A bridge log has no header. A muster
has no form. The Dukhar's Recitation of the Dead — which opens every session and is called
"the shadow-agenda" — has no text. Renn attends every funeral of every sailor who dies
under his command and never delegates it, and there is no eulogy form for him to use.

### 9. Manner, and repetition.

No *quickly*, no *quietly*, no *again*. In a culture whose entire military doctrine is
going quiet in the Voice, the absence of *quietly* is not a small one. And a sergeant
repeating an order has no word for the repetition — though GRAMMAR 4.8 turns that into
characterisation: "does not repeat an instruction unless the second asking is better than
the first."

### 10. The bare numeral.

A count-off on the march has no grammar: ten numerals exist and a numeral standing alone is
licensed nowhere. Minor, and only bites the chant.

---

## 7. What the story does not need

This matters as much as the gaps. Each of these would be real work spent on something no
reader will meet.

**Numbers past a hundred.** `dekh-dekh` is ten tens and that is where counting stops. Every
large figure in the bible — a trillion people, ~80 billion under arms, ~5,000c, 1,700 km
tip to tip — is narrator arithmetic in Imperial Standard, and the bible marks all of them
"RELATIVE benchmarks, not literal." No scene in any entry counts past a squad. Leave it
stopped; the stopping is characterisation.

**The native script as a working orthography.** `valkry` / Open — the Author's lists three
anchors, and all three are designed to be looked at rather than read. The glyph ring is
"the universal Lan-kar identifier" — it identifies; it does not communicate. The Drevathar's
mantle carries "encoded scripture … in patterns only senior Temple readers can interpret" —
its function *is* illegibility. The Vaelkar's red robe-script is "one line per rite
attended," which is a tally. A full script serves `prompt-templates/`, not the prose. The
open question that matters there is narrower and already stated: that `kh`, `th`, `sh`, `vh`
and `nh` are each one consonant and should be one sign.

**Dialects as separate grammars.** GRAMMAR 4.11 has already ruled it: "A dialect is an
accent, a name-stock and a set of preferences." The four strata are described by what they
left in the names, and on the page the tell is a name plus a habit — which 4.11 already
delivers in its closing two-soldier vignette. Building further needs named absorbed peoples,
and `valkry` / Open is explicit that "the bible names none."

**Expanding the sacred register.** The `valkry` entry rules it "priest-only and smaller than
it sounds. It is not a vocabulary but a permission," and the entry's own open items warn
that it "is the newest layer and the most provisional. It transfers to whatever the faith
core becomes if the deity concept changes." Both rites that would need new liturgy — the
Halvethun's confirmation and the Leadership-head's confirmation — are "mechanics pending
design" in the bible. Writing liturgy now invents canon the author has reserved.

**A Choir language.** The Choir are "near-extinct by the main story" (`aliens`). Their weapon
is sound turned on the mind, not speech. They have nothing to say and nobody to say it to;
the one thing they need is to have made Valkry's sound what it is, and that is already done.

**A Vanished grammar.** `Vesari` and `Olethan` are placeholders pending "a focused linguistic
pass" in two entries. But GRAMMAR 4.12 already extracts everything those names are worth:
"`Vesari` … is the most un-Valkry string in the order's rolls and it sounds to a Velakhar
like something that has not been through anything," and `Olethan` has "the Temple's own
ending inside a foreigner's surname, and nobody can say what it is doing there." Saa and
Devansh "communicate by speaking. Voice, words, presence in a room"; the only named use of
her people's tongue is a teasing phrase (`saa` / Writing Traps). Eight more Lan-kar need one
name each, not a naming system, and 4.12 gives the rule for coining them in one paragraph.

**Drogan's kingdom's dead language.** `openItems` flags it, but Drogan's entry needs exactly
one string: a replacement for "Iron Two Hundred." No line of it is ever spoken on the page.

**Etymologies for `korv-`, `drev-`, `-var`, `Sevhar`, `Tharven`, `Korven` and `Soren-en`.**
Marked the author's in both the bible and GRAMMAR's open questions, and the absence is
already doing work: 4.12's note on `Olvar` — "in a culture where a name is supposed to say
where blood comes from, a name that answers with silence is its own kind of answer."

**Valkry words for Velakhar kit.** The Lock, the Marlock, the Wreath, Bondsense, the
prayer-cloth, Bone Steel, the Fall, the Silence Hall. Coining these would destroy the single
best texture in the soldier register — 4.5's "Standard hardware," where "a sergeant's
sentence runs Valkry grammar to the last particle and fills half its noun slots with
Imperial Standard. No Velakhar finds this strange. Every outsider does."

**More vocabulary in general.** The dictionary went from 68 words to 335 and the corpus's own
verdict is that vocabulary was not what unblocked the texts: "What closed it is not mainly
vocabulary … the eight things that were blocking the most texts were seven pieces of grammar
and one noun." Every remaining blocked scene in Part 6 is grammar, a bible ruling, or a name
for an institution — not a missing common noun.

---

## What only the author can settle

Eight questions. The language cannot move past them and no amount of linguistics will
answer any of them.

1. **Does Devansh speak Valkry?** Nothing in the bible says. It decides the register of
   every Quiet Lord scene.
2. **What language does the Dukhar floor run in?** `dukhar` and working-locks 13 want real
   speeches; GRAMMAR 4.8 already rules the Leadership's working language is Standard. Both
   are currently asserted.
3. **`tor` or `korth` — which dead are burned and which are buried?** Every funerary formula
   waits on it.
4. **Is the heresy-hunting agency in Halix Drath's entry the Inquisition, or a second body?**
   The `valkry` entry holds the Inquisition's Valkry names on this question.
5. **The nine Orders' structure,** which the Lan-kary address waits on.
6. **How the sung `Vaelthuun` is realised,** and — separately and more urgently — how a held
   vowel is shown on a printed page.
7. **`-eth` on the coined high roots,** `sarneth` first.
8. **The three sentences in the Register Ladder** that the corpus does not record, and
   whether `Du' kar na vesh.` keeps its printed form or its printed gloss. They cannot both
   stand.
