# Valkry, measured

A benchmark, not a proposal. Nothing in the language is changed here, and nothing is
recommended that the author has not asked for. The question this answers is narrow: where
does Valkry actually sit against real languages and against the constructed ones that are
taken seriously, so that the next decision is made against a known standard.

Read in full for this: `valkry/GRAMMAR.md` (1,952 lines), `valkry/DICTIONARY.md` (850),
`valkry/CORPUS.md` (1,291). Figures for Valkry below were counted out of those three files
by script, not estimated. Figures for other languages are cited at the foot.

Two notes on method. Direct page fetches were refused by this session's network for every
host tried (`wals.info`, `en.wikipedia.org`, Cambridge Core, `conlang.org`), so the outside
figures come from search results rather than from the pages themselves; where sources
disagreed, both numbers are given. And where this file reasons rather than reports, it says
so in the line.

---

## 0. What Valkry is, in numbers

| | Valkry |
|---|---|
| Consonant phonemes | 18, including /n̥/, /rː/ and /ʔ/ |
| Vowel phonemes | 5 short, plus /æ/ in one root; /uː/ only in a priest's `Vaelthuun` |
| Tone | none, by doctrine |
| Length | none, by doctrine |
| Syllable template | (C)(C)V(C)(C) |
| Distinct syllables actually used in the lexicon | **234** |
| Distinct onsets used / codas used | 20 / 25 |
| Root shape | monosyllabic: 238 of 346 measured word-pieces are one syllable, 102 are two, 6 are three |
| Dictionary entries | **337** headwords (326 distinct normalised forms) |
| — grammatical particles | 35 |
| — affixes and bound stems | 21 |
| — numerals | 10, stopping at `dekh-dekh`, 100 |
| — pronouns | 4 |
| — content words, net | **≈ 270** |
| Visibly derived entries (`X` + `Y`) | 83, about 25% |
| Registers | 5 |
| Attested high/common doublet pairs | 9 |
| Evidentials | 3, obligatory on an assertion |
| Clause-final particles | 8, non-stacking |
| Numeral classifiers | 1 (`-vhen`, on worlds) |
| Serial verb constructions | 0 |
| Historical sound changes, dated | 13 |
| Attested utterances that cannot change | **31** |
| Running Valkry text in the worked corpus | **418 word tokens** across 88 quoted lines |
| Dictionary forms that have never appeared in any sentence | **232 of 326 — 71%** |

That last line is the measured form of "it feels empty." It is not a feeling. Seven words
in ten in this language have never been used.

---

## 1. Against natural languages

### Sound

**Inventory size is unremarkable, and that is fine.** WALS treats 22 ± 3 consonants as the
average band and 6–14 as small; the cross-linguistic mean is just under 23 consonants and
almost exactly 6 vowels. Valkry's 18 and 6 sit inside the ordinary range. Hawaiian runs on
8 consonants, Rotokas on 6 to 9, !Xóõ on over 100. Valkry is not an outlier here and nothing
about its size needs defending.

**The distribution is where it is unusual.** The grammar's own claim that /ɾ/ is better than
one sound in five is a functional-load skew well outside the normal range, and five of
eighteen consonants are confined to one or two words each (/m/, /g/, /h/, /n̥/, /rː/). Real
languages do carry dead weight like this — marginal phonemes surviving in a handful of
lexical fossils are ordinary — so this reads as naturalistic rather than wrong.

**Two properties are genuine designed impossibilities.** No natural language carries
*nothing* in its intonation. Every documented spoken language uses pitch for something —
questions, focus, turn-taking, affect — even the ones without lexical tone. Valkry's 1.9
("Valkry carries nothing in its pitch") puts it outside the attested range. The same goes
for 3.6's flat prohibition on modification: languages without an adjective word class are
common (Mandarin's stative verbs, Hausa's tiny closed class), but a language with no
modification strategy at all and no degree is not attested. These are conceits with an
in-world cause, which is a legitimate move, and the file is already honest that the cause is
the Choir. They should be understood as the two places Valkry deliberately steps out of the
naturalistic range, not as accidents.

**The syllable inventory is the number that matters most, and nobody has looked at it.**
Valkry realises 234 distinct syllables. Mandarin runs on about 400 syllables ignoring tone,
about 1,255 once the four tones are counted; English is variously put at 8,000–12,000. So:

> An isolating, monosyllabic-root language is carried by its syllable inventory, because
> every root has to be one of them. Valkry has fewer syllables than toneless Mandarin and
> no tone to multiply them, and it is already noticing the pressure — the dictionary's own
> preface says "the language is short of room," and cites `kald`/`kalth`, `dalk`/`dralk`,
> `hekh`/`hesh`.

Mandarin survives 400 syllables in two ways: tone multiplies them by four or five, and the
modern lexicon went overwhelmingly disyllabic, so meaning is carried by compounds rather
than by single syllables. Valkry has ruled out the first for excellent in-world reasons and
is doing the second already. This is reasoning, not canon: at roughly 270 content words
Valkry is nowhere near the ceiling; at 2,000 it would be, unless compounding carries more of
the load than it currently does.

One line in the grammar already anticipates this and is worth more than it has been given.
1.6: *"the law always permitted more than the old words happened to use."* `nalk` and `gond`
were coined on that principle. The coda law licenses far more than the 25 codas in use.

### Structure

| | Valkry | Real analogue |
|---|---|---|
| Morphological type | analytic, with marginal agglutination and heavy compounding | Mandarin, Vietnamese, Thai, Yoruba, Khmer |
| Root shape | monosyllabic, compounds disyllabic | Chinese exactly |
| Case | none | Mandarin, Vietnamese, Thai, Yoruba |
| Agreement | none | same |
| Word order | rigid SOV, verb-final, head-final NP, prenominal relatives | Japanese, Korean, Turkish |
| Adpositions | **prepositive** (`la`, `vha`, `su`, `me`, `khu`, `ge`, `da`) | see below |
| Tense | 3 particles; aspect by stacking, 5 combinations | thinner than Mandarin's |
| Mood | irrealis `kha`, two imperatives, no modals at all | modals absent is unusual |
| Evidentiality | 3-term, obligatory on assertions | Quechua, Tariana, Tuyuca |
| Lexicon | ≈ 270 content words | Swadesh is 207 |

**The word-order profile contains one real anomaly, and it is survivable.** Greenberg's
Universal 4 holds that SOV languages take postpositions; it is a strong statistical tendency
rather than a law. Valkry is SOV with prepositions, prenominal genitives and prenominal
relatives — head-final everywhere except its adpositions. Persian is the standard
counterexample: SOV, a large set of prepositions, and a single postpositional enclitic.
Old Indic is another. So Valkry sits in a rare but genuinely attested corner. An outlier is
not automatically wrong, and this one has a name.

**Evidentiality is the best-built system in the language.** Grammatical evidentiality exists
in roughly a quarter of the world's languages (Aikhenvald 2004); three-term systems of the
seen / told / inferred shape are a common type; five-term systems like Tuyuca's are the
extreme. Valkry's is a textbook A3 system, obligatory on assertions, barred from subordinate
clauses, barred from non-assertions — all of which is correct typology — and it is motivated
by the war rather than bolted on. Nothing in the language should be protected harder.

**Modality is the one place the structure is thin rather than stylised.** Valkry has no
*can*, no *may*, no *must*, no *should*. Languages with no grammatical modality exist;
languages with no lexical means of expressing capacity do not. 3.4's ruling ("ability and
permission are not things this language discusses") is a fine cultural statement and the
corpus's own Part Four identifies it as the single biggest functional hole, biting four of
fourteen texts. In isolating languages this is normally carried by a verb, not by grammar —
Mandarin's 能 and 可以 are verbs. That route is open without touching the typology.

### Lexicon and derivation

270 content words is a Swadesh list with a military vocabulary attached. For scale: the
Swadesh list is 207 items; a functional conversational vocabulary for a natural language is
usually put in the low thousands; an educated adult native vocabulary is 15,000–20,000 word
families; Esperanto's reference dictionary carries about 16,000–17,000 headwords and nearly
47,000 entries.

Derivational productivity is where an analytic language is supposed to keep its complexity,
and Valkry's is thin by its own account. Eleven suffixes, of which the grammar declares `-n`
dead, `or-` closed, `-uun` archaic, and `-eth` and `-y` restricted to five ancient stems.
That leaves roughly eight live affixes (`-kar`, `-khar`, `-thar`, `-thuun`, `-vurn`, `-en`,
`du-`, `nu-`) plus free compounding.

What is missing from the derivational machinery, by type rather than by word:

- no instrument or tool nominaliser (the grammar lists this as open)
- no abstract nominaliser — no *-ness*, *-hood*, *-ship*
- no stative or property-deriving affix, which is what 3.6's adjective ban makes necessary
- no manner derivation at all
- no verbaliser, no inchoative, no iterative
- no augmentative or diminutive, which every stratified culture's language has somewhere

Compounding itself is strong and is the real engine: 83 entries visibly derived, modifier
first, head last, one stress, seam rules stated. That part works.

---

## 2. Against constructed languages

Figures below are as reported; where sources conflict both are given. Development time for
Valkry is taken from the repository's own file dates, which run from late December to
the present.

| Language | Lexicon | Years in development | Can people converse in it? | What its designer did that Valkry has not |
|---|---|---|---|---|
| **Valkry** | ≈ 270 content words / 337 entries | weeks | no | — |
| **Klingon** (Okrand, 1984) | ~1,500 in the 1985 dictionary; ~2,000–4,000 counting later canon | 40+ | yes — estimates run from ~12 fluent (1996) to 20–30 (2009) to 50–60 conversational (2021) | translated *Hamlet* and *Gilgamesh*; an institute (KLI); an annual conference held in the language; a Duolingo course ~306,000 people tried |
| **Na'vi** (Frommer, 2005) | ~2,000 earlier, Frommer now estimates 3,000+ | 20 | yes, a small community | a standing community (LearnNa'vi) feeding the designer gaps for two decades |
| **Dothraki** (Peterson, 2009) | ~3,800 by season 4, ~4,000 by season 5; one later source says 10,000 | 17 | a handful | a published grammar and a paid commission forcing production at volume |
| **High Valyrian** (Peterson, 2012) | 667 words in June 2013; ~2,000 by season 6 | 14 | some | a Duolingo course ~1.2 million people have started |
| **Quenya / Sindarin** (Tolkien, 1910–1973) | large but fragmentary; "never enough vocabulary to converse" | 63 | no — and that is the point | a 2,000-year internal history with regular sound changes from Primitive Quendian forward |
| **Esperanto** (Zamenhof, 1887) | ~16,000–17,000 headwords, ~47,000 entries | 139 | yes — 100,000 to 2,000,000 speakers, and native speakers | a literature, a press, congresses, and a century of second users finding the holes |
| **Lojban** (LLG, 1987) | ~1,350 root gismu plus structure words | 39 | dozens of competent speakers | a published complete reference grammar and a formal baseline freeze |
| **Toki Pona** (Lang, 2001) | 120–137 words, up to 187 | 25 | yes — a 2021 community census had 165 of 1,000 respondents self-reporting fluent or advanced | proof that a tiny lexicon can be spoken, if the grammar is finished and people use it daily |

Three readings of that table matter.

**On grammar, Valkry already beats Tolkien.** Tolkien spent sixty-three years on Quenya and
never finished a synchronic grammar; the published material is fragmentary and it is
"almost impossible to extrapolate the morphological rules" from it. Valkry has a complete,
internally consistent, machine-checkable grammar of 1,952 lines. That is not a small thing
and it is the fastest-won part of the job.

**On lexicon, Valkry is between a tenth and a sixtieth of the serious fictional languages.**
270 content words against Na'vi's 3,000 and Dothraki's 4,000. Those are languages that
people describe as workable and no more; they are not the deep end.

**On corpus, Valkry is two orders of magnitude short of everything on the list.** Total
running Valkry text across every worked passage: 418 words. A single Klingon translation
project runs to tens of thousands. This is the difference between a language and a
description of one.

What the designers on that list did that Valkry has not, stated plainly:

1. **Translated something long.** This is the standard stress test and nothing substitutes
   for it. Fourteen set-piece scenes written in one pass by the person who wrote the grammar
   will not surface the holes that a borrowed text surfaces, because the author
   unconsciously writes around them. The corpus's own Part Four is evidence of this: it
   found ten shortfalls, and they are ten shortfalls of an army drama, not ten shortfalls of
   a language.
2. **Said it out loud, to another person, unrehearsed.** Every conlang that is taken
   seriously has been spoken. Valkry's validator proves legality; it cannot prove usability.
3. **Opened the numerals.** Valkry stops at 100. Every working conlang has an unbounded
   numeral system, because the moment anyone counts anything real, it needs one.
4. **Let second users in.** Na'vi, Klingon, Lojban and Esperanto all improved because
   somebody other than the designer tried to say something and could not.

Valkry does have one thing most of these do not: a published coining policy (2.9) and a
validator that reads the dictionary at run time. Very few conlangs ship a checker. That is
infrastructure the others had to build late or never built.

---

## 3. The isolating-language question

The premise is correct and worth stating flatly: **isolating languages are not simple.** The
claim that morphologically economical languages compensate elsewhere is contested in its
strong form, but the lexical side is well supported — Riddle's study of Hmong and Mandarin
argues that languages economical in inflection carry more complex lexical patterning than
synthetic languages like Polish and English. Mandarin has no case, no agreement, no tense
morphology and nobody calls it easy.

Here is where real isolating languages actually put the complexity, with Valkry's position
on each.

| Device | What it carries in real isolating languages | Valkry now | Available without betraying the typology? |
|---|---|---|---|
| **Tone** | Mandarin 4 + neutral; Cantonese 6; Thai 5; Vietnamese 6; Hmong 7–8. Multiplies a small syllable inventory | none | **No.** Closed by doctrine, for the best reason in the document |
| **Compounding into disyllables** | The main engine of the modern Chinese lexicon | yes, well done | already in use |
| **Numeral classifiers** | Mandarin: estimates from "several dozen" or ~50 to over 900, depending what counts. Thai, Vietnamese, Khmer similar | **1** (`-vhen`, and it is a social marker rather than a grammatical one) | **Yes**, and it is the largest untapped space in the language |
| **Serial verb constructions** | Carry direction, instrument, benefactive, comparison, capacity, result, manner — in Mandarin, Vietnamese, Thai, Yoruba | **0** | **Yes.** Verb sequences are already legal word order |
| **Resultative and directional complements** | An enormous productive system in Mandarin (*hit-break*, *take-come*) | none | **Yes.** `drok` and `vad` are sitting there unused as directionals |
| **Aspect particles** | Mandarin 了 / 过 / 着 / 在 — perfective, experiential, durative, progressive | 5 combinations from stacking 3 tense particles | **Yes**, the verb stack already exists |
| **Clause-final discourse particles** | Cantonese: counts from 30 to 206 depending on the analyst, ~40 in common use, **and they stack** | **8**, and they do not stack | **Yes**, and see below |
| **Expressives and ideophones** | Mainland Southeast Asia is described as having rich inventories of ideophones, echo words, chiming derivatives and four-syllable elaborate expressions | **0** | **Yes**, with one caveat below |
| **Register and speech levels with paired lexicons** | Javanese ngoko / madya / krama; Khmer's royal and clerical registers built on Sanskrit and Pali; Thai *rachasap* | **9 doublet pairs**, five registers | Already the right shape, and far too small |
| **Address and person reference** | Vietnamese has no neutral pronoun; kinship terms are the primary pronouns; strangers ask each other's age to settle how to speak | 4 pronouns, fully neutral, plus a rich *title* system | Partly done, and inconsistent with itself — see below |

Three of those rows deserve more than a line.

**Clause-final particles are the cheapest, highest-yield thing available, and the logic is
the language's own.** 1.9 says Valkry carries nothing in its pitch: no rising question, no
intonational focus, no prosodic affect. In every other language that work is done by
intonation. If a language refuses intonation, the load does not vanish — it has to land
somewhere, and in Sinitic languages it lands on the sentence-final particle, which is why
Cantonese has dozens of them and stacks them. A language designed to be unsingable has
*more* reason for a large final-particle inventory than an ordinary one, not less. Valkry
has eight, it already has the slot, and the second law of 3.1 already licenses anything in
it. This is analysis, not canon, but the inference is tight.

**Serial verbs dissolve four of the corpus's top five complaints at once.** Part Four's
ranked shortfalls are capacity (#1), degree (#2), purpose (#3), manner adverbs (#5). In
Mandarin, Vietnamese, Thai and Yoruba every one of those is carried by a verb in series —
comparison by a verb meaning *compare*, capacity by a verb, purpose by a directional verb,
manner and result by a complement verb. None of it requires a single new inflection, a
single new particle class, or any change to word order. Valkry has zero. It is the single
largest absence measured against its own declared type.

**The reduplication ban rests on a reason that does not hold.** 2.1 states there is no
reduplication "and no room for any: a one-vowel syllable with no length to play with has
nothing to grade and nothing to insert into." That argument is about vowel gradation and
infixation, which are different processes. Reduplication in isolating languages copies whole
syllables and whole words — Mandarin 看看 *kànkan*, 红红的; Vietnamese *đo đỏ* — and a
monosyllabic root is the ideal input for it, not an obstacle. Reporting this as a factual
observation: the prohibition may well be right, but the reason written down for it is not
the reason. There is a better one already in the document — repetition is the shape of
chant, and this language was flattened to defeat a Choir. That is the author's to rule on.

**On the doublets: nine pairs is the sketch of a system.** What Valkry is doing here —
an inherited prestige layer over an absorbed substrate layer, with the split running by
semantic field rather than by politeness — is exactly the Javanese and Khmer pattern, and
exactly the Norman/Anglo-Saxon pattern in English. Khmer borrowed its royal and clerical
vocabulary from Sanskrit and Pali; Valkry inherits its high layer and borrows its common
one, which is the same machine running backwards. The 4.10 table of what is high and what is
common, and the finding that every emotion word is borrowed, is the best single page of
lexical design in the three files. It is supported by nine pairs.

**On pronouns, the language contradicts its own culture.** Vietnamese has no neutral pronoun;
address is built out of kinship terms and a speaker cannot open their mouth without placing
themselves. Valkry's §4.9 does this magnificently with *titles* — `ta` versus `mo`, clipping
upward but never downward, `gankar` versus `khar`, `kho` as an insult with no insulting word
in it. And then it has four pronouns, all socially neutral, one of which covers he, she, it
and they. The title system says this is a culture where nobody can speak without declaring
a relation; the pronoun system says relation is invisible. Those two statements are in the
same file.

---

## 4. What makes a constructed language feel real

The most useful published frame is Peterson and Peterson's, which separates auxiliary
languages aiming at learnability from naturalistic conlangs aiming "to appear as realistic
as a natural language, complete with the irregularities and oddities of real speech," and
sets the target as landing "within the plausible range of typological variation." Their
criteria include principled paradigmatic irregularity, allophony, morphophonological
variation, realistic lexical gaps, and — the one most conlangs skip — emulating a linguistic
history through regular sound change and grammaticalisation. Quijada's complementary list of
what conlangs usually lack is shorter: idioms, idiomatic constructions, conceptual metaphor,
and polysemy.

Against that standard, sorted honestly.

### Present in Valkry, and genuinely good

- **Emulated history.** Thirteen dated sound changes, each with surviving irregular output,
  and the irregularities are *derived* rather than decorated: `Drennar` against `gankar`
  because they were coined nine hundred years apart with S7 in between. `Vaeleth khar` →
  `Velakhar` worn down beside the unworn Temple phrase. This is the rarest item on the list
  and Valkry does it better than most published fictional languages.
- **Grammaticalisation.** Particle → prefix (`du-`, `nu-`); noun → suffix (`thar`, `kar`,
  `khar`, `vurn`, all still free words); `-uun` reanalysed as `-thuun` by misparsing. That is
  how real affixes are born and it is correct.
- **Principled irregularity.** Bound stems that never go free (`korv-`, `drev-`, `-var` — the
  *cran-* of *cranberry*, named as such); `sevh` / `sev-`; `khar` / `-har`; the hyphen as a
  device that freezes a word against further wear.
- **Realistic lexical gaps.** No word for victory. No word for must. No conjunction. Every
  emotion word borrowed and audible as borrowed in the first syllable. This is superb and it
  is the kind of thing that makes readers believe a language.
- **Allophony and morphophonology.** Six live rules (S1–S6), stated, with the closed ones
  dated. Sparse but real.
- **Sociolinguistic texture.** Five registers, four name strata, an ordered list of how an
  outsider's competence fails month by month, and a page on where a man's blood is audible.
  Most fictional languages never get near this.

### Absent, and this is what "empty" means

- **Polysemy.** Nearly every dictionary entry carries one gloss. Real words sprawl:
  they accumulate senses, metaphors and collocations that do not follow from the first
  meaning. The exception is `vesh` — watch, guard, stand, acknowledge, highest praise — and
  it is the best word in the language precisely because of that sprawl. Nothing else does it.
- **Idiom and conceptual metaphor.** Twenty set phrases, most of which are formulae (an
  oath, a blessing, a creed) rather than idioms. There is no productive metaphor system: the
  excellent "time is ground" move in 3.7 is stated once and never extended, and there are no
  body-part metaphors, no spatial metaphors for state, no dead metaphors at all. Dead
  metaphor is most of what a real lexicon is made of.
- **Usage, which is the big one.** 232 of 326 forms have never appeared in a sentence. The
  dictionary gives meanings; it does not give uses, collocations, or the range a word covers.
  A writer at the desk cannot tell from the entry whether `dorn` takes an abstract object,
  whether `gath` can take a person, or which of `tark` and `thar` a farmer says.
- **Frequency structure.** Real lexicons are Zipfian and a writer needs to know the top
  hundred words. Nothing in the files marks frequency.
- **A long text.** 418 running words, all of it written by the grammar's own author, in one
  pass, in a single narrow register of scene-writing.

### Why it reads as "broken"

Measured, not inferred:

- The grammar carries **twenty-five open questions**, several of which block ordinary
  sentences: capacity, degree, purpose, manner, the `tor`/`korth` funerary ruling, `-eth`
  on coined high roots, an address for the Lan-kary.
- The corpus's own verdict says two of fourteen ordinary scenes are still short, and a
  damaged-ship report cannot say how bad the damage is. A language that cannot answer
  *how bad is it* on a bridge is broken at that point, and the file says so.
- There is small drift between the files. `Sarn dorn.` appears three ways in three
  documents: GRAMMAR 1864 quotes the lexicon as giving `Sarn dorn.`; DICTIONARY 804 gives
  `Sarn ta dorn.`; CORPUS 1268 says the dictionary gives `Ta sarn dorn.`
- CORPUS Part Four says `korthnoth` and `drenthar` are not in the dictionary. Both are, at
  DICTIONARY 306 and 108.
- The validator run printed in CORPUS reports 335 forms. The dictionary now has 337. The
  checker is sound; the pasted output is stale.

None of these five is serious on its own. Together they are what drift looks like at 4,093
lines across three files, and they are the reason the validator needs to be a gate that is
run, rather than a result that was once quoted.

---

## 5. The verdict

A scale, since the question asks for one:

| | What it means | Examples |
|---|---|---|
| **Sketch** | A phonology, a word list, a handful of sample sentences. Enough to put names and a battle cry on a page | most fictional languages in novels |
| **Usable conlang** | A second person can write new correct sentences from the grammar; the lexicon covers ordinary life; nothing ordinary is unsayable | Na'vi, Dothraki, High Valyrian |
| **Speakable language** | People converse in it unrehearsed; there is a literature; a community finds the holes | Esperanto, Klingon, Toki Pona, Lojban |

**Valkry is past sketch and short of usable, and it is lopsided.** The grammar is at the
usable level or above — better documented than Quenya ever was, internally consistent,
historically derived, machine-checkable. The lexicon is at the sketch level: 270 content
words, a Swadesh list plus an army. The corpus is below the sketch level: 418 words.

The imbalance is the diagnosis. The author has built the expensive half and not the cheap
half, and it feels empty because the cheap half is where the feeling of a language lives.
Nobody experiences a sound law. They experience a word having three senses and a phrase
meaning something it does not say.

### What is genuinely good and should survive anything that happens next

1. The thirteen dated sound changes and the irregular words they produced. This is
   expensive, rare, and correct. Nothing should touch it.
2. The three-term evidential system and the war that motivates it.
3. The high/common stratification mapped onto absorption — and especially the finding that
   every word for a feeling is borrowed.
4. The register ladder and the address system in 4.9; `ta` versus `mo` distinguished by who
   is answerable rather than by politeness is original and better than most real honorific
   systems are at being interesting.
5. The learner-error ordering in 4.14 and the name strata in 4.11. These are what make a
   language feel inhabited rather than described.
6. `vesh`, the one word in the language that behaves like a real word.
7. The coining policy in 2.9 and the validator. Infrastructure most conlangs never build.
8. The thirty-one attested utterances. They are mutually consistent and they all parse.

### The gap, exactly

The ask was "more complex than Mandarin." Measured against Mandarin, on the axes that can
be measured:

| | Mandarin | Valkry | Ratio |
|---|---|---|---|
| Contrastive syllables | ~400 toneless, ~1,255 with tone | 234 | 1 : 5 |
| Tones | 4 + neutral | 0 | — |
| Numeral classifiers | ~50 to 900+ | 1 | 1 : 50+ |
| Aspect system | 4 dedicated markers plus a productive complement system | 5 stacked combinations | 1 : 5 or worse |
| Serial verbs | pervasive | none | — |
| Clause-final particles | ~8 in Mandarin; 30–206 in Cantonese, stacking | 8, non-stacking | 1 : 5 against Cantonese |
| Lexicon | tens of thousands, plus ~5,000 four-character idioms | ~270 | 1 : 100 |

**Valkry is not more complex than Mandarin. On every comparable axis it is between a fifth
and a hundredth of it.** That is not a criticism of the design — Mandarin has three thousand
years and a billion speakers and no conlang has ever matched it on usage. But the gap in
*designed machinery*, which is the part that can be closed by work, is roughly one order of
magnitude.

The minimum that would put Valkry's machinery in Mandarin's range, without tone: a classifier
system of 40–80 members; serial verb constructions; a resultative and directional complement
system; an aspect series distinct from tense; a stacking clause-final particle set of 20–30;
and 2,000–3,000 words. Every one of those is an addition in the analytic mode. None requires
inflection. None contradicts a printed line.

---

## 6. Two paths, costed

### Path A — extend what exists

**What it buys.** Complexity in exactly the register the language already claims. All six
items above are additive and all of them land in slots that already exist: serial verbs are
verb sequences in an order already legal; classifiers occupy the pre-nominal slot `du` and
the numerals share; final particles join a class of eight with a stated placement law;
aspect markers join a verb stack with a stated ordering. The top four entries of the corpus's
own shortfall table — capacity, degree, purpose, manner — are carried by serial verbs in
every isolating language that has them, so they close together rather than one at a time.

**What it breaks.** Checked against all thirty-one attested utterances: **none of them
contains a classifier slot, a verb series, a stacked final particle, or an aspect marker, so
none of them becomes ungrammatical under any of these additions.** Thirty-one of thirty-one
survive untouched.

Three written rulings would come under pressure and would need restating rather than
reversing:

- 2.1's blanket "no reduplication," whose stated reason does not hold (§3 above). The
  prohibition can stand on the anti-chant reason instead.
- 3.6's "no more and no most." A comparison verb in series sits *beside* the existing ruling
  that comparison is two clauses with one negated; the sentence that would need rewriting is
  "there is no more and no most," not the analysis around it.
- 3.4's "there is no word for can." The analytic repair is a verb, not a modal, which keeps
  the cultural point — that this people does not discuss permission — while letting a
  damaged ship report what it has left. That is the author's ruling to make; it is raised
  here because Part Four ranks it first.

**Work.** Rough and honest, at the pace these files were evidently written:

| | Estimate |
|---|---|
| Lexicon 270 → 1,200, with register marking and derivations | 20–30 hours |
| Classifier system, plus a pass over every noun | 4–6 hours |
| Serial verbs, resultatives, directionals: a new grammar section, plus reworking Part Four | 3–5 hours |
| Final particles 8 → 25, plus a stacking law | 2–3 hours |
| Aspect series distinct from tense | 2–3 hours |
| Polysemy and collocation pass over the existing 270 words | 8–12 hours |
| Corpus 418 → 5,000 running words, including one long translated text | 15–25 hours |
| Validator extension and a standing gate | 5–8 hours |
| **To "usable conlang" by the Na'vi standard** | **60–100 hours** |
| To "more complex than Mandarin" in designed machinery | roughly double |

**Risk.** Drift. Three files and 4,093 lines already disagree about one set phrase and carry
two stale claims. At three times the size, hand-maintained consistency fails. The mitigation
already exists and works; it has to be run rather than quoted.

**The cheapest first move, which requires no decision about direction at all:** 232 of the
326 forms have never been used in a sentence. Writing twenty more passages using *only*
words that already exist would roughly quadruple the running corpus, surface the real holes
by experiment instead of by introspection, and add not one word of new canon. Measured by
value per hour, nothing else on this page comes close.

### Path B — rebuild on different foundations

Two variants are worth separating, because they cost very differently.

**B1 — keep the typology, widen the phonology.** The real constraint is 234 syllables
carrying a lexicon meant to reach thousands. Tone would multiply the space by four and is
closed by doctrine. Length is closed by doctrine. So the only rebuild that buys room is a
wider segment inventory or a wider syllable template.

- *If the widening is additive* — new codas, new onset clusters, new legal shapes the old
  words happened not to use — then nothing breaks, all thirty-one utterances survive, and
  1.6 already licenses it in so many words. This is not a rebuild. It is Path A with a
  phonology pass, and it is cheap: 4–8 hours.
- *If the widening is substitutive* — new vowels replacing old ones, tone, length — then
  every word in the language changes, including all thirty-one. `Vaelthuun` held as the one
  permitted long vowel collapses as a concept the moment length is phonemic, and that word
  carries the entire heresy. Cost: everything. Verdict: not available.

**B2 — change the type: make it agglutinative or fusional.**

- *What it buys.* Morphological complexity, which is the kind that is easiest to make look
  complex on the page, and the kind Klingon and Quenya use.
- *What it breaks.* All thirty-one utterances are analytic particle strings. `Du' marth
  vesh`, `Vael to vesh`, `Du' gan, du' vesh, du' korth` work **because** words do not
  inflect. An inflecting Valkry must either contradict them or reclassify them as a frozen
  archaic register. The second is a real historical move and the carved register is already
  one — but it would make the creed and the blessing, the two most-said lines in the book,
  sound archaic to every living character, which is the opposite of what they are.
- *What else it costs.* The thirteen sound changes are built to explain analytic outcomes —
  `-har`, the bound stems, the collective, the glottal stops in `ve'` and `du'`. A typology
  change retires most of them, which means retiring the best work in the file.
- *Work.* 150–250 hours, and a rewrite of the bible's `valkry` entry and every Valkry line
  printed elsewhere.

### The thirty-one, under each path

| Path | Utterances surviving unchanged |
|---|---|
| A — extend | **31 of 31** |
| B1 additive widening | **31 of 31** |
| B1 with tone or length | **0 of 31** |
| B2 typology change | 0 unchanged; 31 reclassifiable as a frozen register, at the cost of making the creed archaic |

**Reading, stated as reasoning rather than as a finding:** the foundations are not what is
wrong with Valkry. The foundations are the strongest part of it, they are the part that is
expensive to build and cheap to lose, and every measured shortfall in this document is an
absence of material rather than a flaw in the frame. The complexity the author wants and the
thirty-one lines already printed are not in conflict, and no path that puts them in conflict
buys anything that Path A does not buy more cheaply.

---

## Sources

Direct page fetches were blocked by this session's network; figures below come from search
results, and where sources disagreed both numbers are reported above.

Phonology and typology
- [WALS, Consonant Inventories](https://wals.info/chapter/1) — the 22 ± 3 average band
- [Cysouw, Dediu & Moran 2012, supplementary material](https://pure.mpg.de/pubman/item/item_1094595_12/component/file_1321267/Cysouw-Dediu-Moran-2012-SOM.pdf) — WALS means, just under 23 consonants and almost 6 vowels
- [List of languages by number of phonemes](https://en.wikipedia.org/wiki/List_of_languages_by_number_of_phonemes)
- [The Phoneme Inventory of the Aita Dialect of Rotokas](https://muse.jhu.edu/article/201327/summary)
- [Duanmu, *The Phonology of Standard Chinese*, ELL chapter](https://public.websites.umich.edu/~duanmu/ELL05.pdf) — 1,255 tonal syllables, 402 syllables
- [Oxford thesis on Mandarin syllable counts](https://ora.ox.ac.uk/objects/uuid:1b0bcc47-dd35-4108-9219-6616f82973ae/files/ddj52w472t) — ~400 toneless, ~1,255 tonal, ~9,000 English
- [Greenberg's linguistic universals](https://en.wikipedia.org/wiki/Greenberg%27s_linguistic_universals) — Universal 4
- [Universals Archive, counterexamples to Universal 4](https://typo.uni-konstanz.de/rara/?p=491) — Persian, Old Indic
- [Dryer, *Greenbergian word order correlations*](https://www.acsu.buffalo.edu/~dryer/DryerGreenbergian.pdf)

Isolating-language complexity
- [Riddle 2008, *Complexity in Isolating Languages: Lexical Elaboration versus Grammatical Economy*](https://www.degruyterbrill.com/document/doi/10.1075/slcs.94.09rid/html)
- [Chinese classifier](https://en.wikipedia.org/wiki/Chinese_classifier) — "several dozen" or ~50 to over 900
- [Language Log, Cantonese sentence-final particles](https://languagelog.ldc.upenn.edu/nll/?p=31664) — estimates from 30 to 206; Matthews & Yip list 36, Kwok 30
- [Lam 2014, Cantonese SFPs](https://www.cuhk.edu.hk/ics/clrc/scl_35_2/lam.pdf)
- [Law, Li & Bhadra 2020, SFP stacking](https://publikationen.ub.uni-frankfurt.de/frontdoor/index/index/year/2020/docId/55833)
- [Expressives in mainland Southeast Asia](https://pure.mpg.de/pubman/item/item_492919_7/component/file_2463593/2007_Expressives.pdf)
- [Dingemanse 2019, *Ideophone as a comparative concept*](https://www.smg.surrey.ac.uk/media/134335/dingemanse_2019_ideophone-as-a-comparative-concept.pdf)
- [Chronology of Registrogenesis in Khmer](https://evols.library.manoa.hawaii.edu/items/d9c1a058-f346-4e89-b08c-511998313b43) — Sanskrit and Pali in the royal and religious registers
- [Vietnamese pronouns](https://en.wikipedia.org/wiki/Vietnamese_pronouns) — kinship terms as primary pronouns
- [Farris, self-reference and address in Vietnamese](https://journals.pan.pl//Content/82162/PDF/ROrient%201-12%20Farris.pdf)

Evidentiality
- [Aikhenvald 2004, *Evidentiality*, front matter](https://researchonline.jcu.edu.au/9634/2/9634_Aikhenvald_2004_front_pages.pdf) — about a quarter of the world's languages
- [Aikhenvald 2015, *Linguistic Typology*](https://www.jcu.edu.au/__data/assets/pdf_file/0010/785773/27_Aikhenvald.LinguisticTypology-2015.pdf)
- [Barnes 1984, *Evidentials in the Tuyuca Verb*](https://www.journals.uchicago.edu/doi/abs/10.1086/465835)

Constructed languages
- [Klingon language](https://en.wikipedia.org/wiki/Klingon_language) and [The Klingon Dictionary](https://en.wikipedia.org/wiki/The_Klingon_Dictionary)
- [Klingon grammar](https://en.wikipedia.org/wiki/Klingon_grammar) — OVS, agglutinative
- [KLI, Development and Use of the Klingon Language](https://www.kli.org/?p=139)
- [JSTOR Daily, *Why We Love Klingon*](https://daily.jstor.org/why-we-love-klingon-art-of-constructed-languages)
- [USC Dornsife, on Frommer and Na'vi](https://dornsife.usc.edu/news/stories/the-science-of-language-navi-that-is/) — 3,000+ words
- [Nautilus, *14 Words for Horse*](https://nautil.us/14-words-for-horse-the-linguistics-of-game-of-thrones-234392)
- [Lexicon evolution in Game of Thrones](https://www.languagesandnumbers.com/articles/en/lexicon-evolution-Game-of-Thrones)
- [Valyrian languages](https://en.wikipedia.org/wiki/Valyrian_languages) — 667 words in June 2013
- [CBS, 1.2 million Duolingo High Valyrian learners](https://www.cbsnews.com/amp/baltimore/news/the-game-of-thrones-language-that-1-2m-people-are-learning)
- [Digital Trends, Duolingo Klingon](https://digitaltrends.com/movies/learn-klingon-with-duolingo)
- [Esperanto dictionaries, UK Esperanto Association](https://esperanto.org.uk/resources/dictionaries/) — PIV, 16,000+ headwords, ~47,000 entries
- [Plena Ilustrita Vortaro](https://en.wikipedia.org/wiki/Plena_Ilustrita_Vortaro_de_Esperanto)
- [Lojban gismu brochure](https://www.lojban.org/static/files/brochures/gismu.html) and [CLL §4.4](https://lojban.github.io/cll/4/4) — ~1,350 gismu
- [sona.pona.la, *How many words does Toki Pona have?*](https://sona.pona.la/wiki/howmany)
- [Toki Pona: basic concepts and tools (arXiv 1712.09359)](https://arxiv.org/pdf/1712.09359)
- [Languages constructed by J. R. R. Tolkien](https://en.wikipedia.org/wiki/Languages_constructed_by_J._R._R._Tolkien) and [Quenya](https://en.wikipedia.org/wiki/Quenya) — never enough vocabulary to converse
- [Ardalambion](https://www.uib.no/people/hnohf/) and [Eldamo](https://eldamo.org/)

Conlang evaluation
- [Peterson & Peterson, *A methodological proposal for conlang evaluation*, Annual Review of Applied Linguistics 2024](https://www.cambridge.org/core/journals/annual-review-of-applied-linguistics/article/methodological-proposal-for-conlang-evaluation/33EFC2E84700497CE4AAF9CC56BFD355)
- [Peterson & Peterson, *How to Create a Language*, Cambridge](https://www.cambridge.org/core/books/how-to-create-a-language/conlangs/5C64BA13FBFB4F18BB8AB12FE41861F9)
- [Quijada, *Cryptotypes*, LCC5](https://conlang.org/cms/wp-content/uploads/jquijada_lcc5.pdf)
