# Valkry off the wall — what happens to a soldiers' language when civilians have to live in it

Research file. Nothing here is canon, nothing here is proposed canon, and no word is coined.
This measures the language as it stands in `valkry/GRAMMAR.md`, `valkry/DICTIONARY.md` and
`valkry/CORPUS.md` against ordinary civilian speech, and shows the failures rather than
asserting them.

**Method.** Every Valkry line below was run through the validator printed in CORPUS.md Part
Two, loading the live dictionary at run time. Lines marked *checked* passed it. Lines marked
*rejected* failed it and the finding is quoted. Where I say a word does not exist, I have
searched every gloss in the dictionary for it and the search is reproducible. Where the
grammar rules something out on purpose, I say so and count it separately from an accident.

---

## 0. The measurements, first

| | count |
|---|---|
| Dictionary entries | 337 |
| — proper nouns: institutions, ranks, ship classes, the Fall's names | 50 |
| — affixes and bound stems | 21 |
| — grammatical particles and pronouns | 40 |
| — numerals | 10 |
| **— content words available to an ordinary speaker** | **216** |
| Verbs in the whole language, counting nouns that do verb work | **69** |
| Content words marked *Common* (the absorbed, domestic stratum) | 124 |
| Content words marked *High* (the Valkar, institutional stratum) | 100 |
| Content words that have never appeared in a sentence anywhere in the corpus | **159 of 216 — 74%** |
| Worked texts in CORPUS.md set outside the order's business | **0 of 14** |

The fourteen worked texts are a sentry, a squad order, a burial, a drill chant, a prayer, a
dressing-down, a soldier's letter home, a bridge exchange, two veterans on a third who died,
a Lan-kar to his Order, an oath, a combat shout, a child learning the creed, and a death.
Nothing happens in a kitchen, a field, a market or a workshop. The one text with a child in
it teaches her the creed and the names of the dead.

Of 256 everyday English concepts probed against every gloss in the dictionary, **seven** are
lexicalised: hunger (`nulth`), light (`relth`), to hide (`kheld`), to rise (`kanth`), to
abandon (`hesh`), armour plate (`kalth`), and song (`vol`, which is the enemy's weapon and an
accusation when said of a man). The other 249 return nothing — including *bring*, *put*,
*touch*, *wake*, *wear*, *mend*, *feed*, *buy*, *owe*, *again*, *back*, *ready*, *hot*,
*animal*, *rain*, *play*, *dream*, *good* and *bad*.

The twenty ordinary civilian sentences in §3 come out: **2 sayable, 6 sayable-but-clumsy, 12
impossible.**

---

## 1. Four days, hour by hour

Each utterance is what the person would actually say, then what Valkry gives them.

### 1a. A farmer on an absorbed world — Ossarai-Vhen, second generation under the banner

**Before dawn.** *"It's getting light. Get up."*
`Relth na dalth.` — *there is light, now.* **Checked.** `Ta kanth.` — *rise.* **Checked, and
wrong in the mouth.** `kanth` is High, and it is the word a Sevkar uses over a recruit who has
broken (CORPUS text 6: `Ta kanth. Ta nu drath.`). There is no domestic word for waking, and
no verb for waking another person at all; the nearest is the causative, `Sa ta he kanth`, *have
him rise*. A farmer wakes his household with the parade ground.

**Dawn.** *"I'm going up to the field. The water's low."*
`Ve' vha galth sho drok.` **Checked.** The second half has no shape: there is no *low*, no
*high*, no *less*, no comparative of any kind (3.6), and no verb of level or quantity. The
nearest honest sentence is `Tu larth dalth.` — *there is little water* — using the quantifier
`tu`. **Checked.** It is a different statement and it is the only one available.

**Mid-morning.** *"This ground's gone hard. It needs rain."*
Impossible in both halves. There is no *hard*, no *soft*, no *dry*, no *wet*, no *rain*, and
no verb of need. `tark` is ordinary dirt and `thar` is ground held; neither can be described.
3.6 is explicit that a Velakhar cannot describe a thing on the spot — he can only call it by a
compound the order has already issued, and the order has issued no compounds about soil.

**Midday.** *"Is there salt? There's no salt."*
`Mesh dalth ka?` / `Mu mesh dalth.` **Both checked.** This works, and it is the whole of the
language's kitchen: `thulk` a meal, `sulk` a drink, `mesh` salt, `nulth` hunger, `larth` water,
`lorn` the fire in a stove, `galth` a tilled field. Seven words. No grain, no bread, no meat,
no milk, no oil, no pot, no bowl, no knife that is not a weapon, no verb for cooking anything.

**Afternoon.** *"Two of the beasts are missing."*
Impossible. There is no word for an animal, a beast, a bird, a fish, a herd, wool, milk, hide,
an egg, or any verb of tending, feeding, driving or slaughtering one. The domain is empty. A
farmer on a farming world cannot name a single living thing that is not a person.

**Dusk.** *"It's getting dark. Shut the gate."*
`Nothvad na vad.` — *dusk is coming.* **Checked, and good.** `Kend ta thokh.` — *shut the
gate.* **Checked.** This hour is the best hour in the day, and it works because dusk and gates
are watch-words.

**Night.** *"Goodnight."*
No word. The available partings are `Vael to vesh.`, the blessing, and `Sho vad.`, *until you
come again*, which 4.4 and the dictionary both gloss as a parting between kin on a deployment.
A man saying either of them to his wife across a table every night is saying something much
larger than goodnight, and the language offers nothing smaller.

**Day's tally.** Eight hours. Two utterances land clean, three land clumsy or in the wrong
register, three are impossible.

### 1b. A mother with three children

This is the worst of the four and the gap is not close.

**Waking them.** *"Up. All three of you, up."*
`Ta kanth.` **Checked**, and again it is the sergeant's word. *All three* is **rejected**:
`Ma tesh telk ...` fails with `S8 SLOT: 'ma' and 'tesh' compete for one slot before the noun
(3.9)`. The language can say *all the children* or *three children* and cannot say *all three*.

**Breakfast.** *"Eat your food."*
`Da to thulk ta thulk.` **Checked** — *your meal, eat.* The noun and the verb are the same
word, so the sentence stutters. It is legal and it is the only route.

**Getting them out.** *"Put your coat on, it's cold."*
Half impossible. `Ha dorth te thand.` — *this day is cold* — **checked**. The other half has
nothing: there is no verb *to wear*, *to dress*, *to put on* or *to take off*, and the only
clothing nouns in the language are `thelk`, a bolt of cloth, and `relk`, a cord. Every named
garment in the bible — the prayer-cloth, the robe, the mantle, the surplice, the coat, the
Marlock — carries an Imperial Standard name and the dictionary says so outright.

**The yard.** *"Come here. Don't run. Don't push your brother."*
*Come here* cannot be said. 3.8: "There is no word for *here*. `la ha` would be a relational
particle and a demonstrative with nothing behind them, ending on a vowel." You must name the
ground: `Vha ha tark ta vad.` **Checked.** Four words where a mother says two, and she has to
name the dirt to call a child across it. `Ta nu drolk.` **Checked.** `Da to thevh ta nu vorkh.`
— *do not push your sibling* — **checked**. `vorkh` is the only verb of contact in the
language that is not lethal. There is no *touch*, no *hit*, no *hold*, no *pull her hair*.

**When one falls.** *"Are you all right? Does it hurt? Let me look."*
`Vesh ka?` **Checked, attested — and it is the discipline check.** 4.13: "every hello in this
language asks whether a man has broken yet." A mother asking a grazed five-year-old whether
she is all right is asking her whether she has held. `To te nard ka?` — *are you pain?* —
**checked**, and this one is clean. `Da to rakh ve' na sath ho.` — *I am looking at your
wound* — **checked**.

**Comforting.** *"It's all right. Don't cry. Good girl."*
`Ta nu molth.` **Checked** (`Mo nu molth.` is attested in CORPUS text 7). *It's all right*
has no shape — no word for *all right*, *fine*, *better*, *enough*. *Good girl* is flatly
impossible: 4.13 says there are no adjectives and nothing can be called good, brave or well
done, and the highest praise in the language is `Vesh.` — *held*. A mother praising a small
child says the word a sergeant says to a soldier who did not break.

**Evening.** *"Sing to her, she won't settle."*
Structurally impossible, and correctly so. `vol` is voice and song and it is the enemy's
weapon; said of a man it is the heresy accusation, in its short form `nharvol`. The Velakhar
flattened their tongue over centuries precisely so that it could not be sung (1.9, H4). There
is no neutral verb for singing and there cannot be one. The consequence is that a Velakhar
mother cannot sing her child to sleep and has no word for the thing she is not doing.

**Bed.** *"Go to sleep. I love you."*
`Ma telk ta surk.` **Checked.** `kernsevh`, to love, exists and the dictionary says it is not
said aloud. What is said instead is `Ve' to vesh.` — **checked, attested** — and 4.13 says the
frame is spent perhaps three times in a life: to a child, to a spouse at a deployment, and to
a dying man. A mother who says it at bedtime has spent one of the three.

**Day's tally.** Of roughly fourteen things a mother says in a day, two come out clean, five
come out in the wrong register, and seven cannot be said at all. The domestic day is the part
of Velakhar life the language handles worst, and it is also the part a trillion of them live.

### 1c. A trader, working the smuggler routes into Velakhar space

**Arriving.** *"I came up from Maren. The road was shut — they told me."*
`Ve' su Maren vad ho.` **Checked.** `Nalk ve do thokh vo.` **Checked, and good** — the
evidential does real work here, and the passive `do` is honest because nobody knows who shut
it. This is the one hour of the four days where the language's own machinery earns its keep.

**Opening.** *"What have you got?"*
There is **no verb for *to have*** anywhere in the dictionary. Possession is `da`, a particle
that marks a possessor inside a noun phrase, and it cannot be predicated. The nearest is
`Da to mesh dalth ka?` — *does your salt exist?* **Checked**, and absurd in a doorway.

**The transaction.** *"How much do you want for it?"*
**Impossible, and this is the trader's whole job.** GRAMMAR 3.11 gives one interrogative, `ke`,
plus a noun — who, what, why, how, when, where — and CORPUS Part Four already ranks the
absence: "no interrogative for *how much* or *how many*". There is no noun for an amount, a
price, a cost or a quantity to put behind `ke`. The best available question is
`To ke gond vokh ka?` — *which thing do you want?* **Checked**, and a different question.

**The haggle.** *"Too dear. I'll give you eight."*
**Impossible on four counts.** No *dear*, no *cheap*, no *worth*; no *too*, because there is no
intensifier and no degree (3.6); no money word of any kind; and a bare numeral is licensed
nowhere — `Ve' doth sho thend.` is **rejected**: `S3 NOUN PARTICLE: 'doth' is not in front of
a noun`. You must count something, and there is no unit to count. `Ve' vha to doth mesh sho
thend.` — *I will give you eight salt* — **checked**, and that is as close as the language
gets to an offer.

**The ledger.** *"He still owes me for the last load."*
**Impossible.** No *owe*, no *debt*, no *still*, no *load*. The commercial lexicon is five
words: `nolk` to trade, `sald` to sell, `saldkar` a seller, `thend` to give, `gath` to take.
And `sald` is not neutral — the dictionary glosses it "to sell; to hand over; to give up a
thing that was not yours to give", and builds `shurnsald`, the Empire-sale, and `saldkar`,
"one who would hand his own across… said to a man's face once". **A Velakhar trader saying *I
sell* is using the word his people use for the Abandonment.** That is a superb piece of design
and it means there is no clean verb for the ordinary act.

**Settling.** *"I'll take it."* / *"I don't sell this."*
`Ve' sho gath.` / `Ha gond ve' nu sald.` **Both checked.** These work.

**Day's tally.** Three clean, two clumsy, three impossible — and the three impossible ones are
the three that constitute the trade.

### 1d. A Korven apprentice, seven to twelve years bonded to a master, not a soldier

**Morning.** *"Who made this? Which workshop?"*
`Ha darn ke kar ve dalk ka?` **Checked.** 4.8 names the attribution as *the* characteristic
Korven utterance, and the language does it well. `Selk la ke tark dalth ka?` — *at which
ground is the maker's mark?* **Checked.**

**At the bench.** *"Hand me the tool."*
`Vha ve' darn ta thend.` **Checked syntactically**, and there is no recipient particle. The
seven relational particles (3.7) are at/in, toward, from, by-means-of, alongside, on-behalf-of,
and of-the-possessor. None of them is a dative. `thend` means to hand across and the language
has no way to mark who it is handed to except `vha`, a particle of motion, or `ge`, a particle
of benefit glossed of persons. A craft pillar of a thousand workshops cannot say *give it to
him* without borrowing a direction particle.

**The correction.** *"Not like that. Like this. Again — slower."*
**Impossible, entirely.** There is no word for *like*, *as*, *thus*, *this way*; no manner
adverb of any kind; no *again*; no *slower*, because there is no comparative. CORPUS Part Four
already ranks this at #5 and notes "a sergeant repeating an order has no word for the
repetition". 3.6's own mechanism — intensity is the clause said again — gives `Ta dalk. Ta
dalk.` **Checked**, and it says *make it, make it*, not *try again*. This is the single
most-said sentence in any apprenticeship anywhere and the language has no shape for it.

**The fault.** *"This one's cracked. Can it be mended?"*
`Ha kald ve do dralk ho.` — *this weapon was broken, seen* — **checked**. But there is no
*crack*, *flaw*, *fault* or *wear*; `dralk` is to smash or wreck. And there is **no verb for
repair, mend, refit or restore**, in the pillar whose business includes refurbishing every
Marlock of every soldier who dies. `dalk`, to make, is the only verb available, so the Korven
re-make what they in fact repair. *Can it* is ruled out on purpose: 3.4 says there is no word
for *can* and "ability and permission are not things this language discusses", and CORPUS Part
Four ranks capacity as its #1 shortfall.

**Measuring.** *"Measure it. Is it straight?"*
**Impossible.** No *measure*, no *straight*, no *level*, no *fit*, no *join*, no *test*, no
unit of length, mass or volume. The craft lexicon is seventeen words — `dalk`, `dralk`, `darn`,
`selk`, `skath`, `geld`, `ralk`, `tulk`, `vorkh`, `torkh`, `velth`, `thokh`, `kurd`, `nurd`,
`harn`, `thurd`, `relk` — and none of them is a verb of precision.

**Not following.** *"I don't understand."*
No verb for understanding. `Ve' nu gelk.` — *I do not know* — **checked**, and it is a
confession of ignorance rather than a request to be shown again. An apprentice who says it has
said something about himself he did not mean to say.

**Day's tally.** Three clean, two clumsy, four impossible. The Korven are the order's largest
civilian institution and the language is thinnest exactly where their hands are.

---

## 2. The domains with nothing in them

Counts are of content words; overlaps between domains are noted. *Verbs* is the number that can
head a clause, which is what decides whether a sentence can be built at all.

| Domain | Words | Verbs | What is there | What cannot be said |
|---|---|---|---|---|
| **Animals** | **0** | **0** | nothing | animal, beast, bird, fish, dog, herd, flock, egg, wool, hide, milk, meat, to feed, to graze, to slaughter, to ride, to tame. The only quadrupeds in the bible are Vesh-walkers, which are machines with a Standard name. |
| **Music** | **1** | **0** | `vol` voice/song — the enemy's weapon; `nharvol` the heresy charge | to sing, a song as a thing anyone may make, tune, instrument, drum, dance, rhythm, to hum, to whistle. *By design (1.9, H4, 4.13) — but the civilian consequence has never been counted.* |
| **Clothing** | **2** | **0** | `thelk` cloth, `relk` cord | to wear, to dress, to put on, to take off, to sew, to wash, to mend; coat, shirt, boot, belt, hem, thread, needle. Every Velakhar garment named in the bible is named in Standard. |
| **Sleep and dreams** | **2** | **1** | `surk` sleep, `dolth` weariness | to wake, to dream, a dream, bed, to lie down, to rest, blanket. `nold` is to sit, and there is no verb for lying down. |
| **Sex and courtship** | **4** | **2** | `mald` spouse, `drenmald` widow/er, `kernsevh` to love (not said aloud), `vhend` birth | desire, beauty, to court, to marry as an act, a wedding, to kiss, to touch, to hold, pregnant, to conceive, a lover. The Vaeltharn performs marriage rites and the language has no verb for marrying. |
| **Buying, selling, owing** | **5** | **4** | `nolk`, `sald`, `saldkar`, `thend`, `gath` | to buy, price, cost, money, coin, to pay, wage, debt, to owe, to lend, cheap, dear, worth, market, a measure, a weight. And no interrogative for how much. |
| **Weather** | **6** | **0** | `sulth` wind, `thand` cold, `vorn` mist, `relth` light, `sord` sky, `kaln` star | rain, snow, cloud, storm, thunder, frost, sun, moon, heat, warm, wet, dry, summer, winter. **Zero verbs**: nothing in the language can be said to fall, blow, shine or break. `Larth na nurkh` — *water is falling* — is a circumlocution nothing licenses. |
| **Food and cooking** | **7** | **2** | `thulk` eat/meal, `sulk` drink, `nulth` hunger, `mesh` salt, `larth` water, `lorn` stove-fire, `galth` tilled field | grain, bread, seed, crop, harvest, to sow, to reap, to grow, ripe; meat, milk, fat, oil; to cook, boil, bake, roast; pot, bowl, cup, spoon; taste, sweet, bitter, sour, hot. |
| **Illness and healing** | **6** + 15 body parts | **1** | `soth` heal/tend, `sothkar` medic, `rakh` wound, `nard` pain, `sarth` scar, `dolth` weariness | **There is no word for illness.** No sick, ill, fever, disease, medicine, cure, to cough, to vomit, to swell, to recover, to rest. A people with medics, ship's surgeries and joint-crewed medical vessels has one healing verb and no noun for what it heals. Body parts present: head, eye, ear, mouth, tooth, throat, heart, hand, foot, skin, bone, body, face, breath, scar. Absent: arm, leg, back, belly, chest, shoulder, knee, finger, neck, nose, hair. |
| **Children and play** | **13** | **4** | `telk`, `daln`, `dalnkhar`, `galk`, `melk`, `thevh`, `mern`, `gorn`, `tolk`, `vhend`, `gelkgath`, `gelkthend`, `gald` | **Play is a zero domain**: no play, game, toy, doll. No baby or infant distinct from `telk`, no boy, no girl, no to grow up, no to carry a child, to hold, to hug, to comfort, to scold, to praise. The kinship nouns are complete; everything a person *does* with a child is missing. |
| **Directions and travel** | **11** + 7 particles | **5** | `drok`, `vad`, `drolk`, `vurd`, `lond`, `nalk`, `halk`, `merk`, `kend`, `larkh`, `drok-helth` | here, there-as-place, back, again, to return, to arrive, to leave, to bring, up, down, in, out, across, behind, in front, near, far, between, a distance, a journey. 3.8 rules out *here* explicitly; the rest are simply absent. |
| **Building and repairing** | **17** | **11** | `dalk`, `dralk`, `darn`, `selk`, `skath`, `geld`, `ralk`, `tulk`, `vorkh`, `torkh`, `velth`, `thokh`, `kurd`, `nurd`, `harn`, `thurd`, `relk` | to repair, to mend, to fit, to join, to measure; wood, timber, plank, nail, hammer, rope, brick, roof, floor, window; straight, level, heavy, light, sharp. |
| **Counting money** | 10 numerals + `rond` | **1** | one to ten, and `rond`, to count — itself a loanword | any money word at all; half, portion, share, amount, quantity; **and every numeral from eleven to a hundred.** GRAMMAR 3.9 gives the forms `dekh-en`, `dav-dekh`, `lan-dekh`, `dekh-dekh`; not one of them is a dictionary entry, so the validator **rejects all three** I tested with `L1 UNKNOWN`. By the bible's own rule — a word is canon when it is in the dictionary — Valkry can currently count to ten. The language also stops dead at a hundred by design (3.9), in a civilisation of a trillion people whose administrators allocate across fifty sectors. |

**The pattern.** The domains the order touches are full and the domains a person lives in are
empty, and the emptiness is not even: it falls on **verbs**. The language has 69 verbs. Not one
of them is a verb you use on a child, a pot, a garment, a debt, an animal or a broken hinge.

---

## 3. The sentence problem — twenty ordinary sentences, worked

The author's complaint is that the language produces words and not sentences. These twenty are
things people say. Each is attempted honestly: if the grammar offers a route, it is taken, and
the line is run through the checker.

**1. "Wait here. I'll be back before dark."**
> `La ha tark ta hend. Ve' sho vad.` — *at this ground, wait. I will come.* **Checked.**

Three pieces lost. *Here* cannot be said (3.8) and must become *this ground*. There is **no
verb for returning or coming back** — `vad` is to come, and the attested `Sho vad.` carries
*again* idiomatically only in the parting formula. And *before dark* has no shape: `venth` is a
noun meaning the earlier time, not an adposition, and there is no anteriority marker anywhere.
The nearest is `Nothvad vad tho, ve' sho vad.` — *when dusk comes, I will come* — which says
*at* dusk, not *before* it, and is a promise the farmer did not make. **Impossible as said.**

**2. "Come here."**
> `Vha ha tark ta vad.` — *come to this ground.* **Checked.** **Clumsy.** Two words become
> four, and the speaker must name the ground he is standing on every time he calls anyone.

**3. "The food's ready — sit down and eat."**
> `Thulk dalth. Ta nold. Ta thulk.` — *there is a meal. sit. eat.* **Checked.** **Clumsy.**
> There is no word for *ready*, and no state-noun near it. The invitation becomes a report of
> existence.

**4. "Are you hungry?"**
> `To te nulth ka?` — *are you hunger?* **Checked.** **Sayable, clean.** `nulth` is a
> state-noun predicated through `te` on the attested model of `Noth te vurn.` This is the
> mechanism working exactly as 3.6 describes it.

**5. "It's raining. Bring the cloth in."**
> `Larth na nurkh. Thelk vha ha helk ta dorn.` **Checked, and dishonest.** **Impossible.**
> There is no word for rain and no weather verb of any kind, so *it's raining* becomes *water
> is falling* — a circumlocution the dictionary does not license. There is no verb *to bring*;
> `dorn` is High and glossed "to carry; to bear — a body, a pack, a name", so the cloth is
> carried the way the dead are carried. And there is no *in*: you must name the house.

**6. "Don't touch that, it's hot."**
> Best available: `Kho gond ta nu gath. Lorn dalth.` — *do not take that thing. there is fire.*
> **Checked, and it is not the sentence.** **Impossible.** **There is no verb for touching**
> anywhere in the language, and **no word for hot or warm** — `thand`, cold, exists and has no
> opposite. The antonym gaps are systematic: cold without hot, dark without bright, white and
> red and no third colour.

**7. "He's been ill three days."**
> `Sa tesh dorth na te nard.` — *he is pain three days.* **Checked.** **Clumsy, and a meaning
> change.** There is no word for illness. A man can be ill without pain and the language cannot
> say it. Duration itself works: a bare time-noun phrase in the time slot carries it, on the
> attested model `Du' tesh dekhnoth ve vorth ho.`

**8. "Does it hurt?"**
> `To te nard ka?` **Checked.** **Sayable, clean.** The second of two.

**9. "She's asleep — don't wake her."**
> `Sa na surk. Sa ta nu he kanth.` — *she is sleeping. do not have her rise.* **Checked.**
> **Clumsy, with a register collision.** The causative carries it elegantly; the verb it
> carries is the High word a sergeant uses over a broken recruit. There is no domestic verb for
> waking anyone.

**10. "Put something on, it's cold out."**
> `Ha dorth te thand.` **Checked** for the second half only. **Impossible.** Clothing has two
> nouns and no verbs; *out* does not exist — `kho` is a demonstrative meaning *beyond the
> line*, not a locative. The best remaining is `Thelk ta gath.`, *take cloth*.

**11. "The roof's broken. I'll mend it tomorrow."**
> `Helk ve do dralk ho.` — *the house was broken, seen.* **Checked.** **Clumsy, and then
> rejected.** There is no *roof*, no *floor*, no *window*; only `helk` the house, `gurth` the
> wall, `kend` the door. There is no verb for mending, so *I will mend it* becomes `Ve' sho
> dalk.`, *I will make it.* And *tomorrow* cannot be put in the clause: `Ve' sho dorth sho
> dalk.` is **rejected** — `S3 VERB PARTICLE: 'sho' is not in front of a verb or another verb
> particle`. See §5, hole 5: this is a live conflict between GRAMMAR 3.7 and the validator.

**12. "Go and feed the animals."**
> **Impossible.** The grammar supplies the verb beautifully — `he thulk`, *have them eat* — and
> the lexicon supplies no object. There is no word for an animal.

**13. "How much do you want for it?"**
> Best available: `To ke gond vokh ka?` — *which thing do you want?* **Checked, and a different
> question.** **Impossible.** No quantity interrogative, no price, no money. CORPUS Part Four
> already knows this hole; nobody has yet counted that it is the sentence a trader says fifty
> times a day.

**14. "That's too dear. I'll give you eight."**
> **Impossible on four counts** — no *dear*, no *too*, no money, and a bare numeral is licensed
> nowhere (`Ve' doth sho thend.` **rejected**). `Ve' vha to doth mesh sho thend.` **Checked**,
> and it commits the speaker to salt.

**15. "He still owes me for the last load."**
> **Impossible.** Four content gaps: *owe*, *still*, *load*, *last*. Nothing to salvage.

**16. "Where have you been?"**
> `To su ke tark ve vad ka?` — *which ground did you come from?* **Checked.** **Clumsy, and a
> meaning change.** There is no locative copula. `te` predicates a category; `dalth` asserts
> existence. `To la ke tark ve vesh ka?` **checks** but means *where did you stand watch?* — a
> sergeant's question, not a mother's. The mother cannot ask the question she means.

**17. "Say it again, slower."**
> `Ta tekh. Ta tekh.` **Checked.** **One third sayable.** 3.6's own mechanism is repetition, so
> the language says *say it, say it*, which among these people is already an event. *Slower*
> has no shape at all — no manner adverb exists.

**18. "Not that one — the bigger one."**
> `Ve' kho gond nu vokh. Ve' ha gond vokh.` — *I don't want that thing. I want this thing.*
> **Checked.** **Impossible as said.** The contrast survives in two clauses; *bigger* does not
> exist, because there are no adjectives and no comparative. Any civilian exchange that turns
> on which of two similar things is meant has to fall back on a compound the order has already
> issued, and the order has issued none about size.

**19. "I missed you."**
> **Impossible.** No verb for missing. `halth` is to forget, `hekh` is to lose, `kernsevh` is
> to love and is not said aloud. The only near-equivalent is `Ve' to vesh.` — **checked,
> attested** — which 4.13 rations to three utterances in a life. The language has no
> low-stakes affectionate register at all, so every warm sentence a civilian wants is either
> unsayable or enormous.

**20. "Sing to her, she won't sleep."**
> **Impossible, and rightly.** `vol` is the enemy's weapon and an accusation. And *won't* in
> the sense of refusal has no clean shape: `nu` negates the act, not the will, and `nek`, to
> refuse, has no attested complement structure — `Sa sho surk lo nek.` **checks** but nothing
> in the grammar or corpus supports `nek` taking a `lo` clause.

**Score: 2 sayable, 6 clumsy, 12 impossible.**

---

## 4. What a soldier's language borrows when it has to live

GRAMMAR 4.10 makes the claim directly, and it is the right claim:

> **Common holds** the body, the household, the ground, food, drink, sleep, tools, cloth,
> stone, metal, water, the day, the season, the watch-shift, the wall, the shield, and every
> feeling a person has.

So the design says the absorbed peoples supplied the whole domestic half of life. The
measurement says they supplied **one token per item on that list**:

| what Common is said to hold | what Common actually holds |
|---|---|
| food | `thulk` — and `mesh`, salt |
| drink | `sulk` |
| sleep | `surk` |
| cloth | `thelk` |
| tools | `darn` |
| the household | `ganhar`, `helk` |
| the ground | `tark` |
| stone, metal, water | `kurd`, `nurd`, `larth` |
| the day, the season | `dorth`, `kelth` |
| the wall, the shield | `gurth`, `gelth` |
| every feeling a person has | `rulth`, `gurkh`, `molth`, `thurk`, `gald`, `kernsevh`, `nard` |

Thirteen centuries of absorbing whole civilisations, and the trace is a word each. Whole
peoples came in with names for rain, for the animals they kept, for the cloth they wove, for
what they cooked and what they owed each other, and the language kept the label of the stratum
and not its contents.

**The borrowings that are visible are eight, and they are the wrong eight.** The dictionary's
sharpest device is the initial rolled `r`, which marks a word as substrate audibly, in the
first syllable, every time it is said. Eight words carry it:

`rakh` a wound · `ralk` to lift · `relk` a cord · `relth` light · `rolk` to send ·
`rond` to count · `rulk` smoke · `rulth` anger

That is the entire audible loan layer. Three are domestic (cord, light, smoke), two are
physical (wound, to lift), two are procedural (to send, to count), one is emotional (anger).
**There is no borrowed food word, no borrowed animal word, no borrowed clothing word, no
borrowed plant word, no borrowed weather word** — which is to say, the eight audible loans
avoid precisely the domains where absorbed farmers and weavers would have been the source.

**Two further traces that ought to be there and are not.**

*The absorbed have no names.* GRAMMAR 4.11 describes four name-strata by the shape of what they
left and states plainly: "The absorbed peoples themselves have no names yet." The valkry entry
lists this as the author's. There is therefore no substrate to borrow *from* — the dictionary
cannot mark a word as coming from the Osari or the Nomai because those peoples are not yet
peoples. This is the structural reason the loan layer is eight words deep rather than eighty,
and it is upstream of everything in §2.

*The words for the absorbed are in the absorber's register.* `gathkhar`, the absorbed;
`gathvhen`, an absorbed world; `kelkvhen`, a world under the banner; `nukhar`, not-kin — all
four are marked **High**, which is to say Valkar-descended. `vadkar`, a levy, is Common but is
built from two High roots, `vad` + `kar`. The absorbed peoples do not have a word of their own
for being absorbed. That is a real and good observation about the culture; it is also a
measurement of how little came in the other direction.

---

## 5. The holes, ranked by how badly they block ordinary speech

Counts are of the twenty sentences in §3. A sentence is counted under every hole that breaks
it, so the column sums above twenty.

| # | Hole | Breaks | Which |
|---|---|---|---|
| 1 | **Verbs of ordinary handling and tending.** 69 verbs in the language and not one for *touch, bring, put, wear, wake, feed, mend, wash, cook, carry-to, hit, return, buy, owe, miss, play*. This is the single largest block and it is not a vocabulary shortfall in one domain — it is the absence of a whole verb class. | **8** | 1, 5, 6, 9, 10, 11, 12, 20 |
| 2 | **No place deixis.** No *here* (ruled out by 3.8), no *there* as a place, no *in*, *out*, *back*, *up*, *down*, *near*, *far*. Every location has to be named as a piece of ground, which is a wall's habit imposed on a kitchen. | **6** | 1, 2, 5, 10, 16, 17 |
| 3 | **Thirteen domains empty or near-empty.** Animals 0 words. Clothing 2, no verbs. Weather 6, no verbs. Illness has no word for illness. Music 1, and it is an accusation. Play 0. Dreams 0. Money 0. | **6** | 5, 6, 7, 10, 12, 20 |
| 4 | **No description on the spot.** No adjectives, no degree, no comparative, no intensifier — so no *ready*, *hot*, *big*, *bigger*, *too*, *dear*, *slower*. 3.6 rules this deliberately and CORPUS Part Four already ranks Degree at #2; what has not been counted is that it breaks a quarter of ordinary domestic speech, not just reportage. | **5** | 3, 6, 14, 17, 18 |
| 5 | **Time and number machinery.** Three separate faults. (a) *Yesterday* and *tomorrow* exist as `ve dorth` and `sho dorth` in GRAMMAR 3.7 and **the validator rejects every attempt to put them in a clause** — five configurations tested, all `S3 VERB PARTICLE`. The two words appear nowhere in the fourteen worked texts. GRAMMAR 3.7 and the checker contradict each other and the checker is currently winning. (b) **Numerals 11–100 are in GRAMMAR 3.9 and not in DICTIONARY.md**, so by the bible's own canon rule the language counts to ten. (c) A bare numeral is licensed nowhere, so no count-off, no offer, no price. | **3** | 1, 11, 14 |
| 6 | **Commerce.** Five words, none of them *buy*, and `sald` carries the moral weight of the Abandonment. No money, no price, no debt, no quantity interrogative. Small count against the twenty; a total block on one of the four lives. | **3** | 13, 14, 15 |
| 7 | **No locative predicate and no verb *to have*.** `te` predicates a category, `dalth` asserts existence, `da` marks a possessor inside a phrase and cannot be predicated. *Where is it* and *do you have it* both have to be bent into something else. | **2** | 13, 16 |
| 8 | **No manner and no repetition.** No *quickly*, *quietly*, *carefully*, *like this*, *again*. Already ranked #5 in CORPUS Part Four. Against the twenty it is one sentence; against an apprenticeship it is the only sentence that matters. | **1** | 17 |
| 9 | **No low-stakes warmth and no praise.** 4.13 rules it, and it works superbly in a squad. Against the domestic day it means a parent cannot say *good girl*, *it's all right*, *I missed you*, or anything affectionate that is not one of three utterances rationed across a lifetime. | **1** | 19 |

---

## A note on what is *not* a hole

Three of the things measured above are the language working as designed, and the file would be
dishonest without saying so.

**The missing word for singing is the premise.** 1.9 and H4 build the whole sound system around
a tongue that cannot be sung, and `vol` being an accusation is the best single piece of
vocabulary in the dictionary. The finding is not that it should change — it is that nobody has
yet written down what it costs a mother at a cot.

**The missing praise and the missing *sorry* are 4.13 working.** `Vesh.` as the highest praise
a sergeant gives, and `Ve' nuvesh.` as the apology, are both excellent. The finding is that
civilians have been handed the soldier's whole emotional register with nothing underneath it.

**The missing *can* and the missing degree are deliberate rulings** (3.4, 3.6), already carried
in CORPUS Part Four's own verdict. They are counted here not to re-litigate them but because
their reach has only ever been measured against fourteen military texts.

The holes that are *not* in this category — the ones that are simply absent rather than ruled
out — are the verb class in rank 1, the place deixis in rank 2, the twelve empty domains in
rank 3, the numeral gap in rank 5, and the commerce gap in rank 6. Those five are where the
emptiness the author is hearing actually lives.

---

## Reproducing the measurements

The validator was extracted verbatim from CORPUS.md Part Two and run against the live
DICTIONARY.md. Every line in this file marked *checked* returned no findings; every line marked
*rejected* is quoted with the checker's own message. The concept probe searched all 337 glosses
for 256 everyday English concepts with word boundaries; the corpus-coverage figure compared the
116 distinct tokens in CORPUS.md's 130 passing lines against the 216 lowercase content words in
the dictionary.
