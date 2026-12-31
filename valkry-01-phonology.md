# Valkry — Layer 1: Phonology and Morphology

The sound system and the word-building engine of the Velakhar tongue.

This file settles the sounds of Valkry and the machinery that makes words out of them. It
settles nothing about meaning, syntax, register or script beyond what the sounds force.
Where a question belongs to another layer it is listed in §8 and left alone.

**What is locked.** Every attested word, phrase and rank keeps its spelling exactly as the
bible has it. Nothing here renames anything. The irregularities the author has ruled on —
Marthuun below Sevthuun, `-thuun` at three heights, `Lan-kary` and `Valkry` on vowels,
Halvethun's single u, Sevthuunvurn unreduced, Nothkar beside Nothkhar — are kept, and §7
gives each of them a history instead of an excuse.

**The test corpus.** 104 attested forms: the 68 free headwords, the
nine Marthar tiers, the nine Kharvurn tiers, the Vaeltharn and Korven title words, the seven
ship classes, the institution and place names, and the ten compounds coined in the last pass
(gankar, drenkhar, gandrath, nugan, drenvad, drenvhen, nharvhen, dekhnoth, sevh, Drathskar).
Every rule below was run against all 104. Where a rule and a word disagreed, the word won and
the rule was rewritten. §2.7 shows the finished parse of all 104.

**How to read the markers.** Plain statements are either in the bible or follow from it by
arithmetic on the corpus. Where a claim is Layer 1's reasoning and not canon, the paragraph
says so in its own words. §9 lists the eleven places where Layer 1 has made a ruling the
author can overturn without the rest of the system falling over.

---

## 1. The phoneme inventory

### 1.1 Consonants

| IPA | Written | Description | Where it occurs | Witnesses |
|---|---|---|---|---|
| /k/ | `k` | voiceless velar stop, unaspirated | onset, coda | kar, Sevkar, drok |
| /t/ | `t` | voiceless dental stop, unaspirated | onset only | to, tor, tesh, Torvurn |
| /d/ | `d` | voiced dental stop | onset, coda | du, dekh, vad, Therrad |
| /g/ | `g` | voiced velar stop | onset only | gan, gankar, gandrath, nugan |
| /x/ | `kh` | voiceless velar fricative, the rasp of *loch* | onset, coda | khar, Dukhar, sekh, dekh |
| /θ/ | `th` | voiceless dental fricative, flat-tongued | onset, coda | thar, Marthar, noth, drath |
| /s/ | `s` | voiceless alveolar fricative | onset only | sa, sekh, skar, Soren-en |
| /ʃ/ | `sh` | voiceless post-alveolar fricative | coda; onset in one particle | vesh, tesh, kesh; `sho` |
| /v/ | `v` | voiced labiodental fricative | onset, coda | vael, vurn, dav, Sevvurn |
| /f/ | `vh` | voiceless labiodental fricative | onset, coda | vhen, Sevhar, Drevhar, sevh |
| /h/ | `h` | voiceless glottal fricative | onset only | huln, Halven, Halvethun |
| /n/ | `n` | alveolar nasal | onset, coda | noth, nu, dren, veln |
| /n̥/ | `nh` | voiceless alveolar nasal | word-initial only | nhar, nharvhen |
| /m/ | `m` | bilabial nasal | onset only | marth, and its compounds |
| /l/ | `l` | alveolar lateral | onset, coda | lan, vol, vael, huln |
| /ɾ/ | `r` | alveolar tap, a single flick | never word-initial alone | kar, tor, Tharen, dr-, kr- |
| /rː/ | `rr` | alveolar trill, two or three contacts | one onset, one coda | Therrad, norr |
| /ʔ/ | `'` | glottal stop | word-final in pronouns; before any initial vowel | ve', du'; en, eth |

Eighteen consonants. The three the bible's letter-list leaves out — /f/, /n̥/, /rː/ — are in
attested words and are settled here. The glottal stop the bible names separately is in the
table because it does phonological work (§4, rule S1) beyond the two pronouns.

**r is a tap, not a trill.** More rests on this than on anything else in the table. A trill is
a held, voiced, sustainable sound; it is the one consonant a singer can lean on. A tap is a
momentary closure — it is, mechanically, a stop. A language built so it cannot sing takes the
tap. Valkry's commonest consonant (87 tokens across the corpus, more than one in five) is
therefore a sound that cannot be held at all, which is most of why the language sounds the way
the bible says it sounds.

The trill `rr` survives in exactly two words, one of them a place-name older than the
hardening and one a numeral drilled into children before they can be corrected. It is the
only sonorant in Valkry that can be extended, and a Velakhar who rolls an ordinary `r` is
heard to be doing something faintly improper with his mouth — the same instinct that clips
`-thuun`. *That last reading is Layer 1's, not canon.*

**/ʃ/ is a coda sound.** It appears as a coda in vesh, tesh, kesh and Veshvurn, and as an
onset in exactly one word, the future particle `sho`. That distribution is not an accident;
§7 derives it.

**The marginal consonants.** /m/ occurs in one root in the whole native corpus — *marth* — and
in nothing else but its compounds. /g/ occurs in one root, *gan*. /h/ occurs in *huln* and in
the Halven family. /f/ occurs in six words and all six belong to the absorbed stratum. /n̥/
occurs in one root. /rː/ in two words. A real language has an inventory with a slope like
this; an invented one usually does not.

*nhar* is the only word in Valkry that begins with no voice at all — a breath pushed through
the nose with the throat open. The language's word for the Choir is the one word in it that
cannot be sung even in part.

### 1.2 The digraph principle

`h` after a consonant letter means *not the plain letter*. It does three different jobs, and
the three are the scars of three different histories, not one tidy rule:

- it opens a stop into friction — `k` → `kh` /x/, `t` → `th` /θ/;
- it takes the voice out of a continuant — `v` → `vh` /f/, `n` → `nh` /n̥/;
- in one case it records a cluster that fused — `s` + `kh` → `sh` /ʃ/ (§7, change H4).

A scribe meeting a sound the Valkar alphabet had no letter for wrote the nearest letter and
added `h`. The convention is old enough that nobody now reads it as two sounds. `kh`, `th`,
`sh`, `vh` and `nh` are each one consonant; a line break may fall before them or after them
but never inside them.

### 1.3 Vowels

| IPA | Written | Description |
|---|---|---|
| /a/ | `a` | open central, unrounded |
| /ɛ/ | `e` | open-mid front, unrounded |
| /ɪ/ | `i` | near-close front, lax |
| /ɔ/ | `o` | open-mid back, rounded |
| /ʊ/ | `u` | near-close back, lax |

Five, as the bible has them: short, flat, and none of them peripheral. There is no /i/, no
/u/, no /e/, no /o/ in the tense cardinal sense. Every Valkry vowel sits in the slack middle
of the mouth, and slack middle vowels are the ones a singer gets least out of. The vowel
system is where the refusal to sing is built in; the consonants only enforce it.

**i is the rarest of the five.** It does not appear in a single inherited content word. In the
whole corpus it occurs twice, both times as the collective ending `-y` (Valkry, Lan-kary),
and otherwise only in substrate names — Halix, Nomai, Ossarai, Osari — which are not bound by
content-word rules at all. §7, change H3, says where the inherited *i went.

### 1.4 `ae` and `uu`

**`ae` is /æ/ — one short vowel, level, no glide.** The bible settles this and the spelling is
the only thing about it that is old. It occurs in five words and all five are the same
morpheme: *vael*, and Vaeleth, Vaelthuun, Vaelkar, Vaeltharn built on it. No other root in
Valkry carries this vowel. The holiest word in the language has a vowel nothing else has, and
it keeps it because the people who say it most often are the people least willing to let it
change.

**`uu` is a length the mouth refuses.** Phonemically it is /uː/; in every ordinary word it is
realised [ʊ], clipped hard against the consonant after it, indistinguishable from plain `u`.
Marthuun is said [maɾˈθʊn]. Korvuun is said [kɔɾˈvʊn]. The spoken language has no long vowels,
exactly as the bible states. What `uu` records is a length the language systematically
declines to produce.

In Vaelthuun, and only there, and only by a priest, the clipping is suspended and the vowel
comes out at its written length, [vælˈθuːn], held and given tone. The heresy is not the word;
it is the suspension. A layman saying Vaelthuun with a clipped vowel has said the name
correctly and committed no offence — he has simply said what everyone else says, which is why
the lay clipping to *Vael* is a second and more cautious step rather than the only one.

This is also why `uu` can go on being written in words nobody holds. The spelling is not a
pronunciation guide. It is a record of where the length would be if the language allowed any.

### 1.5 The glottal stop

Written with a straight apostrophe. It has two jobs.

First, it is the final consonant of the two first-person pronouns, *ve'* and *du'*. They are
not vowel-final words; their final consonant is a stop with no articulation left in it (§7,
change H5). This is why *ve'* (I) and *ve* (past) are different words and not one word in two
positions: *ve'* ends on a closure and *ve* does not.

Second, and this is the part the bible's "common and characteristic" is really describing,
**every vowel-initial word begins with a glottal stop.** *en* is [ʔɛn]. *eth* is [ʔɛθ]. The
`-en` of Marthar-en is [ʔɛn]. Valkry has no true vowel onset and no hiatus anywhere; the
throat closes before every initial vowel and opens onto it. In running speech this is heard
constantly, far more often than the two pronouns would account for.

The carved register drops the written apostrophe (the Fall reads DU VAEL, not DU' VAEL). It
does not drop the stop. Stone does not need the mark; a mouth still makes the closure.

### 1.6 What the inventory adds up to

Eighteen consonants to five vowels, counting the marginals. The consonants carry the
information and the vowels get out of the way. Three quarters of the consonant tokens in the
corpus are /ɾ/, /n/, /v/, /θ/ — a tap, a nasal, and two fricatives made with almost no jaw
movement. Valkry is a language you can speak with your teeth nearly shut, in a helmet, over a
bad channel, while holding your breath on purpose. That is what two and a half millennia of
being hunted by voice does to a mouth.

---

## 2. Phonotactics

### 2.1 The syllable

    (C)(C) V (C)(C)

One vowel, always, exactly one. No attested Valkry word has two vowels in contact anywhere —
the parse in §2.7 was checked for it and found none. `ae` and `uu` are single segments, not
sequences, and that is the whole of why they are spelled with two letters and still obey the
rule.

### 2.2 Onsets

**Law.** A single consonant, or one of a closed set of two-consonant clusters: a stop plus
/ɾ/, or /s/ plus a voiceless stop.

Witnessed clusters: `dr-` (15 words), `kr-` (1 — Valkry), `sk-` (2 — skar, Drathskar). Nothing
else is attested and nothing else should be coined without reason. `tr-` and `gr-` fall inside
the law and are available; `thr-`, `khr-`, `vr-`, `shr-`, `sp-`, `st-` are not witnessed and
`st-` has no /t/-coda language to come from.

**/ɾ/ never begins a word on its own.** Not once in 104 forms. It occurs word-initially only
as the second member of `dr-` or `kr-`. A tap wants a vowel behind it to flick against; with
nothing behind it there is nothing to tap. No Valkry word may be coined beginning with a bare
`r-`.

**/h/, /s/, /t/, /m/, /g/ and /n̥/ are onset-only.** /n̥/ further occurs only word-initially,
in *nhar*.

### 2.3 Codas

**Law.** A single consonant, or a sonorant (/ɾ l n m/) followed by one more consonant.

Witnessed clusters: `-rth` /ɾθ/ (marth, korth), `-rn` /ɾn/ (vurn and the whole `-vurn` ladder),
`-ln` /ln/ (veln, huln), `-nn` /nː/ (Drennvar, Drennvurn). All four are sonorant-first. No
coda cluster in the corpus begins with an obstruent and none should be coined.

**No coda /h/, /s/, /t/, /m/ or /g/.** /h/ is a breath and cannot close a syllable. The
others are historical: §7 derives the missing /s/ coda (change H4) and the missing /m/ coda
(change H2). /t/ and /g/ are absent because the coda neutralises voicing (§4, rule S6) —
where `d` or `v` is written in a coda it is spoken voiceless, and the written letter records
the morpheme rather than the sound.

**A content word must end on a consonant.** The corpus confirms it absolutely. Ten forms end
on a vowel and eight of them are the particles and pronouns `du ve na sho nu ka to sa`, which
the bible exempts. The other two are `Valkry` and `Lan-kary`, which the covenant keeps and §7
explains.

### 2.4 Across a boundary

**Law.** A medial cluster must divide into a legal coda plus a legal onset. There is no
further constraint, and none is needed: all 104 forms parse under this rule alone, including
every three-consonant seam in the corpus.

| seam | parse | word |
|---|---|---|
| /θsk/ | coda θ + onset sk | Drathskar |
| /lkɾ/ | coda l + onset kr | Valkry |
| /ndɾ/ | coda n + onset dr | gandrath |
| /ɾdɾ/ | coda r + onset dr | ordren |
| /lnv/ | coda ln + onset v | Velnvurn |
| /nːv/ | coda nn + onset v | Drennvar, Drennvurn |

Two-consonant seams are freer still, and include obstruent on obstruent: /θk/ (Nothkar), /θx/
(Nothkhar), /vθ/ (Sevthuun), /vk/ (Sevkar), /θv/ (Ethvurn, Nothvurn), /ʃv/ (Veshvurn), /vv/
(Sevvurn). Valkry does not smooth these. The seam is meant to be audible; a speaker who runs
one together is heard as slurring.

### 2.5 Geminates

Valkry writes and says doubled consonants: `nn` /nː/, `vv` /vː/, `rr` /rː/. A geminate is held
— it is the one thing in the language that *is* held. The language refuses to sustain a vowel
and compensates by sustaining consonants instead. Drennar, Sevvurn and Therrad each have one
long consonant in them and no long vowel at all, and that is the characteristic Valkry
trade.

The single exception is /θ/, which cannot be doubled: a held dental fricative has no audible
release and nothing to hold. Where a seam would produce /θθ/ the two fuse into one (§4, rule
S3). Four words in the corpus are the product of that fusion.

### 2.6 What is forbidden, and why it sounds wrong

- **Two vowels in contact.** A vowel running into a vowel is a glide forming, and a glide is
  the smallest unit of song. The throat shuts between them instead.
- **Any vowel held.** Length is tone's doorway. Unsanctioned length in Valkry does not sound
  foreign; it sounds obscene, in roughly the register in which a sung name sounds obscene.
- **A word ending on a vowel.** An open final syllable gives the voice somewhere to go after
  the beat lands. Content words stop.
- **A bare `r-` at the front of a word.** Mechanically impossible for a tap; a speaker
  attempting it produces a trill, and a trill at the head of a word is the sound of a foreign
  mouth.
- **Rising pitch at the end of a clause.** Not a sound rule but a prosodic one, and heard as
  worse than any of the above. See §3.5.

An outsider's accent in Valkry announces itself in four ways, in descending order of how
quickly it is noticed: held vowels, a trilled `r` for a tapped one, a rising question, and a
smoothed seam.

### 2.7 The test — all 104 attested forms, parsed

Phonemic transcription. The clipped surface of `uu` is [ʊ] in every one of these but
Vaelthuun in priestly use (§1.4). Primary stress final, secondary as §3 sets out. Particles
and pronouns are given unstressed, as they are in connected speech.

| form | /phonemic/ | form | /phonemic/ | form | /phonemic/ |
|---|---|---|---|---|---|
| `kar` | /ˈkaɾ/ | `vor` | /ˈvɔɾ/ | `Sevvurn` | /sɛvˈvʊɾn/ |
| `khar` | /ˈxaɾ/ | `kesh` | /ˈkɛʃ/ | `Marthuunvurn` | /ˌmaɾθuːnˈvʊɾn/ |
| `vael` | /ˈvæl/ | `sav` | /ˈsav/ | `Sevthuunvurn` | /ˌsɛvθuːnˈvʊɾn/ |
| `nhar` | /ˈn̥aɾ/ | `norr` | /ˈnɔrː/ | `Kharvurn-en` | /xaɾˌvʊɾn-ˈʔɛn/ |
| `dren` | /ˈdɾɛn/ | `doth` | /ˈdɔθ/ | `Marthar-vurn` | /maɾˌθaɾ-ˈvʊɾn/ |
| `ordren` | /ʔɔɾˈdɾɛn/ | `lan` | /ˈlan/ | `Kharvurn-thuun` | /xaɾˌvʊɾn-ˈθuːn/ |
| `vol` | /ˈvɔl/ | `dekh` | /ˈdɛx/ | `Kharvurn` | /xaɾˈvʊɾn/ |
| `marth` | /ˈmaɾθ/ | `gankar` | /ganˈkaɾ/ | `Drevath` | /dɾɛˈvaθ/ |
| `thar` | /ˈθaɾ/ | `drenkhar` | /dɾɛnˈxaɾ/ | `Drevathar` | /ˌdɾɛvaˈθaɾ/ |
| `huln` | /ˈhʊln/ | `gandrath` | /ganˈdɾaθ/ | `Halvethun` | /ˌhalvɛˈθʊn/ |
| `gan` | /ˈgan/ | `nugan` | /nʊˈgan/ | `Halven` | /halˈvɛn/ |
| `eth` | /ˈʔɛθ/ | `drenvad` | /dɾɛnˈvad/ | `Korven` | /kɔɾˈvɛn/ |
| `tor` | /ˈtɔɾ/ | `drenvhen` | /dɾɛnˈfɛn/ | `Korvuun` | /kɔɾˈvuːn/ |
| `noth` | /ˈnɔθ/ | `nharvhen` | /n̥aɾˈfɛn/ | `Korvuun-en` | /kɔɾˌvuːn-ˈʔɛn/ |
| `vurn` | /ˈvʊɾn/ | `dekhnoth` | /dɛxˈnɔθ/ | `Tharven` | /θaɾˈvɛn/ |
| `vhen` | /ˈfɛn/ | `Marthar` | /maɾˈθaɾ/ | `Drennvar` | /dɾɛnːˈvaɾ/ |
| `sevh` | /ˈsɛf/ | `Nothkhar` | /nɔθˈxaɾ/ | `Drevhar` | /dɾɛˈfaɾ/ |
| `korth` | /ˈkɔɾθ/ | `Dukhar` | /dʊˈxaɾ/ | `Tharen` | /θaˈɾɛn/ |
| `sekh` | /ˈsɛx/ | `Vaeleth` | /væˈlɛθ/ | `Sevhar` | /sɛˈfaɾ/ |
| `drath` | /ˈdɾaθ/ | `Vaelthuun` | /vælˈθuːn/ | `Lan-kar` | /ˌlan-ˈkaɾ/ |
| `vesh` | /ˈvɛʃ/ | `Vaelkar` | /vælˈkaɾ/ | `Lan-kary` | /ˌlan-kaˈɾɪ/ |
| `vad` | /ˈvad/ | `Vaeltharn` | /vælˈθaɾn/ | `Soren-en` | /sɔˌɾɛn-ˈʔɛn/ |
| `drok` | /ˈdɾɔk/ | `Velakhar` | /ˌvɛlaˈxaɾ/ | `Therrad` | /θɛˈrːad/ |
| `skar` | /ˈskaɾ/ | `Valkry` | /valˈkɾɪ/ | `Nothkar` | /nɔθˈkaɾ/ |
| `du` | /dʊ/ | `veln` | /ˈvɛln/ | `Ethvurn` | /ʔɛθˈvʊɾn/ |
| `ve` | /vɛ/ | `Drennar` | /dɾɛˈnːaɾ/ | `Veshvurn` | /vɛʃˈvʊɾn/ |
| `na` | /na/ | `Sevkar` | /sɛvˈkaɾ/ | `Tharvurn` | /θaɾˈvʊɾn/ |
| `sho` | /ʃɔ/ | `Marthuun` | /maɾˈθuːn/ | `Nothvurn` | /nɔθˈvʊɾn/ |
| `nu` | /nʊ/ | `Sevthuun` | /sɛvˈθuːn/ | `Torvurn` | /tɔɾˈvʊɾn/ |
| `ka` | /ka/ | `Marthar-en` | /maɾˌθaɾ-ˈʔɛn/ | `Kharthar` | /xaɾˈθaɾ/ |
| `to` | /tɔ/ | `Marthar-kar` | /maɾˌθaɾ-ˈkaɾ/ | `Drathskar` | /dɾaθˈskaɾ/ |
| `sa` | /sa/ | `Marthar-thuun` | /maɾˌθaɾ-ˈθuːn/ | `thuun` | /ˈθuːn/ |
| `en` | /ˈʔɛn/ | `Velnvurn` | /vɛlnˈvʊɾn/ | `ve'` | /vɛʔ/ |
| `dav` | /ˈdav/ | `Karvurn` | /kaɾˈvʊɾn/ | `du'` | /dʊʔ/ |
| `tesh` | /ˈtɛʃ/ | `Drennvurn` | /dɾɛnːˈvʊɾn/ | | |

Failures: none. Every onset in the corpus is a legal onset, every coda a legal coda, every
nucleus a single vowel, every seam a legal coda plus a legal onset.

---

## 3. Stress and prosody

### 3.1 Word stress

Primary stress falls on the final syllable of the word. Without exception, including the two
words that end on vowels: Valkry is /valˈkɾɪ/, Lan-kary is /ˌlan-kaˈɾɪ/.

Words of three syllables or more take a secondary stress on the first: Velakhar /ˌvɛlaˈxaɾ/,
Halvethun /ˌhalvɛˈθʊn/, Drevathar /ˌdɾɛvaˈθaɾ/. The middle syllable of a three-syllable word
is the weakest thing in the language.

### 3.2 Fused compounds and hyphenated compounds

These are two different prosodic objects and the hyphen is what tells them apart.

A **fused compound** is one prosodic word with one primary stress and no internal boundary.
Drennar, Velakhar, Sevkar, Marthuunvurn, gankar, dekhnoth, Nothkhar.

A **hyphenated compound** is two prosodic words held together. Each element keeps a stress on
its own final syllable — secondary on the earlier elements, primary on the last. Marthar-thuun
is /maɾˌθaɾ-ˈθuːn/: two beats, with a real break between them.

**The hyphen is a prosodic boundary, and because it is a prosodic boundary it blocks every
sandhi rule in §4.** This is the single most useful structural fact in Layer 1 and the corpus
proves it four times:

- *Lan-kar* keeps its /nk/. The same /nk/ inside a fused word was eaten long ago and gave
  Drennar its double n.
- *Soren-en*, *Marthar-en*, *Kharvurn-en* and *Korvuun-en* keep the glottal stop before the
  `-en`. The fused forms of the same suffix resyllabified and lost it: Tharen /θaˈɾɛn/,
  Korven /kɔɾˈvɛn/.
- *Marthar-vurn* keeps a full *Marthar* where a fused form would have worn it.
- *Lan-kary* keeps *Lan-kar* whole under the collective ending, where the fused *Valkry*
  syncopated the same shape (Valkar + y → Valkry).

So the hyphen in a Valkry word is never decorative and never a typesetting choice. It says:
these two pieces are still two pieces, do not let them touch. Nothing may be hyphenated
casually and nothing already hyphenated may be run together.

### 3.3 Particles

The six grammatical particles — `du ve na sho nu ka` — and the four pronouns are proclitic:
unstressed, tucked hard against the word that follows, and extremely short.

They do not reduce in quality. `du`, `nu`, `ve` and `na` stay /dʊ nʊ vɛ na/ and never fall
together into a central vowel, because this language keeps its entire grammar in those four
syllables and cannot afford to lose one. What an unstressed particle loses is duration and
any trace of pitch movement. It is said level, flat and fast, and then the stressed word
lands on top of it.

*du kar* is [dʊˈkaɾ] — one weak beat, one hard one. *nu korth* is [nʊˈkɔɾθ]. The pronouns
*ve'* and *du'* are the same, with the glottal stop closing the weak beat so it cannot run
into the word after it: *du' vesh* is [dʊʔ ˈvɛʃ], and the stop is doing real work there.

### 3.4 `ka`, and why a question sounds unfinished

`ka` is the only enclitic in Valkry. It is the one particle that follows its word instead of
preceding it, it is unstressed like the others, and it comes at the very end of the sentence —
after the verb, which is where the stress is.

So a question is the one kind of Valkry sentence that does not end on its strongest beat. *To
na drath ka?* is [tɔ na ˈdɾaθ ka]: the sentence lands on *drath* and then there is one light
syllable hanging off the end with nothing after it.

Which means that in Valkry a question is audibly a sentence left open, and it is marked that
way by a word rather than by pitch. *Vesh ka?* hangs. *Vesh.* lands. The greeting and its
answer are the same root, and the difference between asking and answering is whether the
sentence is allowed to finish. *Layer 1's reading of an attested pair, not canon — but the
prosody forces it once `ka` is enclitic, and `ka` must be enclitic because it is sentence-final
and the language does not put stress on a particle.*

### 3.5 The rhythm of a sentence

Verb-final order plus final word stress means every clause ends on a hard beat on a closed
syllable. That is the bible's signature and it holds all the way down: the last thing you hear
in a Valkry sentence is a stressed vowel stopped by a consonant.

Between those beats the rhythm is short and even. Valkry has no long vowels to lengthen a
syllable and no unstressed-vowel reduction to shorten one, so every syllable in a phrase takes
close to the same time, with the final one longer and louder. It is a drummed rhythm, not a
sung one — closer to a march count than to a sentence in Standard.

**Valkry has no intonational grammar.** Nothing is marked by pitch. Questions are marked by
`ka`, negation by `nu`, tense by `ve`/`na`/`sho`, and all of them are words. A rising contour
at the end of a clause is not ungrammatical; it is the thing the Choir does, performed with
your own throat, and a Velakhar will stop mid-sentence at hearing it. Pitch in Valkry carries
nothing, on purpose, and a language that carries nothing in its pitch has nothing an enemy can
take hold of there.

The creed-triad shows the whole prosody in nine syllables:

    Du' gan, du' vesh, du' korth.
    [dʊʔ ˈgan | dʊʔ ˈvɛʃ | dʊʔ ˈkɔɾθ]

Three identical units, each a glottal-stopped weak beat and a stressed stop. It is recitable
by a thousand people at once and impossible to sing.

### 3.6 Where the prosody breaks

Once, by sanction. In priestly Vaelthuun the clipping law lifts, the vowel comes out at
length, and the word takes a tone — which means a Valkry word is, for that moment, being
pitched. That is the whole offence, and it is a prosodic offence rather than a lexical one.
The priesthood holds the only licence to put a tone on a Valkry syllable.

---

## 4. Allophony and sandhi

Nine rules. Each is given with its witnesses and the words that would break it if it were
written any wider. Rules S1–S6 are live in the modern language; S7–S9 are closed and their
outputs survive as irregulars (§7).

**S1 — Glottal onset.** Every vowel-initial word or hyphenated element takes a preceding
glottal stop. `en` [ʔɛn], `eth` [ʔɛθ], `ordren` [ʔɔɾˈdɾɛn], `Marthar-en` [maɾˌθaɾ ˈʔɛn].
This is why Valkry has no hiatus and why the apostrophe is "common and characteristic" far
beyond the two pronouns that write it.

**S2 — The hyphen blocks everything.** No rule in this section applies across a hyphen. See
§3.2 for the four witnesses.

**S3 — θ-fusion.** /θ/ + /θ/ at a fused seam gives one /θ/. Four witnesses, and all four are
words the bible already has:

| input | output | note |
|---|---|---|
| marth + thar | **Marthar** | the bible's own model compound |
| marth + thuun | **Marthuun** | |
| Drevath + thar | **Drevathar** | glossed in the bible as the collective of Drevath |
| Halven-eth + thuun | **Halvethun** | |

The rule applies to /θ/ alone. /n/, /v/ and /ɾ/ double freely and are held (§2.5): Drennvar,
Sevvurn, Therrad.

**S4 — The `sev-` alternation.** The morpheme *sevh* /sɛf/ has three surface shapes and the
spelling keeps only two of them. Before a vowel and word-finally it is [f]. Before a voiced
consonant it voices to [v]. Before a voiceless consonant it stays [f] and the spelling writes
`v` anyway, because the devoicing is predictable there and the scribe spells the morpheme
rather than the sound.

| form | said | why |
|---|---|---|
| `sevh` | [ˈsɛf] | word-final |
| `Sevhar` | [sɛˈfaɾ] | before a vowel — the /h/ of `-har` is absorbed and the result is [f] |
| `Drevhar` | [dɾɛˈfaɾ] | the same seam on the other bound stem |
| `Sevkar` | [sɛfˈkaɾ] | before voiceless /k/ |
| `Sevthuun` | [sɛfˈθʊn] | before voiceless /θ/ |
| `Sevvurn` | [sɛvˈvʊɾn] | before voiced /v/ — held, [vː] |
| `Sev` (address) | [ˈsɛf] | word-final, so the clipping is said exactly like `sevh` |

That last line is worth having. *Sev*, what a squad calls its sergeant, and *sevh*, the word
cut into the right-hand statue at the Fall, are the same sound. A Velakhar soldier answering
his sergeant and a pilgrim reading DU SEVH off the stone make the same syllable. *Layer 1's
finding; the author may want them kept apart, in which case see §9.*

**S5 — /x/ hardens after an obstruent.** /x/ → [k] when an obstruent precedes it directly.

| word | said | why |
|---|---|---|
| `Nothkhar` | [nɔθˈkaɾ] | /θ/ + /x/ → [θk] |
| `Nothkar` | [nɔθˈkaɾ] | the same, already written as it is said |
| `drenkhar` | [dɾɛnˈxaɾ] | /n/ is a sonorant, no hardening |
| `Dukhar` | [dʊˈxaɾ] | between vowels, no hardening |
| `Velakhar` | [ˌvɛlaˈxaɾ] | between vowels, no hardening |

So the pair the covenant keeps, *Nothkhar* beside *Nothkar*, is a difference in writing and
not in speech. The sailors' name and the corvette class are homophones. The sailors keep the
`kh` because they hear *khar* in their name and will not give it up; the ship class, named
later by shipwrights with no such attachment, was written the way it is said. Nothing is lost
and the author's irregularity stands exactly as written. *Layer 1's ruling; §9.*

**S6 — Coda devoicing.** /v d g/ are spoken voiceless in a coda: [f t k]. *vad* is [vat].
*drenvad* is [dɾɛnˈvat]. *Therrad* is [θɛˈrːat]. The voicing is in the morpheme, not the
syllable, and reappears whenever a vowel or a voiced consonant follows — which is exactly the
alternation S4 describes for `sev-`. This is also why no coda /t/ or /g/ is spelled: the
contrast is neutralised there and the spelling records where the sound came from.

**S7 — Post-nasal velar loss (closed).** /n/ + /k/ → /nː/, the stop absorbed into the nasal.
One witness in the lexicon and the bible gives it outright: *dren* + *kar* → **Drennar**, "the
k worn away across the double n."

The rule is dead. Compounds made after it closed keep their /nk/ untouched: *gankar*
[ganˈkaɾ], and across a hyphen *Lan-kar* [ˌlan ˈkaɾ] was never exposed to it at all. The
doubled n then spread by analogy from Drennar to the whole bound stem, which is why *drenn-*
carries two n's even before /v/, where no /k/ was ever lost: Drennvurn, Drennvar.

**S8 — Velar lenition in bound position (closed).** Unstressed /x/ → /h/, and the /h/ then
assimilated into a preceding /v/ as [f] (S4). This is what made the worn bound form *-har* out
of *khar*, and it is why *-har* appears only in the two old opaque words, Sevhar and Drevhar,
while every compound made since takes the live free word: Dukhar, Nothkhar, drenkhar,
Velakhar.

**S9 — The clipping law.** /uː/ → [ʊ] everywhere. Live, absolute, and suspended only in
priestly Vaelthuun. Listed here rather than with the closed rules because it is the one
"historical" change that is still being enforced consciously, every day, by people who know
why.

---

## 5. Morphology — the engine

### 5.1 The shape of the system

Valkry is not an affixing language that lost its affixes. It is a stem-and-particle language
that builds vocabulary almost entirely by **putting whole words together**, and that makes its
few genuine suffixes out of words it is still using separately. *thar* is a free noun meaning
held ground and a suffix meaning seat-of. *kar* is a free noun meaning soldier and a suffix
meaning the-one-who. *khar* is a free noun meaning a people and a suffix meaning body-of.
*vurn* is a free noun meaning dark and a suffix meaning of-the-fleet. Nothing in that list has
stopped being a word.

This is why the language can grow very fast without sounding like anything new has been
invented. A Velakhar coining a word is not reaching for morphology; he is putting two things
he already says next to each other and stressing the second one.

Six processes make words. In descending order of how much of the lexicon they account for:

1. compounding
2. suffixing with semi-free elements
3. particle fusion
4. zero-derivation
5. clipping
6. a handful of inherited suffixes that are no longer anything else

There is no infixing, no reduplication and no ablaut anywhere in the corpus, and no room for
any: a one-vowel syllable with no length contrast has nothing to grade and nothing to insert
into.

### 5.2 Free stems and bound stems

Every noun has two shapes: the **free** shape, which can stand alone and take stress, and the
**bound** shape, which is what it becomes as the left-hand member of a compound. For most
words the two are identical. For a handful of high words the bound shape has worn away from
the free one and the two are now different enough to be felt as separate things:

| free | bound | witnesses |
|---|---|---|
| vesh — the watch (high) | — | Vaeleth-class, takes `-eth` |
| sevh — to keep, the kept (common, substrate) | **sev-** | Sevkar, Sevthuun, Sevvurn, Sevhar |
| khar — kin, host, a people (high) | **-har** (worn) | Drevhar, Sevhar |
| dren — the dead (high) | **drenn-** | Drennar, Drennvurn, Drennvar |
| marth — the line | marth- | Marthar, Marthuun, Marthar-thuun |
| noth — night | noth- | Nothkhar, Nothkar, Nothvurn, dekhnoth |

The bible names the three doublets and names *sev-* as the common bound form opposite high
*vesh*. Layer 1 reads the system as follows, and this is a reading rather than a report: the
doublet is *vesh* (high, Valkar) against *sevh* (common, absorbed), and *sev-* is simply what
*sevh* looks like with a consonant after it. The bible has *sevh* in the lexicon as "common,
absorbed substrate", which is the same stratum *sev-* belongs to, and S4 derives all four of
its surface shapes from one morpheme. The alternative — that *sev-* is a metathesis of *vesh*
— would make a substrate form out of a Valkar word, which the doublet model does not do.

### 5.3 Compounding

**Pattern: modifier + head, head on the right, one stress, on the last syllable.** The left
member goes into its bound shape. Seams follow §4.

The corpus does noun + noun, noun + verb and particle + noun:

| word | parts | shape |
|---|---|---|
| Marthar | marth + thar | N + N, θ-fusion |
| Nothkhar | noth + khar | N + N |
| drenkhar | dren + khar | N + N |
| drenvhen | dren + vhen | N + N |
| nharvhen | nhar + vhen | N + N |
| dekhnoth | dekh + noth | numeral + N |
| gankar | gan + kar | N + N |
| gandrath | gan + drath | N + V |
| drenvad | dren + vad | N + V |
| Drathskar | drath + skar | V + V |
| Kharthar | khar + thar | N + N |

The head on the right is absolute. *drenvhen* is a dead world, not a world's dead. *nharvhen*
is a world the enemy holds. *gandrath* is an oath-break, and the same two roots the other way
round would be a broken-thing's oath, which is not a word.

### 5.4 The suffixes

Each of these is attested in the corpus. Where the bible glosses the element, the gloss is
quoted; where it does not, the function is read off the words it makes and said to be read off
them.

| suffix | makes | gloss | witnesses |
|---|---|---|---|
| **-kar** | agent, and instrument | "the one who stands in it" (bible) | Sevkar, Vaelkar, Lan-kar, Marthar-kar, gankar, Drennar (< dren-kar), Nothkar-class |
| **-khar / -har** | collective of persons | "kin, host, a people (collective)" (bible) | Dukhar, Nothkhar, drenkhar, Velakhar; worn: Sevhar, Drevhar |
| **-thar** | seat, holding, place | "held ground; fortress" (bible) | Marthar, Kharthar, Drevathar; with -n, Vaeltharn |
| **-thuun** | office, lordship | "lordship" (bible, as a rank element) | Marthuun, Sevthuun, Vaelthuun, Marthar-thuun, Kharvurn-thuun, Halvethun |
| **-uun** | office (older form of the same) | — | Korvuun, Korvuun-en |
| **-vurn** | of the fleet; branch marker | "marks every rank as Kharvurn-specific" (bible) | the nine Kharvurn tiers, and Ethvurn, Veshvurn, Tharvurn, Nothvurn, Torvurn |
| **-en** | single seat, the one of | from *en*, one | Korvuun-en "First Maker", Marthar-en, Kharvurn-en, Tharen, Korven, Soren-en |
| **-y** | collective, class, body | — | Lan-kary (the body of Lan-kar), Valkry (< Valkar) |
| **-n** | state, abstract (closed) | — | huln, vurn, Vaeltharn |
| **-eth** | adnominal, of / belonging to | "old genitive from House Valkar" (bible) | Vaeleth, Halvethun (< Halven-eth-) |

Three notes on that table.

**-uun and -thuun.** They are the same office suffix at two ages. *-uun* is the older; *-thuun*
is what it became once it had absorbed a preceding /θ/ often enough to be reanalysed with one.
The Korven, whose craft-guilds ran informally for the order's first thirteen hundred years and
whose tiers are not ranks at all, keep the archaic form in *Korvuun* and *Korvuun-en*. Every
ladder word, all of them coined after the institutions were built, takes the modern *-thuun*. *This split is
Layer 1's reasoning; the two forms are both attested and neither is being changed.*

**-n.** The bases are gone. There is no free *hul and no free *vur in the language; what is
left is *huln* "hollowness" and *vurn* "darkness", two state-nouns with a dead ending on them.
That is exactly the shape a suffix leaves when it dies. Do not coin with it.

**-y.** The only suffix in the language that ends on a vowel, and therefore the only reason two
content words in the corpus end on a vowel. §7, change H6, says why it is allowed to.

### 5.5 Prefixes

Valkry has almost no inherited prefixes. What it has instead is a live process: **a proclitic
particle fuses to the word it governs and becomes a prefix.** The bible describes two of these
in those words — Dukhar is "fused", nugan is "fused the way Dukhar is fused" — which makes
fusion an attested derivational process and not a guess.

| prefix | from | sense | witnesses |
|---|---|---|---|
| **du-** | the plural particle | collective, the whole body of | Dukhar "the peoples; the Senate" |
| **nu-** | the negation particle | privative, un-, the lack of | nugan "the un-bled, the un-sworn" |
| **or-** | — | reversive, the un-done | ordren "the risen dead" |

*or-* is inherited and has one witness. It is read here as a reversive because *ordren* is
exactly *dren* undone — the dead that did not stay dead. One witness is one witness; treat it
as closed and do not coin with it.

The tense particles *ve*, *na* and *sho* have not been seen to fuse. They could, and the
process is available; nothing in the corpus does it yet.

### 5.6 Zero-derivation

The commonest way to make a new part of speech in Valkry is to change nothing at all. The
bible states it outright for *dren*: "No new word and no change of shape: ve dren (died), sho
dren (will die)."

| form | as a noun | as a verb |
|---|---|---|
| gan | blood | to swear a blood-oath |
| sevh | the kept | to keep, to hold |
| dren | the dead, a corpse | to die |
| korth | the korth, the pyre-rite | to burn |
| sekh | the sekh rite | to silence |
| vesh | the watch | to keep watch |

**This is also how Valkry names results and events.** A rite is the bare verb with the article
in Standard around it: *the korth*, *the sekh*. There is no result suffix and none is needed.
A Velakhar naming the outcome of an action names the action.

### 5.7 Clipping

Attested twice, and both times the clipping is a social act rather than a lazy one.

- **Sev** < Sevkar, Sevvurn. The address form. Not available for Sevthuun, which the bible
  states is never shortened; shortening a captain to the sergeant's address collapses the
  ladder.
- **Vael** < Vaelthuun. The lay clipping of the holy name, done out of reverence and out of
  the instinct not to sing.

The rule the two share: **clip to the first syllable and keep the stress on it.** [ˈsɛf],
[ˈvæl]. Both results are legal free words with legal codas, which is why those two words could
be clipped and most could not.

### 5.8 The bound forms the bible names

Layer 1 owns their *form*. Three of them have their sense settled in the bible and three are
the author's open ghost roots; Layer 1 describes how they behave and assigns them no meaning.

| element | position | behaviour | sense |
|---|---|---|---|
| **sev-** | initial, bound | from *sevh*; three surface shapes by S4 | settled: the common-register watch/keeping word |
| **-har** | final, bound | worn from *khar* by S8; only in old opaque words | settled: the collective of persons |
| **drenn-** | initial, bound | from *dren*; the geminate from S7, generalised by analogy | settled: the dead |
| **korv-** | initial, bound only; never free, never final | takes `-en` (Korven), the archaic `-uun` (Korvuun), and hyphenated Standard heads (Korv-walker) | the author's |
| **drev-** | initial, bound only; never free, never final | takes `-ath` (Drevath), `-thar` with θ-fusion (Drevathar), worn `-har` (Drevhar) | the author's |
| **-var** | final, bound only; one witness | /nːv/ seam in Drennvar, legal and unremarkable | the author's |

Two things fall out of the form alone and are worth having before the senses are set. *korv-*
and *drev-* behave as **stems that never go free** — the only such stems in the language. A
Velakhar cannot say *korv* on its own any more than an English speaker can say *cran*. That is
a strong hint that both are substrate, carried in whole inside the institution-names that
absorbed them, which would also explain why neither takes `-eth`. *-var*, by contrast, behaves
like any other final element; nothing about its shape marks it out, and whatever it means it
is not phonologically special.

### 5.9 What the engine does not have

Reported as gaps, not filled.

**No instrument suffix.** Machines take `-kar` when they act (Nothkar-class) or `-vurn` when
they belong to the fleet (Ethvurn, Veshvurn, Tharvurn, Nothvurn, Torvurn). Most Velakhar
equipment is named in Imperial Standard — the Lock, the Marlock, the Wreath, Bone Steel — and
the inventory already notes this as a gap the bible knows about.

**No diminutive.** The corpus has no diminutive affix and no sign one existed. What Valkry
uses where another language would use one is the collective **-khar**: *Nothkhar*, the
night-kin, which the bible glosses as informal and as carrying "affection and gravity". The
affective device in this language is not smallness. It is kinship. *That reading is Layer 1's;
the gloss it rests on is the bible's.*

**No augmentative.** Magnitude is done by compounding with *thar* — Marthar is a great wall —
or by raising the office with *-thuun*. Nothing is made bigger by changing its shape.

**No comparative, no superlative, no degree morphology of any kind** anywhere in the corpus.
Whether that gap is filled by particles belongs to whoever owns the grammar (§8).

### 5.10 How to coin a word

The procedure, in order. The first four steps are the bible's own Rules for Coining; the rest
is what this file adds.

1. Build from roots already in the lexicon. Do not invent a root unless the thing has no
   parts — the bible lists the five primitives that genuinely need one.
2. Modifier left, head right. Left member in its bound shape.
3. Check the seam against §4. θ meeting θ fuses. /n/ meeting /k/ does **not** wear away any
   more; that rule is closed and a new compound keeps its /nk/.
4. Check the result against §2: legal onsets, legal codas, one vowel per syllable, and a
   consonant at the end.
5. Put the stress on the final syllable and say it. If it can be sung, it is wrong.
6. Fuse it unless the two parts must stay apart. If they must, hyphenate — and know that the
   hyphen then freezes the word against all further wear.
7. If the base is Valkar-descended, it may take `-eth` and `-y`. If it is substrate, it may
   not (§6).

---

## 6. Inflection

### 6.1 The split

The bible: words mostly do not change shape, particles do the grammatical work, and high
Valkar-descended words **may** inflect while common substrate words do not. `-eth` proves
inflection exists, so the question is how much of it there is.

The answer is: three categories, all nominal, two of them restricted to the high register, and
no verbal inflection at all.

### 6.2 What the high register inflects for

**One — the adnominal, `-eth`.** Of, belonging to. Attaches only to ancient high words.
*Vael* → *Vaeleth*, and *Vaeleth khar*, Kin of the Quiet. It is a suffix and it takes the
stress: /væˈlɛθ/. It appears word-internally in exactly one derivation, *Halvethun* <
Halven-eth-thuun, which is how we know it could be built on before a further suffix.

**Two — the collective, `-y`.** A body, a class, the whole of them taken together. *Lan-kar* →
*Lan-kary*, the Nine as one thing. *Valkar* → *Valkry*, the Valkar manner of speaking.
Restricted to the high register in the same way `-eth` is, and for the same reason: it is
Valkar machinery and the absorbed words never had it.

The contrast with the common register is sharp and useful. A common word pluralises with the
particle: *du kar*, soldiers, a number of them. A high word takes the collective: *Lan-kary*,
the body of them. *Du kar* is many ones. *Lan-kary* is one many. A speaker choosing between
them is choosing between counting people and naming a thing, and the choice is only open to
him on a high word.

**Three — the bound stem.** Every noun has one (§5.2). On most words it is identical to the
free form and therefore invisible; on the high words that have worn it is a real alternation,
and the high register is where the worn ones live: *khar* → *-har*, *dren* → *drenn-*. A
substrate word's bound form is simply the word.

That is the whole of it. There is no case system, no gender, no agreement, no definiteness
marking, no number marking on anything but what is listed above.

### 6.3 Verbs do not inflect

The bible states it with the one word that would be likeliest to break: *ve dren*, *na dren*,
*sho dren*, *nu dren* — four grammatical categories and not one change of shape. Tense,
aspect, polarity, mood, person and number are all carried by particles standing in front of
the verb.

There is no participle, no infinitive, no converb and no nominalised verb form, because
zero-derivation (§5.6) does all of that work without a change of shape either. A Valkry verb
is the same four or five sounds in every sentence it ever appears in, and the last of those
sounds is where the sentence lands.

### 6.4 When a case is needed

It is not. Verb-final order does the work: subject, then object, then verb, and the position
tells you which is which. *Du' marth vesh* can only mean we guard the line.

Where a relation needs marking that position cannot give, the language has `-eth` on a high
word and juxtaposition otherwise. Whether juxtaposition alone can carry an oblique relation —
instruments, locations, recipients — belongs to whoever owns the grammar. Layer 1's only
constraint on the answer: **it must not be a suffix on a common word**, because that would
make substrate words inflect, and the bible says they do not.

---

## 7. Historical phonology

What follows is the sequence of changes from Old Valkar to modern Valkry that produces the
irregularities the author has kept. The point of writing it down is that a language with a
history has exceptions that are explained instead of excused, and every one of the exceptions
in the covenant can be explained.

**This section is Layer 1's reconstruction.** The bible dates no sound change. It dates events,
and the changes are hung on those events. Where a date is given it is the date of the event the
change is tied to, not a claim the bible makes.

### 7.1 The anchors

| date | event (from the bible) |
|---|---|
| — | House Valkar's old tongue, carried into the frontier by scattered survivor-peoples |
| BFF 1,300 | the Velakhar form. The Marthar name and the fighting begin. Absorption starts |
| BFF 1,300 → AFF 0 | the ragtag era: dozens of absorbed peoples, scattered craft-guilds, the Choir war |
| AFF 0 | the Fall of the Founding. Halven. The Quiet Lord faith begins. The Fall inscriptions are cut |
| AFF 0 → ~200 | the institutions are built: the Marthar ladder, the Kharvurn, the Vaeltharn |
| AFF ~200 | the Korven consolidate; the first true Korven FTL build |
| AFF ~1,000 | smuggler contact; the Empire learns the Velakhar exist |
| AFF ~1,200 | the main story |

### 7.2 The changes, in order

**H1 — Monophthongisation. Before BFF 1,300.**
Old Valkar *ai, *au and the long vowels collapse to short monophthongs. This is the change
that leaves `ae` spelled with two letters and said with one. The scribal convention outlives
the sound by two thousand years.
*Survives in:* vael, and nothing else. See H7.

**H2 — Labial nasal loss. Before BFF 1,300.**
*m merges into *n in codas and before consonants, surviving only as a word-initial onset.
*Result:* /m/ occurs in one root in the entire native corpus, *marth*, and never closes a
syllable. There is no coda /m/ in Valkry and no coinage may have one.

**H3 — The high-vowel merger. BFF 1,300 → AFF 0, through the absorption.**
Inherited *i falls together with /ɛ/. The absorbed peoples, learning the tongue as adults,
heard no difference worth keeping, and the frontier had no schooling to hold the line.
*Result:* not one inherited content word in Valkry contains the letter `i`. The vowel survives
only in the collective `-y` (H6), which was unstressed and escaped, and in substrate personal
and world names, which escape everything.

**H4 — The Frontier Hardening. BFF 1,000 → AFF 0.**
The largest change and the one the bible describes directly: "the sound flattened and stopped
over centuries of fighting the Choir, whose weapon is the voice." Four things happen together:

- all remaining long vowels shorten, and the five that are left lax to /a ɛ ɪ ɔ ʊ/. No tense
  peripheral vowel survives. This is the change that takes the melody out.
- glides are lost outright. No /j/, no /w/ in any native word.
- coda *s backs to /ʃ/. *This is why /ʃ/ is a coda sound* — vesh, tesh, kesh, Veshvurn — and
  why there is no coda /s/ in the language at all. The one /ʃ/ onset, the particle *sho*, was
  unstressed and outside the change.
- the rhotic reduces to a tap. The trill survives only where a geminate protected it: *norr*,
  *Therrad*.

**H5 — Velar weakening. BFF 1,000 → AFF 0, alongside H4.**
The velars go soft in weak positions, three outcomes in one chain:

- word-final *k debuccalises to /ʔ/. This is where the pronoun apostrophes come from: *ve'* <
  *vek, *du'* < *duk. The pronouns are not vowel-final; their final consonant lost its
  articulation and kept its closure. Unstressed, frequent and short — exactly the words
  lenition eats first.
- *k after a nasal is absorbed into the nasal: /nk/ → /nː/. **Drennar** < *dren-kar*, which the
  bible already describes as "the k worn away across the double n."
- *kh in unstressed bound position lenites to /h/, giving the worn **-har** out of *khar*
  (S8).

The chain closes before the institutions are built. Everything compounded afterwards keeps its
velars: *gankar*, *Dukhar*, *drenkhar*, *Nothkhar*. That is why Drennar looks broken next to
gankar — they were made nine hundred years apart with a sound law in between.

**H6 — The collective in `-y`. Late ragtag era.**
Old Valkar's collective ending *-ikh is caught by H5: the *kh lenites to /h/, and an /h/
between a vowel and nothing at all is not pronounceable in a language with no hiatus and no
coda /h/. It drops, and the suffix is left as a bare /ɪ/.

This is the only way a content word in Valkry can end on a vowel, and it produces exactly the
two that do:

- *Lan-kar* + *-ikh* → **Lan-kary** /ˌlan-kaˈɾɪ/. No syncope: the hyphen blocks it (S2).
- *Valkar* + *-ikh* → *Valkarih* → **Valkry** /valˈkɾɪ/. Syncope of the unstressed middle
  vowel, because this one is a single fused word with nothing protecting its interior.

One rule, two words, both attested shapes predicted including the difference between them. It
is the strongest single piece of evidence in this file that the hyphen is doing phonological
work.

*A note that belongs to the buried thread and must not be surfaced in-world:* the name of the
language is the name of the House with the collective ending on it. In-world the word is
opaque — a Velakhar hears *Valkry* as an unanalysable name, the way an English speaker does not
hear *Deutsch* inside *Dutch*. The derivation is for the writer.

**H7 — The sacred vowel is frozen. AFF 0 onward.**
After H4 the /æ/ of H1 should have merged into /a/ along with everything else, and in ordinary
words it did. It did not in *vael*, because *vael* was by then the most-said word in the
frontier — the Quiet is the discipline, and the discipline was the only shield the early
Velakhar had. A word nobody stops saying is a word nobody lets change. When the faith arrived
at AFF 0 it took an already-frozen word and froze it harder.
*Result:* /æ/ exists in one morpheme. Vael, Vaeleth, Vaelthuun, Vaelkar, Vaeltharn.

**H8 — The clipping law. AFF 0 onward, and still being enforced.**
No vowel may be held. The last of the Hardening's effects and the only one that became
doctrine rather than habit, which is why `uu` can still be written: the spelling records a
length the mouth refuses on principle rather than by inability.

The sacred register, which is only about 1,200 years old, is therefore built on top of a
language that already could not sing. That is the whole reason Vaelthuun is a scandal instead
of a curiosity. The faith arrived too late to put a held vowel in the language; it could only
put one in a single word and then forbid everyone but its own priests from realising it.

**H9 — θ-fusion. AFF 0 → ~200, and still live.**
/θ/ + /θ/ → /θ/ (S3). Running through the whole institutional coinage period, which is why
three of its four witnesses are institution-words.

**H10 — The ethnonym fuses. Earliest of the institutional words.**
*Vaeleth khar*, Kin of the Quiet, is a two-word phrase. Said a hundred times a day for a
thousand years, it fused:

    Vaeleth khar  →  *vaelethkhar  →  *vaelakhar  →  Velakhar

Three steps. The /θ/ before /x/ drops, a cluster reduction that predates H5's hardening and
is the oldest change in the list that we can see the output of. The vowel of the genitive
assimilates to the /a/ after it. And the /æ/ flattens to /ɛ/ two syllables ahead of the
stress, which it could do because by the time the fusion was complete nobody heard *vael*
inside the word any more. That is the same loss of transparency the bible records as a fact
about the people: they do not know what their own name says.

Compare *Vaeleth khar* itself, which survives unchanged as a Temple formula. The liturgical
phrase was protected; the everyday name was not. The same two words gave two forms because
they were said by two different kinds of mouth.

**H11 — Hardening at new seams. AFF 0 → 200.**
/x/ → [k] after an obstruent (S5). Later than H10's deletion, which is why the same cluster
has two outcomes in the corpus: *Vaeleth khar* lost its /θ/ and *noth + khar* hardened its
/x/. Relative chronology, not inconsistency.

**H12 — The office suffix is reanalysed. AFF 0 → 200.**
*-uun*, repeatedly attaching to stems ending in /θ/ and fusing with them by H9, is reanalysed
as *-thuun*. The old form survives where the old institutions are: *Korvuun*, *Korvuun-en*.
The new form goes into every ladder built after.

**H13 — Frequency wear on the Temple titles. AFF ~200 onward.**
Halven + *-eth* + *-thuun* → *Halveth-thuun* → by H9 **Halvethun**. The `uu` is written with
one u because, with the suffix's own onset absorbed into the genitive's /θ/, there is no seam
left to see — and since H8 makes `uu` and `u` the same sound in the mouth, a scribe writing
the most-said title in the Temple had nothing to tell him which to write, and wrote what he
heard.

The test is the contrast with Korvuun, which also lost material and kept its `uu`. In Korvuun
the stem is whole and the suffix sits after it as a visible piece; in Halvethun the suffix's
first sound *is* the stem's last sound. Deletion leaves a boundary. Fusion erases one, and a
spelling only survives as long as there is a boundary to hang it on.

### 7.3 The irregularities, one at a time

**Why Drennar lost its k.** H5. The compound is nine hundred years older than the sound law
that would have saved it. *gankar*, made last week, keeps its /nk/ because the law closed in
between.

**Why the bound stem is drenn- even before v.** Analogy. The geminate was phonologically
earned in Drennar and then spread to the whole stem by people who heard it as part of the
word. Drennvurn and Drennvar have a double n that no lost /k/ accounts for.

**Why Halvethun has one u.** H13.

**Why Korvuun has no th.** H12. It is older than the suffix's reanalysis.

**Why Marthuun sits below Sevthuun.** The author's ruling stands: the ladder does not sort by
its parts and the words were kept for how they sound. The history says why they stopped
parsing. *Marthuun* is ambiguous: *marth* + *-uun* and *marth* + *-thuun* collapse to the same
word by H9, and once a word's own speakers cannot tell which suffix it carries, that word has
stopped being a sum. It is also older than the ladder — a field title from the ragtag era,
when a line-lord was a man holding a piece of a line with eleven others — where *Sevthuun* was
coined by the institution builders for a designed command of a hundred. An old word for a
small real thing was slotted below a new word for a large designed thing, and nobody minded,
because by then neither word parsed. *The relative dating is Layer 1's reasoning. It explains
the author's ruling; it does not replace it.*

**Why -thuun attaches at three heights.** Because it is not a rank marker. It marks an office,
and an office exists at the fifth tier, the sixth and the ninth. A ladder built by soldiers
out of words soldiers already used will do this; a ladder designed from nothing will not,
which is part of how you can tell them apart.

**Why Lan-kary and Valkry end on vowels.** H6, and the hyphen, which is also why they end on
vowels differently.

**Why Sevthuunvurn was not reduced.** Because there was nothing to reduce. /n/ + /v/ is a legal
two-consonant seam and no rule in §4 touches it. The form feels irregular because it is five
syllables long, not because anything happened to it. The Kharvurn's rank five was tidied to
*Marthuunvurn* on the same principle, levelled to the Marthar's word rather than clipped.

**Why Nothkar sits beside Nothkhar.** S5. They are said identically; only the spelling
differs, and the spelling differs because the sailors hear *khar* in their name and the
shipwrights did not.

**Why Sevhar's seam reads the way it does.** S4 and S8 together: the *khar* in it lenited to
*-har* a long time ago, and the /h/ that was left was taken up by the /v/ in front of it.
[sɛˈfaɾ]. Drevhar is the same seam on a different stem.

### 7.4 Relative chronology

| | change | ties to |
|---|---|---|
| H1 | monophthongisation | pre-frontier Old Valkar |
| H2 | labial nasal loss | pre-frontier Old Valkar |
| H10 | *Vaeleth khar* → Velakhar begins | BFF 1,300, the people form and need a name |
| H3 | *i > /ɛ/ | the absorption, BFF 1,300 → AFF 0 |
| H4 | the Frontier Hardening | BFF 1,000 → AFF 0, the Choir war |
| H5 | velar weakening | with H4 |
| H6 | the collective loses its consonant | with H5 |
| H7 | /æ/ frozen in *vael* | protected throughout; sealed at AFF 0 |
| H8 | the clipping law becomes doctrine | AFF 0 onward |
| H9 | θ-fusion | AFF 0 → 200, still live |
| H11 | /x/ hardens after an obstruent | AFF 0 → 200, still live |
| H12 | *-uun* reanalysed as *-thuun* | AFF 0 → 200 |
| H13 | Temple-title wear | AFF ~200 onward |
| S7 | post-nasal velar loss closes | before AFF 0 |
| S8 | bound lenition closes | before AFF 0 |

Everything in the corpus that looks broken was made on one side of a line and compared with
something made on the other.

---

## 8. What Layer 1 needs from the other layers

Listed plainly. Each is something this file deliberately did not decide.

**From whoever owns the lexicon and meaning:**

1. Senses for **korv-**, **drev-** and **-var**. Layer 1 has described how all three behave and
   assigned none of them a meaning. Note the formal finding in §5.8: *korv-* and *drev-* never
   go free, which no other stem in the language does, and which points at substrate.
2. Glosses for **Sevhar**, **Tharven**, **Korven** and **Soren-en**, none of which the bible
   gives. Layer 1 reads *Sevhar* as *sev-* + *-har* on the strength of the bible naming both
   bound forms; the gloss is not Layer 1's to write.
3. The five primitives the bible lists as unbuildable — NAME, ORPHAN, BONE, HAND, and the verbs
   to speak, to carry, to see. When they are coined they must obey §2: a legal onset, one vowel
   per syllable, a legal coda, a consonant at the end, final stress, and no bare `r-`. Layer 1
   will check any candidate against the corpus on request.
4. The insult-set root. Same constraints. Note that the set is specified to come from a root
   for the Empire that does not yet exist, so it is blocked on item 3's kind of decision, not
   on anything here.
5. Whether **Lan-kar** is *lan* + *kar*, nine + one. The parts are both in the lexicon and the
   inventory already glosses it "one of the Nine", but the bible states no derivation. Layer 1
   needs the answer only to know whether the hyphen there is morphological or arbitrary.

**From whoever owns the grammar:**

6. Whether particles may stack, and in what order. Layer 1's prosody assumes each particle is
   its own weak beat; four particles in a row would make a four-beat run-up to one stress,
   which is sayable but has no witness.
7. Whether the oblique relations — instrument, location, recipient — are carried by
   juxtaposition, by a particle, or by something else. Layer 1's only constraint: not by a
   suffix on a common word, because substrate words do not inflect.
8. Whether `ka` is the only enclitic. Layer 1 has ruled it is, because it is the only
   sentence-final particle and because the consequence (§3.4) is worth having. A second
   enclitic would not break anything but would dilute that.
9. The prosody of the carved register. Two nouns standing as an equation with no verb between
   them has no obvious place to put the stress, and DU VAEL, DU VESH is read aloud at the Fall.

**From whoever owns register and the sacred layer:**

10. The exact realisation of the sung Vaelthuun. Layer 1 has settled that it is the suspension
    of the clipping law — the vowel at its written length with a tone on it. Whether the tone
    rises, falls or holds level is a liturgical fact and belongs there.
11. Whether a priest's ordinary speech shows any other relaxation of the clipping law, or
    whether Vaelthuun is the single licensed exception in a priest's entire life.

**From whoever owns the script:**

12. Whether the glyphs record the digraphs as one sign or two. Layer 1's answer if asked:
    `kh`, `th`, `sh`, `vh` and `nh` are each one consonant and should each be one glyph, and
    the Latin digraph is a transliteration artefact. The liturgical hand's treatment of the
    apostrophe matters too — the carved register drops the mark and keeps the sound.

---

## 9. Rulings Layer 1 has made that the author may overturn

Each of these is a place where the corpus underdetermined the answer and this file chose. None
of them changes an attested spelling. Overturning any one costs a paragraph here and nothing
anywhere else.

1. **`r` is a tap, `rr` is a trill.** The alternative is a trilled `r` throughout, which is more
   conventional for a hard-sounding language and worse for one that cannot sing.
2. **`vh` is /f/.** The alternative is reading it as /v/ with a silent h, which makes the
   digraph decorative.
3. **`nh` is a voiceless /n̥/.** The alternative is plain /n/, which makes *nhar* and a
   hypothetical *nar* homophones.
4. **The hyphen blocks sandhi and marks a prosodic boundary.** Four witnesses support it. It
   is the most consequential ruling here because it governs how every future hyphenated
   coinage behaves.
5. **Every vowel-initial word takes a glottal onset.** This is what makes the bible's "common
   and characteristic" true of more than two pronouns.
6. **Nothkar and Nothkhar are homophones.** If the author wants them audibly different, the
   cheapest fix is to drop S5 and let /θx/ stand in Nothkhar, which costs nothing else.
7. **`Sev` and `sevh` are homophones.** Same remedy if unwanted: exempt clippings from coda
   devoicing.
8. **`-uun` and `-thuun` are one suffix at two ages**, which is what lets Korvuun keep its
   shape without being an exception.
9. **`-y` is the collective, and `Valkry` is `Valkar` + `-y`.** Buried-thread material; see the
   note under H6.
10. **Marthuun's position on the ladder has a date behind it.** Offered as the reason for the
    author's existing ruling, not as a replacement for it.
11. **`ka` is unstressed, so questions do not land.** The prosodic consequence in §3.4 follows
    from it, and both stand or fall together.

---

## Appendix — two readings the bible and the inventory disagree on

Flagged, not resolved, because both are the author's.

**Kharvurn rank 5.** The bible's Kharvurn ladder reads **Marthuunvurn**. `valkry-inventory.md`,
which was measured before the Valkry repairs landed, records **Marthvurn**, and
`valkry-speaker.html` carries Marthvurn too. The changelog's Valkry repair entry describes the
regularisation. Layer 1 treats **Marthuunvurn** as current and notes that the earlier form
would have carried a /ɾθv/ seam, which is legal but ugly, and that the levelling to the
Marthar's rank-five word is a tidying rather than a sound change. The two files downstream of
the bible are stale on this word.

**`dro` and `drok`.** The bible's verb list reads **drok**, which obeys the rule that a content
word ends on a consonant. The speaker file still carries `dro`. Layer 1 uses **drok**.
