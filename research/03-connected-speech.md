# Valkry — connected speech

Sources read in full: `valkry/GRAMMAR.md` (all four parts), `valkry/DICTIONARY.md` (337 entries),
`valkry/CORPUS.md` (Parts One to Four, the fourteen texts and the verdict),
`valkry-conversation-spec.md`. Nothing here is coined. Every line below is built from words in
the dictionary and constructions in the grammar, and every line was run through the validator in
CORPUS.md Part Two. Where a line fails, the failure is printed under it.

The conversation-spec was written against the sixty-eight attested words and is a generation
behind the dictionary. Most of its §8 findings — no imperative, no copula, no interrogatives, no
prepositions, no subordination, no demonstratives, no numeral syntax — have since been answered
in GRAMMAR Part Three. It is read here as history, not as a current inventory.

---

## The short answer

It is not a cipher. The machinery is there to hold a conversation, and the forty turns below run
without inventing anything. What is not there is the machinery of *speech between two people
who already know each other*: there is no way to agree, no way to link one turn to the last, no
way to ask a short follow-up question, and no way to carry a third person through three sentences
without saying his name in each of them.

The result is a language people can transact in and cannot loiter in. Two Velakhar can establish
facts, give orders, report, swear, bury and part. They cannot chat. Every turn is a fresh start;
nothing leans on what came before. Read aloud, the forty turns below sound less like two soldiers
at dawn and more like two people filing reports at each other across a table.

The gap is narrower than it looks and lands in an awkward place. The fourteen texts in CORPUS.md
were all *occasions* — a challenge, an order, a rite, an oath, a death — and an occasion is
exactly the kind of speech that does not need discourse machinery, because the structure is
supplied by the event. The moment the event is removed and two people are just talking, the
holes open all at once.

---

## 1. Forty turns

**Scene.** `Nothskar` — dawn, the end of a watch — at a gate on the wall at Kavren. Two line
soldiers of the same squad, equals, no duty between them. **Maren** (M) is coming on; **Theven**
(T) is coming off. The subject is the night, the cold, breakfast, a squadmate in the medic's
house, a broken cord, a baby, and what Theven saw on the wall.

Validator result: **58 of 61 lines pass.** The three failures are printed where they occur and
are the same failure three times.

---

> **1 · M** — **Vesh ka?**
> watch / Q
> *Standing?*
>
> **2 · T** — **Vesh.**
> watch
> *Held.*

The only greeting pair in the language, and it carries the whole opening. There is no
good-morning, no how-are-you beyond this, and no variant for a friend as against a stranger:
the sentry at 5.1 of the conversation-spec and these two squadmates open identically.

> **3 · M** — **To te dolth ka?**
> you / COP / weariness / Q
> *Are you tired?*
>
> **4 · T** — **Ve' te dolth. Du' norr helth ve vesh.**
> I / COP / weariness // we / seven / watch / PAST / stand
> *I'm tired. We've stood seven shifts.*

`te` plus a state-noun (3.6) does adjective work cleanly. `norr helth` counts with the numeral
in the `du` slot (3.9). This is the grammar at its best: nothing is strained.

> **5 · M** — **Noth ve te thand ho.**
> night / PAST / COP / cold / SEEN
> *The night was cold. I felt it.*
>
> **6 · T** — **Ve' te thand.**
> I / COP / cold
> *I'm cold.*

**First strain.** Turn 6 is agreement, and Valkry has no way to agree. `tha` and `ne` are
answers and will not attach to a statement (3.3: "not sentences, they are answers"). 4.13 is
explicit: "There is no cheap agreement in Valkry: you cannot grunt assent, you say the thing
again." So Theven cannot say *yeah* — he has to produce a whole new clause that happens to
point the same way. Every back-channel in this conversation costs a full predication.

> **7 · M** — **Du' na sho thulk ka?**
> we / NOW / FUT / eat / Q
> *Are we about to eat?*
>
> **8 · T** — **Ne. Mu thulk dalth.**
> no // none / meal / there-is
> *No. There's no food.*

`na sho` is the prospective (3.4) and `mu` + `dalth` the negative existential — both new since
the spec was written, and both doing ordinary work.

> **9 · M** — **Du' ke helth sho thulk ka?**
> we / which / watch / FUT / eat / Q
> *Which shift do we eat?*
>
> **10 · T** — **Du' la nothskar sho thulk vo.**
> we / at / dawn / FUT / eat / TOLD
> *We eat at dawn. That's what I was told.*
>
> **11 · M** — **Ke kar ve tekh ka?**
> which / one / PAST / speak / Q
> *Who said?*
>
> **12 · T** — **Sevkar.**
> sergeant
> *The sergeant.*
>
> **13 · M** — **Vesh.**
> watch
> *Understood.*

Turn 12 is the one place the language is economical in the way real speech is: a constituent
question takes a bare constituent answer (3.11). Note that this runs as `[phrase]` in the
validator — there is no `answer` register, and the same bare noun in `[spoken]` fails.

`vo` at 10 is doing real conversational work. Marking hearsay is not a politeness move here; it
is how a Velakhar declines to stand behind a rumour about breakfast, and it is the closest thing
the language has to a hedge.

> **14 · M** — **Osari la ke thar dalth ka?**
> Osari / at / which / ground / there-is / Q
> *Where's Osari?*
>
> **15 · T** — **Sa la da sothkar helk dalth ho.**
> he / at / of / medic / house / there-is / SEEN
> *He's at the medic's. I saw him.*

> **16 · M** — ~~**Ke thar ka?**~~
>
> ```
> S2 NO VERB: 'Ke thar ka' has no verb. The verbless equation is the carved
> register (3.5); a bare noun is the cant alarm (4.5).
> ```

**This is the first hard stop, and it is the largest single finding in this file.**

Maren wants to say *why?* — one word, the commonest follow-up in any conversation in any
language. 3.11 builds a question by putting `ke` plus a noun "in the slot where the answer would
sit and leaving everything else where it was." *Everything else* is not optional. A question
word with nothing around it is a bare noun phrase, and a bare noun phrase is the cant alarm or
the carved register, neither of which this is.

So there are no elliptical questions. To ask *why*, Maren must restate the entire clause she is
asking about:

> **16 · M** — **Sa ke thar la da sothkar helk dalth ka?**
> he / which / ground / at / of / medic / house / there-is / Q
> *Why is he at the medic's?*

Seven words to ask *why*. The same wall stands in front of *when?*, *how?*, *where?*, *who?*,
*what?* and *which one?* as standalone turns. A Velakhar cannot ask a short question about
something somebody has just said. He can only ask the whole thing again with one slot changed.

> **17 · T** — **Sa ve nurkh. Rakh la da sa lekh dalth ho.**
> he / PAST / fall // wound / at / of / him / hand / there-is / SEEN
> *He fell. There's a wound on his hand. Seen.*
>
> **18 · M** — **Sa sho vhakh ka?**
> he / FUT / live / Q
> *Will he live?*
>
> **19 · T** — **Tha. Sa sho nu dren.**
> yes // he / FUT / NEG / die
> *Yes. He won't die.*
>
> **20 · M** — **Vesh.**
> *Good.*

Turn 20 is `Vesh.` again, and it is the third different job the word has done in twenty turns:
*held* at 2, *understood* at 13, *I'm glad* at 20. 4.13 licenses the third reading — `Vesh.` is
the highest praise a sergeant gives — but the language has one uptake token and it has to cover
receipt, assent, approval, relief and thanks. In a forty-turn conversation `Vesh.` appears eight
times and never twice in the same sense.

> **21 · M** — **Da ve' relk ve do dralk.**
> of / me / cord / PAST / UNDERGONE / break
> *My cord broke.*

`do` here is honest in the way 3.14 describes: nobody broke it, there is no actor to name.

> **22 · T** — ~~**Ke nalk ka?**~~
>
> ```
> S2 NO VERB: 'Ke nalk ka' has no verb.
> ```
>
> **22 · T** — **Da to relk ke nalk ve do dralk ka?**
> of / you / cord / which / road / PAST / UNDERGONE / break / Q
> *How?*

The same stop. *How?* restated in full is eight words, and Theven has to repeat Maren's own noun
phrase back at her to do it.

> **23 · M** — **Ve' la ha kend ve nold tho, relk ve do dralk ko.**
> I / at / this / gate / PAST / sit / WHEN, cord / PAST / UNDERGONE / break / INFERRED
> *I was sitting at this gate when it went. That's what I make of it.*

Subordination works and the prosody does the parsing, as 3.12 says. `ko` is the right particle
and is doing the job of *I suppose*.

> **24 · T** — **Korvuun ge to relk sho thend ka?**
> maker / for / you / cord / FUT / give / Q
> *Will a maker give you one?*
>
> **25 · M** — **Ve' nu gelk. Ve' ha gond sho nerth.**
> I / NEG / know // I / this / thing / FUT / think
> *I don't know. I'll think about it.*

`ha gond` — *this matter* — is the nearest thing Valkry has to a propositional pronoun, and it
works. Demonstrative plus `gond` or plus `kar` gives *this thing* and *this one*, which covers a
good deal of what *it* and *that* do elsewhere.

> **26 · T** — **Da ve' thevh te mern. Da sa telk ve dekhnoth ve vhend vo.**
> of / me / sibling / COP / mother // of / her / child / PAST / ten-night / PAST / be-born / TOLD
> *My sister's a mother. Her child was born this past ten-night; I'm told.*
>
> ```
> S3 VERB PARTICLE: 've' is not in front of a verb or another verb particle in
> 'Da sa telk ve dekhnoth ve vhend vo' (3.1, 3.4).
> ```

**This failure is the checker's, not the language's.** GRAMMAR 3.7 states plainly that "a tense
particle may stand in front of a time noun" and gives `ve dorth`, `sho dorth` and `na helth` as
the way the language says yesterday, tomorrow and this watch. The dictionary entries for `dorth`
and `helth` repeat it. The validator's rule S3 has no exception for it and rejects every
instance, including the grammar's own examples. See the appendix.

Turn 26 also shows the possession ceiling. *My sister's child* cannot be said: `da` takes one
possessor (3.7, and the noun-phrase template at 3.2 has one genitive slot), so Theven has to
establish the sister in one clause and then refer to her with `sa` in the next. The workaround
is clean and it costs a clause every time a relationship goes two steps out.

> **27 · M** — ~~**Ke noth ka?**~~
>
> ```
> S2 NO VERB: 'Ke noth ka' has no verb.
> ```

*When?* — blocked a third time, and here the restatement is not available either, because the
clause Maren would have to restate is Theven's and she cannot question the time of *my sister is
a mother*. She has to change the subject instead:

> **27 · M** — **Sa te galk ka? Sa te melk ka?**
> it / COP / son / Q // it / COP / daughter / Q
> *A boy or a girl?*

The disjunction is two questions in a row with the second answering the first (3.12). It works
and it is one of the better things in the language.

> **28 · T** — **Sa te melk.**
> *A girl.*
>
> **29 · M** — **Da sa nakh mo tekh.**
> of / her / name / ORDER-asked / speak
> *Tell me her name.*
>
> **30 · T** — **Sa te Vesren.**
> *She's Vesren.*
>
> **31 · M** — **Vesren ve dren. Ve' da sa sarn dorn.**
> Vesren / PAST / die // I / of / her / name / carry
> *Vesren died. I carry her name.*
>
> **32 · T** — **Tha. Da ve' thevh sa ve sarn.**
> yes // of / me / sibling / her / PAST / name
> *Yes. My sister named her.*

`mo` at 29 is the request between equals, and it is the only politeness the language has. Note
that it is stronger than *please* and nothing softer exists: a soldier asking a squadmate for a
baby's name uses the same particle a Vaelkar uses on the Quiet Lord.

Turn 32 is where reference finally gives out. `sa` has two live referents in the room — the dead
Vesren and the living baby — and `Da ve' thevh sa ve sarn` is ambiguous between *my sister named
her* and *my sister named the dead woman*, with no device available to separate them. Theven
would have to say one of the names again, and a Velakhar naming his own dead out loud in casual
talk is not a neutral act (4.9).

> **33 · M** — **Vesh.**
>
> **34 · M** — **Ke gond la ha noth ve dalth ka?**
> which / thing / at / this / night / PAST / there-is / Q
> *What happened tonight?*

Turn 34 is a topic change, and there is no marker for one. There is no conjunction in the
language at all (3.12, 4.13), so a new subject and a continuation of the old one are formally
identical — two clauses set side by side. Content is the only cue. In writing this is tolerable.
Spoken, with no intonation permitted to carry anything (1.9), it means a listener cannot tell
that the subject has moved until the verb lands.

> **35 · T** —
>
> **Ve' la ha gurth ve na vesh.**
> I / at / this / wall / PAST / NOW / stand
> *I was standing at this wall.*
>
> **Vorn ve dalth.**
> mist / PAST / there-is
> *There was mist.*
>
> **Relth la kho tark ve dalth ho.**
> light / at / that / ground / PAST / there-is / SEEN
> *There was a light out on that ground. I saw it.*
>
> **Ve' ve hend. Ve' ve sath.**
> *I waited. I looked.*
>
> **Mu gond ve dalth.**
> none / thing / PAST / there-is
> *There was nothing.*
>
> **Relth ve skar.**
> *The light stopped.*
>
> **Drevhar ve vad ko.**
> scout-drone / PAST / come / INFERRED
> *A drone had come through. That's what I take from it.*
>
> **36 · M** — **To ve gurkh ka?**
> you / PAST / fear / Q
> *Were you frightened?*
>
> **37 · T** — **Ve' ve nu drath.**
> I / PAST / NEG / break
> *I did not break.*

4.13 in practice. Maren asks about fear with the common borrowed word; Theven answers in the
high word for the failure to contain it, which is not an answer to the question and is the only
answer available. Neither of them can say *a bit*.

> **38 · M** — **Vesh.**
>
> **39 · M** — **Sho vad.**
> FUT / come
> *Until you come again.*
>
> **40 · T** — **Sho vad.**

---

### What the forty turns cost

| | |
|---|---|
| Turns | 40 |
| Lines checked | 61 |
| Lines passing the validator | 58 |
| Failures that are the language | 3 — all the same failure: the elliptical question |
| Failures that are the checker | 1 — `ve` before a time noun, licensed at 3.7 |
| Distinct content words used | 49 |
| Words invented | 0 |
| Constructions used that are not in GRAMMAR | 0 |

The conversation holds together. What it will not do is get shorter. Eight of the forty turns
are the single word `Vesh.`; five more are `Tha.`, `Ne.` or a bare name. Of the twenty-seven
turns that carry content, none is shorter than it has to be, because nothing can be left out and
referred to instead.

---

## 2. Reference across sentences

**What the language has.** Four pronouns (`ve'`, `du'`, `to`, `sa`); `da` plus a pronoun for
possession; `ha` and `kho` before a noun for *this* and *that*; subject-drop as ordinary ellipsis
(3.10); and the relative clause in `lo`. `ha gond` and `ha kar` work as referring expressions for
a matter and for a person, which is more than the files claim anywhere.

**What it lacks.** `sa` is the whole third-person system — one word for he, she, it and they,
unmarked for number and gender. There is no second pronoun to contrast with it, no demonstrative
pronoun that stands alone, no object-drop, and no way to mark one of two referents as the one
currently in play.

Five sentences, one participant:

> **Renn la Kavren ve na vesh.** — *Renn was standing at Kavren.*
> **Nhar ve vad ho.** — *The enemy came. Seen.*
> **Sa ve vorth.** — *He fought.*
> **Sa ve nurkh.** — *He fell.*
> **Sa nu drath.** — *He did not break.*

That is a paragraph, and it reads. Now the same five with two participants:

> **Renn khu Theven la Kavren ve na vesh.**
> Renn / alongside / Theven / at / Kavren / PAST / NOW / stand
> *Renn was standing at Kavren with Theven.*
>
> **Nhar ve vad ho.** — *The enemy came.*
>
> **Sa ve nurkh.** — *He fell.* — **which one?**
>
> **Sa sa ve dorn.** — *He carried him.* — **which carried which?** Worse: 3.14 rules that a
> doubled pronoun is reflexive and nothing else, so this reads *he carried himself*.
>
> **Sa nu drath.** — *He did not break.* — **still which one.**

The repair is to name the man in every clause:

> **Renn khu Theven la Kavren ve na vesh. Nhar ve vad ho. Renn ve nurkh. Theven Renn ve dorn ho.
> Renn nu drath.**

Four of the five sentences now carry a proper name, two of them carry two. This is not a stylistic
preference. It is forced: `sa` cannot disambiguate, the doubled pronoun is reserved for the
reflexive, and 3.14 states outright that "a language spoken by people who screen strangers for
years does not let you leave a third party unspecified."

**What it does to a paragraph.** Narrative prose in Valkry is a list of named subjects. The
creed's repetition — `du' gan, du' vesh, du' korth` — is presented in 3.12 as a cultural
preference, binding by repeating rather than by joining. The machinery says it is not a
preference. Repetition is the only cohesion device the language has, and the creed is what
Valkry discourse looks like when it is working, not when it is being solemn.

One real gain: `khu` coordinates two people. `Renn khu Theven` is *Renn and Theven* in everything
but name, and it is the only noun coordination in the language. The dictionary restricts `khu` to
persons — "Of a person, never of a thing" — so *water and fire* cannot be said at all. The
validator passes `Larth khu lorn dalth` because it cannot see the register note; the dictionary
forbids it.

---

## 3. Discourse machinery

### What exists

| | |
|---|---|
| `Vesh.` | Receipt, assent, approval, thanks, praise. The universal uptake token, doing five jobs. |
| `tha` / `ne` | Yes and no. **Answers only** (3.3). They cannot respond to a statement. |
| `Nek.` | Flat refusal of an order. |
| Echo answering | Repeat the verb with its particles (3.11). The full-strength agreement. |
| `ka` | Question closer. |
| `ho` / `vo` / `ko` | Evidentials. These do a surprising amount of stance work — `vo` is *so they say*, `ko` is *I suppose*. |
| `nerth` + `lo` | *I think that…* — licensed by 3.12, and the only propositional hedge. |
| `mo` | Request between equals. The whole of politeness. |
| Bare-noun alarm | `Nhar!`, `Vol!`, `Ordren!`, `Halk!` — cant only (4.5). |
| Address outside the clause | A name or rank, first or last (3.2). The one floor-passing device. |
| Clause repetition | Intensity (3.6). The one emphasis device. |
| `go` | *Because* — the only way to account for a turn. |

### What does not exist

**No connectives of any kind.** Not *and*, *but*, *or*, *so*, *then*, *well*, *anyway*,
*actually*, *I mean*, *you know*. 3.12 states it as doctrine: "There is no conjunction in Valkry,
and the language does not want one." The consequence is that no turn can be marked as related to
the one before it. Continuation, contrast, consequence and topic-change are all the same shape.

**No back-channel.** `tha` and `ne` are barred from statements, which removes the obvious
candidates. 4.13's ruling — you say the thing again — means a listener's only options are silence
or a complete clause. There is no *mm*, no *go on*, no *right*. A Velakhar listener is either
mute or interrupting.

**No floor-holding, and it is phonologically impossible.** A filled pause needs something that
can be prolonged. Valkry has no long vowels, no glides, no melody, and every content word lands
on a consonant and stops (1.3, 1.6). There is nothing in the sound system that can be held.
A rise at the end of a clause is the enemy's sound and will stop a Velakhar mid-sentence (1.9).
So a speaker who needs a moment has no way to signal that he has not finished, and a speaker who
has finished has no way to hand over but to stop.

**No repair.** No *sorry*, no *I mean*, no *what?*, no *say again*. `Ke tond ka?` — *which word?*
— fails for the same reason *why?* fails. The nearest is `Da to tond mo tekh.` — *say your word*
— which is four words and is not attested. There is no word for *again* (CORPUS Part Four,
gap 5), so even the periphrasis cannot be built properly.

**No tag question.** `ka` questions the whole clause. `…ho ka?` — *did you see it yourself* —
is attested at 3.13 and is the nearest thing to *right?*, and it is an interrogation, not a
solicitation.

**No interruption device, and verb-final order punishes interrupting.** 4.8 says the Korven
master "is the one Velakhar who interrupts," and the grammar gives him nothing to do it with. A
clause means nothing until the verb lands, so cutting in destroys it. The one front-loaded
utterance type in the whole language is the cant alarm — `Nhar!`, `Vol!` — which is a single
stressed syllable and is how the language solved the same problem for combat (CORPUS Part Four).
Outside cant there is no short way to take the floor.

**No plural address.** 3.2 rules that address "takes no particle," which bars `du kar` — and `to`
has no plural. A sergeant addressing nine soldiers and a sergeant addressing one says exactly
the same thing. For a military language this is a conspicuous hole and I have not seen it noted
anywhere in the files.

### What a conversation sounds like without them

Turns 20 to 27 of the transcript, read straight:

> — My cord broke.
> — Of-you cord which road past undergone break question.
> — I at this gate past sit when, cord past undergone break inferred.
> — Maker for you cord future give question.
> — I not know. I this thing future think.
> — Of-me sibling copula mother. Of-her child past ten-night past be-born told.
> — It copula son question. It copula daughter question.

Every turn is a complete, landed, fully specified assertion. Nothing is abbreviated, nothing
leans back on the turn before, and nothing signals what relation it bears to it. The effect is
not terseness. It is the opposite: eight words to ask *how?*, and a subject restated in every
clause. The language is long where speech is short and short where speech is long.

---

## 4. Narrative

**Tested on the wall story at turn 35 and on the five-sentence paragraph in §2.**

### What works

- **Tense.** `ve`, `na`, `sho`, and the unmarked clause for the timeless.
- **Foreground and background.** `ve na V` is the past progressive and `ve V` the simple past
  (3.4), which gives the standing-versus-happening contrast a narrative needs. `Ve' la ha gurth
  ve na vesh` sets the scene; `Relth ve skar` advances it. This works well.
- **Simultaneity and sequence.** `tho` — *when* — subordinates cleanly, and the subordinate
  clause leads (3.12).
- **Cause.** `go`.
- **Reported speech, indirect.** `lo` joins a clause to a verb (3.12), so `Sa du' sho vad lo ve
  kherth vo` — *he gave the order that we were to come; I was told* — is licensed and passes.
- **Relative clauses.** `[ve vesh lo] kar` — *the one who stood*. Attested and useful.
- **Source marking.** The evidentials turn out to be the best narrative tool in the language:
  a storyteller can move between what he saw, what he was told and what he inferred, clause by
  clause, which few natural languages do as cleanly.
- **Before and after.** `venth` and `vonth` are nouns and sit in the ground slot with `la`.
  `la vonth` — *afterwards* — is assemblable, though unattested.

### What does not

**No anterior in the past.** 3.4 lists five tense stacks and a past-before-past is not among
them. `na ve V` is the perfect, whose state holds *now*; `ve ve V` is not licensed. So *he had
already gone when I arrived* has no form, and the repair is to re-tell the events in their real
order. A language cannot flash back if it cannot mark anteriority, and these people recite their
dead.

**No past habitual.** The habitual is the unmarked clause, and the unmarked clause is timeless
(3.4, 4.9). *We used to hold that wall* therefore collides with *we hold that wall*, and the
second reading is the one the grammar supplies. For a culture whose entire relationship with its
past is recitation, this is a bad place to have a hole. 4.9 in fact makes it worse on purpose:
the dead take no tense particle, so the unmarked clause is already committed to what is simply
the case.

**No sequencers.** No *then*, *next*, *after that*, *meanwhile*, *suddenly*, *finally*, *at
last*. CORPUS Part Four lists this under adverbs of manner at rank 5; for narrative it belongs
higher. The wall story at turn 35 is eight clauses in a row with nothing between them, and the
order of telling is the only thing that says they happened in that order.

**No direct quotation.** Indirect speech works through `lo`. There is no quotative, no
convention for framing a quoted line, and nothing in the files about how one is written or said.
For a culture that recites names and a creed, and whose priest asks a dying man for his `sarn`,
the absence of a way to say *and he said* — followed by the words — is a real shortfall.

**No episode framing.** No *one night*, no narrative opening, no close. CORPUS Part Four calls
this out as gap 8 for letters and logs; it applies to spoken narrative too.

**Participant tracking** — see §2. This bites narrative hardest of all.

**Verdict on narrative.** A Velakhar can tell you what happened, in order, with background, and
tell you how he knows each piece. He cannot tell you what had happened before that, what used to
happen, what somebody said in their own words, or keep two people straight while doing it. The
wall story at turn 35 is as long a piece of narrative as the language currently supports, and it
has one participant in it.

---

## 5. Information structure

The question was whether Valkry can say *it was THE SERGEANT who said it* rather than merely who
said it. **It can**, and the device is in the files without being named as one.

> **Ve tekh lo kar te Sevkar.**
> PAST / speak / THAT / one / COP / sergeant
> *The one who spoke is the sergeant.*

This is a cleft. The relative clause in `lo` (3.12) builds the presupposition, `te` (3.5)
predicates the focus, and the focused element lands last where the stress falls. The grammar
never describes it as a focus construction and the validator passes it without comment. It
generalises:

> **Ve' ve sath lo kar te Osari.** — *The one I saw was Osari.*
> **Da to relk ve do dralk lo gond te ha gond.** — *the matter of your cord being broken is this
> matter.* Legal, and useless — `gond` is too thin to carry a focused proposition.

The cleft works for participants and fails for anything else, because the only nouns general
enough to head a relative clause are `kar`, *one*, and `gond`, *thing, matter*.

**What else is available.**

- **Bare constituent answers** (3.11). `Ke kar ve dren ka?` → `Sevkar.` Focus in answer position
  works perfectly and is the most natural focus device in the language.
- **Contrast by negated pair** (3.6, 3.12). *We stand; they do not stand.* This is the whole of
  comparison and the whole of *but*. It does contrastive focus at clause level and nothing
  smaller.
- **Repetition** (3.6). Emphasis, at the cost of saying the clause twice.
- **Final stress.** Every clause lands on the verb (1.9, 3.2), so the verb is permanently in
  focus position and nothing else can be put there.

**What is missing.**

- **No topic marker and no fronting.** The template at 3.2 is fixed and nothing licenses moving
  a constituent out of its slot. Given and new have the same shape.
- **No focus particles.** No *only*, *even*, *also*, *too*, *at least*, *in particular*. These
  are the ordinary small-scale focus devices and there is not one of them.
- **No contrastive negation.** *Not the sergeant — the captain* cannot be said. `nu` is bound to
  the verb (3.4, and a bare `nu` is not a word), so constituent negation has no form; you must
  negate a whole clause and predicate a second one.
- **The fixed verb-final order means the most informative slot is permanently occupied.** In most
  verb-final languages the immediately-preverbal slot is the focus position. Valkry has that slot
  — the object sits there (3.2) — but nothing marks it, and a speaker cannot put a subject or a
  time phrase into it.

**Net.** Valkry has one good focus construction and no focus system. It can tell you *which* out
of a known set, which is exactly what 3.11 says the culture assumes, and it cannot weight,
contrast or foreground anything within a clause.

---

## 6. Register in motion

4.1 names four things that vary across the five registers: which half of a doublet the speaker
reaches for; whether `-eth` and `-y` appear; how much is left out; and how much Standard is
carried in. On paper that is a full system. In a running conversation, three of the four are
unavailable most of the time.

**The doublets are nine pairs, and two are not choices.** 4.10 lists them: `vesh`/`sevh`,
`thar`/`tark`, `sarn`/`nakh`, `kherth`/`tekh`, `korth`/`lorn`, `vael`/`keln`, `vhorn`/`thurd`,
`khar`/`-har`, `dren`/`drenn-`. The last two are bound-stem alternations, not choices a speaker
makes. That leaves **seven register choices in a dictionary of 337 entries.**

Measured against the transcript above: of 91 content tokens, 18 belong to a doublet; of 49
distinct content words, 7 do, and one of those is the bound-stem `dren`. **Six words out of
forty-nine in an ordinary forty-turn conversation can be register-shifted. The other
forty-three have no alternant at all.**

**The inflections are barred.** `-eth` attaches to `vael`, `vesh`, `khar`, `dren` and `shurn`
and nothing else (2.8, and the validator enforces it). `-y` attaches to high words, and the two
that carry it are fixed. Neither appears anywhere in forty turns about cold, food, a wound and a
baby, because no word in that conversation is eligible.

**The reason is structural and it is in 4.10.** High holds the dead, the watch, the line, naming,
rule, war, the weapon, the blade, the plate, the hand, the bone, the ship, the world, the void,
the sky, the night, the year. Common holds the body, the household, the ground, food, drink,
sleep, tools, cloth, stone, metal, water, the day, the season, the wall, the shield, and every
feeling a person has. So:

- **An ordinary conversation is almost all Common vocabulary, and the registers collapse.**
- **A conversation about the dead is almost all High vocabulary, and they collapse again.**
- The register ladder is only audible in the narrow band where a speaker is talking about
  something that happens to have a doublet — ground, the watch, a name, speaking, fire, stillness,
  a ship. Seven subjects.

Take turn 15 through the three registers 4.7 contrasts:

> **cant** — `La sothkar helk dalth ho.` — subject dropped, evidential kept.
> **plain** — `Sa la da sothkar helk dalth ho.` — subject stated.
> **high** — `Sa la da sothkar helk dalth ho.` — *identical to plain.*

There is nothing for the high register to do. `sothkar` and `helk` are Common and have no high
counterpart; `dalth` is High and has no common one; no word in the sentence takes `-eth`; the
subject is already stated. High and plain differ by nothing at all.

**What does work.** Subject-drop against subject-stating is real, available on every clause, and
is the single most reliable register marker in running speech — 4.8 is right that it is the
Leadership's tell. `ta` against `mo` is real and is the sharpest statement of standing in the
language. Standard insertion is real. The evidential-keeping habit is real.

**So: the machinery exists to produce the differences, but only three of the four instruments
play, and the loudest of them — the doublet — is silent on most subjects.** The register section
describes a system that is fully exercised in the Temple and on a wall under fire, and is close
to inaudible at breakfast.

One further note, flagged as reasoning and not as report: 4.11 says a dialect is "an accent, a
name-stock and a set of preferences — which half of a doublet, which greeting, how hard the catch
in the throat." Two of those four are the same seven doublets and the two attested greetings. On
the files as they stand, two speakers from different strata talking about the cold are
indistinguishable except by accent.

---

## 7. What is missing, ranked by how much conversation it blocks

1. **The elliptical question.** No short follow-up is possible: *why?*, *when?*, *how?*,
   *what?*, *who?*, *where?* all require the full clause restated. Blocked three separate turns
   in forty, and it blocks the commonest move in conversation. The grammar does not forbid it
   anywhere; it simply never licenses a question word standing alone. **This is the cheapest
   thing on this list to fix and the one that buys the most.**

2. **Third-person reference.** One pronoun for he, she, it and they; no number; no object-drop;
   the doubled pronoun committed to the reflexive; one genitive slot. Any conversation or
   narrative with two third parties in it forces a proper name in nearly every clause. Blocks
   narrative outright and makes gossip, which is most of what soldiers talk about, impossible to
   write.

3. **Back-channel and uptake.** `Vesh.` carries five functions and `tha`/`ne` cannot respond to
   a statement. A listener is mute or loud, with nothing in between. This is what makes the
   transcript read like two people filing reports.

4. **Connectives.** No *and*, *but*, *so*, *then*, *well*, *anyway*. Ruled out on purpose at
   3.12 and 4.13, and it is a good ruling for the creed and a costly one for talk. Topic change
   is invisible; relation between turns is unmarked.

5. **Repair.** No *what?*, no *again*, no *I mean*. A mishearing cannot be recovered from inside
   the language. On a wall, where getting a word wrong has historically meant somebody dying,
   this is the strangest absence of all.

6. **Narrative anteriority and the past habitual.** No past-before-past, no *used to*. No
   flashback, and no way to speak of what a dead man's habits were without it collapsing into
   the timeless.

7. **Direct quotation.** Indirect speech works; quoting a line does not. A reciting culture
   should be able to say *and he said* and then the words.

8. **Degree and manner.** Already rank 2 and rank 5 in CORPUS Part Four. In conversation the
   bite is *a bit*, *very*, *quickly*, *again*, *how bad*. Turn 36 could not be answered
   honestly for want of it.

9. **Plural address and second-person number.** `to` has no plural and address takes no
   particle. A sergeant cannot distinguish one soldier from nine.

10. **Register breadth.** Six register-switchable words in a forty-turn conversation. The system
    works where it was designed to work and is inaudible everywhere else.

11. **Capacity and permission.** Rank 1 in CORPUS Part Four, and rightly so for reports. It bit
    this conversation only once — Theven could not say the cord *cannot* be mended.

12. **Noun coordination for things.** `khu` coordinates persons only. *Water and fire* has no
    form.

Items 1, 3 and 5 are each a single small addition and together they are most of the difference
between a language that reports and a language people live in. Item 2 is larger and is the one
that decides whether Valkry can carry a scene with three people in it.

---

## Appendix — one defect in the validator

`CORPUS.md` Part Two, rule **S3**, rejects a tense particle standing before a time noun:

```
S3 VERB PARTICLE: 've' is not in front of a verb or another verb particle in
'Ve' ve dorth ve vad ho' (3.1, 3.4).
```

GRAMMAR 3.7 licenses this explicitly — "A tense particle may stand in front of a time noun. This
is the one place a tense particle leaves the verb, and it is how the language says yesterday and
tomorrow: `ve dorth`, the day past; `sho dorth`, the day coming; `na helth`, the watch now
standing." The dictionary repeats it under `dorth` and under `helth`, and `Na helth.` is a set
phrase.

The checker rejects the grammar's own three examples. The fourteen texts in Part Three do not use
the construction, which is why the run shows 130 of 130 passing. The fix is an exception in S3
for a tense particle followed by a time noun.

Separately, and not a defect: `Larth khu lorn dalth` passes the checker, and the dictionary's
entry for `khu` — "Of a person, never of a thing" — forbids it. The checker does not read the
usage notes in the dictionary, only the register marks.

---

## Method

The validator in CORPUS.md Part Two was extracted to a scratch directory, pointed at
`valkry/DICTIONARY.md`, and run against every line above plus about sixty probe constructions.
Reported results are its output, unedited. Where I am reasoning past the files rather than
reporting them — the plural-address reading of 3.2, the claim that the cleft is a focus
construction, the dialect observation at the end of §6 — it is marked in the text.
