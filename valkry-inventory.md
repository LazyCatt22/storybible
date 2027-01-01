# Valkry — word inventory

Second run, taken 2026-12-31 against the rebuilt language. The first run, the baseline this file
replaces, was measured before the repair and expansion; the diff between the two is section 2.

Three sources, all of them canon:

- `valkry/DICTIONARY.md` — 335 headwords, 20 set phrases, 21 recorded names.
- `valkry/GRAMMAR.md` — sound, word-building, syntax, and Part Four, Register, which has landed.
- `story_mindmap.html` — the bible. Its `valkry` entry was being rewritten while this run was taken;
  what is counted here is the version on disk at the moment of measurement, which no longer carries
  the lexicon lists and points at the dictionary instead.

All three were snapshotted at 22:06 UTC on 2026-12-31 and measured from the snapshot, so every number
in this file is internally consistent even though the bible was being edited at the time. The source
states measured were `story_mindmap.html` as of 22:04, `DICTIONARY.md` as of 21:51 and `GRAMMAR.md`
as of 21:59. `valkry/CORPUS.md` landed at 22:15, after the snapshot, and is not measured here; the
next run should take it in.

Read-only. Nothing in the bible or the two reference files was altered to produce this, and nothing
was committed. This file is a measuring instrument. It proposes no change, no fix and no new word.

## How the counts were taken

`DEFAULTS` was brace-matched out of `story_mindmap.html` and parsed as JSON. Every top-level key and
list group was walked except `changelog`, which was walked separately and is reported in its own
column. Text was split into three streams, because a rename costs differently in each:

- **prose** — entry names, subtitles, and every thread item. This is the headline count.
- **slug** — entry ids, `parents`, `tags`, `pinnedIds`. Lowercase and hyphenated by convention there,
  so lowercase in that column is house style, not drift.
- **clog** — changelog lines. Counted, held apart, not treated as live text.

A word scores a hit when a token matches it exactly — possessive `’s` stripped, and a plural `-s`
stripped where the stem runs to four letters or more — or when it is a hyphen-delimited component of
a compound token (`Korven-built`, `NOTHKAR-class`). Hyphenated headwords match whole and are not also
counted under their parts, so `lan-kar-tbd` scores for `Lan-kar` and not for `lan` and `kar`
separately. Bound forms the dictionary files as headwords in their own right — `-eth`, `sev-`,
`drenn-`, `marth-`, `-har`, `-var`, `-thuun`, `-vurn`, `-y` — are matched on the literal hyphenated
string, which is how the bible writes them when it names them as parts.

Case is not distinguished in matching, because all-capitals is an emphasis convention in this bible.
It is distinguished in reporting: every surface form carries its own count. Where one spelling serves
two words — `Drath` the family against `drath` the verb — the capitalised token goes to the
capitalised headword.

Twelve words are homographs of English or of another proper noun. Their rows carry a corrected count
and a note saying what was excluded. The expensive ones are new: the rebuilt dictionary coined `to`,
`he`, `do`, `so`, `go` and `me` as pronouns and particles, and the raw string for `to` alone returns
1,216 prose hits of which two are Valkry. `vol` is the old trap and it has gone to zero — every
surviving hit of that string is the alien species Asari Vol.

**Distinct words carried in this inventory: 364.** 335 are headwords in `DICTIONARY.md`; 20 more are
names the dictionary records without filing as headwords; 4 are Valkry-shaped words the bible uses
that the dictionary does not define; 5 are forms `GRAMMAR.md` works with that the dictionary does not
carry. 113 of the 364 appear in the live bible, in prose or in a slug. Total live prose appearances
across all of them: 2,515.

Against the baseline: 115 of its 119 words survive, 4 are gone or renamed, and 249 words are new.

A further 9 names look Valkry but the bible states they are not, and 11 more are Imperial or other
names that merely rhyme with it. Both sets are in Appendix B so a later diff does not read them as
part of the language.

---

## 1. The inventory

Alphabetical by letter, ignoring hyphens and the apostrophe — `kh` under K, `th` under T, `-eth`
under E — which is the dictionary’s own order, so the two files diff line for line. Locations are
*entry name // thread name*; where a word has more than six, the row points to Appendix A, which
carries all of them.

| Word | Meaning | Register | Kind | Defined in | Prose | Slug | Clog | Forms found | Locations |
|---|---|---|---|---|---|---|---|---|---|
| **Belven** | a Korven workshop surname | — | name | DICTIONARY — Names | 3 | 0 | 2 | `Belven`×3 | Valkry — The Velakhar Tongue // Names; The Korven (The Makers) // Structure; The Korven (The Makers) // Open Items & Threads |
| **da** | of — marks the possessor, which comes first | Grammatical | part | DICTIONARY | 0 | 0 | 0 | — | — |
| **dakh** | to kill in combat; to put an enemy down | High | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **dalk** | to make; to build; to fashion | Common | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **daln** | an orphan; a child with no living line | Common | n | DICTIONARY | 0 | 0 | 1 | — | — |
| **dalnkhar** | an orphanage; a foundling house | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **dalth** | there is; to stand in the world. Negated with nu: Gond nu dalth. — there is nothing | High | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **darn** | a tool | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **dav** | two | Attested | num | DICTIONARY | 0 | 0 | 0 | — | — |
| **dekh** | ten | Attested | num | DICTIONARY | 0 | 0 | 0 | — | — |
| **dekhkar** | a squad | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **dekhnoth** | a ten-night; the soldier's reckoning period | High. Attested | n | DICTIONARY | 1 | 0 | 1 | `dekhnoth`×1 | Valkry — The Velakhar Tongue // The Register Ladder |
| **do** | undergone. Puts the thing acted on into the subject slot and takes the actor out <br>*no Valkry use in the bible; the 142 prose hits of the string are the English verb* | Grammatical | part | DICTIONARY | 0 | 0 | n/a | — | — |
| **dolth** | weariness; the end of a long tour or a long watch | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **dorn** | to carry; to bear — a body, a pack, a name | High | v | DICTIONARY | 0 | 0 | 1 | — | — |
| **dornkar** | a bearer: stretcher-crew, body-detail, the man under the load | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **dorth** | a day; the working light | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **doth** | eight | Attested | num | DICTIONARY | 0 | 0 | 0 | — | — |
| **dralk** | to break a thing; to smash, to wreck | High | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **Drath** | family name — Halix, Tessen and Vesren Drath <br>*the family name only; the lowercase hit of the string is the Valkry verb drath* | — | name | DICTIONARY — Names | 20 | 0 | 12 | `Drath`×14, `DRATH`×4, `Drath's`×2 | Marthar-thuun Halix Drath // Personal Life ×3; Captain Renn Vesari Olethan // How The Other Pillars See Him ×2; Saa // What She Has Been Doing (1,200 Andromeda years of work); Marthar-thuun Halix Drath // (entry name); Marthar-thuun Halix Drath // What He Is; Marthar-thuun Halix Drath // The Battle of Kavren; **+11 more — Appendix A** |
| **drath** | to break; to lose the Quiet; to panic. Of a man, not of a thing <br>*the verb only; the capitalised hits of the string are the family name Drath* | High. Attested | v | DICTIONARY | 1 | 1 | 1 | `drath`×1 · slug: `halix-drath`×1 | Valkry — The Velakhar Tongue // The Phrases That Appear |
| **Drathskar** | the breaking-stop; the Sevkar's pulse that resyncs a squad losing its discipline | High. Attested | n | DICTIONARY | 2 | 0 | 2 | `DRATHSKAR`×1, `Drathskar`×1 | The Marthar (The Military) // Tech (Marthar Signature Systems); The Marthar (The Military) // Open Items & Threads |
| **dren** | the dead; a corpse. As a verb, to die | High. Attested | n., v | DICTIONARY | 3 | 0 | 4 | `DREN`×2, `dren`×1 | Valkry — The Velakhar Tongue // The Phrases That Appear; The Marthar (The Military) // Ranks; The Marthar (The Military) // The Fall — The Marthar Sacred Ground |
| **drendorn** | the carrying of the dead; a soldier's borne names | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **drenharn** | the bones of the dead; what is carried when a body cannot be | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **drenkhar** | one's own dead; the family dead a soldier carries and recites | High. Attested | n | DICTIONARY | 0 | 0 | 1 | — | — |
| **drenmald** | a widow or widower | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **drenn-** | the dead | Attested | stem | DICTIONARY | 0 | 0 | 2 | — | — |
| **Drennar** | Marthar rank 3; a veteran squad member — the one who has stood among the dead | High. Attested | n | DICTIONARY | 4 | 0 | 3 | `DRENNAR`×3, `Drennar`×1 | The Marthar (The Military) // Ranks; The Marthar (The Military) // Visual Identity; The Marthar (The Military) // Tech (Marthar Signature Systems); The Kharvurn (The Velakhar Fleet) // Structure & Ranks |
| **Drennvar** | the Korven's vault division on Therrad | Attested | n | DICTIONARY | 57 | 2 | 22 | `Drennvar`×46, `Drennvar's`×4, `DRENNVAR`×3, `Drennvar-built`×1, `Drennvar-engineered`×1, `Drennvar-made`×1, `Drennvar-restricted`×1 · slug: `drennvar`×2 | The Korven (The Makers) // The Two Classified Divisions ×5; The Korven (The Makers) // Relationship to the Other Pillars ×4; Bone Steel // Refinement ×4; The Korven (The Makers) // The Drennvar's Secret FTL Research ×3; The Soren-en System // The Gate Network — In-System + One External ×3; The Soren-en System // Interior — The Waist City, Belly Hubs, and Transit ×3; **+27 more — Appendix A** |
| **Drennvurn** | Kharvurn rank 3; chief petty officer | Attested | n | DICTIONARY | 3 | 0 | 0 | `Drennvurn`×3 | The Kharvurn (The Velakhar Fleet) // Structure & Ranks ×3 |
| **drensevh** | to mourn; to keep one's dead inwardly. Takes no object | Common | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **drenthar** | ground the order holds because its dead are in it | — | n | GRAMMAR, Open questions — re-glossed in Part Four, not in DICTIONARY | 0 | 0 | 0 | — | — |
| **drentolk** | the oldest dead of a line; the ancestors no one living met | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **drenvad** | the coming-dead; the next names on the cloth. What a Drennar calls a Veln when he is not being kind | High. Attested | n | DICTIONARY | 1 | 0 | 1 | `drenvad`×1 | Valkry — The Velakhar Tongue // The Register Ladder |
| **drenvhen** | a dead world; one the order lost, or that died before they came | High. Attested | n | DICTIONARY | 0 | 0 | 1 | — | — |
| **drev-** | no source | Attested | stem | DICTIONARY | 1 | 0 | 1 | `drev-`×1 | Valkry — The Velakhar Tongue // Open — the Author's |
| **Drevath** | Vaeltharn rank 4; a Council Elder | Attested | n | DICTIONARY | 2 | 0 | 1 | `DREVATH`×2 | The Vaeltharn (The Temple) // Authority & Selection; The Vaeltharn (The Temple) // Ranks |
| **Drevathar** | the Drevathar; the Council of Elders | Attested | n | DICTIONARY | 22 | 1 | 3 | `Drevathar`×15, `Drevathar's`×4, `DREVATHAR'S`×2, `DREVATHAR`×1 · slug: `drevathar`×1 | The Vaeltharn (The Temple) // Authority & Selection ×5; The Vaeltharn (The Temple) // Open Items & Threads ×4; The Vaeltharn (The Temple) // Ranks ×2; Captain Renn Vesari Olethan // How The Other Pillars See Him; Valkry — The Velakhar Tongue // The Register Ladder; Valkry — The Velakhar Tongue // Open — the Author's; **+8 more — Appendix A** |
| **Drevhar** | a small reconnaissance drone carried by squad scouts | Attested | n | DICTIONARY | 4 | 0 | 1 | `Drevhar`×3, `DREVHAR`×1 | The Marthar (The Military) // Tech (Marthar Signature Systems); The Marthar (The Military) // Relationship to the Other Pillars; The Marthar (The Military) // Open Items & Threads; The Kharvurn (The Velakhar Fleet) // Ship Classes |
| **drok** | to go | High. Attested | v | DICTIONARY | 0 | 0 | 1 | — | — |
| **drok-helth** | a patrol; a turn of duty spent going | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **drolk** | to run | Common | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **du** | plural — more than one, count not given | Grammatical. Attested | part | DICTIONARY | 10 | 0 | 6 | `DU`×9, `du`×1 | Valkry — The Velakhar Tongue // The Phrases That Appear ×4; The Marthar (The Military) // The Fall — The Marthar Sacred Ground ×4; Valkry — The Velakhar Tongue // How It Sounds; The Dukhar // Overview |
| **du'** | we; us | Attested | pron | DICTIONARY | 10 | 0 | 6 | `Du'`×6, `du'`×4 | Valkry — The Velakhar Tongue // The Phrases That Appear ×7; Valkry — The Velakhar Tongue // The Register Ladder ×2; Valkry — The Velakhar Tongue // How It Sounds |
| **du-** | the whole body of | Attested | pref | DICTIONARY | 0 | 0 | 0 | — | — |
| **Dukhar** | the peoples; the Velakhar Senate | Common. Attested | n | DICTIONARY | 26 | 2 | 23 | `Dukhar`×22, `DUKHAR`×2, `Dukhar's`×2 · slug: `dukhar`×2 | The Sevhar // Powers & the Dukhar ×5; The Inquisition // The Hand — head of the Inquisition ×3; The Leadership // Open Items & Threads ×2; Velakhar Places // Cities, Institutions, and Sites ×2; The Sevhar // Overview ×2; The Dukhar // Overview ×2; **+9 more — Appendix A** |
| **dulk** | a captive; one held | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **-en** | the single seat; the one of | Attested | suf | DICTIONARY | 0 | 0 | 0 | — | — |
| **en** | one <br>*the numeral only; every other hit of the string sits inside Soren-en, Korven, Marthar-en, Tharen or Korvuun-en* | Attested | num | DICTIONARY | 0 | 0 | 0 | — | — |
| **-eth** | of; belonging to. The old genitive, and it takes the stress | High. Attested | suf | DICTIONARY | 2 | 0 | 1 | `-eth`×2 | Valkry — The Velakhar Tongue // The Register Ladder ×2 |
| **eth** | breath; the held breath | High. Attested | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **Ethvurn** | Ethvurn-class cruiser; the fleet's workhorse | Attested | n | DICTIONARY | 4 | 0 | 2 | `Ethvurn-class`×3, `ETHVURN-class`×1 | Captain Renn Vesari Olethan // What He Is; Captain Renn Vesari Olethan // His Cruiser; The Kharvurn (The Velakhar Fleet) // Ship Classes; The Kharvurn (The Velakhar Fleet) // The Young Captain Everyone Is Watching (Renn) |
| **gakh** | a tooth | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **gald** | to laugh. As a noun, laughter | Common | n., v | DICTIONARY | 0 | 0 | 0 | — | — |
| **galk** | son | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **galth** | a field; tilled ground | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **gan** | blood. As a verb, to swear a blood-oath | High. Attested | n., v | DICTIONARY | 3 | 0 | 2 | `gan`×3 | Valkry — The Velakhar Tongue // The Phrases That Appear ×3 |
| **gandrath** | oath-break, and the one who breaks an oath | High. Attested | n | DICTIONARY | 0 | 0 | 1 | — | — |
| **ganhar** | a household; a family as a body under one roof | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **gankar** | a blood relation; kin by birth rather than by oath or banner | High. Attested | n | DICTIONARY | 0 | 0 | 1 | — | — |
| **gankherth** | an oath; the sworn word as a thing | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **gansarn** | the family name; the line a person descends in | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **garth** | strength | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **gath** | to take; to take in | High | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **gathkhar** | the absorbed; peoples taken in under the banner | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **gathvhen** | an absorbed world | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **ge** | for; on behalf of | Grammatical | part | DICTIONARY | 0 | 0 | 0 | — | — |
| **geld** | to dig | Common | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **gelk** | to know | High | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **gelkgath** | to learn | Common | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **gelkthend** | to teach | Common | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **gelth** | a shield | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **go** | because <br>*no Valkry use in the bible; the 23 prose hits of the string are the English verb* | Grammatical | part | DICTIONARY | 0 | 0 | n/a | — | — |
| **gond** | a thing; a matter; the case | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **gorn** | father | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **gu** | many; a great number | Grammatical | part | DICTIONARY | 0 | 0 | 0 | — | — |
| **gurkh** | to fear. As a noun, fear | Common | n., v | DICTIONARY | 0 | 0 | 0 | — | — |
| **gurth** | a wall | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **gurthkhar** | a city | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **ha** | this; here; held; within the line | Grammatical | part | DICTIONARY | 0 | 0 | 0 | — | — |
| **Halix** | given name — Marthar-thuun Halix Drath | — | name | DICTIONARY — Names | 22 | 1 | 17 | `Halix`×17, `Halix's`×4, `HALIX`×1 · slug: `halix-drath`×1 | Captain Renn Vesari Olethan // How The Other Pillars See Him ×4; Saa // What She Has Been Doing (1,200 Andromeda years of work) ×2; The Kharvurn (The Velakhar Fleet) // The Young Captain Everyone Is Watching (Renn) ×2; Saa // Relationship with Devansh (her perspective); Marthar-thuun Halix Drath // (entry name); Marthar-thuun Halix Drath // What He Is; **+11 more — Appendix A** |
| **halk** | the left; the left side | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **halth** | to forget; to let go of a name | High | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **Halven** | the Vaelthuun holy planet; site of the founding miracle | — | name | DICTIONARY — Names | 91 | 3 | 37 | `Halven`×79, `HALVEN`×5, `Halven's`×5, `HALVEN'S`×1, `Halven-witnesses`×1 · slug: `halven`×3 | The Soren-en System // The Gate Network — In-System + One External ×6; The Vaeltharn (The Temple) // Structure ×5; The Vaeltharn (The Temple) // Overview ×4; The Kharvurn (The Velakhar Fleet) // FTL & Operational Character ×4; Velakhar Places // Cities, Institutions, and Sites ×4; Halven // Sites & Institutions ×4; **+39 more — Appendix A** |
| **Halvethun** | the High Priest; head of the Vaeltharn | Sacred. Attested | n | DICTIONARY; Names | 54 | 1 | 12 | `Halvethun`×38, `Halvethun's`×9, `HALVETHUN`×6, `Halvethuns`×1 · slug: `halvethun`×1 | The Vaeltharn (The Temple) // Authority & Selection ×7; The Vaeltharn (The Temple) // Relationship to the Other Pillars ×3; The Vaeltharn (The Temple) // Open Items & Threads ×3; Marthar-thuun Halix Drath // Bearing ×2; The Vaeltharn (The Temple) // Origin & History ×2; The Vaeltharn (The Temple) // Ranks ×2; **+28 more — Appendix A** |
| **-har** | a body of people. The worn shape of -khar | Attested | suf | DICTIONARY | 0 | 0 | 2 | — | — |
| **harn** | bone | High | n | DICTIONARY | 0 | 0 | 1 | — | — |
| **he** | causative — had it done <br>*no Valkry use in the bible; the 585 prose hits of the string are the English pronoun* | Grammatical | part | DICTIONARY | 0 | 0 | n/a | — | — |
| **hekh** | to lose — a man, a world, an argument | Common | v | DICTIONARY | 1 | 0 | 0 | `hekh`×1 | Valkry — The Velakhar Tongue // On the Page |
| **helk** | a house; a dwelling | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **helth** | a watch; a turn of duty; a shift | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **hend** | to wait | Common | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **hesh** | to abandon; to leave people where they stand; to walk away from a line | High | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **heshkar** | one who walks away; the man who left a line standing | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **ho** | seen. It came in through the body | Grammatical | part | DICTIONARY | 0 | 0 | 0 | — | — |
| **huln** | the empty; hollowness — the state in which the Nhar find nothing to take | High. Attested | n | DICTIONARY | 0 | 0 | 4 | — | — |
| **ka** | question — closes every question | Grammatical. Attested | part | DICTIONARY | 1 | 0 | 2 | `ka`×1 | Valkry — The Velakhar Tongue // The Phrases That Appear |
| **kald** | a weapon | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **kaln** | a star | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **kalth** | armour; plate | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **kanth** | to rise; to stand up | High | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **-kar** | the one who; and, of a machine, the thing that does it | Attested | suf | DICTIONARY | 0 | 0 | 0 | — | — |
| **kar** | a soldier; one. The base of the Marthar's ladder, and what a Velakhar means by a soldier with no further word <br>*the free noun only; hits inside Sevkar, Marthar-kar, Lan-kar and gankar go to those words* | High. Attested | n | DICTIONARY | 7 | 0 | 5 | `kar`×4, `Kar`×2, `KAR`×1 | The Marthar (The Military) // Ranks ×3; Marthar-thuun Halix Drath // Origin & Career; Marthar-thuun Halix Drath // Personal Life; Valkry — The Velakhar Tongue // The Register Ladder; Valkry — The Velakhar Tongue // Open — the Author's |
| **Karvurn** | Kharvurn rank 2; petty officer | Attested | n | DICTIONARY | 1 | 0 | 0 | `Karvurn`×1 | The Kharvurn (The Velakhar Fleet) // Structure & Ranks |
| **Kavren** | the world, and the battle, of the Battle of Kavren | — | name | DICTIONARY — Names | 17 | 1 | 8 | `Kavren`×17 · slug: `kavren`×1 | Marthar-thuun Halix Drath // The Battle of Kavren ×4; Marthar-thuun Halix Drath // What He Is ×2; Marthar-thuun Halix Drath // Origin & Career ×2; Marthar-thuun Halix Drath // The Secret (writer eyes only) ×2; Marthar-thuun Halix Drath // Visual Identity ×2; Marthar-thuun Halix Drath // Open Items & Threads ×2; **+3 more — Appendix A** |
| **ke** | which | Grammatical | part | DICTIONARY | 0 | 0 | 0 | — | — |
| **kelk** | the banner; the standard | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **kelkvhen** | a world under the banner | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **keln** | quiet; ordinary stillness | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **kelth** | a season | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **kend** | a door; a gate; a gate-mouth | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **kern** | the heart | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **kernsevh** | to love | Common | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **kesh** | five | Attested | num | DICTIONARY | 0 | 0 | 0 | — | — |
| **kha** | would; the irrealis | Grammatical | part | DICTIONARY | 0 | 0 | 0 | — | — |
| **khald** | a blade | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **-khar** | a body of people | Attested | suf | DICTIONARY | 0 | 0 | 0 | — | — |
| **khar** | kin; a host; a people, taken as one body. Takes in absorbed worlds and war-orphans | High. Attested | n | DICTIONARY | 3 | 0 | 5 | `khar`×3 | Valkry — The Velakhar Tongue // The Register Ladder; The Kharvurn (The Velakhar Fleet) // Visual Identity, Culture & Life Aboard; The Dukhar // Overview |
| **Kharthar** | Kharthar-class carrier | Attested | n | DICTIONARY | 1 | 0 | 3 | `KHARTHAR-class`×1 | The Kharvurn (The Velakhar Fleet) // Ship Classes |
| **Kharvurn** | the Kharvurn; the Velakhar Fleet — the dark-host, the host gathered in the void | Attested | n | DICTIONARY | 96 | 5 | 41 | `Kharvurn`×75, `Kharvurn's`×9, `KHARVURN`×8, `Generationally-Kharvurn`×1, `KHARVURN'S`×1, `Kharvurn-deployed`×1, `Kharvurn-specific`×1 · slug: `kharvurn`×5 | The Kharvurn (The Velakhar Fleet) // Relationship to the Other Pillars ×15; The Kharvurn (The Velakhar Fleet) // The Lan-kary Fleet ×9; The Kharvurn (The Velakhar Fleet) // Overview ×6; The Kharvurn (The Velakhar Fleet) // FTL & Operational Character ×5; The Soren-en System // Interior — The Waist City, Belly Hubs, and Transit ×5; Velakhar Places // Cities, Institutions, and Sites ×5; **+33 more — Appendix A** |
| **Kharvurn-en** | Kharvurn rank 7; commodore | Attested | n | DICTIONARY | 4 | 0 | 0 | `Kharvurn-en`×4 | The Kharvurn (The Velakhar Fleet) // Structure & Ranks ×2; Captain Renn Vesari Olethan // How The Other Pillars See Him; The Kharvurn (The Velakhar Fleet) // Authority & Selection |
| **Kharvurn-thuun** | Kharvurn rank 9; Fleet Admiral | Attested | n | DICTIONARY | 31 | 0 | 4 | `Kharvurn-thuun`×20, `Kharvurn-thuun's`×7, `KHARVURN-THUUN`×3, `KHARVURN-THUUN'S`×1 | The Kharvurn (The Velakhar Fleet) // Authority & Selection ×5; The Kharvurn (The Velakhar Fleet) // The Young Captain Everyone Is Watching (Renn) ×3; Saa // What She Has Been Doing (1,200 Andromeda years of work) ×2; The Kharvurn (The Velakhar Fleet) // Structure & Ranks ×2; Velakhar Places // Cities, Institutions, and Sites ×2; Therrad // Sites & Institutions ×2; **+15 more — Appendix A** |
| **kheld** | to hide; to conceal | Common | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **kherth** | to pronounce; to give the word. As a noun, an order given, a ruling | High | n., v | DICTIONARY | 0 | 0 | 0 | — | — |
| **kho** | that; out there; beyond the line; not ours | Grammatical | part | DICTIONARY | 0 | 0 | 0 | — | — |
| **khu** | alongside; in company with. Of a person, never of a thing | Grammatical | part | DICTIONARY | 0 | 0 | 0 | — | — |
| **ko** | inferred. Nobody saw it; this is what the ground says | Grammatical | part | DICTIONARY | 0 | 0 | 0 | — | — |
| **kolth** | the head | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **korth** | the pyre-rite. As a verb, to burn | High. Attested | n., v | DICTIONARY | 3 | 0 | 1 | `korth`×3 | Valkry — The Velakhar Tongue // The Register Ladder ×2; Valkry — The Velakhar Tongue // The Phrases That Appear |
| **korthnoth** | the burn-night; the night after a pyre | — | n | GRAMMAR 4.5 and Open questions — not in DICTIONARY | 0 | 0 | 0 | — | — |
| **korv-** | no source | Attested | stem | DICTIONARY | 1 | 0 | 1 | `korv-`×1 | Valkry — The Velakhar Tongue // Open — the Author's |
| **Korven** | the Korven; the Velakhar engineering pillar | Attested | n | DICTIONARY | 152 | 7 | 31 | `Korven`×126, `KORVEN`×10, `Korven's`×8, `Korven-built`×2, `Korven-Marthar`×1, `Korven-Worked`×1, `Korven-developed`×1, `Korven-made`×1, `Korven-trained`×1, `first-Korven`×1 · slug: `korven`×7 | The Korven (The Makers) // Relationship to the Other Pillars ×14; The Marthar (The Military) // Visual Identity ×6; The Kharvurn (The Velakhar Fleet) // Origin & History ×6; The Leadership // Relationship to the Other Pillars ×5; The Marthar (The Military) // Tech (Marthar Signature Systems) ×5; Therrad // Sites & Institutions ×5; **+58 more — Appendix A** |
| **Korvuun** | a Korven master running his own workshop | Attested | n | DICTIONARY | 23 | 0 | 1 | `Korvuun`×22, `KORVUUN`×1 | The Korven (The Makers) // Authority & Selection ×7; The Korven (The Makers) // Tiers (Informal — Not Ranks) ×6; The Korven (The Makers) // Visual Identity ×2; Captain Renn Vesari Olethan // His Cruiser; Captain Renn Vesari Olethan // How The Other Pillars See Him; Valkry — The Velakhar Tongue // The Sacred Word; **+5 more — Appendix A** |
| **Korvuun-en** | First Maker; head of the Korven | Attested | n | DICTIONARY | 16 | 0 | 3 | `Korvuun-en`×9, `KORVUUN-EN`×4, `Korvuun-en's`×3 | The Korven (The Makers) // Authority & Selection ×4; The Korven (The Makers) // Relationship to the Other Pillars ×3; The Korven (The Makers) // Overview ×2; Captain Renn Vesari Olethan // How The Other Pillars See Him; The Korven (The Makers) // Tiers (Informal — Not Ranks); The Korven (The Makers) // Visual Identity; **+4 more — Appendix A** |
| **Korv-walker** | bipedal and quadrupedal combat frames, squad-support up to house-sized | — | equipment | bible only — DICTIONARY names it under `korv-` and gives it no entry | 8 | 0 | 1 | `Korv-walkers`×5, `Korv-walker`×2, `KORV-WALKERS`×1 | The Marthar (The Military) // Tech (Marthar Signature Systems) ×4; Valkry — The Velakhar Tongue // Open — the Author's; The Marthar (The Military) // Relationship to the Other Pillars; The Marthar (The Military) // Open Items & Threads; The Korven (The Makers) // Origin & History |
| **kurd** | stone | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **la** | at; in; on; and in time, during | Grammatical | part | DICTIONARY | 0 | 0 | 0 | — | — |
| **lan** | nine <br>*the numeral only; every other hit of the string sits inside Lan-kar or Lan-kary* | Attested | num | DICTIONARY | 1 | 0 | 0 | `lan`×1 | Valkry — The Velakhar Tongue // Open — the Author's |
| **Lan-kar** | one of the Nine; the augmented commander of an Order | Attested | n | DICTIONARY | 152 | 11 | 54 | `Lan-kar`×123, `LAN-KAR`×21, `Lan-kar's`×8 · slug: `lan-kar-tbd`×8, `lan-kar`×3 | The Kharvurn (The Velakhar Fleet) // The Lan-kary Fleet ×12; The Lan-kary & The Lan-kar (The Augmented Elite) // Overview ×12; The Lan-kary & The Lan-kar (The Augmented Elite) // The Two Tiers — Lan-kar & Lan-kary ×8; The Lan-kary & The Lan-kar (The Augmented Elite) // Timing — The Project Within The Institutionalization ×7; The Lan-kary & The Lan-kar (The Augmented Elite) // Devansh's Relationship to the Lan-kar (Lock) ×6; The Lan-kary & The Lan-kar (The Augmented Elite) // Open Items & Threads ×6; **+65 more — Appendix A** |
| **Lan-kary** | the Lan-kary; the augmented elite as one body | High. Attested | n | DICTIONARY | 171 | 14 | 61 | `Lan-kary`×153, `LAN-KARY`×16, `Lan-kary's`×2 · slug: `lan-kary`×14 | The Kharvurn (The Velakhar Fleet) // The Lan-kary Fleet ×14; The Lan-kary & The Lan-kar (The Augmented Elite) // Overview ×9; The Lan-kary & The Lan-kar (The Augmented Elite) // The Two Tiers — Lan-kar & Lan-kary ×9; The Velakhar (placeholder name) // The Lan-kary — The Augmented Elite ×8; The Marthar (The Military) // Relationship to the Other Pillars ×7; The Vaeltharn (The Temple) // Structure ×5; **+77 more — Appendix A** |
| **lankary** | the entry id of the Lan-kary entry; the parent id of the nine Orders and of Bone Steel | — | id | structural only — not a word | 0 | 11 | 6 | slug: `lankary`×11 | — |
| **larkh** | a river; moving water | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **larth** | water | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **lavh** | the ear | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **lekh** | the hand | High | n | DICTIONARY | 0 | 0 | 1 | — | — |
| **lekhskath** | a thing written by hand; a personal hand — a name on a Lock's stock, a Vaelkar's red line on his own robe | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **lo** | that — joins a clause to a verb or a noun | Grammatical | part | DICTIONARY | 0 | 0 | 0 | — | — |
| **lond** | to follow | Common | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **lorn** | fire | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **lurd** | the skin | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **ma** | all; every one of them | Grammatical | part | DICTIONARY | 0 | 0 | 0 | — | — |
| **Maad** | family name — Theven Maad, head of the Leadership | — | name | DICTIONARY — Names | 24 | 1 | 14 | `Maad's`×12, `Maad`×11, `MAAD`×1 · slug: `theven-maad`×1 | Captain Renn Vesari Olethan // How The Other Pillars See Him ×3; The Kharvurn (The Velakhar Fleet) // The Young Captain Everyone Is Watching (Renn) ×2; Saa // What She Has Been Doing (1,200 Andromeda years of work); Marthar-thuun Halix Drath // Bearing; Marthar-thuun Halix Drath // On the Sevhar; Valkry — The Velakhar Tongue // Names; **+15 more — Appendix A** |
| **mald** | a spouse; the sworn partner, husband or wife | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **Maren** | Maren 3 — the older Korven industrial heart | — | name | DICTIONARY — Names | 35 | 3 | 17 | `Maren`×29, `MAREN`×6 · slug: `maren`×3 | The Korven (The Makers) // Origin & History ×5; Maren 3 // History ×4; Maren 3 // Cultural Significance ×4; Therrad // Sites & Institutions ×3; The Korven (The Makers) // Structure ×2; Velakhar Places // Systems ×2; **+15 more — Appendix A** |
| **Marlock** | the Marthar’s bonded exoskeleton | — | equipment | DICTIONARY rules it Imperial Standard, not Valkry | 37 | 2 | 7 | `Marlock`×19, `MARLOCK`×4, `Marlocks`×4, `Marlock's`×3, `MARLOCKS`×2, `Marlock-to-Marlock`×2, `MARLOCK-INTEGRATED`×1, `Marlock-augmented`×1, `Marlock-grade`×1 · slug: `marlock`×2 | The Marthar (The Military) // Visual Identity ×12; The Marthar (The Military) // Tech (Marthar Signature Systems) ×8; Marthar-thuun Halix Drath // Visual Identity ×2; The Marthar (The Military) // Structure ×2; The Marthar (The Military) // Open Items & Threads ×2; The Korven (The Makers) // Open Items & Threads ×2; **+9 more — Appendix A** |
| **marth** | the line; the battle-line; rank | High. Attested | n | DICTIONARY | 1 | 0 | 0 | `marth`×1 | Valkry — The Velakhar Tongue // The Phrases That Appear |
| **marth-** | the line | Attested | stem | DICTIONARY | 2 | 0 | 2 | `marth-`×2 | The Marthar (The Military) // Ranks ×2 |
| **Marthar** | the Marthar; the Velakhar military pillar. Also a line-fortress, a great wall | High. Attested | n | DICTIONARY | 178 | 7 | 49 | `Marthar`×141, `Marthar's`×23, `MARTHAR`×9, `Korven-Marthar`×1, `MARTHARS`×1, `Marthar-attached`×1, `Marthar-recruited`×1, `Marthar-trained`×1 · slug: `marthar`×7 | The Marthar (The Military) // Relationship to the Other Pillars ×19; The Marthar (The Military) // Origin & History ×11; The Marthar (The Military) // Structure ×8; The Kharvurn (The Velakhar Fleet) // Relationship to the Other Pillars ×7; The Leadership // Relationship to the Other Pillars ×6; The Vaeltharn (The Temple) // Relationship to the Other Pillars ×6; **+64 more — Appendix A** |
| **Marthar-en** | Marthar rank 7; battalion or regimental commander | Attested | n | DICTIONARY | 3 | 0 | 1 | `Marthar-en`×2, `MARTHAR-EN`×1 | Valkry — The Velakhar Tongue // Names; The Marthar (The Military) // Structure; The Marthar (The Military) // Ranks |
| **Marthar-kar** | Marthar rank 8; field-general, commanding a sector force | Attested | n | DICTIONARY | 7 | 0 | 2 | `Marthar-kar`×5, `MARTHAR-KAR`×1, `Marthar-kar's`×1 | The Marthar (The Military) // Structure ×2; Marthar-thuun Halix Drath // Personal Life; The Marthar (The Military) // Authority & Selection; The Marthar (The Military) // Ranks; The Marthar (The Military) // Relationship to the Other Pillars; Nomai // Character |
| **Marthar-thuun** | Marthar rank 9; Lord of the Line | Attested | n | DICTIONARY | 29 | 1 | 10 | `Marthar-thuun`×23, `MARTHAR-THUUN`×3, `Marthar-thuun's`×3 · slug: `marthar-thuun`×1 | The Kharvurn (The Velakhar Fleet) // Authority & Selection ×4; The Marthar (The Military) // Structure ×3; Marthar-thuun Halix Drath // Visual Identity ×2; The Marthar (The Military) // Ranks ×2; The Marthar (The Military) // Open Items & Threads ×2; The Sevhar // The Four Voices ×2; **+14 more — Appendix A** |
| **Marthar-vurn** | Kharvurn rank 8; admiral | Attested | n | DICTIONARY | 4 | 0 | 1 | `Marthar-vurn`×4 | The Kharvurn (The Velakhar Fleet) // Structure & Ranks ×2; Captain Renn Vesari Olethan // How The Other Pillars See Him; The Kharvurn (The Velakhar Fleet) // Authority & Selection |
| **Marthuun** | Marthar rank 5; lieutenant, line-officer | Attested | n | DICTIONARY | 4 | 0 | 5 | `Marthuun`×3, `MARTHUUN`×1 | The Marthar (The Military) // Ranks ×2; Valkry — The Velakhar Tongue // The Sacred Word; The Marthar (The Military) // Structure |
| **Marthuunvurn** | Kharvurn rank 5; lieutenant | Attested | n | DICTIONARY | 1 | 0 | 1 | `Marthuunvurn`×1 | The Kharvurn (The Velakhar Fleet) // Structure & Ranks |
| **me** | by means of. Of a thing used, never of a person <br>*no Valkry use in the bible; the 1 prose hit of the string is the English pronoun* | Grammatical | part | DICTIONARY | 0 | 0 | n/a | — | — |
| **melk** | daughter | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **merk** | the right | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **mern** | mother | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **mesh** | salt | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **mo** | the order you are asking for. Between equals, and from anyone to the Quiet | Grammatical | part | DICTIONARY | 0 | 0 | 1 | — | — |
| **molk** | the void; the deep between stars | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **molth** | to weep. As a noun, grief | Common | n., v | DICTIONARY | 0 | 0 | 0 | — | — |
| **mu** | none; not one | Grammatical | part | DICTIONARY | 0 | 0 | 0 | — | — |
| **mulk** | to hear; to listen | Common | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **murth** | the mouth | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **-n** | a state. Dead; do not build with it | Attested | suf | DICTIONARY | 0 | 0 | 0 | — | — |
| **na** | now; ongoing | Grammatical. Attested | part | DICTIONARY | 4 | 0 | 2 | `na`×4 | Valkry — The Velakhar Tongue // The Register Ladder ×3; Valkry — The Velakhar Tongue // The Phrases That Appear |
| **nakh** | a name in the ordinary sense; what a man is called | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **nalk** | a road; a path | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **nalth** | white | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **nard** | pain | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **ne** | no | Grammatical | part | DICTIONARY | 0 | 0 | 0 | — | — |
| **nek** | to refuse; to deny. Nek. is the flat refusal a man gives an order he will not carry | Common | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **nelk** | the eye | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **nerk** | to read. As a noun, a reading; a written thing | Common | n., v | DICTIONARY | 0 | 0 | 0 | — | — |
| **nerth** | to think; to turn a thing over | High | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **nhar** | the enemy; the Choir. So absolute it became their proper name | High. Attested | n | DICTIONARY | 1 | 0 | 1 | `Nhar`×1 | Valkry — The Velakhar Tongue // The Phrases That Appear |
| **nhargan** | enemy-blood; the accusation of taint | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **nharvhen** | a world the enemy holds | High. Attested | n | DICTIONARY | 0 | 0 | 1 | — | — |
| **nharvol** | enemy-voice; said of a man who sings | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **nold** | to sit | Common | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **nolk** | to trade; to barter | Common | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **nolth** | a year | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **Nomai** | Velakhar frontier outpost planet; the Nomai wall | — | name | DICTIONARY — Names | 14 | 2 | 6 | `Nomai`×11, `Nomai's`×2, `NOMAI`×1 · slug: `nomai`×2 | Nomai // Open Items ×4; Nomai // Character ×3; Nomai // Overview ×2; Valkry — The Velakhar Tongue // Names; The Vaeltharn (The Temple) // Structure; Velakhar Places // Planets; **+2 more — Appendix A** |
| **norr** | seven | Attested | num | DICTIONARY | 0 | 0 | 0 | — | — |
| **noth** | night | High. Attested | n | DICTIONARY | 1 | 0 | 1 | `noth`×1 | The Kharvurn (The Velakhar Fleet) // Visual Identity, Culture & Life Aboard |
| **noth-** | night | Attested | stem | DICTIONARY | 0 | 0 | 0 | — | — |
| **Nothkar** | Nothkar-class patrol corvette | Attested | n | DICTIONARY | 1 | 0 | 1 | `NOTHKAR-class`×1 | The Kharvurn (The Velakhar Fleet) // Ship Classes |
| **Nothkhar** | the night-kin; the Kharvurn's sailors on long deep-sector tours | Common. Attested | n | DICTIONARY | 1 | 0 | 3 | `NOTHKHAR`×1 | The Kharvurn (The Velakhar Fleet) // Visual Identity, Culture & Life Aboard |
| **nothskar** | dawn; and the end of a watch | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **nothvad** | dusk | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **Nothvurn** | Nothvurn-class small-mission craft | Attested | n | DICTIONARY | 2 | 0 | 1 | `NOTHVURN-class`×1, `Nothvurn-class`×1 | The Kharvurn (The Velakhar Fleet) // Ship Classes; The Kharvurn (The Velakhar Fleet) // Open Items & Threads |
| **nu** | not | Grammatical. Attested | part | DICTIONARY | 0 | 0 | 1 | — | — |
| **nu-** | un-; the lack of | Attested | pref | DICTIONARY | 0 | 0 | 1 | — | — |
| **nugan** | a green recruit; the un-bled, the un-sworn | Common. Attested | n | DICTIONARY | 1 | 0 | 1 | `nugan`×1 | Valkry — The Velakhar Tongue // The Register Ladder |
| **nugelk** | not-knowing; a fool | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **nukelk** | one who refused the banner. Said of a world more often than of a man | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **nukend** | one under seal; a locked door in his own life | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **nukhar** | not-kin: an alien, an Imperial, a refugee, any outsider at all | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **nukharvhen** | a world held by outsiders generally, where nharvhen is specifically one the Choir hold | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **nulekh** | handless; useless with his gear, and literal of a man who has lost one | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **nulth** | hunger | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **nurd** | metal; iron | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **nurkh** | to fall | Common | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **nusarn** | the nameless; one struck out of the recitation | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **nusath** | unseen; the condition of not being found | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **nusketh** | never | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **nutond** | a lie | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **nuvesh** | no watch; he did not stand | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **Olvar** | an invented family name, worked as an example of a name ending in -var | — | name | GRAMMAR 4.12 — example only | 0 | 0 | 0 | — | — |
| **or-** | undone; reversed | Attested | pref | DICTIONARY | 0 | 0 | 0 | — | — |
| **ordren** | the risen tainted dead — the dead the Quiet did not take. Thrown at a person, the worst naming in the language | High. Attested | n | DICTIONARY | 2 | 0 | 1 | `Ordren`×2 | Valkry — The Velakhar Tongue // The Register Ladder; Valkry — The Velakhar Tongue // The Phrases That Appear |
| **Osari** | the spacer name for Ossarai-Vhen | — | name | DICTIONARY — Names | 6 | 1 | 1 | `Osari`×4, `OSARI`×2 · slug: `osari`×1 | Ossarai-Vhen // Overview ×2; Valkry — The Velakhar Tongue // Names; Book One — The Kidnap Arc // Group A — Alia's People; Book One — The Kidnap Arc // Emotional Spine (DRAFT); Ossarai-Vhen // (subtitle) |
| **Ossarai** | the name element in Ossarai-Vhen, the world of Ossarai | — | name | DICTIONARY — Names | 2 | 0 | 2 | `Ossarai`×2 | Valkry — The Velakhar Tongue // Names ×2 |
| **Ossarai-Vhen** | abandoned ruin-world in the uncharted alien sector | — | name | DICTIONARY — Names | 16 | 2 | 11 | `Ossarai-Vhen`×14, `OSSARAI-VHEN`×2 · slug: `ossarai-vhen`×2 | Book One — The Kidnap Arc // Group A — Alia's People ×5; Valkry — The Velakhar Tongue // Names ×2; Book One — The Kidnap Arc // Emotional Spine (DRAFT) ×2; Ossarai-Vhen // Overview ×2; Ossarai-Vhen // The Voice ×2; Ossarai-Vhen // (entry name); **+2 more — Appendix A** |
| **Othen** | Korven workshop surname; the Othen Institute on Maren 3 | — | name | DICTIONARY — Names | 18 | 1 | 6 | `Othen`×15, `OTHEN`×3 · slug: `othen-institute`×1 | The Korven (The Makers) // The Two Universities ×4; The Korven (The Makers) // Structure ×2; Maren 3 // Cultural Significance ×2; Maren 3 // Open Items ×2; Valkry — The Velakhar Tongue // Names; The Korven (The Makers) // Open Items & Threads; **+6 more — Appendix A** |
| **rakh** | a wound; an open wound | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **ralk** | to lift | Common | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **rekh** | to speak, to give the word — the pre-rebuild high verb, re-coined as `kherth` | — | v | GRAMMAR, Open questions — retired by DICTIONARY | 0 | 0 | 0 | — | — |
| **relk** | a cord | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **relth** | light | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **Renn** | birth name from Yomadden 4 — Captain Renn Vesari Olethan | — | name | DICTIONARY — Names | 31 | 3 | 14 | `Renn`×27, `RENN`×2, `Renn's`×2 · slug: `renn`×2, `renn-vesari-olethan`×1 | Captain Renn Vesari Olethan // Saa and Devansh ×6; Captain Renn Vesari Olethan // How The Other Pillars See Him ×5; The Kharvurn (The Velakhar Fleet) // The Young Captain Everyone Is Watching (Renn) ×4; Yomadden 4 // Renn's Origin & Devansh's Involvement ×4; The Kharvurn (The Velakhar Fleet) // Open Items & Threads ×2; Saa // What She Has Been Doing (1,200 Andromeda years of work); **+9 more — Appendix A** |
| **Renth** | an invented family name, worked as an example of the hard-cluster stratum | — | name | GRAMMAR 4.12 — example only | 0 | 0 | 0 | — | — |
| **Reskar** | a Korven workshop surname | — | name | DICTIONARY — Names | 3 | 0 | 1 | `Reskar`×3 | Valkry — The Velakhar Tongue // Names; The Korven (The Makers) // Structure; The Korven (The Makers) // Open Items & Threads |
| **rolk** | to send | Common | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **rond** | to count | Common | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **rulk** | smoke | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **rulth** | anger | Common | n | DICTIONARY | 1 | 0 | 0 | `rulth`×1 | Valkry — The Velakhar Tongue // How It Sounds |
| **sa** | he; she; it; they. Valkry does not gender the third person | Attested | pron | DICTIONARY | 0 | 0 | 0 | — | — |
| **sald** | to sell; to hand over; to give up a thing that was not yours to give | Common | v | DICTIONARY | 0 | 0 | 1 | — | — |
| **saldkar** | a seller; one who would hand his own across | Common | n | DICTIONARY | 0 | 0 | 1 | — | — |
| **sarn** | a name — the thing recited, engraved inside the Marlock, embroidered on the prayer-cloth, burned into the Register and cut into a mask. As a verb, to name | High | n., v | DICTIONARY | 0 | 0 | 1 | — | — |
| **sarnkorth** | the burning of a name — into a marker, into a pyre-list, into the Register | High | n., v | DICTIONARY | 0 | 0 | 0 | — | — |
| **sarnthar** | a name-hold: the inner plate of a Marlock, a carved seat in the Silence Hall, any surface that holds names | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **sarnvesh** | the recitation; the daily keeping of the dead names | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **sarth** | a scar | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **sath** | to see; to look at | Common | v | DICTIONARY | 0 | 0 | 1 | — | — |
| **sathkar** | a scout; a lookout | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **sav** | six | Attested | num | DICTIONARY | 0 | 0 | 0 | — | — |
| **sekh** | the sekh rite. As a verb, to silence — to put down the risen dead | Sacred. Attested | n., v | DICTIONARY | 5 | 0 | 0 | `sekh`×5 | Valkry — The Velakhar Tongue // The Register Ladder; The Vaeltharn (The Temple) // Ranks; The Vaeltharn (The Temple) // Visual Identity; The Vaeltharn (The Temple) // Relationship to the Other Pillars; The Marthar (The Military) // Relationship to the Other Pillars |
| **selk** | a mark; a sigil; a maker's mark | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **Sev** | the address form of Sevkar and Sevvurn. Not available to Sevthuun | Attested | n | DICTIONARY | 4 | 0 | 1 | `Sev`×4 | The Marthar (The Military) // Ranks ×2; The Kharvurn (The Velakhar Fleet) // Structure & Ranks ×2 |
| **sev-** | the kept; the watch kept over soldiers | Attested | stem | DICTIONARY | 1 | 0 | 5 | `sev-`×1 | The Marthar (The Military) // Ranks |
| **sevh** | the kept. As a verb, to keep, to hold. Cut into the right-hand statue at the Fall as SEVH | Common. Attested | n., v | DICTIONARY | 1 | 0 | 2 | `sevh`×1 | Valkry — The Velakhar Tongue // The Register Ladder |
| **Sevhar** | the Sevhar; the ruling council of the four pillar-heads. Also the Sevhar Pulse | Attested | n | DICTIONARY | 80 | 4 | 36 | `Sevhar`×68, `SEVHAR`×7, `Sevhar's`×4, `Sevhar-adjacent`×1 · slug: `sevhar`×4 | The Inquisition // The Hand — head of the Inquisition ×6; The Inquisition // The Temple & the Apparatus Around It ×5; The Kharvurn (The Velakhar Fleet) // Authority & Selection ×4; The Leadership // Open Items & Threads ×3; The Sevhar // Overview ×3; The Sevhar // Powers & the Dukhar ×3; **+42 more — Appendix A** |
| **Sevkar** | Marthar rank 4; squad sergeant. Addressed as Sev | Attested | n | DICTIONARY | 6 | 0 | 3 | `Sevkar`×5, `SEVKAR`×1 | Marthar-thuun Halix Drath // Origin & Career; Valkry — The Velakhar Tongue // The Register Ladder; The Marthar (The Military) // Structure; The Marthar (The Military) // Ranks; The Marthar (The Military) // Tech (Marthar Signature Systems); The Kharvurn (The Velakhar Fleet) // Structure & Ranks |
| **Sevthuun** | Marthar rank 6; captain. Never shortened | Attested | n | DICTIONARY | 8 | 0 | 3 | `Sevthuun`×6, `SEVTHUUN`×1, `Sevthuun's`×1 | Marthar-thuun Halix Drath // The Secret (writer eyes only) ×3; The Marthar (The Military) // Ranks ×3; Marthar-thuun Halix Drath // Origin & Career; The Marthar (The Military) // Structure |
| **Sevthuunvurn** | Kharvurn rank 6; captain | Attested | n | DICTIONARY | 9 | 0 | 2 | `Sevthuunvurn`×8, `Sevthuunvurn's`×1 | The Kharvurn (The Velakhar Fleet) // The Lan-kary Fleet ×5; Captain Renn Vesari Olethan // What He Is; Captain Renn Vesari Olethan // Visual Identity; The Kharvurn (The Velakhar Fleet) // Structure & Ranks; The Kharvurn (The Velakhar Fleet) // Visual Identity, Culture & Life Aboard |
| **Sevvurn** | Kharvurn rank 4; ensign. Addressed as Sev | Attested | n | DICTIONARY | 2 | 0 | 0 | `Sevvurn`×2 | The Kharvurn (The Velakhar Fleet) // Structure & Ranks ×2 |
| **sho** | future; not-yet | Grammatical. Attested | part | DICTIONARY | 2 | 0 | 3 | `Sho`×2 | Valkry — The Velakhar Tongue // The Phrases That Appear ×2 |
| **shurn** | the Empire; the Cindrel Imperium | High, ancient | n | DICTIONARY | 0 | 0 | 1 | — | — |
| **shurneth** | of the Empire; Imperial | High | gen | DICTIONARY | 0 | 0 | 0 | — | — |
| **Shurnhesh** | the Abandonment — what the Empire did when the Navigators were pulled | High | n | DICTIONARY | 0 | 0 | 1 | — | — |
| **shurnkar** | an Imperial; a man of the Empire. Turned on a Velakhar: he signs, he files, he walks away | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **shurnsald** | the Empire-sale: abandoning people to save cost, and the man who does it | High | n | DICTIONARY | 0 | 0 | 1 | — | — |
| **shurnvhen** | an Imperial world | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **skar** | to stop | High. Attested | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **skath** | to cut; to inscribe | Common | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **sketh** | always; without end. Emphatic only — the habitual is already the unmarked clause | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **so** | if <br>*no Valkry use in the bible; the 78 prose hits of the string are the English conjunction* | Grammatical | part | DICTIONARY | 0 | 0 | n/a | — | — |
| **sord** | the sky | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **Soren-en** | the Velakhar civic and political capital — the system and its megastructure | — | name | DICTIONARY — Names | 95 | 7 | 96 | `Soren-en`×72, `SOREN-EN`×11, `Soren-en's`×10, `soren-en-system`×2 · slug: `soren-en`×4, `soren-en-system`×3 | The Soren-en System // The Gate Network — In-System + One External ×10; The Marthar (The Military) // Structure ×6; The Kharvurn (The Velakhar Fleet) // FTL & Operational Character ×6; The Soren-en System // Interior — The Waist City, Belly Hubs, and Transit ×5; Velakhar Places // Planets ×5; Velakhar Places // Cities, Institutions, and Sites ×5; **+34 more — Appendix A** |
| **sorkh** | a rite | Sacred | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **sorth** | red | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **soth** | to heal; to tend | Common | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **sothkar** | a medic; the line's healer | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **su** | from; out of; since | Grammatical | part | DICTIONARY | 0 | 0 | 0 | — | — |
| **sulk** | to drink. As a noun, a drink | Common | n., v | DICTIONARY | 0 | 0 | 0 | — | — |
| **sulth** | wind | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **surk** | to sleep. As a noun, sleep | Common | n., v | DICTIONARY | 0 | 0 | 0 | — | — |
| **ta** | the order you are answerable for. Downward through a chain | Grammatical | part | DICTIONARY | 0 | 0 | 0 | — | — |
| **tark** | the ground; earth underfoot | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **te** | is — stands as. The spoken copula | Grammatical | part | DICTIONARY | 0 | 0 | 0 | — | — |
| **tekh** | to speak; to say | Common | v | DICTIONARY | 0 | 0 | 1 | — | — |
| **telk** | a child; any child, one's own or not | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **tesh** | three | Attested | num | DICTIONARY | 0 | 0 | 0 | — | — |
| **Tessen** | given name — Tessen Drath | — | name | DICTIONARY — Names | 3 | 0 | 3 | `Tessen`×2, `TESSEN`×1 | Marthar-thuun Halix Drath // The Droid; Marthar-thuun Halix Drath // Personal Life; Valkry — The Velakhar Tongue // Names |
| **tha** | yes | Grammatical | part | DICTIONARY | 0 | 0 | 0 | — | — |
| **thalk** | the foot | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **thand** | cold, as a state | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **-thar** | a seat; a holding | Attested | suf | DICTIONARY | 0 | 0 | 0 | — | — |
| **thar** | held ground; a fortress; a position | High. Attested | n | DICTIONARY | 2 | 0 | 1 | `thar`×2 | Valkry — The Velakhar Tongue // The Register Ladder; Valkry — The Velakhar Tongue // On the Page |
| **Tharen** | a sector-governor; the Leadership's governing tier | Attested | n | DICTIONARY | 17 | 1 | 3 | `Tharen`×13, `THAREN`×2, `Tharens`×2 · slug: `tharen`×1 | The Leadership // Structure ×4; The Leadership // Relationship to the Other Pillars ×3; The Leadership // Ranks ×2; The Leadership // Visual Identity ×2; Valkry — The Velakhar Tongue // The Register Ladder; Valkry — The Velakhar Tongue // Names; **+4 more — Appendix A** |
| **Tharven** | the Tharven; the Korven's isolated-world division, the Outer Forges | Attested | n | DICTIONARY | 5 | 1 | 2 | `Tharven`×3, `THARVEN`×1, `Tharven's`×1 · slug: `tharven`×1 | The Korven (The Makers) // The Two Classified Divisions ×2; Valkry — The Velakhar Tongue // Open — the Author's; The Korven (The Makers) // Origin & History; The Korven (The Makers) // Open Items & Threads |
| **Tharvurn** | Tharvurn-class dreadnought | Attested | n | DICTIONARY | 4 | 0 | 1 | `Tharvurn-class`×2, `THARVURN-class`×1, `Tharvurn`×1 | The Kharvurn (The Velakhar Fleet) // Visual Identity, Culture & Life Aboard ×2; The Kharvurn (The Velakhar Fleet) // Ship Classes; The Kharvurn (The Velakhar Fleet) // Open Items & Threads |
| **thelk** | cloth | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **thend** | to give; to hand across | Common | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **Therrad** | habitable planet of the Soren-en System; Marthar, Kharvurn and Korven headquarters | — | name | DICTIONARY — Names | 78 | 5 | 42 | `Therrad`×60, `THERRAD`×9, `Therrad's`×8, `Therrad-based`×1 · slug: `therrad`×5 | The Marthar (The Military) // Structure ×6; The Korven (The Makers) // The Two Universities ×5; Velakhar Places // Cities, Institutions, and Sites ×4; The Marthar (The Military) // The Fall — The Marthar Sacred Ground ×3; Velakhar Places // Planets ×3; Therrad // Sites & Institutions ×3; **+40 more — Appendix A** |
| **Theven** | given name — Theven Maad | — | name | DICTIONARY — Names | 25 | 1 | 14 | `Theven`×23, `THEVEN`×1, `theven`×1 · slug: `theven-maad`×1 | Captain Renn Vesari Olethan // How The Other Pillars See Him ×3; The Kharvurn (The Velakhar Fleet) // The Young Captain Everyone Is Watching (Renn) ×2; [openItems] // (openItems) ×2; Saa // What She Has Been Doing (1,200 Andromeda years of work); Marthar-thuun Halix Drath // Bearing; Marthar-thuun Halix Drath // On the Sevhar; **+15 more — Appendix A** |
| **thevh** | a sibling, brother or sister | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **tho** | when | Grammatical | part | DICTIONARY | 0 | 0 | 0 | — | — |
| **thokh** | to shut; to close | Common | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **thulk** | to eat. As a noun, a meal, a ration | Common | n., v | DICTIONARY | 0 | 0 | 0 | — | — |
| **thurd** | the hull | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **thurk** | to hate | Common | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **-thuun** | an office; lordship | Attested | suf | DICTIONARY | 3 | 0 | 1 | `-thuun`×3 | The Marthar (The Military) // Ranks ×2; Valkry — The Velakhar Tongue // The Sacred Word |
| **to** | you <br>*the pronoun only; the raw string returns 1,216 prose hits, of which these 2 are Valkry* | Attested | pron | DICTIONARY | 2 | 0 | n/a | `to`×2 | Valkry — The Velakhar Tongue // The Phrases That Appear ×2 |
| **tolk** | an elder; a senior of the line; the one the names are recited to. Also how the language says old of a person | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **tond** | a word; a thing said | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **tor** | a dug pit; a grave | High. Attested | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **torkh** | to throw | Common | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **Torvurn** | Torvurn-class frigate | Attested | n | DICTIONARY | 1 | 0 | 1 | `TORVURN-class`×1 | The Kharvurn (The Velakhar Fleet) // Ship Classes |
| **tovh** | a friend | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **tu** | few; not enough of them | Grammatical | part | DICTIONARY | 0 | 0 | 0 | — | — |
| **tulk** | to pull | Common | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **-uun** | an office. The older form of -thuun | Attested | suf | DICTIONARY | 0 | 0 | 0 | — | — |
| **vad** | to come | High. Attested | v | DICTIONARY | 1 | 0 | 1 | `vad`×1 | Valkry — The Velakhar Tongue // The Phrases That Appear |
| **vadkar** | a levy; a soldier from an absorbed population | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **vael** | the Quiet; sacred silence; the state the Choir cannot enter. Also the lay clipping of Vaelthuun | Sacred. Attested | n | DICTIONARY | 8 | 0 | 5 | `Vael`×4, `VAEL`×3, `vael`×1 | Valkry — The Velakhar Tongue // The Phrases That Appear ×3; Valkry — The Velakhar Tongue // The Sacred Word ×2; Valkry — The Velakhar Tongue // How It Sounds; Valkry — The Velakhar Tongue // The Register Ladder; The Marthar (The Military) // The Fall — The Marthar Sacred Ground |
| **Vaeleth** | of the Quiet | Sacred. Attested | n | DICTIONARY | 1 | 0 | 0 | `Vaeleth`×1 | Valkry — The Velakhar Tongue // The Register Ladder |
| **Vaelkar** | the keeper of the Quiet; a posting's commander-priest. Vaeltharn rank 3 | Sacred. Attested | n | DICTIONARY | 49 | 0 | 4 | `Vaelkar`×40, `VAELKAR`×6, `Vaelkar's`×3 | The Vaeltharn (The Temple) // Visual Identity ×11; The Vaeltharn (The Temple) // Structure ×6; The Vaeltharn (The Temple) // Relationship to the Other Pillars ×4; The Vaeltharn (The Temple) // Authority & Selection ×3; The Vaeltharn (The Temple) // Ranks ×3; The Marthar (The Military) // Structure ×3; **+13 more — Appendix A** |
| **vaellekh** | to bless. As a noun, a blessing | Sacred | n., v | DICTIONARY | 0 | 0 | 0 | — | — |
| **Vaeltharn** | the Vaeltharn; the Velakhar religious pillar, the Temple | Sacred. Attested | n | DICTIONARY | 90 | 4 | 22 | `Vaeltharn`×76, `Vaeltharn's`×8, `VAELTHARN`×5, `Vaeltharn-priority`×1 · slug: `vaeltharn`×4 | The Vaeltharn (The Temple) // Relationship to the Other Pillars ×10; The Vaeltharn (The Temple) // Origin & History ×5; The Marthar (The Military) // Relationship to the Other Pillars ×4; The Korven (The Makers) // Relationship to the Other Pillars ×4; The Vaeltharn (The Temple) // Overview ×3; The Vaeltharn (The Temple) // Open Items & Threads ×3; **+52 more — Appendix A** |
| **Vaelthuun** | the Quiet Lord. Priest-only in prayer, and the one word permitted a held vowel | Sacred. Attested | n | DICTIONARY | 33 | 1 | 7 | `Vaelthuun`×26, `VAELTHUUN`×5, `Vaelthuun's`×2 · slug: `vaelthuun`×1 | Valkry — The Velakhar Tongue // The Sacred Word ×3; Velakhar Places // Cities, Institutions, and Sites ×3; The Leadership // Authority & Selection ×2; The Leadership // Open Items & Threads ×2; The Vaeltharn (The Temple) // Structure ×2; The Soren-en System // Soren-en — The Megastructure ×2; **+18 more — Appendix A** |
| **vaelvesh** | to pray. As a noun, the daily prayer | Sacred | n., v | DICTIONARY | 0 | 0 | 0 | — | — |
| **Valkar** | House Valkar, the Great House whose old tongue Valkry descends from | High. Attested | n | DICTIONARY | 14 | 2 | 4 | `Valkar`×13, `Valkar's`×1 · slug: `valkar`×2 | Valkry — The Velakhar Tongue // What It Is ×5; House Nyralis // FTL & The Navigators; House Valkar // (entry name); Valkry — The Velakhar Tongue // (subtitle); Valkry — The Velakhar Tongue // The Register Ladder; Valkry — The Velakhar Tongue // Names; **+4 more — Appendix A** |
| **Valkry** | the Velakhar tongue — the Valkar manner of speaking | High. Attested | n | DICTIONARY | 41 | 2 | 31 | `Valkry`×35, `valkry`×4, `Valkry's`×1, `non-Valkry`×1 · slug: `valkry`×2 | Valkry — The Velakhar Tongue // What It Is ×4; Valkry — The Velakhar Tongue // The Register Ladder ×4; Valkry — The Velakhar Tongue // Names ×4; Valkry — The Velakhar Tongue // Where the Language Lives ×4; Valkry — The Velakhar Tongue // On the Page ×3; [openItems] // (openItems) ×3; **+17 more — Appendix A** |
| **vand** | the deck | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **-var** | no source | Attested | stem | DICTIONARY | 1 | 0 | 1 | `-var`×1 | Valkry — The Velakhar Tongue // Open — the Author's |
| **ve** | past | Grammatical. Attested | part | DICTIONARY | 0 | 0 | 1 | — | — |
| **ve'** | I; me | Attested | pron | DICTIONARY | 3 | 0 | 1 | `Ve'`×2, `ve'`×1 | Valkry — The Velakhar Tongue // How It Sounds; Valkry — The Velakhar Tongue // The Register Ladder; Valkry — The Velakhar Tongue // The Phrases That Appear |
| **Velakhar** | the Velakhar; Kin of the Quiet | High. Attested | n | DICTIONARY | 401 | 39 | 191 | `Velakhar`×328, `Velakhar's`×46, `proto-Velakhar`×4, `velakhar`×4, `VELAKHAR`×3, `Generationally-Velakhar`×2, `Velakhar-added`×2, `Velakhar-controlled`×2, `Velakhar-generated`×2, `Empire-Velakhar`×1, `Proto-Velakhar`×1, `Velakhar-held`×1, `Velakhar-manufacture`×1, `Velakhar-space`×1, `Velakhar-standard`×1, `extra-Velakhar`×1, `non-Velakhar`×1 · slug: `velakhar`×33, `velakhar-places`×4, `velakhar-adjacent`×1, `velakhar-civil-war-arc`×1 | The Kharvurn (The Velakhar Fleet) // FTL & Operational Character ×15; The Soren-en System // Interior — The Waist City, Belly Hubs, and Transit ×14; The Marthar (The Military) // Origin & History ×11; The Velakhar (placeholder name) // How the Empire Found Out ×10; [openItems] // (openItems) ×9; The Velakhar (placeholder name) // Overview ×8; **+164 more — Appendix A** |
| **veln** | a recruit; the unblooded. Marthar rank 1 | High. Attested | n | DICTIONARY | 1 | 0 | 2 | `VELN`×1 | The Marthar (The Military) // Ranks |
| **Velnvurn** | Kharvurn rank 1; seaman | Attested | n | DICTIONARY | 3 | 0 | 0 | `Velnvurn`×3 | Captain Renn Vesari Olethan // Origin & Career; Captain Renn Vesari Olethan // Visual Identity; The Kharvurn (The Velakhar Fleet) // Structure & Ranks |
| **velth** | to open | Common | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **vend** | the face | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **venth** | before; the time earlier | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **vesh** | the watch. As a verb, to keep watch, to guard, to stand. Vesh. is the acknowledgement: understood, held | High. Attested | n., v | DICTIONARY | 15 | 0 | 10 | `vesh`×10, `Vesh`×3, `VESH`×2 | Valkry — The Velakhar Tongue // The Phrases That Appear ×10; Valkry — The Velakhar Tongue // The Register Ladder ×4; The Marthar (The Military) // The Fall — The Marthar Sacred Ground |
| **Veshvurn** | Veshvurn-class capital ship | Attested | n | DICTIONARY | 3 | 0 | 1 | `Veshvurn-class`×2, `VESHVURN-class`×1 | The Kharvurn (The Velakhar Fleet) // Ship Classes; The Kharvurn (The Velakhar Fleet) // The Lan-kary Fleet; The Kharvurn (The Velakhar Fleet) // Open Items & Threads |
| **Vesh-walker** | small Korv-walkers, dog-sized quadrupeds walking with line squads | — | equipment | bible only — DICTIONARY does not mention it | 3 | 0 | 2 | `VESH-WALKERS`×1, `Vesh-walker`×1, `Vesh-walkers`×1 | The Marthar (The Military) // Tech (Marthar Signature Systems) ×2; The Marthar (The Military) // Open Items & Threads |
| **Vesren** | given name — Vesren Drath | — | name | DICTIONARY — Names | 6 | 0 | 6 | `Vesren`×5, `VESREN`×1 | Marthar-thuun Halix Drath // Open Items & Threads ×2; Marthar-thuun Halix Drath // Personal Life; Captain Renn Vesari Olethan // Open Items & Threads; Valkry — The Velakhar Tongue // Names; The Inquisition // The Temple & the Apparatus Around It |
| **vha** | to; toward; into | Grammatical | part | DICTIONARY | 0 | 0 | 0 | — | — |
| **vhakh** | to live | High | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **vhelk** | the body; a living body | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **vhen** | a world; an inhabited, settled world | High. Attested | n | DICTIONARY | 0 | 1 | 2 | slug: `vhen`×1 | — |
| **vhend** | a birth. As a verb, to be born | High | n., v | DICTIONARY | 0 | 0 | 0 | — | — |
| **vhorn** | a ship | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **vhornkhar** | a ship's company; the crew as kin | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **vo** | told. It came by voice | Grammatical | part | DICTIONARY | 0 | 0 | 0 | — | — |
| **vokh** | to want | Common | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **vol** | voice; song — the enemy's weapon. Said of a man, an accusation <br>*no Valkry use in the bible; all 6 prose hits of the string are the alien species Asari Vol* | High. Attested | n | DICTIONARY | 0 | 0 | n/a | — | — |
| **vond** | to find | Common | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **vonth** | after; the time later | High | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **vor** | four | Attested | num | DICTIONARY | 0 | 0 | 0 | — | — |
| **vorkh** | to push | Common | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **vorn** | mist; the spray-fog standing in the Fall's basin | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **vorth** | to fight. As a noun, a fight, a battle | High | n., v | DICTIONARY | 0 | 0 | 0 | — | — |
| **vulth** | the throat | Common | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **vurd** | to flee | Common | v | DICTIONARY | 0 | 0 | 0 | — | — |
| **-vurn** | of the fleet | Attested | suf | DICTIONARY | 2 | 0 | 0 | `-vurn`×2 | The Kharvurn (The Velakhar Fleet) // Structure & Ranks ×2 |
| **vurn** | dark; darkness | High. Attested | n | DICTIONARY | 0 | 0 | 0 | — | — |
| **-y** | the whole body of them, taken as one thing | High. Attested | suf | DICTIONARY | 1 | 0 | 0 | `-y`×1 | Valkry — The Velakhar Tongue // Names |
| **Yomadden** | Yomadden 4 — desert ruin-world on the far frontier | — | name | DICTIONARY — Names | 22 | 3 | 10 | `Yomadden`×22 · slug: `yomadden`×3 | Captain Renn Vesari Olethan // Visual Identity ×3; Captain Renn Vesari Olethan // Origin & Career ×2; Captain Renn Vesari Olethan // Saa and Devansh ×2; Captain Renn Vesari Olethan // Open Items & Threads ×2; Captain Renn Vesari Olethan // (subtitle); Captain Renn Vesari Olethan // What He Is; **+11 more — Appendix A** |

---

## 2. The diff against the old baseline

The baseline carried 119 words. 115 of them survive into this run. Four are gone, four more are
still in the bible but are no longer part of the language or no longer count as words, and 249
words are new. This is the record of what the rebuild did.

### 2.1 Gone or renamed

| Baseline word | What replaced it | Where the old form survives |
|---|---|---|
| `dro` — to go | **`drok`**. The dictionary pairs it with `vad`, to come, and derives `drok-helth`, a patrol, from it. | Changelog only, ×1. The bible’s live text no longer carries either form, because the rewritten `valkry` entry dropped the verb list. |
| `Marthvurn` — Kharvurn rank 5 | **`Marthuunvurn`**. The clipped `marth-` was restored to the full `Marthuun` before the fleet suffix. | Nowhere. The bible already reads `Marthuunvurn` at *The Kharvurn // Structure & Ranks*. |
| `Sevh` — ‘the kept’ | **`sevh`**, now a common noun and verb with a full entry — the kept; to keep, to hold. It is no longer a one-off from the Fall inscription. | The bible writes it `SEVH` twice, both inside the carved inscription DU DREN, DU SEVH, which is the carved register and correct. |
| `thuun` — ‘lordship’ | **`-thuun`**, filed as a suffix, with `-uun` beside it as the older form of the same office ending. | The bible writes the hyphenated `-thuun` ×3, at *The Marthar // Ranks* and in the `valkry` entry. The bare form is gone. |

Four more baseline rows are still counted here but have changed status rather than spelling:

- **`Marlock`** — the dictionary rules it Imperial Standard and not Valkry, and lists it with the Lock,
  the prayer-cloth, the Wreath and Bone Steel. The bible’s rewritten `valkry` entry says the same
  thing in the soldiers’-cant paragraph. It still runs to 37 prose appearances and it is no longer a
  Valkry word.
- **`Korv-walker`** — the dictionary names it under `korv-` and gives it no entry of its own.
- **`Vesh-walker`** — the dictionary does not mention it at all.
- **`lankary`** — the unhyphenated entry id. Structural, never prose, and not a word in the language.

### 2.2 New since

249 words. 244 are headwords or recorded names added to `DICTIONARY.md`; 5 are forms `GRAMMAR.md`
works with that the dictionary does not carry.

**Grammatical** — the particle set, which the baseline had only as seven items — 29:

`da`, `do`, `ge`, `go`, `gu`, `ha`, `he`, `ho`, `ke`, `kha`, `kho`, `khu`, `ko`, `la`, `lo`, `ma`, `me`, `mo`, `mu`, `ne`, `so`, `su`, `ta`, `te`, `tha`, `tho`, `tu`, `vha`, `vo`

**High** — the Valkar-descended stratum, the layer that takes `-eth` and the collective `-y` — 69:

`dakh`, `dalth`, `dekhnoth`, `dorn`, `dornkar`, `dralk`, `Drathskar`, `drendorn`, `drenharn`, `drenkhar`, `drenmald`, `drentolk`, `drenvad`, `drenvhen`, `drok`, `gandrath`, `gankar`, `gankherth`, `gansarn`, `gath`, `gathkhar`, `gathvhen`, `gelk`, `halth`, `harn`, `hesh`, `heshkar`, `kald`, `kalth`, `kanth`, `khald`, `kherth`, `lekh`, `mald`, `molk`, `nerth`, `nhargan`, `nharvhen`, `nharvol`, `nolth`, `nothskar`, `nothvad`, `nukhar`, `nukharvhen`, `nulekh`, `nusarn`, `nusath`, `nusketh`, `nuvesh`, `sarn`, `sarnkorth`, `sarnthar`, `sarnvesh`, `shurneth`, `Shurnhesh`, `shurnkar`, `shurnsald`, `shurnvhen`, `sketh`, `sord`, `tolk`, `venth`, `vhakh`, `vhend`, `vhorn`, `vhornkhar`, `vonth`, `vorth`, `-y`

**Common** — absorbed substrate, which never inflects — 122:

`dalk`, `daln`, `dalnkhar`, `darn`, `dekhkar`, `dolth`, `dorth`, `drensevh`, `drok-helth`, `drolk`, `dulk`, `gakh`, `gald`, `galk`, `galth`, `ganhar`, `garth`, `geld`, `gelkgath`, `gelkthend`, `gelth`, `gond`, `gorn`, `gurkh`, `gurth`, `gurthkhar`, `halk`, `hekh`, `helk`, `helth`, `hend`, `kaln`, `kelk`, `kelkvhen`, `keln`, `kelth`, `kend`, `kern`, `kernsevh`, `kheld`, `kolth`, `kurd`, `larkh`, `larth`, `lavh`, `lekhskath`, `lond`, `lorn`, `lurd`, `melk`, `merk`, `mern`, `mesh`, `molth`, `mulk`, `murth`, `nakh`, `nalk`, `nalth`, `nard`, `nek`, `nelk`, `nerk`, `nold`, `nolk`, `nugan`, `nugelk`, `nukelk`, `nukend`, `nulth`, `nurd`, `nurkh`, `nutond`, `rakh`, `ralk`, `relk`, `relth`, `rolk`, `rond`, `rulk`, `rulth`, `sald`, `saldkar`, `sarth`, `sath`, `sathkar`, `selk`, `sevh`, `skath`, `sorth`, `soth`, `sothkar`, `sulk`, `sulth`, `surk`, `tark`, `tekh`, `telk`, `thalk`, `thand`, `thelk`, `thend`, `thevh`, `thokh`, `thulk`, `thurd`, `thurk`, `tond`, `torkh`, `tovh`, `tulk`, `vadkar`, `vand`, `velth`, `vend`, `vhelk`, `vokh`, `vond`, `vorkh`, `vorn`, `vulth`, `vurd`

**Sacred** — the thin top layer, about twelve hundred years old — 3:

`sorkh`, `vaellekh`, `vaelvesh`

**High, ancient** — 1:

`shurn`

**Unmarked for register** — institution names, rank names, ship classes and bound stems — 20:

`drenn-`, `drev-`, `du-`, `-en`, `-har`, `-kar`, `-khar`, `korv-`, `marth-`, `Marthuunvurn`, `-n`, `noth-`, `nu-`, `or-`, `sev-`, `-thar`, `-thuun`, `-uun`, `-var`, `-vurn`

**In `GRAMMAR.md` only** — 5:

`drenthar`, `korthnoth`, `Olvar`, `rekh`, `Renth`

Of the 249, 16 appear in the bible as it stands: `-thuun`, `-var`, `-vurn`, `-y`, `dekhnoth`, `Drathskar`, `drenvad`, `drev-`, `hekh`, `korv-`, `marth-`, `Marthuunvurn`, `nugan`, `rulth`, `sev-`, `sevh`.
The rest are lexicon the bible has not needed yet.

### 2.3 Changed spelling, capitalisation or hyphenation

| Word | Baseline form | Now | What moved |
|---|---|---|---|
| to go | `dro` | `drok` | A consonant added. The baseline form ended on a vowel, which Rule 1 forbids of a content word; `drok` obeys it. |
| Kharvurn rank 5 | `Marthvurn` | `Marthuunvurn` | Four letters. The rank is built on the full `Marthuun`, not on a clipped `marth-`. |
| ‘the kept’ | `Sevh` | `sevh` | Capital to lowercase. It was a proper-looking one-off from an inscription; it is now an ordinary common word, and the inscription’s `SEVH` is the carved register of it. |
| ‘lordship’ | `thuun` | `-thuun` | A hyphen. It is a bound office ending and is now written as one everywhere, with `-uun` recorded as its older form. |
| the glottal stop | `Du’` / `du’` with U+2019 | `Du'` / `du'` with ASCII | Live prose has gone over to the straight apostrophe entirely. The baseline found 19 typographic apostrophes in the file, 18 of them inside the `valkry` entry; live prose now holds 7 and not one of them is on a Valkry form. The four surviving typographic glottal stops are all in the changelog, in one line, and the changelog is history. |

---

## 3. Spelling and capitalisation drift

Every word that appears in more than one form across the bible and the two reference files.
Counts are prose unless marked.

### 3.1 Nothkhar / Nothkar — still two spellings, now both ruled

- `NOTHKHAR` ×1, *The Kharvurn (The Velakhar Fleet) // Visual Identity, Culture & Life Aboard*. The
  night-kin. The entry spells the derivation out: “From Valkry noth (night) and khar (kin/host)”.
- `NOTHKAR-class` ×1, *The Kharvurn (The Velakhar Fleet) // Ship Classes*. The patrol corvettes.

The baseline flagged this as one word spelled two ways. The dictionary now carries both as separate
headwords and rules the pronunciation identical — `Nothkar` is “said noth-KAR, as `Nothkhar` is”. The
two spellings remain, three threads apart in one entry, and they are now deliberate.

### 3.2 The carved hand drops the apostrophe, and the bible is consistent about it

- With the stop: `Du'` ×6, `du'` ×4 — all in *Valkry — The Velakhar Tongue*: *// The Phrases
  That Appear* ×7, *// The Register Ladder* ×2, *// How It Sounds* ×1.
- Without: `DU` ×9 — four in the two Fall inscriptions at *Valkry // The Phrases That Appear*,
  four in the same two inscriptions at *The Marthar (The Military) // The Fall — The Marthar Sacred
  Ground*, and one at *Valkry // How It Sounds*, where the rule is stated. `du` ×1, the plural
  particle, at *The Dukhar // Overview*.

The baseline read this as drift. It is not: the rewritten `valkry` entry and GRAMMAR 4.6 both state
that the carved hand cuts the mark away and keeps the sound. The inscriptions are the only place the
stop is dropped, and that is the rule working.

What is still live: the two apostrophe characters. Live prose now uses ASCII throughout. Four
typographic glottal stops survive in one changelog line — `Du’ vesh`, `Du’ gan`, `du’ vesh`,
`du’ korth`. A future Valkry line typed with the other character is a silent change, invisible in a
read-through and visible only in a diff.

### 3.3 lankary — the structural id is unhyphenated, the prose never is

- Prose: `Lan-kary` ×155, `LAN-KARY` ×16, `Lan-kar` ×131, `LAN-KAR` ×21. Always hyphenated.
- Ids and parents: `lankary` ×11 — the entry id itself, the `parents` of all nine Orders, and the
  `parents` of *Bone Steel*.
- Tags: `lan-kary` ×14, `lan-kar` ×3, and `lan-kar-tbd` ×8, the placeholder tag on Orders II–IX.

Three spellings of one name across prose, ids and tags. The dictionary now states that the hyphen in
`Lan-kar` is frozen and that nothing crosses it — which is exactly what `lankary` does.

### 3.4 English plurals on Valkry nouns, applied to some and not others

Valkry marks plural with the particle `du` before the noun, and the dictionary adds the collective
`-y` for high words taken as one body. The bible pluralises some Valkry nouns with an English `-s`
and leaves others bare, in the same entries.

Pluralised: `Marlocks` ×4 and `MARLOCKS` ×2 · `Tharens` ×2 · `MARTHARS` ×1 · `Halvethuns` ×1 ·
`Korv-walkers` ×5 and `KORV-WALKERS` ×1 against a single `Korv-walker` ×2 · `Vesh-walkers` ×1 and
`VESH-WALKERS` ×1 against a single `Vesh-walker`.

Not pluralised, in the same positions: `Drevhar`, `Vaelkar` (49 appearances, never `Vaelkars`),
`Drennar`, `Nothkhar`, `Lan-kar`, `Lan-kary`, `Korvuun`, `Sevkar`, and `Drevathar`, which is itself
the collective of `Drevath`. `Marlock` is the heaviest of these and it is the one word in the list
the dictionary says is not Valkry at all.

### 3.5 Ship-class names still have no settled capitalisation

| Class | Forms found |
|---|---|
| Nothkar | `NOTHKAR-class`×1 |
| Torvurn | `TORVURN-class`×1 |
| Kharthar | `KHARTHAR-class`×1 |
| Ethvurn | `Ethvurn-class`×3, `ETHVURN-class`×1 |
| Veshvurn | `Veshvurn-class`×2, `VESHVURN-class`×1 |
| Nothvurn | `NOTHVURN-class`×1, `Nothvurn-class`×1 |
| Tharvurn | `Tharvurn-class`×2, `THARVURN-class`×1, `Tharvurn`×1 |

All in *The Kharvurn (The Velakhar Fleet)*, across *// Ship Classes*, *// Open Items & Threads*,
*// Visual Identity, Culture & Life Aboard* and *// The Lan-kary Fleet*. Every one of the seven is
now a dictionary headword, where all seven are title case. Three appear in the bible once each and
only in capitals; three appear twice in two different cases; `Tharvurn` appears in three.

### 3.6 The two rank ladders still present their Valkry in opposite directions

- *The Marthar (The Military) // Ranks* puts the Valkry word in capitals and the Standard gloss in
  lower case: “1. VELN — recruit”, “4. SEVKAR — squad sergeant”, “9. MARTHAR-THUUN — Lord of the Line”.
- *The Kharvurn (The Velakhar Fleet) // Structure & Ranks* reverses it — Standard in capitals, Valkry
  in title case: “1. SEAMAN — Velnvurn”, “4. ENSIGN — Sevvurn”, “9. FLEET ADMIRAL — Kharvurn-thuun”.

Nine ranks each, two opposite conventions, adjacent entries. Unchanged since the baseline.

### 3.7 Case variation inside prose, word by word

All-capitals is an emphasis convention in this bible, so most of this is house style. These are the
words carrying three or more prose forms, which is where it stops reading as emphasis:

| Word | Prose forms |
|---|---|
| Drennvar | `Drennvar`×50, `DRENNVAR`×3, `Drennvar-built`×1, `Drennvar-engineered`×1, `Drennvar-made`×1, `Drennvar-restricted`×1 |
| Drevathar | `Drevathar`×19, `DREVATHAR'S`×2, `DREVATHAR`×1 |
| Halven | `Halven`×84, `HALVEN`×5, `HALVEN'S`×1, `Halven-witnesses`×1 |
| Halvethun | `Halvethun`×47, `HALVETHUN`×6, `Halvethuns`×1 |
| kar | `kar`×4, `Kar`×2, `KAR`×1 |
| Kharvurn | `Kharvurn`×84, `KHARVURN`×8, `Generationally-Kharvurn`×1, `KHARVURN'S`×1, `Kharvurn-deployed`×1, `Kharvurn-specific`×1 |
| Kharvurn-thuun | `Kharvurn-thuun`×27, `KHARVURN-THUUN`×3, `KHARVURN-THUUN'S`×1 |
| Korven | `Korven`×134, `KORVEN`×10, `Korven-built`×2, `Korven-Marthar`×1, `Korven-Worked`×1, `Korven-developed`×1, `Korven-made`×1, `Korven-trained`×1, `first-Korven`×1 |
| Korv-walker | `Korv-walkers`×5, `Korv-walker`×2, `KORV-WALKERS`×1 |
| Marlock | `Marlock`×22, `MARLOCK`×4, `Marlocks`×4, `MARLOCKS`×2, `Marlock-to-Marlock`×2, `MARLOCK-INTEGRATED`×1, `Marlock-augmented`×1, `Marlock-grade`×1 |
| Marthar | `Marthar`×164, `MARTHAR`×9, `Korven-Marthar`×1, `MARTHARS`×1, `Marthar-attached`×1, `Marthar-recruited`×1, `Marthar-trained`×1 |
| Sevhar | `Sevhar`×72, `SEVHAR`×7, `Sevhar-adjacent`×1 |
| Soren-en | `Soren-en`×82, `SOREN-EN`×11, `soren-en-system`×2 |
| Tharen | `Tharen`×13, `THAREN`×2, `Tharens`×2 |
| Tharvurn | `Tharvurn-class`×2, `THARVURN-class`×1, `Tharvurn`×1 |
| Therrad | `Therrad`×68, `THERRAD`×9, `Therrad-based`×1 |
| Theven | `Theven`×23, `THEVEN`×1, `theven`×1 |
| vael | `Vael`×4, `VAEL`×3, `vael`×1 |
| Vaeltharn | `Vaeltharn`×84, `VAELTHARN`×5, `Vaeltharn-priority`×1 |
| Valkry | `Valkry`×36, `valkry`×4, `non-Valkry`×1 |
| Velakhar | `Velakhar`×374, `proto-Velakhar`×4, `velakhar`×4, `VELAKHAR`×3, `Generationally-Velakhar`×2, `Velakhar-added`×2, `Velakhar-controlled`×2, `Velakhar-generated`×2, `Empire-Velakhar`×1, `Proto-Velakhar`×1, `Velakhar-held`×1, `Velakhar-manufacture`×1, `Velakhar-space`×1, `Velakhar-standard`×1, `extra-Velakhar`×1, `non-Velakhar`×1 |
| vesh | `vesh`×10, `Vesh`×3, `VESH`×2 |
| Vesh-walker | `VESH-WALKERS`×1, `Vesh-walker`×1, `Vesh-walkers`×1 |

Two-form words where the capitals outnumber the title case: `DRENNAR` ×3 against `Drennar` ×1, and
`DREVATH` ×2 with no title-case form anywhere — the Council Elder rank is never written `Drevath` in
ordinary prose.

### 3.8 A lowercase slug leaking into prose

`soren-en-system` appears twice in live prose, not in a slug — *The Leadership // Open Items &
Threads* (“now developed in the dedicated soren-en-system entry”) and *Velakhar Places // Systems*
(“See soren-en-system entry”). Both are the id used as a cross-reference inside a sentence. Prose
elsewhere is `Soren-en` ×82 and `SOREN-EN` ×11.

### 3.9 Two words respelled for pronunciation

*Valkry — The Velakhar Tongue // The Sacred Word* writes “Marthuun is mar-THUN, Korvuun is kor-VUN”.
Those four hyphenated syllables are not Valkry spellings and should not be read as variants; they are
the only place in the bible where a word is written out as sound rather than as itself.

### 3.10 A name clipped

`TESS` ×2, *Marthar-thuun Halix Drath // The Droid* and *// Visual Identity* — the droid, named for
Tessen. The entry states the derivation. `Tessen` itself appears ×2 and `TESSEN` ×1. The dictionary
records `Tessen` as a substrate name and says nothing about clipping names, which 2.7 of GRAMMAR
covers only for titles.

### 3.11 Osari / Ossarai / Ossarai-Vhen

- `Ossarai-Vhen` ×14, `OSSARAI-VHEN` ×2; id and tag `ossarai-vhen` ×2.
- `Osari` ×4, `OSARI` ×2, tag `osari` ×1 — the spacer name.
- Bare `Ossarai` ×2.

One letter away sits `Asari` ×6 — the Asari Vol, the swarm-class psychic species in *Marthar-thuun
Halix Drath // The Battle of Kavren*. Osari and Asari are different things one keystroke apart, and
`Vol` is now the whole of what remains of the Valkry noun `vol` in the bible: nothing.

### 3.12 Drath — the family name is still the verb ‘to break’

`drath` is glossed in the dictionary as to break, to lose the Quiet, to panic — of a man, not of a
thing. `Drath` is the family name of the head of the Velakhar military and of his wife and daughter
— `Drath` ×16, `DRATH` ×4 across 15 locations, including the entry name *Marthar-thuun Halix Drath*.
The dictionary now also carries `gandrath`, oath-break, and `Drathskar`, the breaking-stop. Nothing
anywhere connects the family to the verb. A third string, `Drathameer` ×6, is the wizard-aliens’
world, which the bible marks provisional.

### 3.13 The sev- family and the dre- family

`Sevhar` ×80 · `Sevkar` ×6 · `Sevvurn` ×2 · `Sevthuun` ×8 · `Sevthuunvurn` ×9 · `Sev` ×4 · `sev-` ×1 ·
`sevh` ×1 · `SEVH` ×2. Nine strings off one root, and the dictionary now derives all of them: `sevh`
is the common noun, `sev-` its bound shape, and `Sev` the clipped address.

`Drennvar` ×57 · `Drevathar` ×22 · `Drennvurn` ×3 · `Drevhar` ×4 · `Drennar` ×4 · `Drevath` ×2. Six
strings, two a letter apart. *The Kharvurn // Structure & Ranks* still explains one pair in-line:
“The Drennvurn / Drennar parallel preserves the order-wide meaning of veteran survivor.”

### 3.14 Vaelkar / Valkar / Valkry

`Vaelkar` ×49 (the priest rank), `Valkar` ×14 (the Imperial Great House), `Valkry` ×41 (the tongue).
All three appear inside *Valkry — The Velakhar Tongue*, and `Vaelkar` and `Valkar` differ by one
letter in the first syllable. The dictionary now derives `Valkry` as `Valkar` plus the collective
`-y`, which makes the pair a real relation and the third word a coincidence.

### 3.15 Slug spellings that differ from each other

- *Theven Maad* is tagged `theven-maad` on one entry and `theven` on another.
- Planet ids compress the Standard numeral: `maren-3`, `yomadden-4` against prose `Maren 3`, `Yomadden 4`.
- Compound ids that embed a Valkry word and would have to move with it: `velakhar-places`,
  `velakhar-civil-war-arc`, `velakhar-adjacent`, `cindrel-imperium`, `othen-institute`, `halix-drath`,
  `renn-vesari-olethan`, `soren-en-system`, `lan-kar-tbd`.

### 3.16 One form in `GRAMMAR.md` the dictionary has retired

`GRAMMAR.md`’s Open questions still carries `rekh`, the high verb to speak, and asks for “either a new
form or a ruling that initial `r` is rolled and permitted”. Both have since happened. The
reconciliation ruled initial `r` permitted and substrate-marking, and the dictionary re-coined the
high verb as `kherth` and carries `tekh` as the common one. `rekh` is in neither file’s word list and
nowhere in the bible. This is a reference-file inconsistency, not a bible one.

---

## 4. Stale usage in the bible

**Live prose and slugs: none.** Every word the dictionary retired or respelled was hunted by exact
string across all 3,022 prose items, all 646 slug tokens and all 749 changelog lines. The bible’s
live text does not carry one of them.

The hunt, with what each returned:

| Retired or respelled form | What it became | Prose | Slug | Clog |
|---|---|---|---|---|
| `dro` | `drok`, to go | 0 | 0 | **1** |
| `Marthvurn` | `Marthuunvurn`, Kharvurn rank 5 | 0 | 0 | 0 |
| `vilk` | `vokh`, to want | 0 | 0 | 0 |
| `rekh` | `kherth`, to pronounce (high); `tekh`, to speak (common) | 0 | 0 | 0 |
| `ranth` | `kanth`, to rise | 0 | 0 | 0 |
| `rask` | `rakh`, a wound | 0 | 0 | 0 |
| `re` | `te`, the spoken copula | 0 | 0 | 0 |
| `tha` as the conditional | `so`, if | 0 | 0 | 0 |
| `ti` | `tho`, when | 0 | 0 | 0 |
| `thi`, `shi`, `mi`, `vi` | re-coined as the evidential and clause particles `ho`, `ko`, `vo`, `lo` | 0 | 0 | 0 |

The five words most likely to have been left stale — `drok`, `vokh`, `kherth`, `kanth` and `dorth` —
are the **new** forms, and the bible does not carry any of them either. The rewritten `valkry` entry
dropped its lexicon lists and points at the dictionary instead, so `drok` has gone from three prose
appearances in the previous version of that entry to none, and the re-coined particles are in the
same position. Nothing needs fixing in the bible on this count.

Four residual items, none of which is a retired word:

- **`dro` ×1, changelog.** The entry recording the old lexicon. Changelog lines are history and are
  not normally rewritten.
- **Four typographic glottal stops, changelog.** `Du’ vesh`, `Du’ gan`, `du’ vesh`, `du’ korth`, all
  in one line. Live prose is ASCII throughout.
- **`Korv-walker` ×8 and `Vesh-walker` ×3, live prose.** Not retired — never coined. *The Marthar
  (The Military) // Tech (Marthar Signature Systems)*, *// Relationship to the Other Pillars*,
  *// Open Items & Threads*, and *The Korven (The Makers) // Origin & History*. The dictionary names
  `Korv-walker` in passing under `korv-` and gives it no entry; `Vesh-walker` it does not mention.
- **`lankary` ×11, slugs.** The entry id and ten `parents`. Not prose and not a word.

One thing moved the other way since the baseline. The Marthar’s squad discipline device was the
**Sevhar Pulse**; it is now **DRATHSKAR**, at *The Marthar (The Military) // Tech (Marthar Signature
Systems)* and *// Open Items & Threads*, and the dictionary carries `Drathskar` as `drath` + `skar`,
the breaking-stop. A piece of the bible that was named in Standard is now named in Valkry.

The one genuine stale form in the material is not in the bible at all. `GRAMMAR.md`’s Open questions
still asks what to do about `rekh`; the dictionary already answered it with `kherth`. Section 3.16.

---

## 5. Orphans

### 5.1 Defined in the dictionary, nowhere in the bible

246 of the 335 headwords never appear in the bible, in prose or in a slug. That is the shape of the
rebuild: the baseline measured a language that was almost entirely inside one entry, and the language
now has a lexicon of its own that the bible has not yet had occasion to use. This is not a fault — a
dictionary is meant to be larger than the text — but it is the number to watch, because a word that
is never used in the bible is a word the author has never had to live with.

**Grammatical — particles and pronouns — 31:** `da`, `do`, `ge`, `go`, `gu`, `ha`, `he`, `ho`, `ke`, `kha`, `kho`, `khu`, `ko`, `la`, `lo`, `ma`, `me`, `mo`, `mu`, `ne`, `nu`, `so`, `su`, `ta`, `te`, `tha`, `tho`, `tu`, `ve`, `vha`, `vo`

**High — 71:** `dakh`, `dalth`, `dorn`, `dornkar`, `dralk`, `drendorn`, `drenharn`, `drenkhar`, `drenmald`, `drentolk`, `drenvhen`, `drok`, `eth`, `gandrath`, `gankar`, `gankherth`, `gansarn`, `gath`, `gathkhar`, `gathvhen`, `gelk`, `halth`, `harn`, `hesh`, `heshkar`, `huln`, `kald`, `kalth`, `kanth`, `khald`, `kherth`, `lekh`, `mald`, `molk`, `nerth`, `nhargan`, `nharvhen`, `nharvol`, `nolth`, `nothskar`, `nothvad`, `nukhar`, `nukharvhen`, `nulekh`, `nusarn`, `nusath`, `nusketh`, `nuvesh`, `sarn`, `sarnkorth`, `sarnthar`, `sarnvesh`, `shurneth`, `Shurnhesh`, `shurnkar`, `shurnsald`, `shurnvhen`, `skar`, `sketh`, `sord`, `tolk`, `tor`, `venth`, `vhakh`, `vhend`, `vhorn`, `vhornkhar`, `vol`, `vonth`, `vorth`, `vurn`

**Common — 118:** `dalk`, `daln`, `dalnkhar`, `darn`, `dekhkar`, `dolth`, `dorth`, `drensevh`, `drok-helth`, `drolk`, `dulk`, `gakh`, `gald`, `galk`, `galth`, `ganhar`, `garth`, `geld`, `gelkgath`, `gelkthend`, `gelth`, `gond`, `gorn`, `gurkh`, `gurth`, `gurthkhar`, `halk`, `helk`, `helth`, `hend`, `kaln`, `kelk`, `kelkvhen`, `keln`, `kelth`, `kend`, `kern`, `kernsevh`, `kheld`, `kolth`, `kurd`, `larkh`, `larth`, `lavh`, `lekhskath`, `lond`, `lorn`, `lurd`, `melk`, `merk`, `mern`, `mesh`, `molth`, `mulk`, `murth`, `nakh`, `nalk`, `nalth`, `nard`, `nek`, `nelk`, `nerk`, `nold`, `nolk`, `nugelk`, `nukelk`, `nukend`, `nulth`, `nurd`, `nurkh`, `nutond`, `rakh`, `ralk`, `relk`, `relth`, `rolk`, `rond`, `rulk`, `sald`, `saldkar`, `sarth`, `sath`, `sathkar`, `selk`, `skath`, `sorth`, `soth`, `sothkar`, `sulk`, `sulth`, `surk`, `tark`, `tekh`, `telk`, `thalk`, `thand`, `thelk`, `thend`, `thevh`, `thokh`, `thulk`, `thurd`, `thurk`, `tond`, `torkh`, `tovh`, `tulk`, `vadkar`, `vand`, `velth`, `vend`, `vhelk`, `vokh`, `vond`, `vorkh`, `vorn`, `vulth`, `vurd`

**Sacred — 3:** `sorkh`, `vaellekh`, `vaelvesh`

**High, ancient — 1:** `shurn`

**Unmarked for register — the numerals, the bound stems and the affixes — 22:** `dav`, `dekh`, `doth`, `drenn-`, `du-`, `-en`, `en`, `-har`, `-kar`, `kesh`, `-khar`, `-n`, `norr`, `noth-`, `nu-`, `or-`, `sa`, `sav`, `tesh`, `-thar`, `-uun`, `vor`

The whole numeral set is in that list. Nothing in the bible is counted in Valkry — the nine Orders
are numbered I through IX and the nine rank tiers in Arabic — and the ten numerals went out of the
bible with the old lexicon lists.

Four words sit against things the bible talks about constantly in Imperial Standard instead. Two of
them are in the list above; the other two survive on one or two appearances:

- `huln`, the empty — **zero**. It is glossed as the state in which the Nhar find nothing to take.
  The augmented elite are `Lan-kary` ×171 and `Lan-kar` ×152, and the bible now says plainly that
  the Hollow is what the augmentation does to them and not what they are called.
- `nhar`, the enemy, the Choir — **one**, in the blessing `Nhar to vesh.` The Choir are
  discussed at length across *The Aliens*, *The Voice*, *The Velakhar* and *The Kharvurn*, always as
  “the Choir”.
- `ordren`, the risen tainted dead — **two**, both the thrown noun `Ordren!` The rite that
  puts them down, `sekh`, is used five times and the dead themselves are “risen dead” in Standard.
- `vol`, voice and song, the enemy’s weapon — **zero**. *The Voice* and *The Aliens* carry the concept
  through the whole bible under the Standard word, and every hit of the string is the Asari Vol.

### 5.2 Used in the bible, not defined in the dictionary

Three words and one id. The baseline’s list ran to sixty-two; the dictionary has absorbed all but
these.

| Word | Prose | Slug | Clog | Where | What the dictionary says |
|---|---|---|---|---|---|
| `Korv-walker` | 8 | 0 | 1 | The Marthar (The Military) // Tech (Marthar Signature Systems); Valkry — The Velakhar Tongue // Open — the Author's; The Marthar (The Military) // Relationship to the Other Pillars | named under `korv-`, no entry |
| `Vesh-walker` | 3 | 0 | 2 | The Marthar (The Military) // Tech (Marthar Signature Systems); The Marthar (The Military) // Open Items & Threads | not mentioned |
| `Marlock` | 37 | 2 | 7 | The Marthar (The Military) // Visual Identity; The Marthar (The Military) // Tech (Marthar Signature Systems); Marthar-thuun Halix Drath // Visual Identity | listed as Imperial Standard, not Valkry |
| `lankary` | 0 | 11 | 6 | slugs only | nothing — it is an id |

`TESS` ×2 is a fifth, of a different kind — a clipping of the recorded name `Tessen`, made inside
*Marthar-thuun Halix Drath // The Droid*. The dictionary records `Tessen` and says nothing about
clipping names.

### 5.3 Velakhar things named only in Imperial Standard

No longer a finding, because the dictionary now states it. `DICTIONARY.md` closes with the list —
the Lock, the Marlock, the prayer-cloth, the Drennar Wreath, Bone Steel, the Fall, the Silence Hall,
the Mirror Pool, Bondsense, the Register, the Seal, the Breakwater, the Threadway, the Caster, the
Hollow, Novice, Acolyte, the Leadership, the Enforcement Arm, and the Inquisition with all four of
its ranks — and the bible’s rewritten `valkry` entry names the same set in two threads and points
at the dictionary for the rest. It also records that there is no word for sorry, none for victory
and none for a temple building.

The one Valkry name still held open is the Inquisition’s, pending the ruling on whether the
heresy-hunting agency in Halix Drath’s entry and the Inquisition are one body or two.

---


---

## 6. Load

What a rename costs, by appearance count. Prose is the headline; slug is ids, parents and tags,
where a missed change breaks entry resolution; clog is changelog lines, which are history and are
not normally rewritten, and the location column counts distinct prose *entry // thread* pairs. Top
thirty. The six English homographs the rebuilt dictionary coined — `to`, `he`, `do`, `so`, `go`,
`me` — are left out: their changelog counts cannot be separated from the English, and their Valkry
load is two appearances in one thread.

| Word | Prose | Slug | Clog | Total | Distinct locations |
|---|---|---|---|---|---|
| Velakhar | 401 | 39 | 191 | 631 | 170 |
| Lan-kary | 171 | 14 | 61 | 246 | 83 |
| Marthar | 178 | 7 | 49 | 234 | 70 |
| Lan-kar | 152 | 11 | 54 | 217 | 71 |
| Soren-en | 95 | 7 | 96 | 198 | 40 |
| Korven | 152 | 7 | 31 | 190 | 64 |
| Kharvurn | 96 | 5 | 41 | 142 | 39 |
| Halven | 91 | 3 | 37 | 131 | 45 |
| Therrad | 78 | 5 | 42 | 125 | 46 |
| Sevhar | 80 | 4 | 36 | 120 | 48 |
| Vaeltharn | 90 | 4 | 22 | 116 | 58 |
| Drennvar | 57 | 2 | 22 | 81 | 33 |
| Valkry | 41 | 2 | 31 | 74 | 23 |
| Halvethun | 54 | 1 | 12 | 67 | 34 |
| Maren | 35 | 3 | 17 | 55 | 21 |
| Vaelkar | 49 | 0 | 4 | 53 | 19 |
| Dukhar | 26 | 2 | 23 | 51 | 15 |
| Renn | 31 | 3 | 14 | 48 | 15 |
| Marlock | 37 | 2 | 7 | 46 | 15 |
| Vaelthuun | 33 | 1 | 7 | 41 | 24 |
| Halix | 22 | 1 | 17 | 40 | 17 |
| Marthar-thuun | 29 | 1 | 10 | 40 | 20 |
| Theven | 25 | 1 | 14 | 40 | 21 |
| Maad | 24 | 1 | 14 | 39 | 21 |
| Kharvurn-thuun | 31 | 0 | 4 | 35 | 21 |
| Yomadden | 22 | 3 | 10 | 35 | 17 |
| Drath | 20 | 0 | 12 | 32 | 17 |
| Ossarai-Vhen | 16 | 2 | 11 | 29 | 8 |
| Drevathar | 22 | 1 | 3 | 26 | 14 |
| Kavren | 17 | 1 | 8 | 26 | 9 |

Four words carry the civilization — `Velakhar`, `Lan-kary`, `Marthar`, `Lan-kar` — at 902 prose
appearances between them. Renaming `Velakhar` alone is 401 prose edits across 170 entry-and-thread
locations, plus 39 ids, parents and tags in which the word is embedded.

Below the top twelve the curve falls off hard, and it falls off harder than it did at the baseline,
because the words the rebuild added are not in the bible yet. 251 of the 364 words in this inventory
have no bible presence at all and cost one line in the dictionary to rename.

Four cost multipliers that do not show in the count:

- **Compounds.** `Marthar` is also inside `Marthar-thuun`, `Marthar-kar`, `Marthar-en` and
  `Marthar-vurn`. `Kharvurn` is inside `Kharvurn-thuun` and `Kharvurn-en`. `sev-` opens six other
  words, `-vurn` closes fifteen, and `Marthuunvurn` now carries `Marthuun` whole where the baseline’s
  `Marthvurn` carried only a clipped stem — so the Kharvurn rank 5 moves with the Marthar rank 5.
- **Ids and parents.** `lankary` is the parent id of ten entries, `velakhar` of twelve; `marthar`,
  `korven`, `kharvurn`, `vaeltharn` and `therrad` each appear as id, parent and tag. These are not
  prose and will not turn up in a prose search.
- **The render tail.** The two identical `keys=[...]` arrays after `DEFAULTS` hold 17 Valkry-derived
  top-level keys — `velakhar`, `sevhar`, `dukhar`, `valkry`, `vaeltharn`, `marthar`, `korven`,
  `kharvurn`, `lankary`, `soren-en-system`, `velakhar-places`, `halven`, `therrad`, `maren-3`,
  `nomai`, `yomadden-4`, `ossarai-vhen`. They sit outside the JSON, so they are outside every count
  in this file, and both arrays have to change together or the render order breaks.
- **Homographs.** `to`, `he`, `do`, `so`, `go`, `me`, `en`, `lan`, `na`, `sa`, `ka`, `nu`, `ve`,
  `du`, `vol`, `kar`, `tor`, `eth`, `gan`, `marth`, `thar`, `noth`, `dren` and `drath` cannot be
  found by a plain search. The rebuilt particle set made this much worse than it was: six of the
  commonest words in English are now Valkry words.

---

## Appendix A — full location index

Every prose location for every word that appears in the bible, with per-location counts, and the
slug locations beneath. The six English homographs are listed by their Valkry uses only: `to` has
two, at *Valkry — The Velakhar Tongue // The Phrases That Appear*, and `he`, `do`, `so`, `go` and
`me` have none.

**Belven** — prose 3
- Valkry — The Velakhar Tongue // Names
- The Korven (The Makers) // Structure
- The Korven (The Makers) // Open Items & Threads

**dekhnoth** — prose 1
- Valkry — The Velakhar Tongue // The Register Ladder

**Drath** — prose 20
- Marthar-thuun Halix Drath // Personal Life ×3
- Captain Renn Vesari Olethan // How The Other Pillars See Him ×2
- Saa // What She Has Been Doing (1,200 Andromeda years of work)
- Marthar-thuun Halix Drath // (entry name)
- Marthar-thuun Halix Drath // What He Is
- Marthar-thuun Halix Drath // The Battle of Kavren
- Marthar-thuun Halix Drath // Open Items & Threads
- Captain Renn Vesari Olethan // The Performance
- Captain Renn Vesari Olethan // Open Items & Threads
- Valkry — The Velakhar Tongue // Names
- Valkry — The Velakhar Tongue // Open — the Author's
- The Marthar (The Military) // Open Items & Threads
- The Kharvurn (The Velakhar Fleet) // Authority & Selection
- The Kharvurn (The Velakhar Fleet) // The Young Captain Everyone Is Watching (Renn)
- The Aliens // Alien FTL — Varied & Strange
- The Sevhar // The Four Voices
- The Inquisition // The Temple & the Apparatus Around It

**drath** — prose 1
- Valkry — The Velakhar Tongue // The Phrases That Appear
- *slug:* Marthar-thuun Halix Drath // (id)

**Drathskar** — prose 2
- The Marthar (The Military) // Tech (Marthar Signature Systems)
- The Marthar (The Military) // Open Items & Threads

**dren** — prose 3
- Valkry — The Velakhar Tongue // The Phrases That Appear
- The Marthar (The Military) // Ranks
- The Marthar (The Military) // The Fall — The Marthar Sacred Ground

**Drennar** — prose 4
- The Marthar (The Military) // Ranks
- The Marthar (The Military) // Visual Identity
- The Marthar (The Military) // Tech (Marthar Signature Systems)
- The Kharvurn (The Velakhar Fleet) // Structure & Ranks

**Drennvar** — prose 57
- The Korven (The Makers) // The Two Classified Divisions ×5
- The Korven (The Makers) // Relationship to the Other Pillars ×4
- Bone Steel // Refinement ×4
- The Korven (The Makers) // The Drennvar's Secret FTL Research ×3
- The Soren-en System // The Gate Network — In-System + One External ×3
- The Soren-en System // Interior — The Waist City, Belly Hubs, and Transit ×3
- Lan-kar Maugrath // Prosthetic Right Arm ×2
- The Kharvurn (The Velakhar Fleet) // FTL & Operational Character ×2
- The Kharvurn (The Velakhar Fleet) // Ship Classes ×2
- The Kharvurn (The Velakhar Fleet) // The Lan-kary Fleet ×2
- The Lan-kary & The Lan-kar (The Augmented Elite) // The Order Marks — Material & Position ×2
- Bone Steel // Open Items & Threads ×2
- The Soren-en System // Soren-en — The Megastructure ×2
- The Soren-en System // Gate Age and History ×2
- Lan-kar Maugrath // Signature Weapon — The Hammer
- Lan-kar Maugrath // Combat Systems
- Lan-kar Maugrath // Visual Identity
- The Velakhar (placeholder name) // Emotional Dampening
- Valkry — The Velakhar Tongue // Open — the Author's
- The Korven (The Makers) // Origin & History
- The Korven (The Makers) // Open Items & Threads
- The Kharvurn (The Velakhar Fleet) // Open Items & Threads
- The Lan-kary & The Lan-kar (The Augmented Elite) // Open Items & Threads
- Bone Steel // Origin
- Bone Steel // Properties
- The Soren-en System // Therrad — The Habitable Planet
- The Soren-en System // Activation of Soren-en
- The Soren-en System // Open Items
- Velakhar Places // Planets
- Velakhar Places // Cities, Institutions, and Sites
- Therrad // Overview
- Therrad // Sites & Institutions
- The Voice // The Velakhar and the Voice — Dampening
- *slug:* The Korven (The Makers) // (tags); Bone Steel // (tags)

**Drennvurn** — prose 3
- The Kharvurn (The Velakhar Fleet) // Structure & Ranks ×3

**drenvad** — prose 1
- Valkry — The Velakhar Tongue // The Register Ladder

**drev-** — prose 1
- Valkry — The Velakhar Tongue // Open — the Author's

**Drevath** — prose 2
- The Vaeltharn (The Temple) // Authority & Selection
- The Vaeltharn (The Temple) // Ranks

**Drevathar** — prose 22
- The Vaeltharn (The Temple) // Authority & Selection ×5
- The Vaeltharn (The Temple) // Open Items & Threads ×4
- The Vaeltharn (The Temple) // Ranks ×2
- Captain Renn Vesari Olethan // How The Other Pillars See Him
- Valkry — The Velakhar Tongue // The Register Ladder
- Valkry — The Velakhar Tongue // Open — the Author's
- The Vaeltharn (The Temple) // Origin & History
- The Vaeltharn (The Temple) // Structure
- The Vaeltharn (The Temple) // Visual Identity
- The Kharvurn (The Velakhar Fleet) // Relationship to the Other Pillars
- Velakhar Places // Planets
- Velakhar Places // Cities, Institutions, and Sites
- Halven // Overview
- Halven // Sites & Institutions
- *slug:* The Vaeltharn (The Temple) // (tags)

**Drevhar** — prose 4
- The Marthar (The Military) // Tech (Marthar Signature Systems)
- The Marthar (The Military) // Relationship to the Other Pillars
- The Marthar (The Military) // Open Items & Threads
- The Kharvurn (The Velakhar Fleet) // Ship Classes

**du** — prose 10
- Valkry — The Velakhar Tongue // The Phrases That Appear ×4
- The Marthar (The Military) // The Fall — The Marthar Sacred Ground ×4
- Valkry — The Velakhar Tongue // How It Sounds
- The Dukhar // Overview

**du'** — prose 10
- Valkry — The Velakhar Tongue // The Phrases That Appear ×7
- Valkry — The Velakhar Tongue // The Register Ladder ×2
- Valkry — The Velakhar Tongue // How It Sounds

**Dukhar** — prose 26
- The Sevhar // Powers & the Dukhar ×5
- The Inquisition // The Hand — head of the Inquisition ×3
- The Leadership // Open Items & Threads ×2
- Velakhar Places // Cities, Institutions, and Sites ×2
- The Sevhar // Overview ×2
- The Dukhar // Overview ×2
- The Dukhar // The Tiered Vote ×2
- The Soren-en System // Soren-en — The Megastructure
- The Dukhar // (entry name)
- The Dukhar // Membership & the Covenant
- The Dukhar // Sessions & Politics
- The Dukhar // Origin
- The Dukhar // The Hall (to design)
- The Inquisition // Overview
- The Inquisition // The Temple & the Apparatus Around It
- *slug:* The Dukhar // (id); The Dukhar // (tags)

**-eth** — prose 2
- Valkry — The Velakhar Tongue // The Register Ladder ×2

**Ethvurn** — prose 4
- Captain Renn Vesari Olethan // What He Is
- Captain Renn Vesari Olethan // His Cruiser
- The Kharvurn (The Velakhar Fleet) // Ship Classes
- The Kharvurn (The Velakhar Fleet) // The Young Captain Everyone Is Watching (Renn)

**gan** — prose 3
- Valkry — The Velakhar Tongue // The Phrases That Appear ×3

**Halix** — prose 22
- Captain Renn Vesari Olethan // How The Other Pillars See Him ×4
- Saa // What She Has Been Doing (1,200 Andromeda years of work) ×2
- The Kharvurn (The Velakhar Fleet) // The Young Captain Everyone Is Watching (Renn) ×2
- Saa // Relationship with Devansh (her perspective)
- Marthar-thuun Halix Drath // (entry name)
- Marthar-thuun Halix Drath // What He Is
- Marthar-thuun Halix Drath // The Battle of Kavren
- Marthar-thuun Halix Drath // Bearing
- Marthar-thuun Halix Drath // Open Items & Threads
- Captain Renn Vesari Olethan // The Performance
- Captain Renn Vesari Olethan // Open Items & Threads
- Valkry — The Velakhar Tongue // Names
- Valkry — The Velakhar Tongue // Open — the Author's
- The Marthar (The Military) // Open Items & Threads
- The Kharvurn (The Velakhar Fleet) // Authority & Selection
- The Aliens // Alien FTL — Varied & Strange
- The Sevhar // The Four Voices
- *slug:* Marthar-thuun Halix Drath // (id)

**Halven** — prose 91
- The Soren-en System // The Gate Network — In-System + One External ×6
- The Vaeltharn (The Temple) // Structure ×5
- The Vaeltharn (The Temple) // Overview ×4
- The Kharvurn (The Velakhar Fleet) // FTL & Operational Character ×4
- Velakhar Places // Cities, Institutions, and Sites ×4
- Halven // Sites & Institutions ×4
- Halven // Cultural Significance ×4
- The Velakhar (placeholder name) // Overview ×3
- The Vaeltharn (The Temple) // Authority & Selection ×3
- The Vaeltharn (The Temple) // Open Items & Threads ×3
- The Marthar (The Military) // Origin & History ×3
- The Soren-en System // Soren-en — The Megastructure ×3
- Velakhar Places // Systems ×3
- The Vaeltharn (The Temple) // Origin & History ×2
- The Vaeltharn (The Temple) // Ranks ×2
- The Korven (The Makers) // Origin & History ×2
- The Lan-kary & The Lan-kar (The Augmented Elite) // Overview ×2
- The Soren-en System // Energy & Strategic Vulnerability ×2
- The Soren-en System // Interior — The Waist City, Belly Hubs, and Transit ×2
- Velakhar Places // Open Items ×2
- Halven // Access & Transit ×2
- Halven // Open Items ×2
- Therrad // Overview ×2
- The Velakhar (placeholder name) // What They Know About Devansh
- Valkry — The Velakhar Tongue // Names
- The Leadership // Open Items & Threads
- The Marthar (The Military) // Structure
- The Marthar (The Military) // The Fall — The Marthar Sacred Ground
- The Korven (The Makers) // Visual Identity
- The Kharvurn (The Velakhar Fleet) // Origin & History
- The Lan-kary & The Lan-kar (The Augmented Elite) // Origin — The Device & The Early Failures
- The Lan-kary & The Lan-kar (The Augmented Elite) // The Two Tiers — Lan-kar & Lan-kary
- The Aliens // The Empire–Alien DMZ
- The Decade of Returns (Book One Backstory) // Timing
- The Soren-en System // Overview
- The Soren-en System // Gate Age and History
- The Soren-en System // Why This System Became the Capital
- The Soren-en System // Strategic Importance
- The Soren-en System // Open Items
- Velakhar Places // Planets
- Halven // (entry name)
- Halven // Overview
- Nomai // Overview
- Nomai // Character
- The Voice // The Velakhar and the Voice — Dampening
- *slug:* The Vaeltharn (The Temple) // (tags); Halven // (id); Halven // (tags)

**Halvethun** — prose 54
- The Vaeltharn (The Temple) // Authority & Selection ×7
- The Vaeltharn (The Temple) // Relationship to the Other Pillars ×3
- The Vaeltharn (The Temple) // Open Items & Threads ×3
- Marthar-thuun Halix Drath // Bearing ×2
- The Vaeltharn (The Temple) // Origin & History ×2
- The Vaeltharn (The Temple) // Ranks ×2
- The Vaeltharn (The Temple) // Visual Identity ×2
- The Kharvurn (The Velakhar Fleet) // The Lan-kary Fleet ×2
- The Kharvurn (The Velakhar Fleet) // The Young Captain Everyone Is Watching (Renn) ×2
- The Lan-kary & The Lan-kar (The Augmented Elite) // Open Items & Threads ×2
- The Soren-en System // The Gate Network — In-System + One External ×2
- Halven // Sites & Institutions ×2
- Halven // Cultural Significance ×2
- Saa // Relationship with Devansh (her perspective)
- Saa // What She Has Been Doing (1,200 Andromeda years of work)
- Marthar-thuun Halix Drath // On the Sevhar
- Captain Renn Vesari Olethan // The Performance
- Captain Renn Vesari Olethan // Visual Identity
- Captain Renn Vesari Olethan // Bearing
- Captain Renn Vesari Olethan // How The Other Pillars See Him
- Lan-kar Maugrath // What He Is to the Velakhar
- The Vaeltharn (The Temple) // Overview
- The Vaeltharn (The Temple) // Structure
- The Marthar (The Military) // Authority & Selection
- The Marthar (The Military) // Relationship to the Other Pillars
- The Korven (The Makers) // Relationship to the Other Pillars
- The Korven (The Makers) // The Drennvar's Secret FTL Research
- The Kharvurn (The Velakhar Fleet) // Relationship to the Other Pillars
- The Lan-kary & The Lan-kar (The Augmented Elite) // Devansh's Relationship to the Lan-kar (Lock)
- The Lan-kary & The Lan-kar (The Augmented Elite) // The Order Marks — Material & Position
- The Soren-en System // Strategic Importance
- Velakhar Places // Cities, Institutions, and Sites
- Halven // Overview
- The Sevhar // The Four Voices
- *slug:* The Vaeltharn (The Temple) // (tags)

**hekh** — prose 1
- Valkry — The Velakhar Tongue // On the Page

**ka** — prose 1
- Valkry — The Velakhar Tongue // The Phrases That Appear

**kar** — prose 7
- The Marthar (The Military) // Ranks ×3
- Marthar-thuun Halix Drath // Origin & Career
- Marthar-thuun Halix Drath // Personal Life
- Valkry — The Velakhar Tongue // The Register Ladder
- Valkry — The Velakhar Tongue // Open — the Author's

**Karvurn** — prose 1
- The Kharvurn (The Velakhar Fleet) // Structure & Ranks

**Kavren** — prose 17
- Marthar-thuun Halix Drath // The Battle of Kavren ×4
- Marthar-thuun Halix Drath // What He Is ×2
- Marthar-thuun Halix Drath // Origin & Career ×2
- Marthar-thuun Halix Drath // The Secret (writer eyes only) ×2
- Marthar-thuun Halix Drath // Visual Identity ×2
- Marthar-thuun Halix Drath // Open Items & Threads ×2
- Marthar-thuun Halix Drath // (subtitle)
- Marthar-thuun Halix Drath // The Droid
- Valkry — The Velakhar Tongue // Names
- *slug:* Marthar-thuun Halix Drath // (tags)

**khar** — prose 3
- Valkry — The Velakhar Tongue // The Register Ladder
- The Kharvurn (The Velakhar Fleet) // Visual Identity, Culture & Life Aboard
- The Dukhar // Overview

**Kharthar** — prose 1
- The Kharvurn (The Velakhar Fleet) // Ship Classes

**Kharvurn** — prose 96
- The Kharvurn (The Velakhar Fleet) // Relationship to the Other Pillars ×15
- The Kharvurn (The Velakhar Fleet) // The Lan-kary Fleet ×9
- The Kharvurn (The Velakhar Fleet) // Overview ×6
- The Kharvurn (The Velakhar Fleet) // FTL & Operational Character ×5
- The Soren-en System // Interior — The Waist City, Belly Hubs, and Transit ×5
- Velakhar Places // Cities, Institutions, and Sites ×5
- Captain Renn Vesari Olethan // Tactical Mind ×4
- The Kharvurn (The Velakhar Fleet) // Visual Identity, Culture & Life Aboard ×4
- The Kharvurn (The Velakhar Fleet) // Ship Classes ×3
- The Kharvurn (The Velakhar Fleet) // The Young Captain Everyone Is Watching (Renn) ×3
- The Kharvurn (The Velakhar Fleet) // Open Items & Threads ×3
- The Soren-en System // Soren-en — The Megastructure ×3
- The Kharvurn (The Velakhar Fleet) // Origin & History ×2
- The Kharvurn (The Velakhar Fleet) // Structure & Ranks ×2
- The Soren-en System // The Gate Network — In-System + One External ×2
- Therrad // Access & Transit ×2
- Captain Renn Vesari Olethan // (subtitle)
- Captain Renn Vesari Olethan // What He Is
- Captain Renn Vesari Olethan // Origin & Career
- Captain Renn Vesari Olethan // The Performance
- Captain Renn Vesari Olethan // Visual Identity
- Captain Renn Vesari Olethan // Personal Life
- Captain Renn Vesari Olethan // Bearing
- Captain Renn Vesari Olethan // How The Other Pillars See Him
- The Kharvurn (The Velakhar Fleet) // (entry name)
- The Kharvurn (The Velakhar Fleet) // Authority & Selection
- The Lan-kary & The Lan-kar (The Augmented Elite) // Open Items & Threads
- The Soren-en System // Energy & Strategic Vulnerability
- The Soren-en System // Strategic Importance
- Velakhar Places // Planets
- Velakhar Places // Open Items
- Therrad // (subtitle)
- Therrad // Sites & Institutions
- Maren 3 // Overview
- Maren 3 // Sites & Institutions
- Yomadden 4 // Renn's Origin & Devansh's Involvement
- The Sevhar // The Four Voices
- The Dukhar // The Tiered Vote
- The Inquisition // The Temple & the Apparatus Around It
- *slug:* Captain Renn Vesari Olethan // (parents); Captain Renn Vesari Olethan // (tags); The Kharvurn (The Velakhar Fleet) // (id); The Kharvurn (The Velakhar Fleet) // (tags); Therrad // (tags)

**Kharvurn-en** — prose 4
- The Kharvurn (The Velakhar Fleet) // Structure & Ranks ×2
- Captain Renn Vesari Olethan // How The Other Pillars See Him
- The Kharvurn (The Velakhar Fleet) // Authority & Selection

**Kharvurn-thuun** — prose 31
- The Kharvurn (The Velakhar Fleet) // Authority & Selection ×5
- The Kharvurn (The Velakhar Fleet) // The Young Captain Everyone Is Watching (Renn) ×3
- Saa // What She Has Been Doing (1,200 Andromeda years of work) ×2
- The Kharvurn (The Velakhar Fleet) // Structure & Ranks ×2
- Velakhar Places // Cities, Institutions, and Sites ×2
- Therrad // Sites & Institutions ×2
- Captain Renn Vesari Olethan // (subtitle)
- Captain Renn Vesari Olethan // What He Is
- Captain Renn Vesari Olethan // Self-Knowledge
- Captain Renn Vesari Olethan // How The Other Pillars See Him
- Captain Renn Vesari Olethan // Open Items & Threads
- The Kharvurn (The Velakhar Fleet) // Overview
- The Kharvurn (The Velakhar Fleet) // Origin & History
- The Kharvurn (The Velakhar Fleet) // The Lan-kary Fleet
- The Kharvurn (The Velakhar Fleet) // Visual Identity, Culture & Life Aboard
- The Kharvurn (The Velakhar Fleet) // Relationship to the Other Pillars
- The Kharvurn (The Velakhar Fleet) // Open Items & Threads
- The Soren-en System // Soren-en — The Megastructure
- The Soren-en System // Therrad — The Habitable Planet
- Velakhar Places // Planets
- Therrad // Overview

**korth** — prose 3
- Valkry — The Velakhar Tongue // The Register Ladder ×2
- Valkry — The Velakhar Tongue // The Phrases That Appear

**korv-** — prose 1
- Valkry — The Velakhar Tongue // Open — the Author's

**Korven** — prose 152
- The Korven (The Makers) // Relationship to the Other Pillars ×14
- The Marthar (The Military) // Visual Identity ×6
- The Kharvurn (The Velakhar Fleet) // Origin & History ×6
- The Leadership // Relationship to the Other Pillars ×5
- The Marthar (The Military) // Tech (Marthar Signature Systems) ×5
- Therrad // Sites & Institutions ×5
- The Vaeltharn (The Temple) // Relationship to the Other Pillars ×4
- The Marthar (The Military) // Relationship to the Other Pillars ×4
- The Korven (The Makers) // Overview ×4
- The Korven (The Makers) // The Two Classified Divisions ×4
- The Korven (The Makers) // Tiers (Informal — Not Ranks) ×4
- Velakhar Places // Cities, Institutions, and Sites ×4
- Maren 3 // Cultural Significance ×4
- Marthar-thuun Halix Drath // The Droid ×3
- The Marthar (The Military) // Structure ×3
- The Korven (The Makers) // Origin & History ×3
- The Korven (The Makers) // Visual Identity ×3
- The Kharvurn (The Velakhar Fleet) // FTL & Operational Character ×3
- The Kharvurn (The Velakhar Fleet) // Relationship to the Other Pillars ×3
- Velakhar Places // Planets ×3
- Therrad // History ×3
- Maren 3 // Overview ×3
- Maren 3 // History ×3
- Marthar-thuun Halix Drath // Visual Identity ×2
- Captain Renn Vesari Olethan // His Cruiser ×2
- Valkry — The Velakhar Tongue // Open — the Author's ×2
- The Korven (The Makers) // Authority & Selection ×2
- The Korven (The Makers) // Open Items & Threads ×2
- The Korven (The Makers) // The Drennvar's Secret FTL Research ×2
- The Kharvurn (The Velakhar Fleet) // The Lan-kary Fleet ×2
- Bone Steel // Refinement ×2
- The Soren-en System // Gate Age and History ×2
- Therrad // Overview ×2
- Maren 3 // Sites & Institutions ×2
- Maren 3 // Access & Transit ×2
- Marthar-thuun Halix Drath // The Battle of Kavren
- Captain Renn Vesari Olethan // Bearing
- Captain Renn Vesari Olethan // How The Other Pillars See Him
- The Velakhar (placeholder name) // Emotional Dampening
- Valkry — The Velakhar Tongue // Names
- The Leadership // Overview
- The Leadership // Authority & Selection
- The Leadership // Structure
- The Vaeltharn (The Temple) // Authority & Selection
- The Vaeltharn (The Temple) // Structure
- The Marthar (The Military) // Open Items & Threads
- The Korven (The Makers) // (entry name)
- The Korven (The Makers) // Structure
- The Kharvurn (The Velakhar Fleet) // Overview
- The Kharvurn (The Velakhar Fleet) // Authority & Selection
- The Kharvurn (The Velakhar Fleet) // Ship Classes
- The Kharvurn (The Velakhar Fleet) // The Young Captain Everyone Is Watching (Renn)
- The Kharvurn (The Velakhar Fleet) // Open Items & Threads
- The Lan-kary & The Lan-kar (The Augmented Elite) // The Order Marks — Material & Position
- Bone Steel // (subtitle)
- Bone Steel // Origin
- Bone Steel // Properties
- Bone Steel // Visual Quality
- The Soren-en System // Therrad — The Habitable Planet
- The Soren-en System // Interior — The Waist City, Belly Hubs, and Transit
- Therrad // (subtitle)
- Maren 3 // (subtitle)
- The Voice // The Velakhar and the Voice — Dampening
- The Sevhar // The Four Voices
- *slug:* The Korven (The Makers) // (id); The Korven (The Makers) // (tags); Bone Steel // (parents); Bone Steel // (tags); Therrad // (tags); Maren 3 // (tags); The Sevhar // (tags)

**Korvuun** — prose 23
- The Korven (The Makers) // Authority & Selection ×7
- The Korven (The Makers) // Tiers (Informal — Not Ranks) ×6
- The Korven (The Makers) // Visual Identity ×2
- Captain Renn Vesari Olethan // His Cruiser
- Captain Renn Vesari Olethan // How The Other Pillars See Him
- Valkry — The Velakhar Tongue // The Sacred Word
- Valkry — The Velakhar Tongue // Open — the Author's
- The Marthar (The Military) // Structure
- The Marthar (The Military) // Relationship to the Other Pillars
- The Korven (The Makers) // Relationship to the Other Pillars
- The Kharvurn (The Velakhar Fleet) // Relationship to the Other Pillars

**Korvuun-en** — prose 16
- The Korven (The Makers) // Authority & Selection ×4
- The Korven (The Makers) // Relationship to the Other Pillars ×3
- The Korven (The Makers) // Overview ×2
- Captain Renn Vesari Olethan // How The Other Pillars See Him
- The Korven (The Makers) // Tiers (Informal — Not Ranks)
- The Korven (The Makers) // Visual Identity
- The Korven (The Makers) // Open Items & Threads
- Velakhar Places // Cities, Institutions, and Sites
- Therrad // Sites & Institutions
- The Sevhar // The Four Voices

**Korv-walker** — prose 8
- The Marthar (The Military) // Tech (Marthar Signature Systems) ×4
- Valkry — The Velakhar Tongue // Open — the Author's
- The Marthar (The Military) // Relationship to the Other Pillars
- The Marthar (The Military) // Open Items & Threads
- The Korven (The Makers) // Origin & History

**lan** — prose 1
- Valkry — The Velakhar Tongue // Open — the Author's

**Lan-kar** — prose 152
- The Kharvurn (The Velakhar Fleet) // The Lan-kary Fleet ×12
- The Lan-kary & The Lan-kar (The Augmented Elite) // Overview ×12
- The Lan-kary & The Lan-kar (The Augmented Elite) // The Two Tiers — Lan-kar & Lan-kary ×8
- The Lan-kary & The Lan-kar (The Augmented Elite) // Timing — The Project Within The Institutionalization ×7
- The Lan-kary & The Lan-kar (The Augmented Elite) // Devansh's Relationship to the Lan-kar (Lock) ×6
- The Lan-kary & The Lan-kar (The Augmented Elite) // Open Items & Threads ×6
- Lan-kar Maugrath // What He Is ×5
- The Vaeltharn (The Temple) // Relationship to the Other Pillars ×5
- The Vaeltharn (The Temple) // Structure ×4
- The Lan-kary & The Lan-kar (The Augmented Elite) // The Augmentation — Devansh's Black Blood ×4
- The Lan-kary & The Lan-kar (The Augmented Elite) // The Order Marks — What They Are ×3
- The First Order // What It Is ×3
- Captain Renn Vesari Olethan // How The Other Pillars See Him ×2
- Lan-kar Maugrath // Visual Identity ×2
- The Velakhar (placeholder name) // The Lan-kary — The Augmented Elite ×2
- The Korven (The Makers) // Relationship to the Other Pillars ×2
- The Kharvurn (The Velakhar Fleet) // Visual Identity, Culture & Life Aboard ×2
- The Lan-kary & The Lan-kar (The Augmented Elite) // Order I's Lan-kar — Maugrath ×2
- The Lan-kary & The Lan-kar (The Augmented Elite) // The Trials & Selection ×2
- The Lan-kary & The Lan-kar (The Augmented Elite) // The Order Marks — Material & Position ×2
- The Lan-kary & The Lan-kar (The Augmented Elite) // The Nine Orders — Structure ×2
- The Second Order // What It Is ×2
- The Third Order // What It Is ×2
- The Fourth Order // What It Is ×2
- The Fifth Order // What It Is ×2
- The Sixth Order // What It Is ×2
- The Seventh Order // What It Is ×2
- The Eighth Order // What It Is ×2
- The Ninth Order // What It Is ×2
- Velakhar Places // Cities, Institutions, and Sites ×2
- Devansh Sharma // His Power — The Black Liquid
- Death & Fear // The Black Liquid — Their Visible Form
- Lan-kar Maugrath // (entry name)
- Lan-kar Maugrath // (subtitle)
- Lan-kar Maugrath // Origin — TBD
- Lan-kar Maugrath // His Standing — Devansh, Saa, and the Order
- Lan-kar Maugrath // Armor — Order I Configuration
- Lan-kar Maugrath // Open Items & Threads
- Valkry — The Velakhar Tongue // Names
- Valkry — The Velakhar Tongue // Open — the Author's
- The Vaeltharn (The Temple) // Overview
- The Marthar (The Military) // Origin & History
- The Marthar (The Military) // Relationship to the Other Pillars
- The Korven (The Makers) // The Two Classified Divisions
- The Kharvurn (The Velakhar Fleet) // Overview
- The Kharvurn (The Velakhar Fleet) // Relationship to the Other Pillars
- The Lan-kary & The Lan-kar (The Augmented Elite) // (entry name)
- The Lan-kary & The Lan-kar (The Augmented Elite) // The Order Marks — Design System
- The First Order // (subtitle)
- The Second Order // (subtitle)
- The Second Order // Open Items & Threads
- The Third Order // (subtitle)
- The Third Order // Open Items & Threads
- The Fourth Order // (subtitle)
- The Fourth Order // Open Items & Threads
- The Fifth Order // (subtitle)
- The Fifth Order // Open Items & Threads
- The Sixth Order // (subtitle)
- The Sixth Order // Open Items & Threads
- The Seventh Order // (subtitle)
- The Seventh Order // Open Items & Threads
- The Eighth Order // (subtitle)
- The Eighth Order // Open Items & Threads
- The Ninth Order // (subtitle)
- The Ninth Order // Open Items & Threads
- Bone Steel // Origin
- Bone Steel // Properties
- Bone Steel // Refinement
- Halven // Sites & Institutions
- Therrad // Sites & Institutions
- The Voice // Open Items
- *slug:* Lan-kar Maugrath // (tags); The Vaeltharn (The Temple) // (tags); The Lan-kary & The Lan-kar (The Augmented Elite) // (tags); The Second Order // (tags); The Third Order // (tags); The Fourth Order // (tags); The Fifth Order // (tags); The Sixth Order // (tags); The Seventh Order // (tags); The Eighth Order // (tags); The Ninth Order // (tags)

**Lan-kary** — prose 171
- The Kharvurn (The Velakhar Fleet) // The Lan-kary Fleet ×14
- The Lan-kary & The Lan-kar (The Augmented Elite) // Overview ×9
- The Lan-kary & The Lan-kar (The Augmented Elite) // The Two Tiers — Lan-kar & Lan-kary ×9
- The Velakhar (placeholder name) // The Lan-kary — The Augmented Elite ×8
- The Marthar (The Military) // Relationship to the Other Pillars ×7
- The Vaeltharn (The Temple) // Structure ×5
- The Velakhar (placeholder name) // Theven Maad — Current Leader ×4
- The Vaeltharn (The Temple) // Relationship to the Other Pillars ×4
- The Kharvurn (The Velakhar Fleet) // Relationship to the Other Pillars ×4
- The Lan-kary & The Lan-kar (The Augmented Elite) // Open Items & Threads ×4
- Lan-kar Maugrath // His Order ×3
- The Velakhar (placeholder name) // Society and Gender Roles ×3
- The Velakhar (placeholder name) // Xenophobia ×3
- The Korven (The Makers) // Relationship to the Other Pillars ×3
- The Kharvurn (The Velakhar Fleet) // Open Items & Threads ×3
- The Lan-kary & The Lan-kar (The Augmented Elite) // The Order Marks — Material & Position ×3
- Saa // What She Has Been Doing (1,200 Andromeda years of work) ×2
- Saa // What She Withholds (WRITER ONLY — not surfaced in Books 1–3) ×2
- Death & Fear // The Black Liquid — Their Visible Form ×2
- Captain Renn Vesari Olethan // How The Other Pillars See Him ×2
- Lan-kar Maugrath // Armor — Order I Configuration ×2
- Lan-kar Maugrath // Combat Systems ×2
- The Marthar (The Military) // Overview ×2
- The Marthar (The Military) // Origin & History ×2
- The Marthar (The Military) // Visual Identity ×2
- The Kharvurn (The Velakhar Fleet) // Overview ×2
- The Lan-kary & The Lan-kar (The Augmented Elite) // Order I's Lan-kar — Maugrath ×2
- The Lan-kary & The Lan-kar (The Augmented Elite) // The Augmentation — Devansh's Black Blood ×2
- Bone Steel // What It Is ×2
- Bone Steel // Properties ×2
- Bone Steel // What This Means For The Velakhar ×2
- Velakhar Places // Systems ×2
- Velakhar Places // Cities, Institutions, and Sites ×2
- The Dukhar // The Tiered Vote ×2
- Saa // Why She Stayed
- Saa // Relationship with Devansh (her perspective)
- Marthar-thuun Halix Drath // Origin & Career
- Marthar-thuun Halix Drath // On the Sevhar
- Lan-kar Maugrath // Origin — TBD
- Lan-kar Maugrath // His Standing — Devansh, Saa, and the Order
- The Velakhar (placeholder name) // Military Capability vs the Empire
- Valkry — The Velakhar Tongue // Names
- Valkry — The Velakhar Tongue // Open — the Author's
- The Vaeltharn (The Temple) // Overview
- The Vaeltharn (The Temple) // Authority & Selection
- The Marthar (The Military) // Authority & Selection
- The Marthar (The Military) // Tech (Marthar Signature Systems)
- The Marthar (The Military) // Open Items & Threads
- The Kharvurn (The Velakhar Fleet) // FTL & Operational Character
- The Kharvurn (The Velakhar Fleet) // Visual Identity, Culture & Life Aboard
- The Lan-kary & The Lan-kar (The Augmented Elite) // (entry name)
- The Lan-kary & The Lan-kar (The Augmented Elite) // The Trials & Selection
- The Lan-kary & The Lan-kar (The Augmented Elite) // The Order Marks — What They Are
- The Lan-kary & The Lan-kar (The Augmented Elite) // The Order Marks — Doctrinal Significance
- The Lan-kary & The Lan-kar (The Augmented Elite) // The Nine Orders — Structure
- The First Order // (subtitle)
- The First Order // What It Is
- The First Order // Identification
- The Second Order // (subtitle)
- The Second Order // Identification
- The Third Order // (subtitle)
- The Third Order // Identification
- The Fourth Order // (subtitle)
- The Fourth Order // Identification
- The Fifth Order // (subtitle)
- The Fifth Order // Identification
- The Sixth Order // (subtitle)
- The Sixth Order // Identification
- The Seventh Order // (subtitle)
- The Seventh Order // Identification
- The Eighth Order // (subtitle)
- The Eighth Order // Identification
- The Ninth Order // (subtitle)
- The Ninth Order // Identification
- Bone Steel // (subtitle)
- Bone Steel // Supply
- Bone Steel // Refinement
- The Velakhar Civil War Arc (future, DRAFT) // The Velakhar Split
- [openItems] // (openItems)
- Velakhar Places // Planets
- Velakhar Places // Open Items
- Halven // Sites & Institutions
- The Voice // Open Items
- *slug:* The Vaeltharn (The Temple) // (tags); The Marthar (The Military) // (tags); The Kharvurn (The Velakhar Fleet) // (tags); The Lan-kary & The Lan-kar (The Augmented Elite) // (tags); The First Order // (tags); The Second Order // (tags); The Third Order // (tags); The Fourth Order // (tags); The Fifth Order // (tags); The Sixth Order // (tags); The Seventh Order // (tags); The Eighth Order // (tags); The Ninth Order // (tags); Bone Steel // (tags)

**lankary** — prose 0
- —
- *slug:* The Lan-kary & The Lan-kar (The Augmented Elite) // (id); The First Order // (parents); The Second Order // (parents); The Third Order // (parents); The Fourth Order // (parents); The Fifth Order // (parents); The Sixth Order // (parents); The Seventh Order // (parents); The Eighth Order // (parents); The Ninth Order // (parents); Bone Steel // (parents)

**Maad** — prose 24
- Captain Renn Vesari Olethan // How The Other Pillars See Him ×3
- The Kharvurn (The Velakhar Fleet) // The Young Captain Everyone Is Watching (Renn) ×2
- Saa // What She Has Been Doing (1,200 Andromeda years of work)
- Marthar-thuun Halix Drath // Bearing
- Marthar-thuun Halix Drath // On the Sevhar
- Valkry — The Velakhar Tongue // Names
- The Leadership // Overview
- The Leadership // Origin & History
- The Leadership // Ranks
- The Leadership // Visual Identity
- The Leadership // Relationship to the Other Pillars
- The Leadership // Open Items & Threads
- The Vaeltharn (The Temple) // Origin & History
- The Vaeltharn (The Temple) // Relationship to the Other Pillars
- The Marthar (The Military) // Authority & Selection
- The Marthar (The Military) // Open Items & Threads
- The Korven (The Makers) // Relationship to the Other Pillars
- The Korven (The Makers) // The Drennvar's Secret FTL Research
- The Kharvurn (The Velakhar Fleet) // Relationship to the Other Pillars
- [openItems] // (openItems)
- The Sevhar // The Four Voices
- *slug:* The Leadership // (tags)

**Maren** — prose 35
- The Korven (The Makers) // Origin & History ×5
- Maren 3 // History ×4
- Maren 3 // Cultural Significance ×4
- Therrad // Sites & Institutions ×3
- The Korven (The Makers) // Structure ×2
- Velakhar Places // Systems ×2
- The Velakhar (placeholder name) // Overview
- Valkry — The Velakhar Tongue // Names
- The Korven (The Makers) // The Two Universities
- The Korven (The Makers) // Open Items & Threads
- The Kharvurn (The Velakhar Fleet) // Origin & History
- Velakhar Places // Planets
- Velakhar Places // Cities, Institutions, and Sites
- Velakhar Places // Open Items
- Therrad // History
- Maren 3 // (entry name)
- Maren 3 // Overview
- Maren 3 // Sites & Institutions
- Maren 3 // Access & Transit
- Maren 3 // Open Items
- The Dukhar // The Tiered Vote
- *slug:* The Korven (The Makers) // (tags); Maren 3 // (id); Maren 3 // (tags)

**Marlock** — prose 37
- The Marthar (The Military) // Visual Identity ×12
- The Marthar (The Military) // Tech (Marthar Signature Systems) ×8
- Marthar-thuun Halix Drath // Visual Identity ×2
- The Marthar (The Military) // Structure ×2
- The Marthar (The Military) // Open Items & Threads ×2
- The Korven (The Makers) // Open Items & Threads ×2
- Marthar-thuun Halix Drath // The Battle of Kavren
- Lan-kar Maugrath // Armor — Order I Configuration
- Valkry — The Velakhar Tongue // The Register Ladder
- Valkry — The Velakhar Tongue // On the Page
- The Marthar (The Military) // The Fall — The Marthar Sacred Ground
- The Marthar (The Military) // Relationship to the Other Pillars
- The Korven (The Makers) // Overview
- The Korven (The Makers) // The Two Classified Divisions
- The Korven (The Makers) // Visual Identity
- *slug:* The Marthar (The Military) // (tags); The Korven (The Makers) // (tags)

**marth** — prose 1
- Valkry — The Velakhar Tongue // The Phrases That Appear

**marth-** — prose 2
- The Marthar (The Military) // Ranks ×2

**Marthar** — prose 178
- The Marthar (The Military) // Relationship to the Other Pillars ×19
- The Marthar (The Military) // Origin & History ×11
- The Marthar (The Military) // Structure ×8
- The Kharvurn (The Velakhar Fleet) // Relationship to the Other Pillars ×7
- The Leadership // Relationship to the Other Pillars ×6
- The Vaeltharn (The Temple) // Relationship to the Other Pillars ×6
- The Korven (The Makers) // Relationship to the Other Pillars ×6
- The Marthar (The Military) // Overview ×4
- The Marthar (The Military) // The Fall — The Marthar Sacred Ground ×4
- The Kharvurn (The Velakhar Fleet) // Visual Identity, Culture & Life Aboard ×4
- Velakhar Places // Cities, Institutions, and Sites ×4
- Therrad // Sites & Institutions ×4
- Therrad // History ×4
- Captain Renn Vesari Olethan // How The Other Pillars See Him ×3
- The Marthar (The Military) // Authority & Selection ×3
- The Marthar (The Military) // Visual Identity ×3
- The Marthar (The Military) // Tech (Marthar Signature Systems) ×3
- The Marthar (The Military) // Open Items & Threads ×3
- The Kharvurn (The Velakhar Fleet) // Origin & History ×3
- The Lan-kary & The Lan-kar (The Augmented Elite) // Open Items & Threads ×3
- The Soren-en System // Therrad — The Habitable Planet ×3
- Velakhar Places // Planets ×3
- Therrad // Open Items ×3
- The Inquisition // The Temple & the Apparatus Around It ×3
- Captain Renn Vesari Olethan // Tactical Mind ×2
- The Leadership // Structure ×2
- The Vaeltharn (The Temple) // Authority & Selection ×2
- The Vaeltharn (The Temple) // Structure ×2
- The Marthar (The Military) // Ranks ×2
- The Korven (The Makers) // Overview ×2
- The Korven (The Makers) // Authority & Selection ×2
- The Korven (The Makers) // Structure ×2
- The Lan-kary & The Lan-kar (The Augmented Elite) // The Augmentation — Devansh's Black Blood ×2
- The First Order // Open Items & Threads ×2
- Therrad // Overview ×2
- Nomai // Overview ×2
- Devansh Sharma // His Power — The Black Liquid
- Saa // What She Has Been Doing (1,200 Andromeda years of work)
- Marthar-thuun Halix Drath // What He Is
- Marthar-thuun Halix Drath // Origin & Career
- Marthar-thuun Halix Drath // Bearing
- Marthar-thuun Halix Drath // Visual Identity
- Lan-kar Maugrath // What He Is to the Velakhar
- The Velakhar (placeholder name) // The Lan-kary — The Augmented Elite
- Valkry — The Velakhar Tongue // The Register Ladder
- Valkry — The Velakhar Tongue // Names
- The Leadership // Overview
- The Leadership // Authority & Selection
- The Vaeltharn (The Temple) // Ranks
- The Marthar (The Military) // (entry name)
- The Korven (The Makers) // Origin & History
- The Korven (The Makers) // Visual Identity
- The Kharvurn (The Velakhar Fleet) // (subtitle)
- The Kharvurn (The Velakhar Fleet) // Overview
- The Kharvurn (The Velakhar Fleet) // Authority & Selection
- The Kharvurn (The Velakhar Fleet) // Structure & Ranks
- The Kharvurn (The Velakhar Fleet) // The Lan-kary Fleet
- The Kharvurn (The Velakhar Fleet) // The Young Captain Everyone Is Watching (Renn)
- The Lan-kary & The Lan-kar (The Augmented Elite) // The Trials & Selection
- The Soren-en System // Strategic Importance
- The Soren-en System // Interior — The Waist City, Belly Hubs, and Transit
- Velakhar Places // Open Items
- Therrad // (subtitle)
- Therrad // Astronomy & Geography
- Maren 3 // History
- Nomai // Character
- The Sevhar // The Four Voices
- The Dukhar // The Tiered Vote
- The Inquisition // Overview
- The Inquisition // The Uniform — the sealed suit
- *slug:* Marthar-thuun Halix Drath // (parents); Marthar-thuun Halix Drath // (tags); The Marthar (The Military) // (id); The Marthar (The Military) // (tags); The Kharvurn (The Velakhar Fleet) // (tags); Therrad // (tags); The Sevhar // (tags)

**Marthar-en** — prose 3
- Valkry — The Velakhar Tongue // Names
- The Marthar (The Military) // Structure
- The Marthar (The Military) // Ranks

**Marthar-kar** — prose 7
- The Marthar (The Military) // Structure ×2
- Marthar-thuun Halix Drath // Personal Life
- The Marthar (The Military) // Authority & Selection
- The Marthar (The Military) // Ranks
- The Marthar (The Military) // Relationship to the Other Pillars
- Nomai // Character

**Marthar-thuun** — prose 29
- The Kharvurn (The Velakhar Fleet) // Authority & Selection ×4
- The Marthar (The Military) // Structure ×3
- Marthar-thuun Halix Drath // Visual Identity ×2
- The Marthar (The Military) // Ranks ×2
- The Marthar (The Military) // Open Items & Threads ×2
- The Sevhar // The Four Voices ×2
- Marthar-thuun Halix Drath // (entry name)
- Marthar-thuun Halix Drath // What He Is
- Marthar-thuun Halix Drath // Origin & Career
- Marthar-thuun Halix Drath // Open Items & Threads
- The Marthar (The Military) // Overview
- The Marthar (The Military) // Authority & Selection
- The Marthar (The Military) // Visual Identity
- The Korven (The Makers) // Visual Identity
- The Korven (The Makers) // Relationship to the Other Pillars
- The Kharvurn (The Velakhar Fleet) // Overview
- The Kharvurn (The Velakhar Fleet) // The Lan-kary Fleet
- The Kharvurn (The Velakhar Fleet) // Visual Identity, Culture & Life Aboard
- The Kharvurn (The Velakhar Fleet) // The Young Captain Everyone Is Watching (Renn)
- Therrad // Overview
- *slug:* Marthar-thuun Halix Drath // (tags)

**Marthar-vurn** — prose 4
- The Kharvurn (The Velakhar Fleet) // Structure & Ranks ×2
- Captain Renn Vesari Olethan // How The Other Pillars See Him
- The Kharvurn (The Velakhar Fleet) // Authority & Selection

**Marthuun** — prose 4
- The Marthar (The Military) // Ranks ×2
- Valkry — The Velakhar Tongue // The Sacred Word
- The Marthar (The Military) // Structure

**Marthuunvurn** — prose 1
- The Kharvurn (The Velakhar Fleet) // Structure & Ranks

**na** — prose 4
- Valkry — The Velakhar Tongue // The Register Ladder ×3
- Valkry — The Velakhar Tongue // The Phrases That Appear

**nhar** — prose 1
- Valkry — The Velakhar Tongue // The Phrases That Appear

**Nomai** — prose 14
- Nomai // Open Items ×4
- Nomai // Character ×3
- Nomai // Overview ×2
- Valkry — The Velakhar Tongue // Names
- The Vaeltharn (The Temple) // Structure
- Velakhar Places // Planets
- Velakhar Places // Open Items
- Nomai // (entry name)
- *slug:* Nomai // (id); Nomai // (tags)

**noth** — prose 1
- The Kharvurn (The Velakhar Fleet) // Visual Identity, Culture & Life Aboard

**Nothkar** — prose 1
- The Kharvurn (The Velakhar Fleet) // Ship Classes

**Nothkhar** — prose 1
- The Kharvurn (The Velakhar Fleet) // Visual Identity, Culture & Life Aboard

**Nothvurn** — prose 2
- The Kharvurn (The Velakhar Fleet) // Ship Classes
- The Kharvurn (The Velakhar Fleet) // Open Items & Threads

**nugan** — prose 1
- Valkry — The Velakhar Tongue // The Register Ladder

**ordren** — prose 2
- Valkry — The Velakhar Tongue // The Register Ladder
- Valkry — The Velakhar Tongue // The Phrases That Appear

**Osari** — prose 6
- Ossarai-Vhen // Overview ×2
- Valkry — The Velakhar Tongue // Names
- Book One — The Kidnap Arc // Group A — Alia's People
- Book One — The Kidnap Arc // Emotional Spine (DRAFT)
- Ossarai-Vhen // (subtitle)
- *slug:* Ossarai-Vhen // (tags)

**Ossarai** — prose 2
- Valkry — The Velakhar Tongue // Names ×2

**Ossarai-Vhen** — prose 16
- Book One — The Kidnap Arc // Group A — Alia's People ×5
- Valkry — The Velakhar Tongue // Names ×2
- Book One — The Kidnap Arc // Emotional Spine (DRAFT) ×2
- Ossarai-Vhen // Overview ×2
- Ossarai-Vhen // The Voice ×2
- Ossarai-Vhen // (entry name)
- The Silent Party // What They Have Done
- The Instrument (Devansh's 'Bridge') // Pull and Push
- *slug:* Ossarai-Vhen // (id); Ossarai-Vhen // (tags)

**Othen** — prose 18
- The Korven (The Makers) // The Two Universities ×4
- The Korven (The Makers) // Structure ×2
- Maren 3 // Cultural Significance ×2
- Maren 3 // Open Items ×2
- Valkry — The Velakhar Tongue // Names
- The Korven (The Makers) // Open Items & Threads
- Velakhar Places // Planets
- Velakhar Places // Cities, Institutions, and Sites
- Therrad // Sites & Institutions
- Maren 3 // Overview
- Maren 3 // Sites & Institutions
- Maren 3 // History
- *slug:* Maren 3 // (tags)

**Renn** — prose 31
- Captain Renn Vesari Olethan // Saa and Devansh ×6
- Captain Renn Vesari Olethan // How The Other Pillars See Him ×5
- The Kharvurn (The Velakhar Fleet) // The Young Captain Everyone Is Watching (Renn) ×4
- Yomadden 4 // Renn's Origin & Devansh's Involvement ×4
- The Kharvurn (The Velakhar Fleet) // Open Items & Threads ×2
- Saa // What She Has Been Doing (1,200 Andromeda years of work)
- Captain Renn Vesari Olethan // (entry name)
- Captain Renn Vesari Olethan // What He Is
- Captain Renn Vesari Olethan // Yomadden 4 — The Catch
- Captain Renn Vesari Olethan // The Shadow Army Years (writer eyes only)
- Valkry — The Velakhar Tongue // Names
- Shadow Army // How The Shadow Army Moves
- Yomadden 4 // (subtitle)
- Yomadden 4 // Overview
- Yomadden 4 // Alignment & Political Status
- *slug:* Captain Renn Vesari Olethan // (id); The Kharvurn (The Velakhar Fleet) // (tags); Yomadden 4 // (tags)

**Reskar** — prose 3
- Valkry — The Velakhar Tongue // Names
- The Korven (The Makers) // Structure
- The Korven (The Makers) // Open Items & Threads

**rulth** — prose 1
- Valkry — The Velakhar Tongue // How It Sounds

**sekh** — prose 5
- Valkry — The Velakhar Tongue // The Register Ladder
- The Vaeltharn (The Temple) // Ranks
- The Vaeltharn (The Temple) // Visual Identity
- The Vaeltharn (The Temple) // Relationship to the Other Pillars
- The Marthar (The Military) // Relationship to the Other Pillars

**Sev** — prose 4
- The Marthar (The Military) // Ranks ×2
- The Kharvurn (The Velakhar Fleet) // Structure & Ranks ×2

**sev-** — prose 1
- The Marthar (The Military) // Ranks

**sevh** — prose 1
- Valkry — The Velakhar Tongue // The Register Ladder

**Sevhar** — prose 80
- The Inquisition // The Hand — head of the Inquisition ×6
- The Inquisition // The Temple & the Apparatus Around It ×5
- The Kharvurn (The Velakhar Fleet) // Authority & Selection ×4
- The Leadership // Open Items & Threads ×3
- The Sevhar // Overview ×3
- The Sevhar // Powers & the Dukhar ×3
- The Inquisition // Overview ×3
- Captain Renn Vesari Olethan // How The Other Pillars See Him ×2
- The Leadership // Overview ×2
- The Leadership // Relationship to the Other Pillars ×2
- The Vaeltharn (The Temple) // Relationship to the Other Pillars ×2
- The Marthar (The Military) // Authority & Selection ×2
- The Marthar (The Military) // Structure ×2
- The Korven (The Makers) // Overview ×2
- The Korven (The Makers) // Relationship to the Other Pillars ×2
- The Kharvurn (The Velakhar Fleet) // Visual Identity, Culture & Life Aboard ×2
- The Kharvurn (The Velakhar Fleet) // Relationship to the Other Pillars ×2
- The Soren-en System // Soren-en — The Megastructure ×2
- The Soren-en System // Strategic Importance ×2
- Saa // What She Has Been Doing (1,200 Andromeda years of work)
- Marthar-thuun Halix Drath // What He Is
- Marthar-thuun Halix Drath // The Battle of Kavren
- Marthar-thuun Halix Drath // Visual Identity
- Captain Renn Vesari Olethan // The Performance
- Valkry — The Velakhar Tongue // The Register Ladder
- Valkry — The Velakhar Tongue // Open — the Author's
- The Leadership // Authority & Selection
- The Leadership // Structure
- The Vaeltharn (The Temple) // Overview
- The Vaeltharn (The Temple) // Origin & History
- The Marthar (The Military) // Overview
- The Marthar (The Military) // Ranks
- The Korven (The Makers) // Authority & Selection
- The Korven (The Makers) // Tiers (Informal — Not Ranks)
- The Korven (The Makers) // Visual Identity
- The Kharvurn (The Velakhar Fleet) // Overview
- The Kharvurn (The Velakhar Fleet) // The Lan-kary Fleet
- The Kharvurn (The Velakhar Fleet) // Open Items & Threads
- The Soren-en System // The Gate Network — In-System + One External
- Velakhar Places // Cities, Institutions, and Sites
- Halven // Cultural Significance
- Therrad // Overview
- Therrad // Sites & Institutions
- The Sevhar // (entry name)
- The Sevhar // Saa's Hand
- The Sevhar // Open / To Develop
- The Dukhar // Overview
- The Dukhar // The Tiered Vote
- *slug:* Marthar-thuun Halix Drath // (tags); The Leadership // (tags); The Sevhar // (id); The Sevhar // (tags)

**Sevkar** — prose 6
- Marthar-thuun Halix Drath // Origin & Career
- Valkry — The Velakhar Tongue // The Register Ladder
- The Marthar (The Military) // Structure
- The Marthar (The Military) // Ranks
- The Marthar (The Military) // Tech (Marthar Signature Systems)
- The Kharvurn (The Velakhar Fleet) // Structure & Ranks

**Sevthuun** — prose 8
- Marthar-thuun Halix Drath // The Secret (writer eyes only) ×3
- The Marthar (The Military) // Ranks ×3
- Marthar-thuun Halix Drath // Origin & Career
- The Marthar (The Military) // Structure

**Sevthuunvurn** — prose 9
- The Kharvurn (The Velakhar Fleet) // The Lan-kary Fleet ×5
- Captain Renn Vesari Olethan // What He Is
- Captain Renn Vesari Olethan // Visual Identity
- The Kharvurn (The Velakhar Fleet) // Structure & Ranks
- The Kharvurn (The Velakhar Fleet) // Visual Identity, Culture & Life Aboard

**Sevvurn** — prose 2
- The Kharvurn (The Velakhar Fleet) // Structure & Ranks ×2

**sho** — prose 2
- Valkry — The Velakhar Tongue // The Phrases That Appear ×2

**Soren-en** — prose 95
- The Soren-en System // The Gate Network — In-System + One External ×10
- The Marthar (The Military) // Structure ×6
- The Kharvurn (The Velakhar Fleet) // FTL & Operational Character ×6
- The Soren-en System // Interior — The Waist City, Belly Hubs, and Transit ×5
- Velakhar Places // Planets ×5
- Velakhar Places // Cities, Institutions, and Sites ×5
- The Velakhar (placeholder name) // Overview ×4
- Velakhar Places // Systems ×4
- Therrad // Overview ×4
- The Leadership // Structure ×3
- Therrad // Access & Transit ×3
- Valkry — The Velakhar Tongue // Names ×2
- The Leadership // Open Items & Threads ×2
- The Kharvurn (The Velakhar Fleet) // Origin & History ×2
- The Soren-en System // Overview ×2
- The Soren-en System // Activation of Soren-en ×2
- The Soren-en System // Gate Age and History ×2
- The Soren-en System // Why This System Became the Capital ×2
- Halven // Cultural Significance ×2
- Halven // Access & Transit ×2
- The Instrument (Devansh's 'Bridge') // Origin ×2
- The Dukhar // Sessions & Politics ×2
- Valkry — The Velakhar Tongue // Open — the Author's
- The Vaeltharn (The Temple) // Overview
- The Vaeltharn (The Temple) // Structure
- The Korven (The Makers) // The Drennvar's Secret FTL Research
- The Soren-en System // (entry name)
- The Soren-en System // Astronomy — The Twin-Star Binary
- The Soren-en System // Strategic Importance
- The Soren-en System // Open Items
- Velakhar Places // Open Items
- Cosmic & Cross-World Places // Open Items
- Halven // Overview
- Therrad // (subtitle)
- Therrad // Astronomy & Geography
- Therrad // Sites & Institutions
- Therrad // History
- The Sevhar // Overview
- The Dukhar // Origin
- The Dukhar // The Hall (to design)
- *slug:* The Leadership // (tags); The Soren-en System // (id); The Soren-en System // (tags); Therrad // (parents); Therrad // (tags); The Sevhar // (tags); The Dukhar // (tags)

**Tessen** — prose 3
- Marthar-thuun Halix Drath // The Droid
- Marthar-thuun Halix Drath // Personal Life
- Valkry — The Velakhar Tongue // Names

**thar** — prose 2
- Valkry — The Velakhar Tongue // The Register Ladder
- Valkry — The Velakhar Tongue // On the Page

**Tharen** — prose 17
- The Leadership // Structure ×4
- The Leadership // Relationship to the Other Pillars ×3
- The Leadership // Ranks ×2
- The Leadership // Visual Identity ×2
- Valkry — The Velakhar Tongue // The Register Ladder
- Valkry — The Velakhar Tongue // Names
- The Leadership // Authority & Selection
- The Marthar (The Military) // Structure
- The Marthar (The Military) // Relationship to the Other Pillars
- Velakhar Places // Cities, Institutions, and Sites
- *slug:* The Leadership // (tags)

**Tharven** — prose 5
- The Korven (The Makers) // The Two Classified Divisions ×2
- Valkry — The Velakhar Tongue // Open — the Author's
- The Korven (The Makers) // Origin & History
- The Korven (The Makers) // Open Items & Threads
- *slug:* The Korven (The Makers) // (tags)

**Tharvurn** — prose 4
- The Kharvurn (The Velakhar Fleet) // Visual Identity, Culture & Life Aboard ×2
- The Kharvurn (The Velakhar Fleet) // Ship Classes
- The Kharvurn (The Velakhar Fleet) // Open Items & Threads

**Therrad** — prose 78
- The Marthar (The Military) // Structure ×6
- The Korven (The Makers) // The Two Universities ×5
- Velakhar Places // Cities, Institutions, and Sites ×4
- The Marthar (The Military) // The Fall — The Marthar Sacred Ground ×3
- Velakhar Places // Planets ×3
- Therrad // Sites & Institutions ×3
- Therrad // History ×3
- Maren 3 // Overview ×3
- Maren 3 // Cultural Significance ×3
- The Korven (The Makers) // Structure ×2
- The Korven (The Makers) // The Two Classified Divisions ×2
- The Korven (The Makers) // Relationship to the Other Pillars ×2
- The Soren-en System // Soren-en — The Megastructure ×2
- Therrad // Overview ×2
- Therrad // Access & Transit ×2
- Therrad // Open Items ×2
- Maren 3 // History ×2
- Marthar-thuun Halix Drath // Origin & Career
- Marthar-thuun Halix Drath // The Droid
- Captain Renn Vesari Olethan // Tactical Mind
- The Velakhar (placeholder name) // Overview
- The Velakhar (placeholder name) // The Lan-kary — The Augmented Elite
- The Velakhar (placeholder name) // Xenophobia
- Valkry — The Velakhar Tongue // Names
- The Marthar (The Military) // Ranks
- The Marthar (The Military) // Open Items & Threads
- The Korven (The Makers) // Overview
- The Korven (The Makers) // Origin & History
- The Korven (The Makers) // The Drennvar's Secret FTL Research
- The Kharvurn (The Velakhar Fleet) // Overview
- The Kharvurn (The Velakhar Fleet) // Origin & History
- The Kharvurn (The Velakhar Fleet) // FTL & Operational Character
- The Kharvurn (The Velakhar Fleet) // Relationship to the Other Pillars
- The Lan-kary & The Lan-kar (The Augmented Elite) // The Trials & Selection
- The Soren-en System // Overview
- The Soren-en System // Astronomy — The Twin-Star Binary
- The Soren-en System // Therrad — The Habitable Planet
- The Soren-en System // Second Planet — Moon-Analog
- The Soren-en System // The Gate Network — In-System + One External
- The Soren-en System // Why This System Became the Capital
- The Soren-en System // Strategic Importance
- The Soren-en System // Open Items
- The Soren-en System // Interior — The Waist City, Belly Hubs, and Transit
- Velakhar Places // Systems
- Therrad // (entry name)
- The Dukhar // The Tiered Vote
- *slug:* The Marthar (The Military) // (tags); The Korven (The Makers) // (tags); The Soren-en System // (tags); Therrad // (id); Therrad // (tags)

**Theven** — prose 25
- Captain Renn Vesari Olethan // How The Other Pillars See Him ×3
- The Kharvurn (The Velakhar Fleet) // The Young Captain Everyone Is Watching (Renn) ×2
- [openItems] // (openItems) ×2
- Saa // What She Has Been Doing (1,200 Andromeda years of work)
- Marthar-thuun Halix Drath // Bearing
- Marthar-thuun Halix Drath // On the Sevhar
- Valkry — The Velakhar Tongue // Names
- The Leadership // Overview
- The Leadership // Origin & History
- The Leadership // Ranks
- The Leadership // Visual Identity
- The Leadership // Relationship to the Other Pillars
- The Leadership // Open Items & Threads
- The Vaeltharn (The Temple) // Origin & History
- The Vaeltharn (The Temple) // Relationship to the Other Pillars
- The Marthar (The Military) // Authority & Selection
- The Marthar (The Military) // Open Items & Threads
- The Korven (The Makers) // Relationship to the Other Pillars
- The Korven (The Makers) // The Drennvar's Secret FTL Research
- The Kharvurn (The Velakhar Fleet) // Relationship to the Other Pillars
- The Sevhar // The Four Voices
- *slug:* The Leadership // (tags)

**-thuun** — prose 3
- The Marthar (The Military) // Ranks ×2
- Valkry — The Velakhar Tongue // The Sacred Word

**to** — prose 2
- Valkry — The Velakhar Tongue // The Phrases That Appear ×2

**Torvurn** — prose 1
- The Kharvurn (The Velakhar Fleet) // Ship Classes

**vad** — prose 1
- Valkry — The Velakhar Tongue // The Phrases That Appear

**vael** — prose 8
- Valkry — The Velakhar Tongue // The Phrases That Appear ×3
- Valkry — The Velakhar Tongue // The Sacred Word ×2
- Valkry — The Velakhar Tongue // How It Sounds
- Valkry — The Velakhar Tongue // The Register Ladder
- The Marthar (The Military) // The Fall — The Marthar Sacred Ground

**Vaeleth** — prose 1
- Valkry — The Velakhar Tongue // The Register Ladder

**Vaelkar** — prose 49
- The Vaeltharn (The Temple) // Visual Identity ×11
- The Vaeltharn (The Temple) // Structure ×6
- The Vaeltharn (The Temple) // Relationship to the Other Pillars ×4
- The Vaeltharn (The Temple) // Authority & Selection ×3
- The Vaeltharn (The Temple) // Ranks ×3
- The Marthar (The Military) // Structure ×3
- Valkry — The Velakhar Tongue // The Register Ladder ×2
- The Marthar (The Military) // The Fall — The Marthar Sacred Ground ×2
- The Marthar (The Military) // Relationship to the Other Pillars ×2
- The Kharvurn (The Velakhar Fleet) // Ship Classes ×2
- Halven // Cultural Significance ×2
- Nomai // Overview ×2
- Valkry — The Velakhar Tongue // Open — the Author's
- The Vaeltharn (The Temple) // Origin & History
- The Vaeltharn (The Temple) // Open Items & Threads
- The Marthar (The Military) // Tech (Marthar Signature Systems)
- The Kharvurn (The Velakhar Fleet) // Visual Identity, Culture & Life Aboard
- The Kharvurn (The Velakhar Fleet) // Relationship to the Other Pillars
- Nomai // Character

**Vaeltharn** — prose 90
- The Vaeltharn (The Temple) // Relationship to the Other Pillars ×10
- The Vaeltharn (The Temple) // Origin & History ×5
- The Marthar (The Military) // Relationship to the Other Pillars ×4
- The Korven (The Makers) // Relationship to the Other Pillars ×4
- The Vaeltharn (The Temple) // Overview ×3
- The Vaeltharn (The Temple) // Open Items & Threads ×3
- The Korven (The Makers) // Overview ×3
- The Korven (The Makers) // Visual Identity ×3
- Halven // Overview ×3
- The Vaeltharn (The Temple) // Structure ×2
- The Kharvurn (The Velakhar Fleet) // Relationship to the Other Pillars ×2
- The Soren-en System // The Gate Network — In-System + One External ×2
- Marthar-thuun Halix Drath // Bearing
- Captain Renn Vesari Olethan // The Shadow Army Years (writer eyes only)
- Captain Renn Vesari Olethan // How The Other Pillars See Him
- Lan-kar Maugrath // What He Is to the Velakhar
- The Velakhar (placeholder name) // Overview
- The Leadership // Overview
- The Leadership // Origin & History
- The Leadership // Authority & Selection
- The Leadership // Structure
- The Leadership // Relationship to the Other Pillars
- The Vaeltharn (The Temple) // (entry name)
- The Marthar (The Military) // Overview
- The Marthar (The Military) // Visual Identity
- The Marthar (The Military) // The Fall — The Marthar Sacred Ground
- The Korven (The Makers) // The Two Classified Divisions
- The Korven (The Makers) // The Drennvar's Secret FTL Research
- The Kharvurn (The Velakhar Fleet) // Overview
- The Kharvurn (The Velakhar Fleet) // Origin & History
- The Kharvurn (The Velakhar Fleet) // FTL & Operational Character
- The Kharvurn (The Velakhar Fleet) // The Young Captain Everyone Is Watching (Renn)
- The Lan-kary & The Lan-kar (The Augmented Elite) // The Trials & Selection
- The Lan-kary & The Lan-kar (The Augmented Elite) // Devansh's Relationship to the Lan-kar (Lock)
- The First Order // Open Items & Threads
- The Second Order // Open Items & Threads
- The Third Order // Open Items & Threads
- The Fourth Order // Open Items & Threads
- The Fifth Order // Open Items & Threads
- The Sixth Order // Open Items & Threads
- The Seventh Order // Open Items & Threads
- The Eighth Order // Open Items & Threads
- The Ninth Order // Open Items & Threads
- The Aliens // What They Actually Are
- The Soren-en System // Overview
- The Soren-en System // Astronomy — The Twin-Star Binary
- The Soren-en System // Why This System Became the Capital
- The Soren-en System // Open Items
- The Soren-en System // Interior — The Waist City, Belly Hubs, and Transit
- Velakhar Places // Cities, Institutions, and Sites
- Velakhar Places // Open Items
- Halven // Sites & Institutions
- Halven // History
- Therrad // Overview
- The Sevhar // The Four Voices
- The Sevhar // Powers & the Dukhar
- The Dukhar // Sessions & Politics
- The Inquisition // The Temple & the Apparatus Around It
- *slug:* The Vaeltharn (The Temple) // (id); The Vaeltharn (The Temple) // (tags); Halven // (tags); The Sevhar // (tags)

**Vaelthuun** — prose 33
- Valkry — The Velakhar Tongue // The Sacred Word ×3
- Velakhar Places // Cities, Institutions, and Sites ×3
- The Leadership // Authority & Selection ×2
- The Leadership // Open Items & Threads ×2
- The Vaeltharn (The Temple) // Structure ×2
- The Soren-en System // Soren-en — The Megastructure ×2
- Velakhar Places // Planets ×2
- Lan-kar Maugrath // What He Is to the Velakhar
- Valkry — The Velakhar Tongue // The Register Ladder
- Valkry — The Velakhar Tongue // Open — the Author's
- The Leadership // Origin & History
- The Vaeltharn (The Temple) // Origin & History
- The Vaeltharn (The Temple) // Authority & Selection
- The Marthar (The Military) // Origin & History
- The Marthar (The Military) // Relationship to the Other Pillars
- The Korven (The Makers) // Origin & History
- The Lan-kary & The Lan-kar (The Augmented Elite) // The Augmentation — Devansh's Black Blood
- Velakhar Places // Systems
- Halven // (subtitle)
- Halven // Overview
- Halven // Sites & Institutions
- The Sevhar // Overview
- The Sevhar // Open / To Develop
- The Inquisition // Overview
- *slug:* The Inquisition // (tags)

**Valkar** — prose 14
- Valkry — The Velakhar Tongue // What It Is ×5
- House Nyralis // FTL & The Navigators
- House Valkar // (entry name)
- Valkry — The Velakhar Tongue // (subtitle)
- Valkry — The Velakhar Tongue // The Register Ladder
- Valkry — The Velakhar Tongue // Names
- [glossary] // (glossary)
- Imperial Places // Systems
- Imperial Places // Planets
- The Cindrel Imperium // Structural Note
- *slug:* House Valkar // (id); Valkry — The Velakhar Tongue // (tags)

**Valkry** — prose 41
- Valkry — The Velakhar Tongue // What It Is ×4
- Valkry — The Velakhar Tongue // The Register Ladder ×4
- Valkry — The Velakhar Tongue // Names ×4
- Valkry — The Velakhar Tongue // Where the Language Lives ×4
- Valkry — The Velakhar Tongue // On the Page ×3
- [openItems] // (openItems) ×3
- The Vaeltharn (The Temple) // Open Items & Threads ×2
- The Aliens // What They Actually Are ×2
- Marthar-thuun Halix Drath // Open Items & Threads
- Valkry — The Velakhar Tongue // (entry name)
- Valkry — The Velakhar Tongue // The Sacred Word
- Valkry — The Velakhar Tongue // The Phrases That Appear
- Valkry — The Velakhar Tongue // Open — the Author's
- The Leadership // Open Items & Threads
- The Marthar (The Military) // Ranks
- The Marthar (The Military) // The Fall — The Marthar Sacred Ground
- The Kharvurn (The Velakhar Fleet) // Overview
- The Kharvurn (The Velakhar Fleet) // Structure & Ranks
- The Kharvurn (The Velakhar Fleet) // Visual Identity, Culture & Life Aboard
- The Lan-kary & The Lan-kar (The Augmented Elite) // Overview
- The Lan-kary & The Lan-kar (The Augmented Elite) // Open Items & Threads
- The Voice // The Voice and the Aliens
- The Dukhar // Overview
- *slug:* Valkry — The Velakhar Tongue // (id); Valkry — The Velakhar Tongue // (tags)

**-var** — prose 1
- Valkry — The Velakhar Tongue // Open — the Author's

**ve'** — prose 3
- Valkry — The Velakhar Tongue // How It Sounds
- Valkry — The Velakhar Tongue // The Register Ladder
- Valkry — The Velakhar Tongue // The Phrases That Appear

**Velakhar** — prose 401
- The Kharvurn (The Velakhar Fleet) // FTL & Operational Character ×15
- The Soren-en System // Interior — The Waist City, Belly Hubs, and Transit ×14
- The Marthar (The Military) // Origin & History ×11
- The Velakhar (placeholder name) // How the Empire Found Out ×10
- [openItems] // (openItems) ×9
- The Velakhar (placeholder name) // Overview ×8
- The Marthar (The Military) // Tech (Marthar Signature Systems) ×8
- The Velakhar (placeholder name) // Relationship with Empire ×7
- The Korven (The Makers) // The Drennvar's Secret FTL Research ×7
- The Soren-en System // Why This System Became the Capital ×7
- The Kharvurn (The Velakhar Fleet) // Origin & History ×6
- The Lan-kary & The Lan-kar (The Augmented Elite) // Timing — The Project Within The Institutionalization ×6
- The Velakhar (placeholder name) // Emotional Dampening ×5
- The Korven (The Makers) // Origin & History ×5
- The Soren-en System // Soren-en — The Megastructure ×5
- The Soren-en System // The Gate Network — In-System + One External ×5
- The Voice // The Velakhar and the Voice — Dampening ×5
- The Inquisition // Overview ×5
- House Nyralis // FTL & The Navigators ×4
- The Velakhar (placeholder name) // Military Capability vs the Empire ×4
- Valkry — The Velakhar Tongue // What It Is ×4
- Valkry — The Velakhar Tongue // The Register Ladder ×4
- The Vaeltharn (The Temple) // Overview ×4
- Bone Steel // Origin ×4
- Shadow Army // How The Shadow Army Moves ×4
- The Aliens // What They Actually Are ×4
- The Soren-en System // Overview ×4
- The Voice // Voice-Sensitives Among the Velakhar — the Heresy ×4
- Saa // What She Has Been Doing (1,200 Andromeda years of work) ×3
- Marthar-thuun Halix Drath // What He Is ×3
- Marthar-thuun Halix Drath // The Battle of Kavren ×3
- The Velakhar (placeholder name) // The Abandonment — How the Routes Closed (LOCKED) ×3
- The Velakhar (placeholder name) // The Lan-kary — The Augmented Elite ×3
- The Velakhar (placeholder name) // Theven Maad — Current Leader ×3
- Valkry — The Velakhar Tongue // How It Sounds ×3
- The Leadership // Structure ×3
- The Vaeltharn (The Temple) // Origin & History ×3
- The Vaeltharn (The Temple) // Visual Identity ×3
- The Marthar (The Military) // Authority & Selection ×3
- The Marthar (The Military) // Visual Identity ×3
- The Kharvurn (The Velakhar Fleet) // The Young Captain Everyone Is Watching (Renn) ×3
- The Lan-kary & The Lan-kar (The Augmented Elite) // Overview ×3
- The Lan-kary & The Lan-kar (The Augmented Elite) // Origin — The Device & The Early Failures ×3
- The Lan-kary & The Lan-kar (The Augmented Elite) // The Trials & Selection ×3
- The Aliens // Alien FTL — Varied & Strange ×3
- [glossary] // (glossary) ×3
- Velakhar Places // Systems ×3
- The Cindrel Imperium // Overview ×3
- Halven // Overview ×3
- Halven // Cultural Significance ×3
- Therrad // History ×3
- Devansh Sharma // His Power — The Black Liquid ×2
- Marthar-thuun Halix Drath // Personal Life ×2
- Captain Renn Vesari Olethan // The Shadow Army Years (writer eyes only) ×2
- Captain Renn Vesari Olethan // How The Other Pillars See Him ×2
- The Velakhar (placeholder name) // What They Know About Devansh ×2
- Valkry — The Velakhar Tongue // The Phrases That Appear ×2
- Valkry — The Velakhar Tongue // On the Page ×2
- The Leadership // Visual Identity ×2
- The Vaeltharn (The Temple) // Authority & Selection ×2
- The Vaeltharn (The Temple) // Ranks ×2
- The Marthar (The Military) // Overview ×2
- The Marthar (The Military) // Structure ×2
- The Marthar (The Military) // Ranks ×2
- The Korven (The Makers) // Authority & Selection ×2
- The Korven (The Makers) // Visual Identity ×2
- The Kharvurn (The Velakhar Fleet) // Overview ×2
- The Lan-kary & The Lan-kar (The Augmented Elite) // Personal vs Institutional Loyalty — Future Arc (DRAFT) ×2
- Bone Steel // What This Means For The Velakhar ×2
- Bone Steel // Open Items & Threads ×2
- The 12 Relics // Current Relic Distribution ×2
- The Aliens // The Empire–Alien DMZ ×2
- The Longevity Economy // Overview ×2
- The Decade of Returns (Book One Backstory) // Timing ×2
- The Decade of Returns (Book One Backstory) // Where This Material Lives — The Spin-Off (planned) ×2
- The Soren-en System // Energy & Strategic Vulnerability ×2
- The Soren-en System // Strategic Importance ×2
- Velakhar Places // Planets ×2
- Velakhar Places // Open Items ×2
- The Cindrel Imperium // How the Empire Functions & Endures (WORKING MODEL — author to refine) ×2
- Halven // History ×2
- Nomai // Overview ×2
- Nomai // Character ×2
- Nomai // Open Items ×2
- The Sevhar // Overview ×2
- The Inquisition // Why It Exists — the Voice-Cults ×2
- Devansh Sharma // What the Power Costs Him Day to Day (LOCKED)
- Devansh Sharma // Exploration — Decade of Returns (locked)
- Saa // Why She Stayed
- Saa // Relationship with Devansh (her perspective)
- Marthar-thuun Halix Drath // (subtitle)
- Marthar-thuun Halix Drath // Origin & Career
- Marthar-thuun Halix Drath // The Droid
- Captain Renn Vesari Olethan // What He Is
- Captain Renn Vesari Olethan // Origin & Career
- Captain Renn Vesari Olethan // Visual Identity
- Lan-kar Maugrath // His Standing — Devansh, Saa, and the Order
- Lan-kar Maugrath // What He Is to the Velakhar
- Lan-kar Maugrath // Visual Identity
- Lan-kar Maugrath // Open Items & Threads
- The Velakhar (placeholder name) // (entry name)
- The Velakhar (placeholder name) // Their Religion — The Quiet Lord
- The Velakhar (placeholder name) // Language and Culture
- The Velakhar (placeholder name) // Xenophobia
- Valkry — The Velakhar Tongue // (entry name)
- Valkry — The Velakhar Tongue // Where the Language Lives
- The Leadership // (subtitle)
- The Leadership // Overview
- The Leadership // Origin & History
- The Leadership // Open Items & Threads
- The Vaeltharn (The Temple) // (subtitle)
- The Vaeltharn (The Temple) // Structure
- The Marthar (The Military) // (subtitle)
- The Marthar (The Military) // The Fall — The Marthar Sacred Ground
- The Marthar (The Military) // Relationship to the Other Pillars
- The Korven (The Makers) // (subtitle)
- The Korven (The Makers) // Overview
- The Korven (The Makers) // The Two Classified Divisions
- The Korven (The Makers) // Tiers (Informal — Not Ranks)
- The Kharvurn (The Velakhar Fleet) // (entry name)
- The Kharvurn (The Velakhar Fleet) // (subtitle)
- The Kharvurn (The Velakhar Fleet) // Structure & Ranks
- The Kharvurn (The Velakhar Fleet) // Visual Identity, Culture & Life Aboard
- The Kharvurn (The Velakhar Fleet) // Open Items & Threads
- The Lan-kary & The Lan-kar (The Augmented Elite) // Order I's Lan-kar — Maugrath
- The Lan-kary & The Lan-kar (The Augmented Elite) // The Order Marks — Material & Position
- Bone Steel // What It Is
- Shadow Army // Cost to Devansh — The Deployment Load (LOCKED)
- The Eternal War // Overview
- Book One — The Kidnap Arc // Book Structure — LOCKED
- Book One — The Kidnap Arc // Group A — Alia's People
- Book One — The Kidnap Arc // Group B — Devansh's School Friends
- Book One — The Kidnap Arc // Tone and Texture
- Book One — The Kidnap Arc // Emotional Spine (DRAFT)
- The Velakhar Civil War Arc (future, DRAFT) // (entry name)
- The Velakhar Civil War Arc (future, DRAFT) // (subtitle)
- The Velakhar Civil War Arc (future, DRAFT) // The Velakhar Split
- [themes] // (themes)
- The Soren-en System // (subtitle)
- The Soren-en System // Astronomy — The Twin-Star Binary
- The Soren-en System // Second Planet — Moon-Analog
- The Soren-en System // Activation of Soren-en
- The Soren-en System // Gate Age and History
- Velakhar Places // (entry name)
- Velakhar Places // Overview
- Velakhar Places // Cities, Institutions, and Sites
- Cosmic & Cross-World Places // Galaxies
- Cosmic & Cross-World Places // Regions Within Andromeda
- The Cindrel Imperium // Structural Note
- Halven // Sites & Institutions
- Halven // Access & Transit
- Therrad // Overview
- Therrad // Access & Transit
- Maren 3 // Overview
- Maren 3 // History
- Maren 3 // Access & Transit
- Nomai // (subtitle)
- Yomadden 4 // Alignment & Political Status
- The Silent Party // Operational Profile
- The Voice // The Voice and the Aliens
- The Voice // Open Items
- The Sevhar // (subtitle)
- The Dukhar // (subtitle)
- The Dukhar // Overview
- The Dukhar // Membership & the Covenant
- The Dukhar // Origin
- The Inquisition // (subtitle)
- The Inquisition // The Enforcer — the working rank
- The Inquisition // The Hand — head of the Inquisition
- The Inquisition // The Register & the Seal
- *slug:* Marthar-thuun Halix Drath // (tags); Captain Renn Vesari Olethan // (tags); The Velakhar (placeholder name) // (id); The Velakhar (placeholder name) // (tags); Valkry — The Velakhar Tongue // (parents); Valkry — The Velakhar Tongue // (tags); The Leadership // (parents); The Leadership // (tags); The Vaeltharn (The Temple) // (parents); The Vaeltharn (The Temple) // (tags); The Marthar (The Military) // (parents); The Marthar (The Military) // (tags); The Korven (The Makers) // (parents); The Korven (The Makers) // (tags); The Kharvurn (The Velakhar Fleet) // (parents); The Kharvurn (The Velakhar Fleet) // (tags); The Lan-kary & The Lan-kar (The Augmented Elite) // (parents); The Lan-kary & The Lan-kar (The Augmented Elite) // (tags); The Velakhar Civil War Arc (future, DRAFT) // (id); The Velakhar Civil War Arc (future, DRAFT) // (tags); The Soren-en System // (parents); The Soren-en System // (tags); Velakhar Places // (id); Velakhar Places // (parents); Velakhar Places // (tags); Halven // (parents); Halven // (tags); Therrad // (tags); Maren 3 // (parents); Maren 3 // (tags); Nomai // (parents); Nomai // (tags); Yomadden 4 // (tags); The Sevhar // (parents); The Sevhar // (tags); The Dukhar // (parents); The Dukhar // (tags); The Inquisition // (parents); The Inquisition // (tags)

**veln** — prose 1
- The Marthar (The Military) // Ranks

**Velnvurn** — prose 3
- Captain Renn Vesari Olethan // Origin & Career
- Captain Renn Vesari Olethan // Visual Identity
- The Kharvurn (The Velakhar Fleet) // Structure & Ranks

**vesh** — prose 15
- Valkry — The Velakhar Tongue // The Phrases That Appear ×10
- Valkry — The Velakhar Tongue // The Register Ladder ×4
- The Marthar (The Military) // The Fall — The Marthar Sacred Ground

**Veshvurn** — prose 3
- The Kharvurn (The Velakhar Fleet) // Ship Classes
- The Kharvurn (The Velakhar Fleet) // The Lan-kary Fleet
- The Kharvurn (The Velakhar Fleet) // Open Items & Threads

**Vesh-walker** — prose 3
- The Marthar (The Military) // Tech (Marthar Signature Systems) ×2
- The Marthar (The Military) // Open Items & Threads

**Vesren** — prose 6
- Marthar-thuun Halix Drath // Open Items & Threads ×2
- Marthar-thuun Halix Drath // Personal Life
- Captain Renn Vesari Olethan // Open Items & Threads
- Valkry — The Velakhar Tongue // Names
- The Inquisition // The Temple & the Apparatus Around It

**vhen** — prose 0
- —
- *slug:* The Dukhar // (tags)

**-vurn** — prose 2
- The Kharvurn (The Velakhar Fleet) // Structure & Ranks ×2

**-y** — prose 1
- Valkry — The Velakhar Tongue // Names

**Yomadden** — prose 22
- Captain Renn Vesari Olethan // Visual Identity ×3
- Captain Renn Vesari Olethan // Origin & Career ×2
- Captain Renn Vesari Olethan // Saa and Devansh ×2
- Captain Renn Vesari Olethan // Open Items & Threads ×2
- Captain Renn Vesari Olethan // (subtitle)
- Captain Renn Vesari Olethan // What He Is
- Captain Renn Vesari Olethan // Tactical Mind
- Captain Renn Vesari Olethan // The Performance
- Captain Renn Vesari Olethan // Personal Life
- Valkry — The Velakhar Tongue // Names
- The Kharvurn (The Velakhar Fleet) // The Young Captain Everyone Is Watching (Renn)
- Imperial Places // Open Items
- Yomadden 4 // (entry name)
- Yomadden 4 // Overview
- Yomadden 4 // Alignment & Political Status
- Yomadden 4 // Renn's Origin & Devansh's Involvement
- Yomadden 4 // Open Items
- *slug:* Captain Renn Vesari Olethan // (tags); Yomadden 4 // (id); Yomadden 4 // (tags)

---

## Appendix B — look-alikes that are not Valkry

Counted and set aside so a later diff does not read them as part of the language. Re-measured
against this snapshot.

### B.1 Stated in the bible not to be Valkry

| Name | Prose | Slug | Clog | What it is |
|---|---|---|---|---|
| Maugrath | 24 | 4 | 36 | Lan-kar of Order I. Saa-given; the Lan-kary entry states Lan-kar names do not follow Valkry conventions |
| Vesari | 10 | 1 | 6 | Renn’s Saa-given middle name, from the language of the Vanished. Placeholder |
| Olethan | 10 | 1 | 6 | Renn’s Saa-given surname, from the language of the Vanished. Placeholder |
| Saavharin | 2 | 0 | 5 | Saa’s true name, SAAVHARIN-Σ.IX — her own people’s language |
| Kharzi | 11 | 1 | 5 | Shadow General, Kharzi the Wrath — not Velakhar |
| Drogan | 18 | 2 | 5 | Shadow General — not Velakhar; his kingdom’s dead language is a separate open item |
| Threth | 34 | 2 | 20 | Shadow General, placeholder name — her species’ coordinate-string is ‘Threth-Veld-Korrai’ |
| Drathameer | 6 | 0 | 3 | the wizard-aliens’ world; the bible calls the name provisional and likely to change |
| Asari | 6 | 0 | 1 | the Asari Vol — a swarm-class psychic alien species |

*The Lan-kary & The Lan-kar (The Augmented Elite) // Overview* states it directly: “Lan-kar names are
GIVEN BY SAA. They are not Velakhar names. They do not follow Valkry conventions.” *The Kharvurn //
Open Items & Threads* adds that “Vesari and Olethan are placeholders” from the Vanished’s language.

### B.2 Imperial and other names that rhyme with Valkry

No statement anywhere connects these to the Velakhar tongue. Several are close enough to Valkry
words to matter in a rename: `Tharkuun` against `Marthuun` and `Vaelthuun`; `Korrath` against
`korth`; `Sarath` against `Drath`; `Halgard` against `Halven` and `Halvethun`.

| Name | Prose | Slug | Clog | What it is |
|---|---|---|---|---|
| Cindrel | 91 | 14 | 37 | Imperial ruling House; the Cindrel Imperium |
| Nyralis | 31 | 1 | 6 | Imperial Great House, water-world |
| Korrath | 12 | 1 | 2 | Imperial Great House, extreme industrial |
| Sarath | 6 | 1 | 0 | Imperial Great House, disgraced core |
| Tharkuun | 5 | 1 | 1 | Imperial Great House, semi-core. Since renamed House Idnir Wolb Ambradak |
| Varadan | 6 | 1 | 0 | Imperial Great House, frontier oath-keepers |
| Virell | 9 | 1 | 1 | Imperial Great House, frontier military culture |
| Halgard | 24 | 2 | 2 | the Halgardi homeworld |
| Halgardi | 47 | 2 | 2 | House Cindrel’s army |
| Cyranus | 14 | 2 | 1 | throne-world of House Cindrel |
| Dyonosys | 12 | 0 | 13 | the Dyonosys System, placeholder name for the Founding Years setting |
