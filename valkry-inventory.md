# Valkry — baseline word inventory

Measured from `story_mindmap.html` as it stands on 2026-12-31. Read-only: nothing in the bible was
altered to produce this, and nothing was committed. This file is a measuring instrument. It proposes
no change, no fix and no new word.

## How the counts were taken

`DEFAULTS` was brace-matched out of the file and parsed as JSON. Every top-level key and list group
was walked except `changelog`, which was walked separately and is reported in its own column.
Text was split into three streams, because a rename costs differently in each:

- **prose** — entry names, subtitles, and every thread item. This is the headline count.
- **slug** — entry ids, `parents`, `tags`, `pinnedIds`. Lowercase and hyphenated by convention there,
  so lowercase in this column is house style, not drift.
- **clog** — changelog lines. Counted, held apart, not treated as live text.

A word scores a hit when a token matches it exactly — possessive `'s` and a plural `-s` stripped — or
when it is a component of a hyphenated token (`Korven-built`, `NOTHKAR-class`). Hyphenated compounds
that are themselves headwords (`Marthar-thuun`, `Lan-kar`, `Soren-en`) match whole and are not also
counted under their parts. Six words are homographs of English or of another proper noun; their rows
carry a corrected count and a note saying what was excluded.

**Distinct Valkry and Valkry-derived words found: 119.** 57 are defined in the `valkry`
entry; 62 are in use elsewhere with no definition there. Total prose appearances across all of
them: 2,462.

A further 9 names look Valkry but the bible states they are not, and 11 more are Imperial or other
names that merely rhyme with it. Both sets are listed in Appendix B so a later diff does not mistake
them for the language.

## The inventory

Alphabetical, case-insensitive, one word per row. Locations are *entry name // thread name*; where a
word has more than six, the row points to Appendix A, which carries all of them.

| Word | Meaning | Gloss given in | Kind | Prose | Slug | Clog | Forms found | Locations |
|---|---|---|---|---|---|---|---|---|
| **Belven** | a Korven workshop surname | — | name | 2 | 0 | 1 | `Belven`×2 | The Korven (The Makers) // Structure; The Korven (The Makers) // Open Items & Threads |
| **dav** | 2 (number) | valkry entry | number | 1 | 0 | 0 | `dav`×1 | Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases |
| **dekh** | 10 (number) | valkry entry | number | 1 | 0 | 0 | `dekh`×1 | Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases |
| **doth** | 8 (number) | valkry entry | number | 1 | 0 | 0 | `doth`×1 | Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases |
| **Drath** | family name — Halix, Tessen and Vesren Drath <br>*the family name only; 2 further lowercase hits of the string are the Valkry verb drath* | — | name | 18 | 1 | n/a | `Drath`×14, `DRATH`×4 · slug: `halix-drath`×1 | Marthar-thuun Halix Drath // Personal Life ×3; Captain Renn Vesari Olethan // How The Other Pillars See Him ×2; Saa // What She Has Been Doing (1,200 Andromeda years of work); Marthar-thuun Halix Drath // (entry name); Marthar-thuun Halix Drath // What He Is; Marthar-thuun Halix Drath // The Battle of Kavren; **+9 more — Appendix A** |
| **drath** | to break — to lose the Quiet; to panic <br>*the verb only; the other 18 hits of the string are the family name Drath* | valkry entry | verb | 2 | 0 | n/a | `drath`×2 | Valkry — The Velakhar Tongue // Lexicon — Verbs; Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery |
| **dren** | the dead; a corpse | valkry entry | noun | 2 | 0 | 1 | `dren`×1, `DREN`×1 | Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots; The Marthar (The Military) // The Fall — The Marthar Sacred Ground |
| **Drennar** | Marthar rank 3, veteran squad member. Also the Drennar Wreath, the sensor halo | — | rank | 4 | 0 | 2 | `DRENNAR`×3, `Drennar`×1 | The Marthar (The Military) // Ranks; The Marthar (The Military) // Visual Identity; The Marthar (The Military) // Tech (Marthar Signature Systems); The Kharvurn (The Velakhar Fleet) // Structure & Ranks |
| **Drennvar** | the Korven's classified division — bonding-keying physics, shadow-tech, Lan-kar gear, observation-collapse FTL. The Drennvar vault sits on Therrad | — | institution | 56 | 2 | 22 | `Drennvar`×49, `DRENNVAR`×3, `Drennvar-made`×1, `Drennvar-engineered`×1, `Drennvar-built`×1, `Drennvar-restricted`×1 · slug: `drennvar`×2 | The Korven (The Makers) // The Two Classified Divisions ×5; The Korven (The Makers) // Relationship to the Other Pillars ×4; Bone Steel // Refinement ×4; The Korven (The Makers) // The Drennvar's Secret FTL Research ×3; The Soren-en System // The Gate Network — In-System + One External ×3; The Soren-en System // Interior — The Waist City, Belly Hubs, and Transit ×3; **+26 more — Appendix A** |
| **Drennvurn** | Kharvurn rank 3, chief petty officer. Parallel to Drennar | — | rank | 3 | 0 | 0 | `Drennvurn`×3 | The Kharvurn (The Velakhar Fleet) // Structure & Ranks ×3 |
| **Drevath** | Vaeltharn rank 4, Council Elder | — | rank | 2 | 0 | 1 | `DREVATH`×2 | The Vaeltharn (The Temple) // Authority & Selection; The Vaeltharn (The Temple) // Ranks |
| **Drevathar** | the Council of Elders — the collective form of Drevath | — | institution | 18 | 1 | 3 | `Drevathar`×17, `DREVATHAR`×1 · slug: `drevathar`×1 | The Vaeltharn (The Temple) // Authority & Selection ×5; The Vaeltharn (The Temple) // Open Items & Threads ×4; The Vaeltharn (The Temple) // Ranks ×2; Captain Renn Vesari Olethan // How The Other Pillars See Him; The Vaeltharn (The Temple) // Origin & History; The Vaeltharn (The Temple) // Structure; **+4 more — Appendix A** |
| **Drevhar** | small reconnaissance drones carried by squad scouts | — | equipment | 4 | 0 | 1 | `Drevhar`×3, `DREVHAR`×1 | The Marthar (The Military) // Tech (Marthar Signature Systems); The Marthar (The Military) // Relationship to the Other Pillars; The Marthar (The Military) // Open Items & Threads; The Kharvurn (The Velakhar Fleet) // Ship Classes |
| **dro** | to go | valkry entry | verb | 1 | 0 | 0 | `dro`×1 | Valkry — The Velakhar Tongue // Lexicon — Verbs |
| **du** | plural particle, placed before the noun (du kar = soldiers) | valkry entry | particle | 9 | 0 | 6 | `du`×5, `DU`×4 | The Marthar (The Military) // The Fall — The Marthar Sacred Ground ×4; Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery ×2; Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots; Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases; The Dukhar // Overview |
| **du'** | we / us | valkry entry | pronoun | 7 | 0 | 4 | `du'`×4, `Du'`×3 | Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases ×4; Valkry — The Velakhar Tongue // Sound; Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery; Valkry — The Velakhar Tongue // Pronouns |
| **Dukhar** | the peoples; the Velakhar Senate. du + khar | valkry entry; Dukhar entry | institution | 27 | 2 | 18 | `Dukhar`×25, `DUKHAR`×2 · slug: `dukhar`×2 | The Sevhar // Powers & the Dukhar ×5; The Inquisition // The Hand — head of the Inquisition ×3; The Leadership // Open Items & Threads ×2; Velakhar Places // Cities, Institutions, and Sites ×2; The Sevhar // Overview ×2; The Dukhar // Overview ×2; **+10 more — Appendix A** |
| **en** | 1 (number) <br>*the numeral only; the other hits of the string are the entry id soren-en-system. The bible nowhere connects the numeral to the -en of Marthar-en, Kharvurn-en or Korvuun-en ("First Maker")* | valkry entry | number | 1 | 0 | n/a | `en`×1 | Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases |
| **-eth** | genitive: of / belonging to. High-register words only <br>*counted by hand: the tokeniser strips the leading hyphen, so these three fold into eth automatically* | valkry entry | particle | 3 | 0 | n/a | `-eth`×3 | Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery; Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases; Valkry — The Velakhar Tongue // Rules for Coining New Words |
| **eth** | breath; the held breath <br>*the noun only; the string's other 3 appearances are the genitive -eth, counted on its own row* | valkry entry | noun | 1 | 0 | n/a | `eth`×1 | Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots |
| **Ethvurn** | Ethvurn-class cruisers — the Kharvurn's workhorses | — | ship class | 4 | 0 | 2 | `Ethvurn-class`×3, `ETHVURN-class`×1 | Captain Renn Vesari Olethan // What He Is; Captain Renn Vesari Olethan // His Cruiser; The Kharvurn (The Velakhar Fleet) // Ship Classes; The Kharvurn (The Velakhar Fleet) // The Young Captain Everyone Is Watching (Renn) |
| **gan** | blood; also the verb to swear (a blood-oath) | valkry entry | noun/verb | 3 | 0 | 1 | `gan`×3 | Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots; Valkry — The Velakhar Tongue // Lexicon — Verbs; Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases |
| **Halix** | given name — Marthar-thuun Halix Drath | — | name | 20 | 1 | 14 | `Halix`×19, `HALIX`×1 · slug: `halix-drath`×1 | Captain Renn Vesari Olethan // How The Other Pillars See Him ×4; Saa // What She Has Been Doing (1,200 Andromeda years of work) ×2; The Kharvurn (The Velakhar Fleet) // The Young Captain Everyone Is Watching (Renn) ×2; Saa // Relationship with Devansh (her perspective); Marthar-thuun Halix Drath // (entry name); Marthar-thuun Halix Drath // What He Is; **+9 more — Appendix A** |
| **Halven** | the Vaelthuun holy planet; site of the founding miracle | — | place | 89 | 3 | 36 | `Halven`×83, `HALVEN`×5, `Halven-witnesses`×1 · slug: `halven`×3 | The Soren-en System // The Gate Network — In-System + One External ×6; The Vaeltharn (The Temple) // Structure ×5; The Vaeltharn (The Temple) // Overview ×4; The Kharvurn (The Velakhar Fleet) // FTL & Operational Character ×4; Velakhar Places // Cities, Institutions, and Sites ×4; Halven // Sites & Institutions ×4; **+38 more — Appendix A** |
| **Halvethun** | the High Priest; head of the Vaeltharn. Vaeltharn rank 5 | — | rank | 54 | 1 | 12 | `Halvethun`×47, `HALVETHUN`×6, `Halvethuns`×1 · slug: `halvethun`×1 | The Vaeltharn (The Temple) // Authority & Selection ×7; The Vaeltharn (The Temple) // Relationship to the Other Pillars ×3; The Vaeltharn (The Temple) // Open Items & Threads ×3; Marthar-thuun Halix Drath // Bearing ×2; The Vaeltharn (The Temple) // Origin & History ×2; The Vaeltharn (The Temple) // Ranks ×2; **+28 more — Appendix A** |
| **huln** | the empty; the Hollow — the augmented elite, hollowed so the Nhar find nothing to take | valkry entry | noun/rank | 2 | 0 | 2 | `huln`×1, `Huln`×1 | Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots; Valkry — The Velakhar Tongue // Ranks (native / Standard) |
| **ka** | question particle, sentence-final | valkry entry | particle | 3 | 0 | 1 | `ka`×3 | Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery ×2; Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases |
| **kar** | soldier; one. Marthar rank 2, the line soldier | valkry entry; Marthar Ranks | noun/rank | 8 | 8 | 7 | `kar`×5, `Kar`×2, `KAR`×1 · slug: `lan-kar-tbd`×8 | Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery ×2; The Marthar (The Military) // Ranks ×2; Marthar-thuun Halix Drath // Origin & Career; Marthar-thuun Halix Drath // Personal Life; Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots; Valkry — The Velakhar Tongue // Ranks (native / Standard) |
| **Karvurn** | Kharvurn rank 2, petty officer | — | rank | 1 | 0 | 0 | `Karvurn`×1 | The Kharvurn (The Velakhar Fleet) // Structure & Ranks |
| **Kavren** | the world and the battle of the Battle of Kavren; 'the Fearless of Kavren' | — | place | 16 | 1 | 8 | `Kavren`×16 · slug: `kavren`×1 | Marthar-thuun Halix Drath // The Battle of Kavren ×4; Marthar-thuun Halix Drath // What He Is ×2; Marthar-thuun Halix Drath // Origin & Career ×2; Marthar-thuun Halix Drath // The Secret (writer eyes only) ×2; Marthar-thuun Halix Drath // Visual Identity ×2; Marthar-thuun Halix Drath // Open Items & Threads ×2; **+2 more — Appendix A** |
| **kesh** | 5 (number) | valkry entry | number | 1 | 0 | 0 | `kesh`×1 | Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases |
| **khar** | kin, host, a people (collective) | valkry entry | noun | 6 | 0 | 3 | `khar`×6 | Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots ×3; Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery; The Kharvurn (The Velakhar Fleet) // Visual Identity, Culture & Life Aboard; The Dukhar // Overview |
| **Kharthar** | Kharthar-class carriers | — | ship class | 1 | 0 | 2 | `KHARTHAR-class`×1 | The Kharvurn (The Velakhar Fleet) // Ship Classes |
| **Kharvurn** | the dark-host, the host gathered in the void — the Velakhar Fleet | Kharvurn entry | institution | 97 | 5 | 39 | `Kharvurn`×85, `KHARVURN`×8, `Generationally-Kharvurn`×1, `Kharvurn-specific`×1, `Kharvurn-deployed`×1, `KHARVURN-THUUN'S`×1 · slug: `kharvurn`×5 | The Kharvurn (The Velakhar Fleet) // Relationship to the Other Pillars ×15; The Kharvurn (The Velakhar Fleet) // The Lan-kary Fleet ×9; The Kharvurn (The Velakhar Fleet) // Overview ×6; The Kharvurn (The Velakhar Fleet) // FTL & Operational Character ×5; The Soren-en System // Interior — The Waist City, Belly Hubs, and Transit ×5; Velakhar Places // Cities, Institutions, and Sites ×5; **+34 more — Appendix A** |
| **Kharvurn-en** | Commodore. Kharvurn rank 7 | — | rank | 4 | 0 | 0 | `Kharvurn-en`×4 | The Kharvurn (The Velakhar Fleet) // Structure & Ranks ×2; Captain Renn Vesari Olethan // How The Other Pillars See Him; The Kharvurn (The Velakhar Fleet) // Authority & Selection |
| **Kharvurn-thuun** | Fleet Admiral. Kharvurn rank 9 | — | rank | 30 | 0 | 4 | `Kharvurn-thuun`×27, `KHARVURN-THUUN`×3 | The Kharvurn (The Velakhar Fleet) // Authority & Selection ×5; The Kharvurn (The Velakhar Fleet) // The Young Captain Everyone Is Watching (Renn) ×3; Saa // What She Has Been Doing (1,200 Andromeda years of work) ×2; The Kharvurn (The Velakhar Fleet) // Structure & Ranks ×2; Therrad // Sites & Institutions ×2; Captain Renn Vesari Olethan // (subtitle); **+15 more — Appendix A** |
| **korth** | to burn; the pyre-rite (the korth) | valkry entry | verb | 8 | 0 | 1 | `korth`×8 | Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery ×5; Valkry — The Velakhar Tongue // Lexicon — Verbs ×2; Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases |
| **Korv-walker** | bipedal and quadrupedal combat frames, squad-support up to house-sized | — | equipment | 7 | 0 | 1 | `Korv-walkers`×5, `KORV-WALKERS`×1, `Korv-walker`×1 | The Marthar (The Military) // Tech (Marthar Signature Systems) ×4; The Marthar (The Military) // Relationship to the Other Pillars; The Marthar (The Military) // Open Items & Threads; The Korven (The Makers) // Origin & History |
| **Korven** | the Makers — the Velakhar engineering pillar | — | institution | 149 | 7 | 29 | `Korven`×131, `KORVEN`×10, `Korven-built`×2, `Korven-trained`×1, `Korven-developed`×1, `Korven-made`×1, `first-Korven`×1, `Korven-Worked`×1, `Korven-Marthar`×1 · slug: `korven`×7 | The Korven (The Makers) // Relationship to the Other Pillars ×14; The Marthar (The Military) // Visual Identity ×6; The Kharvurn (The Velakhar Fleet) // Origin & History ×6; The Leadership // Relationship to the Other Pillars ×5; The Marthar (The Military) // Tech (Marthar Signature Systems) ×5; Therrad // Sites & Institutions ×5; **+56 more — Appendix A** |
| **Korvuun** | a Korven maker; the member-word of the pillar | — | role | 21 | 0 | 1 | `Korvuun`×20, `KORVUUN`×1 | The Korven (The Makers) // Authority & Selection ×7; The Korven (The Makers) // Tiers (Informal — Not Ranks) ×6; The Korven (The Makers) // Visual Identity ×2; Captain Renn Vesari Olethan // His Cruiser; Captain Renn Vesari Olethan // How The Other Pillars See Him; The Marthar (The Military) // Structure; **+3 more — Appendix A** |
| **Korvuun-en** | First Maker — head of the Korven, elected by the guild masters | Korven entry | rank | 16 | 0 | 3 | `Korvuun-en`×12, `KORVUUN-EN`×4 | The Korven (The Makers) // Authority & Selection ×4; The Korven (The Makers) // Relationship to the Other Pillars ×3; The Korven (The Makers) // Overview ×2; Captain Renn Vesari Olethan // How The Other Pillars See Him; The Korven (The Makers) // Tiers (Informal — Not Ranks); The Korven (The Makers) // Visual Identity; **+4 more — Appendix A** |
| **lan** | 9 (number) <br>*the numeral only; the other hits of the string are quoted "Lan-kar"* | valkry entry | number | 1 | 0 | n/a | `lan`×1 | Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases |
| **Lan-kar** | one of the Nine — the augmented commander of an Order | — | rank | 148 | 3 | 45 | `Lan-kar`×127, `LAN-KAR`×21 · slug: `lan-kar`×3 | The Kharvurn (The Velakhar Fleet) // The Lan-kary Fleet ×12; The Lan-kary & The Lan-kar (The Augmented Elite) // Overview ×11; The Lan-kary & The Lan-kar (The Augmented Elite) // The Two Tiers — Lan-kar & Lan-kary ×8; The Lan-kary & The Lan-kar (The Augmented Elite) // Timing — The Project Within The Institutionalization ×6; The Lan-kary & The Lan-kar (The Augmented Elite) // Devansh's Relationship to the Lan-kar (Lock) ×6; The Lan-kary & The Lan-kar (The Augmented Elite) // Open Items & Threads ×6; **+63 more — Appendix A** |
| **Lan-kary** | the augmented elite as a body | — | institution | 169 | 14 | 50 | `Lan-kary`×153, `LAN-KARY`×16 · slug: `lan-kary`×14 | The Kharvurn (The Velakhar Fleet) // The Lan-kary Fleet ×14; The Lan-kary & The Lan-kar (The Augmented Elite) // Overview ×9; The Lan-kary & The Lan-kar (The Augmented Elite) // The Two Tiers — Lan-kar & Lan-kary ×9; The Velakhar (placeholder name) // The Lan-kary — The Augmented Elite ×8; The Marthar (The Military) // Relationship to the Other Pillars ×7; The Vaeltharn (The Temple) // Structure ×5; **+75 more — Appendix A** |
| **lankary** | the entry id of the Lan-kary entry; the parent id of all nine Orders | — (structural only) | id | 0 | 11 | 6 | — · slug: `lankary`×11 | — |
| **Maad** | family name — Theven Maad, head of the Leadership | — | name | 23 | 1 | 13 | `Maad`×22, `MAAD`×1 · slug: `theven-maad`×1 | Captain Renn Vesari Olethan // How The Other Pillars See Him ×3; The Kharvurn (The Velakhar Fleet) // The Young Captain Everyone Is Watching (Renn) ×2; Saa // What She Has Been Doing (1,200 Andromeda years of work); Marthar-thuun Halix Drath // Bearing; Marthar-thuun Halix Drath // On the Sevhar; The Leadership // Overview; **+14 more — Appendix A** |
| **Maren** | Maren 3 — older Korven industrial heart | — | place | 34 | 3 | 16 | `Maren`×28, `MAREN`×6 · slug: `maren`×3 | The Korven (The Makers) // Origin & History ×5; Maren 3 // History ×4; Maren 3 // Cultural Significance ×4; Therrad // Sites & Institutions ×3; The Korven (The Makers) // Structure ×2; Velakhar Places // Systems ×2; **+14 more — Appendix A** |
| **Marlock** | the Marthar's bonded exoskeleton | — | equipment | 34 | 2 | 7 | `Marlock`×20, `MARLOCK`×4, `Marlocks`×4, `MARLOCKS`×2, `Marlock-grade`×1, `MARLOCK-INTEGRATED`×1, `Marlock-augmented`×1, `Marlock-to-Marlock`×1 · slug: `marlock`×2 | The Marthar (The Military) // Visual Identity ×12; The Marthar (The Military) // Tech (Marthar Signature Systems) ×7; Marthar-thuun Halix Drath // Visual Identity ×2; The Marthar (The Military) // Structure ×2; The Marthar (The Military) // Open Items & Threads ×2; The Korven (The Makers) // Open Items & Threads ×2; **+7 more — Appendix A** |
| **marth** | the line; the battle-line; rank | valkry entry | noun | 5 | 0 | 2 | `marth`×5 | The Marthar (The Military) // Ranks ×2; Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery; Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots; Valkry — The Velakhar Tongue // Rules for Coining New Words |
| **Marthar** | the line-fortress (marth + thar); proper name for a great wall; the Velakhar military pillar | valkry entry; Marthar entry | institution | 178 | 7 | 42 | `Marthar`×164, `MARTHAR`×9, `MARTHARS`×1, `Marthar-attached`×1, `Marthar-recruited`×1, `Marthar-trained`×1, `Korven-Marthar`×1 · slug: `marthar`×7 | The Marthar (The Military) // Relationship to the Other Pillars ×19; The Marthar (The Military) // Origin & History ×11; The Marthar (The Military) // Structure ×8; The Kharvurn (The Velakhar Fleet) // Relationship to the Other Pillars ×7; The Leadership // Relationship to the Other Pillars ×6; The Vaeltharn (The Temple) // Relationship to the Other Pillars ×6; **+64 more — Appendix A** |
| **Marthar-en** | Marthar rank 7, battalion / regimental commander | — | rank | 2 | 0 | 1 | `Marthar-en`×1, `MARTHAR-EN`×1 | The Marthar (The Military) // Structure; The Marthar (The Military) // Ranks |
| **Marthar-kar** | Marthar rank 8, field-general | — | rank | 7 | 0 | 2 | `Marthar-kar`×6, `MARTHAR-KAR`×1 | The Marthar (The Military) // Structure ×2; Marthar-thuun Halix Drath // Personal Life; The Marthar (The Military) // Authority & Selection; The Marthar (The Military) // Ranks; The Marthar (The Military) // Relationship to the Other Pillars; Nomai // Character |
| **Marthar-thuun** | Lord of the Line. Marthar rank 9, head of the pillar | Marthar entry | rank | 29 | 1 | 10 | `Marthar-thuun`×26, `MARTHAR-THUUN`×3 · slug: `marthar-thuun`×1 | The Kharvurn (The Velakhar Fleet) // Authority & Selection ×4; The Marthar (The Military) // Structure ×3; Marthar-thuun Halix Drath // Visual Identity ×2; The Marthar (The Military) // Ranks ×2; The Marthar (The Military) // Open Items & Threads ×2; The Sevhar // The Four Voices ×2; **+14 more — Appendix A** |
| **Marthar-vurn** | Admiral. Kharvurn rank 8 | — | rank | 4 | 0 | 0 | `Marthar-vurn`×4 | The Kharvurn (The Velakhar Fleet) // Structure & Ranks ×2; Captain Renn Vesari Olethan // How The Other Pillars See Him; The Kharvurn (The Velakhar Fleet) // Authority & Selection |
| **Marthuun** | lieutenant / line-officer (lit. line-lord). Marthar rank 5 | valkry entry; Marthar Ranks | rank | 4 | 0 | 4 | `Marthuun`×2, `marthuun`×1, `MARTHUUN`×1 | The Marthar (The Military) // Ranks ×2; Valkry — The Velakhar Tongue // Ranks (native / Standard); The Marthar (The Military) // Structure |
| **Marthvurn** | Lieutenant. Kharvurn rank 5 | — | rank | 1 | 0 | 0 | `Marthvurn`×1 | The Kharvurn (The Velakhar Fleet) // Structure & Ranks |
| **na** | now / ongoing tense particle | valkry entry | particle | 4 | 0 | 1 | `na`×4 | Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery ×3; Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases |
| **nhar** | the enemy; the Choir — so absolute it became their proper name | valkry entry | noun | 2 | 0 | 0 | `nhar`×1, `Nhar`×1 | Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots ×2 |
| **Nomai** | Velakhar frontier outpost planet; the Nomai wall | — | place | 14 | 2 | 5 | `Nomai`×13, `NOMAI`×1 · slug: `nomai`×2 | Nomai // Open Items ×4; Nomai // Character ×3; Nomai // Overview ×2; Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots; The Vaeltharn (The Temple) // Structure; Velakhar Places // Planets; **+2 more — Appendix A** |
| **norr** | 7 (number) | valkry entry | number | 1 | 0 | 0 | `norr`×1 | Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases |
| **noth** | night | valkry entry | noun | 3 | 0 | 1 | `noth`×3 | Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots ×2; The Kharvurn (The Velakhar Fleet) // Visual Identity, Culture & Life Aboard |
| **Nothkar** | Nothkar-class patrol corvettes | — | ship class | 1 | 0 | 1 | `NOTHKAR-class`×1 | The Kharvurn (The Velakhar Fleet) // Ship Classes |
| **Nothkhar** | the night-kin — the Kharvurn's sailors on long deep-sector tours. noth + khar | valkry entry; Kharvurn entry | institution | 2 | 0 | 3 | `Nothkhar`×1, `NOTHKHAR`×1 | Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots; The Kharvurn (The Velakhar Fleet) // Visual Identity, Culture & Life Aboard |
| **Nothvurn** | Nothvurn-class small-mission craft | — | ship class | 2 | 0 | 1 | `NOTHVURN-class`×1, `Nothvurn-class`×1 | The Kharvurn (The Velakhar Fleet) // Ship Classes; The Kharvurn (The Velakhar Fleet) // Open Items & Threads |
| **nu** | negation particle, before the verb | valkry entry | particle | 3 | 0 | 1 | `nu`×3 | Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery ×2; Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases |
| **ordren** | the risen tainted dead — the dead the Quiet did not take | valkry entry | noun | 1 | 0 | 0 | `ordren`×1 | Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots |
| **Osari** | spacer name for Ossarai-Vhen | Ossarai-Vhen entry | place | 4 | 1 | 1 | `Osari`×2, `OSARI`×2 · slug: `osari`×1 | Book One — The Kidnap Arc // Group A — Alia's People; Book One — The Kidnap Arc // Emotional Spine (DRAFT); Ossarai-Vhen // (subtitle); Ossarai-Vhen // Overview |
| **Ossarai** | the name element in Ossarai-Vhen, 'the world of Ossarai' | valkry entry | place | 2 | 0 | 0 | `Ossarai`×1, `Ossarai-Vhen'`×1 | Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots; Ossarai-Vhen // Overview |
| **Ossarai-Vhen** | abandoned ruin-world in the uncharted alien sector | valkry entry | place | 14 | 2 | 8 | `Ossarai-Vhen`×12, `OSSARAI-VHEN`×2 · slug: `ossarai-vhen`×2 | Book One — The Kidnap Arc // Group A — Alia's People ×5; Book One — The Kidnap Arc // Emotional Spine (DRAFT) ×2; Ossarai-Vhen // The Voice ×2; Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots; Ossarai-Vhen // (entry name); Ossarai-Vhen // Overview; **+2 more — Appendix A** |
| **Othen** | Korven workshop surname; the Othen Institute on Maren 3 | — | name | 17 | 1 | 6 | `Othen`×14, `OTHEN`×3 · slug: `othen-institute`×1 | The Korven (The Makers) // The Two Universities ×4; The Korven (The Makers) // Structure ×2; Maren 3 // Cultural Significance ×2; Maren 3 // Open Items ×2; The Korven (The Makers) // Open Items & Threads; Velakhar Places // Planets; **+5 more — Appendix A** |
| **Renn** | birth name from Yomadden 4 — Captain Renn Vesari Olethan | — | name | 31 | 3 | 12 | `Renn`×29, `RENN`×2 · slug: `renn`×2, `renn-vesari-olethan`×1 | Captain Renn Vesari Olethan // Saa and Devansh ×6; Captain Renn Vesari Olethan // How The Other Pillars See Him ×5; The Kharvurn (The Velakhar Fleet) // The Young Captain Everyone Is Watching (Renn) ×4; Yomadden 4 // Renn's Origin & Devansh's Involvement ×4; The Kharvurn (The Velakhar Fleet) // Open Items & Threads ×2; Saa // What She Has Been Doing (1,200 Andromeda years of work); **+9 more — Appendix A** |
| **Reskar** | a Korven workshop surname | — | name | 2 | 0 | 1 | `Reskar`×2 | The Korven (The Makers) // Structure; The Korven (The Makers) // Open Items & Threads |
| **sa** | he / she / it / they (Valkry does not gender the third person) | valkry entry | pronoun | 1 | 0 | 0 | `sa`×1 | Valkry — The Velakhar Tongue // Pronouns |
| **sav** | 6 (number) | valkry entry | number | 1 | 0 | 0 | `sav`×1 | Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases |
| **sekh** | to silence — to put down the risen dead; the sekh rite | valkry entry; Vaeltharn entry | verb | 5 | 0 | 0 | `sekh`×5 | Valkry — The Velakhar Tongue // Lexicon — Verbs; The Vaeltharn (The Temple) // Ranks; The Vaeltharn (The Temple) // Visual Identity; The Vaeltharn (The Temple) // Relationship to the Other Pillars; The Marthar (The Military) // Relationship to the Other Pillars |
| **Sev** | the address form of Sevkar and Sevvurn; the cant acknowledgement 'Held, Sev'. Also sev- as a rank element, the watch kept over soldiers | valkry entry; Marthar Ranks | address | 7 | 0 | 3 | `Sev`×6, `sev`×1 | The Marthar (The Military) // Ranks ×3; Valkry — The Velakhar Tongue // Ranks (native / Standard) ×2; The Kharvurn (The Velakhar Fleet) // Structure & Ranks ×2 |
| **Sevh** | 'the kept' — in the Fall inscription DU DREN, DU SEVH | Marthar: The Fall | noun | 1 | 0 | 1 | `SEVH`×1 | The Marthar (The Military) // The Fall — The Marthar Sacred Ground |
| **Sevhar** | the Velakhar ruling council of the four pillar-heads. Also the Sevhar Pulse | — | institution | 80 | 4 | 30 | `Sevhar`×71, `SEVHAR`×8, `Sevhar-adjacent`×1 · slug: `sevhar`×4 | The Inquisition // The Hand — head of the Inquisition ×6; The Inquisition // The Temple & the Apparatus Around It ×5; The Kharvurn (The Velakhar Fleet) // Authority & Selection ×4; The Leadership // Open Items & Threads ×3; The Sevhar // Overview ×3; The Sevhar // Powers & the Dukhar ×3; **+42 more — Appendix A** |
| **Sevkar** | sergeant (lit. watch-one). Marthar rank 4. Addressed as Sev | valkry entry; Marthar Ranks | rank | 6 | 0 | 3 | `Sevkar`×4, `sevkar`×1, `SEVKAR`×1 | Marthar-thuun Halix Drath // Origin & Career; Valkry — The Velakhar Tongue // Ranks (native / Standard); The Marthar (The Military) // Structure; The Marthar (The Military) // Ranks; The Marthar (The Military) // Tech (Marthar Signature Systems); The Kharvurn (The Velakhar Fleet) // Structure & Ranks |
| **Sevthuun** | Marthar rank 6, captain. Never shortened to Sev | — | rank | 9 | 0 | 3 | `Sevthuun`×7, `sevthuun`×1, `SEVTHUUN`×1 | Marthar-thuun Halix Drath // The Secret (writer eyes only) ×3; The Marthar (The Military) // Ranks ×3; Marthar-thuun Halix Drath // Origin & Career; Valkry — The Velakhar Tongue // Ranks (native / Standard); The Marthar (The Military) // Structure |
| **Sevthuunvurn** | Kharvurn rank 6, captain | — | rank | 9 | 0 | 2 | `Sevthuunvurn`×9 | The Kharvurn (The Velakhar Fleet) // The Lan-kary Fleet ×5; Captain Renn Vesari Olethan // What He Is; Captain Renn Vesari Olethan // Visual Identity; The Kharvurn (The Velakhar Fleet) // Structure & Ranks; The Kharvurn (The Velakhar Fleet) // Visual Identity, Culture & Life Aboard |
| **Sevvurn** | Kharvurn rank 4, ensign. Addressed as Sev | — | rank | 2 | 0 | 0 | `Sevvurn`×2 | The Kharvurn (The Velakhar Fleet) // Structure & Ranks ×2 |
| **sho** | future / not-yet tense particle | valkry entry | particle | 3 | 0 | 1 | `sho`×3 | Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery ×2; Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases |
| **skar** | to stop | valkry entry | verb | 1 | 0 | 0 | `skar`×1 | Valkry — The Velakhar Tongue // Lexicon — Verbs |
| **Soren-en** | the Velakhar civic and political capital — the system and its megastructure | — | place | 91 | 4 | 66 | `Soren-en`×80, `SOREN-EN`×11 · slug: `soren-en`×4 | The Soren-en System // The Gate Network — In-System + One External ×10; The Marthar (The Military) // Structure ×6; The Kharvurn (The Velakhar Fleet) // FTL & Operational Character ×6; The Soren-en System // Interior — The Waist City, Belly Hubs, and Transit ×5; Velakhar Places // Planets ×5; Velakhar Places // Cities, Institutions, and Sites ×5; **+33 more — Appendix A** |
| **tesh** | 3 (number) | valkry entry | number | 1 | 0 | 0 | `tesh`×1 | Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases |
| **Tessen** | given name — Tessen Drath | — | name | 2 | 0 | 3 | `Tessen`×1, `TESSEN`×1 | Marthar-thuun Halix Drath // The Droid; Marthar-thuun Halix Drath // Personal Life |
| **thar** | held ground; fortress | valkry entry | noun | 2 | 0 | 1 | `thar`×2 | Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots; Valkry — The Velakhar Tongue // Rules for Coining New Words |
| **Tharen** | sector-governor; the Leadership's governing tier | — | rank | 15 | 1 | 3 | `Tharen`×11, `THAREN`×2, `Tharens`×2 · slug: `tharen`×1 | The Leadership // Structure ×4; The Leadership // Relationship to the Other Pillars ×3; The Leadership // Ranks ×2; The Leadership // Visual Identity ×2; The Leadership // Authority & Selection; The Marthar (The Military) // Structure; **+2 more — Appendix A** |
| **Tharven** | the Outer Forges — the Korven's isolated-world classified division | Korven entry | institution | 4 | 1 | 1 | `Tharven`×3, `THARVEN`×1 · slug: `tharven`×1 | The Korven (The Makers) // The Two Classified Divisions ×2; The Korven (The Makers) // Origin & History; The Korven (The Makers) // Open Items & Threads |
| **Tharvurn** | Tharvurn-class dreadnoughts | — | ship class | 4 | 0 | 1 | `Tharvurn-class`×2, `THARVURN-class`×1, `Tharvurn`×1 | The Kharvurn (The Velakhar Fleet) // Visual Identity, Culture & Life Aboard ×2; The Kharvurn (The Velakhar Fleet) // Ship Classes; The Kharvurn (The Velakhar Fleet) // Open Items & Threads |
| **Therrad** | habitable planet of the Soren-en System; Marthar, Kharvurn and Korven HQ | — | place | 77 | 5 | 41 | `Therrad`×67, `THERRAD`×9, `Therrad-based`×1 · slug: `therrad`×5 | The Marthar (The Military) // Structure ×6; The Korven (The Makers) // The Two Universities ×5; Velakhar Places // Cities, Institutions, and Sites ×4; The Marthar (The Military) // The Fall — The Marthar Sacred Ground ×3; Velakhar Places // Planets ×3; Therrad // Sites & Institutions ×3; **+39 more — Appendix A** |
| **Theven** | given name — Theven Maad | — | name | 23 | 2 | 14 | `Theven`×22, `THEVEN`×1 · slug: `theven-maad`×1, `theven`×1 | Captain Renn Vesari Olethan // How The Other Pillars See Him ×3; The Kharvurn (The Velakhar Fleet) // The Young Captain Everyone Is Watching (Renn) ×2; Saa // What She Has Been Doing (1,200 Andromeda years of work); Marthar-thuun Halix Drath // Bearing; Marthar-thuun Halix Drath // On the Sevhar; The Leadership // Overview; **+14 more — Appendix A** |
| **thuun** | lordship — named as a rank element, attaching at three different heights | Marthar Ranks | element | 2 | 0 | 1 | `thuun`×2 | The Marthar (The Military) // Ranks ×2 |
| **to** | you <br>*the automatic count is 1,230 — English *to* swamps it. The three Valkry uses are all inside the valkry entry* | valkry entry | pronoun | 3 | 0 | n/a | `to`×2, `To`×1 | Valkry — The Velakhar Tongue // Pronouns; Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery; Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases |
| **tor** | a dug pit; a grave | valkry entry | noun | 1 | 0 | 0 | `tor`×1 | Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots |
| **Torvurn** | Torvurn-class frigates | — | ship class | 1 | 0 | 1 | `TORVURN-class`×1 | The Kharvurn (The Velakhar Fleet) // Ship Classes |
| **vad** | to come | valkry entry | verb | 1 | 0 | 0 | `vad`×1 | Valkry — The Velakhar Tongue // Lexicon — Verbs |
| **vael** | the Quiet; sacred silence; the state the Choir cannot enter. Also the lay clipping of Vaelthuun | valkry entry | noun | 5 | 0 | 3 | `Vael`×3, `vael`×1, `VAEL`×1 | Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery; Valkry — The Velakhar Tongue // The Sacred Word; Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots; Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases; The Marthar (The Military) // The Fall — The Marthar Sacred Ground |
| **Vaeleth** | of the Quiet (vael + -eth). Vaeleth khar = Kin of the Quiet | valkry entry | high-register | 2 | 0 | 0 | `Vaeleth`×2 | Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery ×2 |
| **Vaelkar** | the keeper of the Quiet; a posting's commander-priest. Vaeltharn rank 3, senior priest | valkry entry; Vaeltharn Ranks | rank | 47 | 0 | 4 | `Vaelkar`×41, `VAELKAR`×6 | The Vaeltharn (The Temple) // Visual Identity ×11; The Vaeltharn (The Temple) // Structure ×6; The Vaeltharn (The Temple) // Relationship to the Other Pillars ×4; The Vaeltharn (The Temple) // Authority & Selection ×3; The Vaeltharn (The Temple) // Ranks ×3; The Marthar (The Military) // Structure ×3; **+12 more — Appendix A** |
| **Vaeltharn** | the Temple — the Velakhar religious pillar | — (no gloss anywhere) | institution | 90 | 4 | 21 | `Vaeltharn`×84, `VAELTHARN`×5, `Vaeltharn-priority`×1 · slug: `vaeltharn`×4 | The Vaeltharn (The Temple) // Relationship to the Other Pillars ×10; The Vaeltharn (The Temple) // Origin & History ×5; The Marthar (The Military) // Relationship to the Other Pillars ×4; The Korven (The Makers) // Relationship to the Other Pillars ×4; The Vaeltharn (The Temple) // Overview ×3; The Vaeltharn (The Temple) // Open Items & Threads ×3; **+52 more — Appendix A** |
| **Vaelthuun** | the Quiet Lord. Priest-only; the one word permitted to sing | valkry entry | sacred | 33 | 1 | 3 | `Vaelthuun`×28, `VAELTHUUN`×5 · slug: `vaelthuun`×1 | Velakhar Places // Cities, Institutions, and Sites ×3; Valkry — The Velakhar Tongue // The Sacred Word ×2; The Leadership // Authority & Selection ×2; The Leadership // Open Items & Threads ×2; The Vaeltharn (The Temple) // Structure ×2; The Soren-en System // Soren-en — The Megastructure ×2; **+19 more — Appendix A** |
| **Valkar** | House Valkar — the Great House whose old tongue Valkry descends from | valkry entry | ancestor | 14 | 2 | 4 | `Valkar`×9, `VALKAR`×2, `Valkar-descended`×2, `high-Valkar`×1 · slug: `valkar`×2 | Valkry — The Velakhar Tongue // What It Is ×2; Valkry — The Velakhar Tongue // History in Layers (oldest to newest) ×2; House Nyralis // FTL & The Navigators; House Valkar // (entry name); Valkry — The Velakhar Tongue // (subtitle); Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery; **+6 more — Appendix A** |
| **Valkry** | the Velakhar tongue; dialect of House Valkar | valkry entry | language | 26 | 3 | 20 | `Valkry`×25, `non-Valkry`×1 · slug: `valkry`×3 | Valkry — The Velakhar Tongue // History in Layers (oldest to newest) ×3; Valkry — The Velakhar Tongue // What It Is ×2; Valkry — The Velakhar Tongue // On the Page ×2; The Vaeltharn (The Temple) // Open Items & Threads ×2; The Aliens // What They Actually Are ×2; [openItems] // (openItems) ×2; **+13 more — Appendix A** |
| **ve** | past tense particle | valkry entry | particle | 4 | 0 | 1 | `ve`×4 | Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery ×2; Valkry — The Velakhar Tongue // Pronouns; Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases |
| **ve'** | I / me | valkry entry | pronoun | 3 | 0 | 0 | `ve'`×3 | Valkry — The Velakhar Tongue // Pronouns ×2; Valkry — The Velakhar Tongue // Sound |
| **Velakhar** | the Velakhar — from Vaeleth khar, Kin of the Quiet | valkry entry | people | 391 | 42 | 174 | `Velakhar`×367, `proto-Velakhar`×4, `VELAKHAR`×3, `Generationally-Velakhar`×2, `Velakhar-controlled`×2, `Velakhar-added`×2, `Velakhar-generated`×2, `Empire-Velakhar`×1, `Velakhar-held`×1, `Velakhar-manufacture`×1, `non-Velakhar`×1, `Proto-Velakhar`×1, `extra-Velakhar`×1, `Velakhar-standard`×1, `Velakhar-space`×1, `velakhar`×1 · slug: `velakhar`×36, `velakhar-places`×4, `velakhar-civil-war-arc`×1, `velakhar-adjacent`×1 | The Kharvurn (The Velakhar Fleet) // FTL & Operational Character ×15; The Soren-en System // Interior — The Waist City, Belly Hubs, and Transit ×14; The Marthar (The Military) // Origin & History ×11; The Velakhar (placeholder name) // How the Empire Found Out ×10; The Velakhar (placeholder name) // Overview ×8; The Marthar (The Military) // Tech (Marthar Signature Systems) ×8; **+164 more — Appendix A** |
| **veln** | recruit, the unblooded. Marthar rank 1 | valkry entry; Marthar Ranks | rank | 2 | 0 | 2 | `veln`×1, `VELN`×1 | Valkry — The Velakhar Tongue // Ranks (native / Standard); The Marthar (The Military) // Ranks |
| **Velnvurn** | Kharvurn rank 1, seaman | — | rank | 3 | 0 | 0 | `Velnvurn`×3 | Captain Renn Vesari Olethan // Origin & Career; Captain Renn Vesari Olethan // Visual Identity; The Kharvurn (The Velakhar Fleet) // Structure & Ranks |
| **vesh** | to keep watch; to guard; to stand. Also the acknowledgement Vesh. = understood, I'm on it | valkry entry | verb | 7 | 0 | 5 | `vesh`×5, `Vesh`×1, `VESH`×1 | Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases ×4; Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery; Valkry — The Velakhar Tongue // Lexicon — Verbs; The Marthar (The Military) // The Fall — The Marthar Sacred Ground |
| **Vesh-walker** | small Korv-walkers, dog-sized quadrupeds walking with line squads | — | equipment | 3 | 0 | 2 | `VESH-WALKERS`×1, `Vesh-walker`×1, `Vesh-walkers`×1 | The Marthar (The Military) // Tech (Marthar Signature Systems) ×2; The Marthar (The Military) // Open Items & Threads |
| **Veshvurn** | Veshvurn-class capital ships — the Kharvurn's signature class | — | ship class | 3 | 0 | 1 | `Veshvurn-class`×2, `VESHVURN-class`×1 | The Kharvurn (The Velakhar Fleet) // Ship Classes; The Kharvurn (The Velakhar Fleet) // The Lan-kary Fleet; The Kharvurn (The Velakhar Fleet) // Open Items & Threads |
| **Vesren** | given name — Vesren Drath | — | name | 5 | 0 | 6 | `Vesren`×4, `VESREN`×1 | Marthar-thuun Halix Drath // Open Items & Threads ×2; Marthar-thuun Halix Drath // Personal Life; Captain Renn Vesari Olethan // Open Items & Threads; The Inquisition // The Temple & the Apparatus Around It |
| **vhen** | a world; an inhabited, settled world | valkry entry | noun | 1 | 1 | 1 | `vhen`×1 · slug: `vhen`×1 | Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots |
| **vol** | voice; song — the enemy's weapon <br>*the Valkry noun only; the other 6 hits of the string are the alien species Asari Vol* | valkry entry | noun | 1 | 0 | n/a | `vol`×1 | Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots |
| **vor** | 4 (number) | valkry entry | number | 1 | 0 | 0 | `vor`×1 | Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases |
| **vurn** | dark; darkness. Also the -vurn suffix marking every Kharvurn rank | valkry entry; Kharvurn Ranks | noun/suffix | 3 | 0 | 0 | `vurn`×3 | The Kharvurn (The Velakhar Fleet) // Structure & Ranks ×2; Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots |
| **Yomadden** | Yomadden 4 — desert ruin-world on the far frontier | — | place | 21 | 3 | 9 | `Yomadden`×21 · slug: `yomadden`×3 | Captain Renn Vesari Olethan // Visual Identity ×3; Captain Renn Vesari Olethan // Origin & Career ×2; Captain Renn Vesari Olethan // Saa and Devansh ×2; Captain Renn Vesari Olethan // Open Items & Threads ×2; Captain Renn Vesari Olethan // (subtitle); Captain Renn Vesari Olethan // What He Is; **+10 more — Appendix A** |

---

## 1. Spelling and capitalisation drift

Fourteen findings, most useful first. Counts are prose unless marked.

### 1.1 Nothkhar / NOTHKAR — the same two roots spelled two ways

Both are built from `noth` (night) and the kin-root, and they are spelled differently.

- `Nothkhar` — the night-kin, the Kharvurn's deep-sector sailors. 2 prose, 3 changelog.
  *Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots* (`Nothkhar`);
  *The Kharvurn (The Velakhar Fleet) // Visual Identity, Culture & Life Aboard* (`NOTHKHAR`).
  The Kharvurn entry spells out the derivation: "From Valkry noth (night) and khar (kin/host)".
- `NOTHKAR-class` — the fleet's patrol corvettes. 1 prose, 1 changelog.
  *The Kharvurn (The Velakhar Fleet) // Ship Classes*.

Both live in the same entry, three threads apart. `khar` is the root the bible glosses; `kar` is a
different root (soldier; one). Whichever is intended, the two spellings are currently not the same word.

### 1.2 Du' / DU — the glottal stop is dropped in the Fall inscriptions

The valkry entry writes the first-person plural with the glottal stop, and the Sound thread calls that
stop "common and characteristic". The two statue inscriptions at the Fall drop it.

- With the stop: `Du'` / `du'` — 7 prose, all in *Valkry — The Velakhar Tongue*
  (Sound; Grammar — Word Order & Machinery; Pronouns; Lexicon — Particles, Numbers, Set Phrases ×4,
  including the creed-triad "Du' gan, du' vesh, du' korth").
- Without the stop: `DU` ×4 — all in *The Marthar (The Military) // The Fall — The Marthar Sacred Ground*:
  "DU VAEL, DU VESH" and "DU DREN, DU SEVH".
- Without the stop, as the plural particle (a different word): `du` ×5 — *Valkry // Grammar* ×2,
  *// Lexicon — Core Nouns / Roots*, *// Lexicon — Particles*, and *The Dukhar // Overview*.

A second, finer layer: the glottal stop is written with the typographic apostrophe U+2019 (`'`) in all
ten of its appearances, and the whole rest of the live bible uses the straight ASCII apostrophe — 1,234
straight apostrophes against 19 typographic ones, 18 of which are inside the valkry entry and one in
*Book One — The Kidnap Arc*. Any future Valkry line typed with a straight apostrophe will be a silent
character change, invisible in a read-through and visible in a diff.

### 1.3 lankary — the structural id is unhyphenated, the prose never is

- Prose: `Lan-kary` ×153, `LAN-KARY` ×16, `Lan-kar` ×127, `LAN-KAR` ×21. Always hyphenated.
- Ids and parents: `lankary` ×11 — the entry key itself, the `parents` of all nine Order entries, and
  the `parents` of *Bone Steel*.
- Tags: `lan-kary` ×14, `lan-kar` ×3, and `lan-kar-tbd` ×8 (the placeholder tag on Orders II–IX).

Three spellings of one name across prose, ids and tags. A rename of Lan-kar / Lan-kary touches 317
prose tokens, 28 slug tokens in eleven entries, and 95 changelog lines.

### 1.4 English plurals on Valkry nouns, applied to some and not others

Valkry marks plural with the particle `du` before the noun. In practice the bible pluralises some
Valkry nouns with an English `-s` and leaves others uninflected, in the same entries.

Pluralised: `MARTHARS` ×1 (*The Marthar // Origin & History*), `Marlocks` ×4 and `MARLOCKS` ×2
(*The Marthar // Visual Identity*, *// Tech*, *// Relationship to the Other Pillars*),
`Tharens` ×2 (*The Leadership // Visual Identity*, *// Relationship to the Other Pillars*),
`Halvethuns` ×1 (*The Kharvurn // Relationship to the Other Pillars*),
`Korv-walkers` ×5 and `KORV-WALKERS` ×1 against a single `Korv-walker`, `Vesh-walkers` ×1 and
`VESH-WALKERS` ×1 against a single `Vesh-walker`.

Not pluralised, in the same positions: `Drevhar` (never `Drevhars` — the plural rides on the English
noun, "Drevhar drones", "Drevhar drone swarms"), `Vaelkar` (47 appearances, never `Vaelkars`),
`Drennar`, `Nothkhar`, `Lan-kar` / `Lan-kary`, `Korvuun`, `Sevkar`, and `Drevathar`, which is itself
the collective form of `Drevath`.

### 1.5 Ship-class names are capitalised four different ways

One entry, one thread, six classes:

| Class | Forms found |
|---|---|
| Nothkar | `NOTHKAR-class` ×1 only |
| Torvurn | `TORVURN-class` ×1 only |
| Kharthar | `KHARTHAR-class` ×1 only |
| Ethvurn | `Ethvurn-class` ×3, `ETHVURN-class` ×1 |
| Veshvurn | `Veshvurn-class` ×2, `VESHVURN-class` ×1 |
| Nothvurn | `Nothvurn-class` ×1, `NOTHVURN-class` ×1 |
| Tharvurn | `Tharvurn-class` ×2, `THARVURN-class` ×1, bare `Tharvurn` ×1 |

All in *The Kharvurn (The Velakhar Fleet) // Ship Classes*, *// Open Items & Threads*, *// Visual
Identity, Culture & Life Aboard* and *// The Lan-kary Fleet*.

### 1.6 The two rank ladders present their Valkry differently

- *The Marthar (The Military) // Ranks* puts the Valkry word in capitals and the Standard gloss in
  lower case: "1. VELN — recruit", "4. SEVKAR — squad sergeant", "9. MARTHAR-THUUN — Lord of the Line".
- *The Kharvurn (The Velakhar Fleet) // Structure & Ranks* reverses it — Standard in capitals, Valkry
  in title case: "1. SEAMAN — Velnvurn", "4. ENSIGN — Sevvurn", "9. FLEET ADMIRAL — Kharvurn-thuun".

Nine ranks each, two opposite conventions, adjacent entries.

### 1.7 Case variation inside prose, word by word

All-capitals is plainly an emphasis convention in this bible, so most of this is house style rather
than error. These are the words that carry three or more prose forms, which is where it stops reading
as emphasis:

| Word | Prose forms |
|---|---|
| Marthuun | `Marthuun` ×2, `marthuun` ×1, `MARTHUUN` ×1 |
| Sevkar | `Sevkar` ×4, `sevkar` ×1, `SEVKAR` ×1 |
| Sevthuun | `Sevthuun` ×7, `sevthuun` ×1, `SEVTHUUN` ×1 |
| vael | `Vael` ×3, `vael` ×1, `VAEL` ×1 |
| vesh | `vesh` ×5, `Vesh` ×1, `VESH` ×1 |
| vol | `Vol` ×5, `VOL` ×1, `vol` ×1 |
| Drath | `Drath` ×14, `DRATH` ×4, `drath` ×2 (the last two are the verb) |

Two-form, capital-dominant words where the capitals outnumber the title case: `DRENNAR` ×3 against
`Drennar` ×1, and `DREVATH` ×2 with no title-case form at all — the Council Elder rank is never
written as `Drevath` in ordinary prose.

### 1.8 Osari / OSARI / Ossarai / Ossarai-Vhen

The spacer name and the full name both appear, and the spacer name is capitalised two ways within one
arc entry:

- `Ossarai-Vhen` ×12, `OSSARAI-VHEN` ×2; id and tag `ossarai-vhen` ×2.
- `Osari` ×2 (*Book One — The Kidnap Arc // Group A — Alia's People*; *Ossarai-Vhen // (subtitle)*),
  `OSARI` ×2 (*Book One — The Kidnap Arc // Emotional Spine (DRAFT)*; *Ossarai-Vhen // Overview*),
  tag `osari` ×1.
- Bare `Ossarai` ×1 in the valkry entry's gloss, "the world of Ossarai".

One letter away sits `Asari` ×5 / `ASARI` ×1 — the Asari Vol, a swarm-class psychic alien species in
*Marthar-thuun Halix Drath // The Battle of Kavren*. Osari and Asari are different things one keystroke
apart.

### 1.9 Drath — the family name is the verb "to break"

`drath` is glossed in the valkry entry as to break, to lose the Quiet, to panic (2 appearances, both
inside that entry). `Drath` is the family name of the head of the Velakhar military and of his wife and
daughter — 18 appearances across 15 locations, including the entry name *Marthar-thuun Halix Drath*.
The bible nowhere connects the two. A third string, `Drathameer` ×5, is the wizard-aliens' world, which
*Book One — The Kidnap Arc // Emotional Spine (DRAFT)* marks as provisional.

### 1.10 The sev- family: six strings, five referents

`Sevhar` ×80 (the ruling council) · `Sevhar Pulse` ×2, a Marthar squad device triggered by the Sevkar,
in *The Marthar // Tech (Marthar Signature Systems)* and *// Open Items & Threads* · `Sevkar` ×6 (army
sergeant) · `Sevvurn` ×2 (navy ensign) · `Sevthuun` ×9 (army captain) · `Sevthuunvurn` ×9 (navy captain)
· `Sev` ×6 plus `sev-` ×1 (the address, and the rank element glossed as "the watch kept over soldiers")
· `SEVH` ×1 ("the kept", in the right-hand Fall inscription — a word that exists nowhere else).

### 1.11 The dre- family: six strings, two to a letter apart

`Drennvar` ×56 (classified Korven division) · `Drennar` ×4 (army rank 3) · `Drennvurn` ×3 (navy rank 3)
· `Drevathar` ×18 (Council of Elders) · `Drevath` ×2 (one Elder) · `Drevhar` ×4 (recon drones).
*The Kharvurn // Structure & Ranks* already has to explain one of these pairs: "The Drennvurn / Drennar
parallel preserves the order-wide meaning of veteran survivor."

### 1.12 Vaelkar / Valkar / Valkry

`Vaelkar` ×47 (the priest rank), `Valkar` ×14 (the Imperial Great House the tongue descends from),
`Valkry` ×26 (the tongue). All three appear in *Valkry — The Velakhar Tongue*, and `Vaelkar` and
`Valkar` differ by one letter in the first syllable.

### 1.13 Marthar names two things

The valkry entry glosses `Marthar` as "the line-fortress (proper name for a great wall, e.g. the Nomai
wall)". Every one of the other 176 prose appearances is the military pillar. The wall sense exists
only in that one line.

### 1.14 Slug spellings that differ from each other

- *Theven Maad* is tagged `theven-maad` on one entry and `theven` on another.
- Planet ids compress the Standard numeral: `maren-3`, `yomadden-4` against prose `Maren 3`,
  `Yomadden 4`.
- `velakhar-places`, `velakhar-civil-war-arc`, `cindrel-imperium`, `cindrel-emperor`, `othen-institute`,
  `halix-drath`, `renn-vesari-olethan`, `soren-en-system` — compound ids that embed a Valkry word and
  would have to move with it.

---

## 2. Orphans

### 2.1 Defined in the `valkry` entry, used nowhere else in the bible

Thirty-five of the 57 words the valkry entry defines never appear outside it. The whole number set, the
whole tense-and-question particle set, both glottal-stop pronouns, and six of the eight verbs are in
this list (`gan` is both verb and noun and is listed with the nouns).

**Numbers (10 of 10):** `en` 1 · `dav` 2 · `tesh` 3 · `vor` 4 · `kesh` 5 · `sav` 6 · `norr` 7 ·
`doth` 8 · `lan` 9 · `dekh` 10. One appearance each, all in *Lexicon — Particles, Numbers, Set Phrases*.
Nothing in the bible is counted in Valkry — the nine Lan-kar Orders are numbered I through IX in Roman
numerals, the nine rank tiers in Arabic.

**Particles and pronouns:** `ve` (past) · `na` (now) · `sho` (future) · `nu` (not) · `ka` (question) ·
`-eth` (genitive — three appearances, all of them the rule stating itself; it is never attached to a
word anywhere in the bible except inside `Vaeleth`) ·
`ve'` (I) · `du'` (we) · `to` (you) · `sa` (he/she/it/they).

**Verbs:** `drath` to break · `dro` to go · `vad` to come · `skar` to stop · `korth` to burn, the
pyre-rite. `korth` is the notable one: it has 8 appearances, all inside the valkry entry's own grammar
drill, while *The Vaeltharn (The Temple)* describes the order's funerary work four times in Standard —
"funerary rites", "cradle to pyre" — and uses Valkry for the other rite, `sekh`.

**Nouns:** `eth` breath · `gan` blood/to swear · `huln` the empty · `nhar` the enemy · `ordren` the
risen tainted dead · `thar` held ground · `tor` a grave · `vhen` a world · `vol` voice/song ·
`Vaeleth` of the Quiet. `vhen` is the near-miss: it stands alone only in its own gloss, but it is bound
into `Ossarai-Vhen`, which is used 14 times across 8 locations.

Four of these are glossed against things the bible talks about constantly in Standard instead:

- `huln` / `the Huln` is glossed "the augmented elite". The augmented elite are named `Lan-kary` ×169
  and `Lan-kar` ×148 across 81 and 69 locations; neither `huln` nor "the Hollow" appears in the
  Lan-kary entry or anywhere else.
- `nhar` is glossed "the enemy; the Choir (so absolute it became their proper name)". The Choir are
  discussed at length in *The Aliens*, *The Voice*, *The Velakhar* and *The Kharvurn*, always as
  "the Choir". `Nhar` appears twice, both in the valkry entry's own lexicon.
- `ordren` is glossed "the RISEN tainted dead". The rite that puts them down, `sekh`, is used four
  times outside the valkry entry, and where the dead themselves are named there they are "risen dead"
  in Standard.
- `vol` is glossed "voice; song — the enemy's weapon". *The Voice* and *The Aliens* carry that concept
  through the whole bible under the Standard word "the Voice". The only non-valkry-entry hits for the
  string are the alien species Asari Vol.

### 2.2 In use elsewhere, not defined in the `valkry` entry

Sixty-two words. This is the vocabulary the language has grown without the language entry knowing.

**Institutions and bodies (7):** Vaeltharn (90) · Kharvurn (97, glossed in its own entry as "the
dark-host, the host gathered in the void") · Korven (149) · Sevhar (80) · Drennvar (56) · Drevathar (18)
· Tharven (4, glossed in the Korven entry as "the Outer Forges").

**Ranks and titles (21):** Halvethun (54) · Kharvurn-thuun (30) · Marthar-thuun (29) · Korvuun-en (16,
glossed "First Maker") · Tharen (15) · Lan-kar (148) · Lan-kary (169) · Korvuun (21) · Sevthuun (9) ·
Sevthuunvurn (9) · Marthar-kar (7) · Kharvurn-en (4) · Marthar-vurn (4) · Drennar (4) · Drennvurn (3) ·
Velnvurn (3) · Marthar-en (2) · Drevath (2) · Sevvurn (2) · Karvurn (1) · Marthvurn (1).

**Places (10):** Soren-en (91) · Halven (89) · Therrad (77) · Maren (34) · Yomadden (21) ·
Kavren (16) · Nomai (14) · Ossarai-Vhen (14) · Osari (4) · Ossarai (2).

**Ship classes (7):** Ethvurn · Veshvurn · Tharvurn · Nothvurn · Kharthar · Nothkar · Torvurn.
One to four appearances each.

**Equipment (4):** Marlock (34) · Korv-walker (7) · Drevhar (4) · Vesh-walker (3).

**Personal and family names (11):** Renn (31) · Theven (23) · Maad (23) · Halix (20) · Drath (18) ·
Othen (17) · Vesren (5) · Belven (2) · Reskar (2) · Tessen (2) · (plus `Vask`, named once inside the
valkry entry as the example sergeant and nowhere else in the bible).

**Bound elements and fragments (3):** `-thuun` "lordship" and `sev-` "the watch kept over soldiers",
both named as elements in *The Marthar // Ranks* · `SEVH` "the kept", from the Fall inscription.

Two counts against the valkry entry's "Rules for Coining New Words", given as measurements only — the
reading of what they mean is the author's.

- Rule 1 has content words end on a consonant, with only particles and pronoun-clitics ending in a
  vowel. In-use words ending in a vowel: `Lan-kary` (169), `Nomai` (14), `Osari` (4), `Ossarai` (2),
  and the id `lankary`. Defined words ending in a vowel: the particles and pronouns `du`, `ve`, `na`,
  `sho`, `nu`, `ka`, `to`, `sa`, the verb `dro`, and `Valkry` itself.
- Rule 5 says the single permitted sung sound belongs to `Vaelthuun` alone. Eight other words carry the
  same doubled `uu` string: `thuun`, `Marthuun`, `Sevthuun`, `Sevthuunvurn`, `Marthar-thuun`,
  `Kharvurn-thuun`, `Korvuun`, `Korvuun-en`. The entry does not say that the `uu` spelling is the sung
  vowel; this is a count of the string, not a claim about the sound.

### 2.3 Velakhar things named only in Imperial Standard

Measured, not recommended. These are concepts the Velakhar entries treat as their own and name in
English, with no Valkry word anywhere in the bible: the Lock (the bonded personal weapon) · Bondsense ·
the Drennar Wreath (half-Valkry) · the Fall · the Breakwater and the Threadway (the two named FTL
drives) · the Caster · the Hollow · the Prayer-cloth · the Mirror Pool · the Silence Hall · the
Inquisition and all four of its ranks (Enforcer, Judge-Inquisitor, Head Judge, the Hand) · the
Leadership · the Enforcement Arm · Administrator · Novice · Acolyte · the Register.

The bible notes three of these as open itself: *The Leadership // Open Items & Threads* ("A native
Valkry term for the enforcement arm"), *Marthar-thuun Halix Drath // Open Items & Threads* ("The
intelligence/heresy-hunting agency ... Name in Valkry pending"), and *The Vaeltharn // Open Items &
Threads* ("The native Valkry word for the Drevathar's Council").

---

## 3. Load

What a rename costs, by appearance count. Prose is the headline; slug is ids, parents and tags, where a
change breaks entry resolution if it is missed; clog is changelog lines, which are history and are not
normally rewritten.

| Word | Prose | Slug | Clog | Total | Distinct locations |
|---|---|---|---|---|---|
| Velakhar | 391 | 42 | 174 | 607 | 170 |
| Lan-kary | 169 | 14 | 50 | 233 | 81 |
| Marthar | 178 | 7 | 42 | 227 | 70 |
| Lan-kar | 148 | 3 | 45 | 196 | 69 |
| Korven | 149 | 7 | 29 | 185 | 62 |
| Soren-en | 91 | 4 | 66 | 161 | 39 |
| Kharvurn | 97 | 5 | 39 | 141 | 40 |
| Halven | 89 | 3 | 36 | 128 | 44 |
| Therrad | 77 | 5 | 41 | 123 | 45 |
| Vaeltharn | 90 | 4 | 21 | 115 | 58 |
| Sevhar | 80 | 4 | 30 | 114 | 48 |
| Drennvar | 56 | 2 | 22 | 80 | 32 |
| Halvethun | 54 | 1 | 12 | 67 | 34 |
| Maren | 34 | 3 | 16 | 53 | 20 |
| Vaelkar | 47 | 0 | 4 | 51 | 18 |
| Valkry | 26 | 3 | 20 | 49 | 19 |
| Dukhar | 27 | 2 | 18 | 47 | 16 |
| Renn | 31 | 3 | 12 | 46 | 15 |
| Marlock | 34 | 2 | 7 | 43 | 13 |
| Marthar-thuun | 29 | 1 | 10 | 40 | 20 |
| Theven | 23 | 2 | 14 | 39 | 20 |
| Maad | 23 | 1 | 13 | 37 | 20 |
| Vaelthuun | 33 | 1 | 3 | 37 | 25 |
| Halix | 20 | 1 | 14 | 35 | 15 |
| Kharvurn-thuun | 30 | 0 | 4 | 34 | 21 |
| Yomadden | 21 | 3 | 9 | 33 | 16 |
| Kavren | 16 | 1 | 8 | 25 | 8 |
| Ossarai-Vhen | 14 | 2 | 8 | 24 | 8 |
| Othen | 17 | 1 | 6 | 24 | 11 |
| kar | 8 | 8 | 7 | 23 | 6 |

Read down the column and the shape is plain. Four words carry the civilization — `Velakhar`,
`Lan-kary`, `Marthar`, `Lan-kar` — at 886 prose appearances between them, 66 slug tokens and 311
changelog lines. Renaming `Velakhar` alone is 391 prose edits across 170 entry-and-thread locations,
plus 42 ids, parents and tags in which the word is embedded.

One caveat in the table above: `kar`'s slug and clog figures carry the `lan-kar-tbd` tag and
`Lan-kar` changelog lines, which belong to `Lan-kar`, not to the root. Its true standalone load is
the 8 prose appearances.

Below the top twelve the curve falls off hard. Twenty-five of the 119 words appear twice or fewer
anywhere in the file, and 43 appear twice or fewer in prose; nearly all of those appearances are
inside the valkry entry itself — the numbers, the particles, the verbs. Those can be renamed for the
cost of editing one entry. The expensive words are the ones that became institutions.

Four cost multipliers that do not show in the count:

- **Compounds.** `Marthar` is also inside `Marthar-thuun`, `Marthar-kar`, `Marthar-en` and
  `Marthar-vurn` (42 further appearances), and clipped to `Marth-` in `Marthvurn`. `Kharvurn` is
  inside `Kharvurn-thuun` and `Kharvurn-en` (34). `sev-` opens six other words. `-vurn` closes
  fifteen.
- **Ids and parents.** `lankary` is the parent id of ten entries, `velakhar` of twelve; `marthar`,
  `korven`, `kharvurn`, `vaeltharn` and `therrad` each appear as id, parent and tag. These are not
  prose and will not turn up in a prose search.
- **The render tail.** The two identical `keys=[...]` arrays after `DEFAULTS` hold 17 Valkry-derived
  top-level keys — `velakhar`, `sevhar`, `dukhar`, `valkry`, `vaeltharn`, `marthar`, `korven`,
  `kharvurn`, `lankary`, `soren-en-system`, `velakhar-places`, `halven`, `therrad`, `maren-3`,
  `nomai`, `yomadden-4`, `ossarai-vhen`. They sit outside the JSON, so they are outside every count
  in this file, and both arrays have to change together or the render order breaks.
- **Homographs.** `to`, `en`, `lan`, `na`, `sa`, `ka`, `nu`, `ve`, `du`, `vol`, `kar`, `tor`, `eth`,
  `gan`, `marth`, `thar`, `noth`, `dren`, `sev` and `drath` cannot be found by a plain search — the
  first of them returns 1,230 hits, of which 3 are Valkry.

---

## Appendix A — full location index

Every prose location for every word, with per-location counts, and the slug locations beneath.

**Belven** — prose 2
- The Korven (The Makers) // Structure
- The Korven (The Makers) // Open Items & Threads

**dav** — prose 1
- Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases

**dekh** — prose 1
- Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases

**doth** — prose 1
- Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases

**Drath** — prose 18
- Marthar-thuun Halix Drath // Personal Life ×3
- Captain Renn Vesari Olethan // How The Other Pillars See Him ×2
- Saa // What She Has Been Doing (1,200 Andromeda years of work)
- Marthar-thuun Halix Drath // (entry name)
- Marthar-thuun Halix Drath // What He Is
- Marthar-thuun Halix Drath // The Battle of Kavren
- Marthar-thuun Halix Drath // Open Items & Threads
- Captain Renn Vesari Olethan // The Performance
- Captain Renn Vesari Olethan // Open Items & Threads
- The Marthar (The Military) // Open Items & Threads
- The Kharvurn (The Velakhar Fleet) // Authority & Selection
- The Kharvurn (The Velakhar Fleet) // The Young Captain Everyone Is Watching (Renn)
- The Aliens // Alien FTL — Varied & Strange
- The Sevhar // The Four Voices
- The Inquisition // The Temple & the Apparatus Around It
- *slug:* Marthar-thuun Halix Drath // (id)

**drath** — prose 2
- Valkry — The Velakhar Tongue // Lexicon — Verbs
- Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery

**dren** — prose 2
- Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots
- The Marthar (The Military) // The Fall — The Marthar Sacred Ground

**Drennar** — prose 4
- The Marthar (The Military) // Ranks
- The Marthar (The Military) // Visual Identity
- The Marthar (The Military) // Tech (Marthar Signature Systems)
- The Kharvurn (The Velakhar Fleet) // Structure & Ranks

**Drennvar** — prose 56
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

**Drevath** — prose 2
- The Vaeltharn (The Temple) // Authority & Selection
- The Vaeltharn (The Temple) // Ranks

**Drevathar** — prose 18
- The Vaeltharn (The Temple) // Authority & Selection ×5
- The Vaeltharn (The Temple) // Open Items & Threads ×4
- The Vaeltharn (The Temple) // Ranks ×2
- Captain Renn Vesari Olethan // How The Other Pillars See Him
- The Vaeltharn (The Temple) // Origin & History
- The Vaeltharn (The Temple) // Structure
- The Vaeltharn (The Temple) // Visual Identity
- The Kharvurn (The Velakhar Fleet) // Relationship to the Other Pillars
- Velakhar Places // Planets
- Halven // Overview
- *slug:* The Vaeltharn (The Temple) // (tags)

**Drevhar** — prose 4
- The Marthar (The Military) // Tech (Marthar Signature Systems)
- The Marthar (The Military) // Relationship to the Other Pillars
- The Marthar (The Military) // Open Items & Threads
- The Kharvurn (The Velakhar Fleet) // Ship Classes

**dro** — prose 1
- Valkry — The Velakhar Tongue // Lexicon — Verbs

**du** — prose 9
- The Marthar (The Military) // The Fall — The Marthar Sacred Ground ×4
- Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery ×2
- Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots
- Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases
- The Dukhar // Overview

**du'** — prose 7
- Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases ×4
- Valkry — The Velakhar Tongue // Sound
- Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery
- Valkry — The Velakhar Tongue // Pronouns

**Dukhar** — prose 27
- The Sevhar // Powers & the Dukhar ×5
- The Inquisition // The Hand — head of the Inquisition ×3
- The Leadership // Open Items & Threads ×2
- Velakhar Places // Cities, Institutions, and Sites ×2
- The Sevhar // Overview ×2
- The Dukhar // Overview ×2
- The Dukhar // The Tiered Vote ×2
- Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots
- The Soren-en System // Soren-en — The Megastructure
- The Dukhar // (entry name)
- The Dukhar // Membership & the Covenant
- The Dukhar // Sessions & Politics
- The Dukhar // Origin
- The Dukhar // The Hall (to design)
- The Inquisition // Overview
- The Inquisition // The Temple & the Apparatus Around It
- *slug:* The Dukhar // (id); The Dukhar // (tags)

**en** — prose 1
- Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases

**-eth** — prose 3
- Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery
- Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases
- Valkry — The Velakhar Tongue // Rules for Coining New Words

**eth** — prose 1
- Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots

**Ethvurn** — prose 4
- Captain Renn Vesari Olethan // What He Is
- Captain Renn Vesari Olethan // His Cruiser
- The Kharvurn (The Velakhar Fleet) // Ship Classes
- The Kharvurn (The Velakhar Fleet) // The Young Captain Everyone Is Watching (Renn)

**gan** — prose 3
- Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots
- Valkry — The Velakhar Tongue // Lexicon — Verbs
- Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases

**Halix** — prose 20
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
- The Marthar (The Military) // Open Items & Threads
- The Kharvurn (The Velakhar Fleet) // Authority & Selection
- The Aliens // Alien FTL — Varied & Strange
- The Sevhar // The Four Voices
- *slug:* Marthar-thuun Halix Drath // (id)

**Halven** — prose 89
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
- The Vaeltharn (The Temple) // Origin & History ×2
- The Vaeltharn (The Temple) // Ranks ×2
- The Korven (The Makers) // Origin & History ×2
- The Lan-kary & The Lan-kar (The Augmented Elite) // Overview ×2
- The Soren-en System // Energy & Strategic Vulnerability ×2
- The Soren-en System // Interior — The Waist City, Belly Hubs, and Transit ×2
- Velakhar Places // Systems ×2
- Velakhar Places // Open Items ×2
- Halven // Access & Transit ×2
- Halven // Open Items ×2
- Therrad // Overview ×2
- The Velakhar (placeholder name) // What They Know About Devansh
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

**huln** — prose 2
- Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots
- Valkry — The Velakhar Tongue // Ranks (native / Standard)

**ka** — prose 3
- Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery ×2
- Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases

**kar** — prose 8
- Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery ×2
- The Marthar (The Military) // Ranks ×2
- Marthar-thuun Halix Drath // Origin & Career
- Marthar-thuun Halix Drath // Personal Life
- Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots
- Valkry — The Velakhar Tongue // Ranks (native / Standard)
- *slug:* The Second Order // (tags); The Third Order // (tags); The Fourth Order // (tags); The Fifth Order // (tags); The Sixth Order // (tags); The Seventh Order // (tags); The Eighth Order // (tags); The Ninth Order // (tags)

**Karvurn** — prose 1
- The Kharvurn (The Velakhar Fleet) // Structure & Ranks

**Kavren** — prose 16
- Marthar-thuun Halix Drath // The Battle of Kavren ×4
- Marthar-thuun Halix Drath // What He Is ×2
- Marthar-thuun Halix Drath // Origin & Career ×2
- Marthar-thuun Halix Drath // The Secret (writer eyes only) ×2
- Marthar-thuun Halix Drath // Visual Identity ×2
- Marthar-thuun Halix Drath // Open Items & Threads ×2
- Marthar-thuun Halix Drath // (subtitle)
- Marthar-thuun Halix Drath // The Droid
- *slug:* Marthar-thuun Halix Drath // (tags)

**kesh** — prose 1
- Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases

**khar** — prose 6
- Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots ×3
- Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery
- The Kharvurn (The Velakhar Fleet) // Visual Identity, Culture & Life Aboard
- The Dukhar // Overview

**Kharthar** — prose 1
- The Kharvurn (The Velakhar Fleet) // Ship Classes

**Kharvurn** — prose 97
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
- Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots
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

**Kharvurn-thuun** — prose 30
- The Kharvurn (The Velakhar Fleet) // Authority & Selection ×5
- The Kharvurn (The Velakhar Fleet) // The Young Captain Everyone Is Watching (Renn) ×3
- Saa // What She Has Been Doing (1,200 Andromeda years of work) ×2
- The Kharvurn (The Velakhar Fleet) // Structure & Ranks ×2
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
- Velakhar Places // Cities, Institutions, and Sites
- Therrad // Overview

**korth** — prose 8
- Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery ×5
- Valkry — The Velakhar Tongue // Lexicon — Verbs ×2
- Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases

**Korv-walker** — prose 7
- The Marthar (The Military) // Tech (Marthar Signature Systems) ×4
- The Marthar (The Military) // Relationship to the Other Pillars
- The Marthar (The Military) // Open Items & Threads
- The Korven (The Makers) // Origin & History

**Korven** — prose 149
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

**Korvuun** — prose 21
- The Korven (The Makers) // Authority & Selection ×7
- The Korven (The Makers) // Tiers (Informal — Not Ranks) ×6
- The Korven (The Makers) // Visual Identity ×2
- Captain Renn Vesari Olethan // His Cruiser
- Captain Renn Vesari Olethan // How The Other Pillars See Him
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

**lan** — prose 1
- Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases

**Lan-kar** — prose 148
- The Kharvurn (The Velakhar Fleet) // The Lan-kary Fleet ×12
- The Lan-kary & The Lan-kar (The Augmented Elite) // Overview ×11
- The Lan-kary & The Lan-kar (The Augmented Elite) // The Two Tiers — Lan-kar & Lan-kary ×8
- The Lan-kary & The Lan-kar (The Augmented Elite) // Timing — The Project Within The Institutionalization ×6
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
- *slug:* Lan-kar Maugrath // (tags); The Vaeltharn (The Temple) // (tags); The Lan-kary & The Lan-kar (The Augmented Elite) // (tags)

**Lan-kary** — prose 169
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

**Maad** — prose 23
- Captain Renn Vesari Olethan // How The Other Pillars See Him ×3
- The Kharvurn (The Velakhar Fleet) // The Young Captain Everyone Is Watching (Renn) ×2
- Saa // What She Has Been Doing (1,200 Andromeda years of work)
- Marthar-thuun Halix Drath // Bearing
- Marthar-thuun Halix Drath // On the Sevhar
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

**Maren** — prose 34
- The Korven (The Makers) // Origin & History ×5
- Maren 3 // History ×4
- Maren 3 // Cultural Significance ×4
- Therrad // Sites & Institutions ×3
- The Korven (The Makers) // Structure ×2
- Velakhar Places // Systems ×2
- The Velakhar (placeholder name) // Overview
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

**Marlock** — prose 34
- The Marthar (The Military) // Visual Identity ×12
- The Marthar (The Military) // Tech (Marthar Signature Systems) ×7
- Marthar-thuun Halix Drath // Visual Identity ×2
- The Marthar (The Military) // Structure ×2
- The Marthar (The Military) // Open Items & Threads ×2
- The Korven (The Makers) // Open Items & Threads ×2
- Marthar-thuun Halix Drath // The Battle of Kavren
- Lan-kar Maugrath // Armor — Order I Configuration
- The Marthar (The Military) // The Fall — The Marthar Sacred Ground
- The Marthar (The Military) // Relationship to the Other Pillars
- The Korven (The Makers) // Overview
- The Korven (The Makers) // The Two Classified Divisions
- The Korven (The Makers) // Visual Identity
- *slug:* The Marthar (The Military) // (tags); The Korven (The Makers) // (tags)

**marth** — prose 5
- The Marthar (The Military) // Ranks ×2
- Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery
- Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots
- Valkry — The Velakhar Tongue // Rules for Coining New Words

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
- Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots
- Valkry — The Velakhar Tongue // Rules for Coining New Words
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

**Marthar-en** — prose 2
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
- Valkry — The Velakhar Tongue // Ranks (native / Standard)
- The Marthar (The Military) // Structure

**Marthvurn** — prose 1
- The Kharvurn (The Velakhar Fleet) // Structure & Ranks

**na** — prose 4
- Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery ×3
- Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases

**nhar** — prose 2
- Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots ×2

**Nomai** — prose 14
- Nomai // Open Items ×4
- Nomai // Character ×3
- Nomai // Overview ×2
- Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots
- The Vaeltharn (The Temple) // Structure
- Velakhar Places // Planets
- Velakhar Places // Open Items
- Nomai // (entry name)
- *slug:* Nomai // (id); Nomai // (tags)

**norr** — prose 1
- Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases

**noth** — prose 3
- Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots ×2
- The Kharvurn (The Velakhar Fleet) // Visual Identity, Culture & Life Aboard

**Nothkar** — prose 1
- The Kharvurn (The Velakhar Fleet) // Ship Classes

**Nothkhar** — prose 2
- Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots
- The Kharvurn (The Velakhar Fleet) // Visual Identity, Culture & Life Aboard

**Nothvurn** — prose 2
- The Kharvurn (The Velakhar Fleet) // Ship Classes
- The Kharvurn (The Velakhar Fleet) // Open Items & Threads

**nu** — prose 3
- Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery ×2
- Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases

**ordren** — prose 1
- Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots

**Osari** — prose 4
- Book One — The Kidnap Arc // Group A — Alia's People
- Book One — The Kidnap Arc // Emotional Spine (DRAFT)
- Ossarai-Vhen // (subtitle)
- Ossarai-Vhen // Overview
- *slug:* Ossarai-Vhen // (tags)

**Ossarai** — prose 2
- Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots
- Ossarai-Vhen // Overview

**Ossarai-Vhen** — prose 14
- Book One — The Kidnap Arc // Group A — Alia's People ×5
- Book One — The Kidnap Arc // Emotional Spine (DRAFT) ×2
- Ossarai-Vhen // The Voice ×2
- Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots
- Ossarai-Vhen // (entry name)
- Ossarai-Vhen // Overview
- The Silent Party // What They Have Done
- The Instrument (Devansh's 'Bridge') // Pull and Push
- *slug:* Ossarai-Vhen // (id); Ossarai-Vhen // (tags)

**Othen** — prose 17
- The Korven (The Makers) // The Two Universities ×4
- The Korven (The Makers) // Structure ×2
- Maren 3 // Cultural Significance ×2
- Maren 3 // Open Items ×2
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
- Valkry — The Velakhar Tongue // Ranks (native / Standard)
- Shadow Army // How The Shadow Army Moves
- Yomadden 4 // (subtitle)
- Yomadden 4 // Overview
- Yomadden 4 // Alignment & Political Status
- *slug:* Captain Renn Vesari Olethan // (id); The Kharvurn (The Velakhar Fleet) // (tags); Yomadden 4 // (tags)

**Reskar** — prose 2
- The Korven (The Makers) // Structure
- The Korven (The Makers) // Open Items & Threads

**sa** — prose 1
- Valkry — The Velakhar Tongue // Pronouns

**sav** — prose 1
- Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases

**sekh** — prose 5
- Valkry — The Velakhar Tongue // Lexicon — Verbs
- The Vaeltharn (The Temple) // Ranks
- The Vaeltharn (The Temple) // Visual Identity
- The Vaeltharn (The Temple) // Relationship to the Other Pillars
- The Marthar (The Military) // Relationship to the Other Pillars

**Sev** — prose 7
- The Marthar (The Military) // Ranks ×3
- Valkry — The Velakhar Tongue // Ranks (native / Standard) ×2
- The Kharvurn (The Velakhar Fleet) // Structure & Ranks ×2

**Sevh** — prose 1
- The Marthar (The Military) // The Fall — The Marthar Sacred Ground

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
- The Leadership // Authority & Selection
- The Leadership // Structure
- The Vaeltharn (The Temple) // Overview
- The Vaeltharn (The Temple) // Origin & History
- The Marthar (The Military) // Overview
- The Marthar (The Military) // Ranks
- The Marthar (The Military) // Tech (Marthar Signature Systems)
- The Marthar (The Military) // Open Items & Threads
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
- Valkry — The Velakhar Tongue // Ranks (native / Standard)
- The Marthar (The Military) // Structure
- The Marthar (The Military) // Ranks
- The Marthar (The Military) // Tech (Marthar Signature Systems)
- The Kharvurn (The Velakhar Fleet) // Structure & Ranks

**Sevthuun** — prose 9
- Marthar-thuun Halix Drath // The Secret (writer eyes only) ×3
- The Marthar (The Military) // Ranks ×3
- Marthar-thuun Halix Drath // Origin & Career
- Valkry — The Velakhar Tongue // Ranks (native / Standard)
- The Marthar (The Military) // Structure

**Sevthuunvurn** — prose 9
- The Kharvurn (The Velakhar Fleet) // The Lan-kary Fleet ×5
- Captain Renn Vesari Olethan // What He Is
- Captain Renn Vesari Olethan // Visual Identity
- The Kharvurn (The Velakhar Fleet) // Structure & Ranks
- The Kharvurn (The Velakhar Fleet) // Visual Identity, Culture & Life Aboard

**Sevvurn** — prose 2
- The Kharvurn (The Velakhar Fleet) // Structure & Ranks ×2

**sho** — prose 3
- Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery ×2
- Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases

**skar** — prose 1
- Valkry — The Velakhar Tongue // Lexicon — Verbs

**Soren-en** — prose 91
- The Soren-en System // The Gate Network — In-System + One External ×10
- The Marthar (The Military) // Structure ×6
- The Kharvurn (The Velakhar Fleet) // FTL & Operational Character ×6
- The Soren-en System // Interior — The Waist City, Belly Hubs, and Transit ×5
- Velakhar Places // Planets ×5
- Velakhar Places // Cities, Institutions, and Sites ×5
- The Velakhar (placeholder name) // Overview ×4
- Therrad // Overview ×4
- The Leadership // Structure ×3
- Velakhar Places // Systems ×3
- Therrad // Access & Transit ×3
- The Kharvurn (The Velakhar Fleet) // Origin & History ×2
- The Soren-en System // Overview ×2
- The Soren-en System // Activation of Soren-en ×2
- The Soren-en System // Gate Age and History ×2
- The Soren-en System // Why This System Became the Capital ×2
- Halven // Cultural Significance ×2
- Halven // Access & Transit ×2
- The Instrument (Devansh's 'Bridge') // Origin ×2
- The Dukhar // Sessions & Politics ×2
- Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots
- The Leadership // Open Items & Threads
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
- *slug:* The Leadership // (tags); The Soren-en System // (tags); The Sevhar // (tags); The Dukhar // (tags)

**tesh** — prose 1
- Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases

**Tessen** — prose 2
- Marthar-thuun Halix Drath // The Droid
- Marthar-thuun Halix Drath // Personal Life

**thar** — prose 2
- Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots
- Valkry — The Velakhar Tongue // Rules for Coining New Words

**Tharen** — prose 15
- The Leadership // Structure ×4
- The Leadership // Relationship to the Other Pillars ×3
- The Leadership // Ranks ×2
- The Leadership // Visual Identity ×2
- The Leadership // Authority & Selection
- The Marthar (The Military) // Structure
- The Marthar (The Military) // Relationship to the Other Pillars
- Velakhar Places // Cities, Institutions, and Sites
- *slug:* The Leadership // (tags)

**Tharven** — prose 4
- The Korven (The Makers) // The Two Classified Divisions ×2
- The Korven (The Makers) // Origin & History
- The Korven (The Makers) // Open Items & Threads
- *slug:* The Korven (The Makers) // (tags)

**Tharvurn** — prose 4
- The Kharvurn (The Velakhar Fleet) // Visual Identity, Culture & Life Aboard ×2
- The Kharvurn (The Velakhar Fleet) // Ship Classes
- The Kharvurn (The Velakhar Fleet) // Open Items & Threads

**Therrad** — prose 77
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

**Theven** — prose 23
- Captain Renn Vesari Olethan // How The Other Pillars See Him ×3
- The Kharvurn (The Velakhar Fleet) // The Young Captain Everyone Is Watching (Renn) ×2
- Saa // What She Has Been Doing (1,200 Andromeda years of work)
- Marthar-thuun Halix Drath // Bearing
- Marthar-thuun Halix Drath // On the Sevhar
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
- *slug:* The Leadership // (tags); [openItems] // (openItems) tags

**thuun** — prose 2
- The Marthar (The Military) // Ranks ×2

**to** — prose 3
- Valkry — The Velakhar Tongue // Pronouns
- Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery
- Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases

**tor** — prose 1
- Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots

**Torvurn** — prose 1
- The Kharvurn (The Velakhar Fleet) // Ship Classes

**vad** — prose 1
- Valkry — The Velakhar Tongue // Lexicon — Verbs

**vael** — prose 5
- Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery
- Valkry — The Velakhar Tongue // The Sacred Word
- Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots
- Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases
- The Marthar (The Military) // The Fall — The Marthar Sacred Ground

**Vaeleth** — prose 2
- Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery ×2

**Vaelkar** — prose 47
- The Vaeltharn (The Temple) // Visual Identity ×11
- The Vaeltharn (The Temple) // Structure ×6
- The Vaeltharn (The Temple) // Relationship to the Other Pillars ×4
- The Vaeltharn (The Temple) // Authority & Selection ×3
- The Vaeltharn (The Temple) // Ranks ×3
- The Marthar (The Military) // Structure ×3
- The Marthar (The Military) // The Fall — The Marthar Sacred Ground ×2
- The Marthar (The Military) // Relationship to the Other Pillars ×2
- The Kharvurn (The Velakhar Fleet) // Ship Classes ×2
- Halven // Cultural Significance ×2
- Nomai // Overview ×2
- Valkry — The Velakhar Tongue // Ranks (native / Standard)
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
- Velakhar Places // Cities, Institutions, and Sites ×3
- Valkry — The Velakhar Tongue // The Sacred Word ×2
- The Leadership // Authority & Selection ×2
- The Leadership // Open Items & Threads ×2
- The Vaeltharn (The Temple) // Structure ×2
- The Soren-en System // Soren-en — The Megastructure ×2
- Velakhar Places // Planets ×2
- Lan-kar Maugrath // What He Is to the Velakhar
- Valkry — The Velakhar Tongue // History in Layers (oldest to newest)
- Valkry — The Velakhar Tongue // Sound
- Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots
- Valkry — The Velakhar Tongue // Rules for Coining New Words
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
- The Inquisition // Overview
- *slug:* The Inquisition // (tags)

**Valkar** — prose 14
- Valkry — The Velakhar Tongue // What It Is ×2
- Valkry — The Velakhar Tongue // History in Layers (oldest to newest) ×2
- House Nyralis // FTL & The Navigators
- House Valkar // (entry name)
- Valkry — The Velakhar Tongue // (subtitle)
- Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery
- Valkry — The Velakhar Tongue // Rules for Coining New Words
- Valkry — The Velakhar Tongue // Open Items / To Build
- [glossary] // (glossary)
- Imperial Places // Systems
- Imperial Places // Planets
- The Cindrel Imperium // Structural Note
- *slug:* House Valkar // (id); Valkry — The Velakhar Tongue // (tags)

**Valkry** — prose 26
- Valkry — The Velakhar Tongue // History in Layers (oldest to newest) ×3
- Valkry — The Velakhar Tongue // What It Is ×2
- Valkry — The Velakhar Tongue // On the Page ×2
- The Vaeltharn (The Temple) // Open Items & Threads ×2
- The Aliens // What They Actually Are ×2
- [openItems] // (openItems) ×2
- Marthar-thuun Halix Drath // Open Items & Threads
- Valkry — The Velakhar Tongue // (entry name)
- Valkry — The Velakhar Tongue // Pronouns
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
- *slug:* Valkry — The Velakhar Tongue // (id); Valkry — The Velakhar Tongue // (tags); [openItems] // (openItems) tags

**ve** — prose 4
- Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery ×2
- Valkry — The Velakhar Tongue // Pronouns
- Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases

**ve'** — prose 3
- Valkry — The Velakhar Tongue // Pronouns ×2
- Valkry — The Velakhar Tongue // Sound

**Velakhar** — prose 391
- The Kharvurn (The Velakhar Fleet) // FTL & Operational Character ×15
- The Soren-en System // Interior — The Waist City, Belly Hubs, and Transit ×14
- The Marthar (The Military) // Origin & History ×11
- The Velakhar (placeholder name) // How the Empire Found Out ×10
- The Velakhar (placeholder name) // Overview ×8
- The Marthar (The Military) // Tech (Marthar Signature Systems) ×8
- The Velakhar (placeholder name) // Relationship with Empire ×7
- The Korven (The Makers) // The Drennvar's Secret FTL Research ×7
- The Soren-en System // Why This System Became the Capital ×7
- The Kharvurn (The Velakhar Fleet) // Origin & History ×6
- The Lan-kary & The Lan-kar (The Augmented Elite) // Timing — The Project Within The Institutionalization ×6
- [openItems] // (openItems) ×6
- The Velakhar (placeholder name) // Emotional Dampening ×5
- The Korven (The Makers) // Origin & History ×5
- The Soren-en System // Soren-en — The Megastructure ×5
- The Soren-en System // The Gate Network — In-System + One External ×5
- The Voice // The Velakhar and the Voice — Dampening ×5
- The Inquisition // Overview ×5
- House Nyralis // FTL & The Navigators ×4
- The Velakhar (placeholder name) // Military Capability vs the Empire ×4
- Valkry — The Velakhar Tongue // What It Is ×4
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
- Valkry — The Velakhar Tongue // History in Layers (oldest to newest)
- Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery
- Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots
- Valkry — The Velakhar Tongue // On the Page
- Valkry — The Velakhar Tongue // Open Items / To Build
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
- *slug:* [openItems] // (openItems) tags ×3; Marthar-thuun Halix Drath // (tags); Captain Renn Vesari Olethan // (tags); The Velakhar (placeholder name) // (id); The Velakhar (placeholder name) // (tags); Valkry — The Velakhar Tongue // (parents); Valkry — The Velakhar Tongue // (tags); The Leadership // (parents); The Leadership // (tags); The Vaeltharn (The Temple) // (parents); The Vaeltharn (The Temple) // (tags); The Marthar (The Military) // (parents); The Marthar (The Military) // (tags); The Korven (The Makers) // (parents); The Korven (The Makers) // (tags); The Kharvurn (The Velakhar Fleet) // (parents); The Kharvurn (The Velakhar Fleet) // (tags); The Lan-kary & The Lan-kar (The Augmented Elite) // (parents); The Lan-kary & The Lan-kar (The Augmented Elite) // (tags); The Velakhar Civil War Arc (future, DRAFT) // (id); The Velakhar Civil War Arc (future, DRAFT) // (tags); The Soren-en System // (parents); The Soren-en System // (tags); Velakhar Places // (id); Velakhar Places // (parents); Velakhar Places // (tags); Halven // (parents); Halven // (tags); Therrad // (tags); Maren 3 // (parents); Maren 3 // (tags); Nomai // (parents); Nomai // (tags); Yomadden 4 // (tags); The Sevhar // (parents); The Sevhar // (tags); The Dukhar // (parents); The Dukhar // (tags); The Inquisition // (parents); The Inquisition // (tags)

**veln** — prose 2
- Valkry — The Velakhar Tongue // Ranks (native / Standard)
- The Marthar (The Military) // Ranks

**Velnvurn** — prose 3
- Captain Renn Vesari Olethan // Origin & Career
- Captain Renn Vesari Olethan // Visual Identity
- The Kharvurn (The Velakhar Fleet) // Structure & Ranks

**vesh** — prose 7
- Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases ×4
- Valkry — The Velakhar Tongue // Grammar — Word Order & Machinery
- Valkry — The Velakhar Tongue // Lexicon — Verbs
- The Marthar (The Military) // The Fall — The Marthar Sacred Ground

**Vesh-walker** — prose 3
- The Marthar (The Military) // Tech (Marthar Signature Systems) ×2
- The Marthar (The Military) // Open Items & Threads

**Veshvurn** — prose 3
- The Kharvurn (The Velakhar Fleet) // Ship Classes
- The Kharvurn (The Velakhar Fleet) // The Lan-kary Fleet
- The Kharvurn (The Velakhar Fleet) // Open Items & Threads

**Vesren** — prose 5
- Marthar-thuun Halix Drath // Open Items & Threads ×2
- Marthar-thuun Halix Drath // Personal Life
- Captain Renn Vesari Olethan // Open Items & Threads
- The Inquisition // The Temple & the Apparatus Around It

**vhen** — prose 1
- Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots
- *slug:* The Dukhar // (tags)

**vol** — prose 1
- Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots

**vor** — prose 1
- Valkry — The Velakhar Tongue // Lexicon — Particles, Numbers, Set Phrases

**vurn** — prose 3
- The Kharvurn (The Velakhar Fleet) // Structure & Ranks ×2
- Valkry — The Velakhar Tongue // Lexicon — Core Nouns / Roots

**Yomadden** — prose 21
- Captain Renn Vesari Olethan // Visual Identity ×3
- Captain Renn Vesari Olethan // Origin & Career ×2
- Captain Renn Vesari Olethan // Saa and Devansh ×2
- Captain Renn Vesari Olethan // Open Items & Threads ×2
- Captain Renn Vesari Olethan // (subtitle)
- Captain Renn Vesari Olethan // What He Is
- Captain Renn Vesari Olethan // Tactical Mind
- Captain Renn Vesari Olethan // The Performance
- Captain Renn Vesari Olethan // Personal Life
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

Counted and set aside so a later diff does not read them as part of the language.

### B.1 Stated in the bible not to be Valkry

| Name | Prose | Slug | Clog | What it is |
|---|---|---|---|---|
| Maugrath | 24 | 4 | 29 | Lan-kar of Order I. Saa-given; the Lan-kary entry states Lan-kar names do not follow Valkry conventions |
| Vesari | 10 | 1 | 5 | Renn's Saa-given middle name, from the language of the Vanished. Placeholder |
| Olethan | 10 | 1 | 4 | Renn's Saa-given surname, from the language of the Vanished. Placeholder |
| Saavharin | 2 | 0 | 4 | Saa's true name, SAAVHARIN-Σ.IX — her own people's language |
| Kharzi | 11 | 1 | 5 | Shadow General, Kharzi the Wrath — not Velakhar |
| Drogan | 17 | 3 | 5 | Shadow General — not Velakhar; his kingdom's dead language is a separate open item |
| Threth | 32 | 4 | 19 | Shadow General, placeholder name — her species' coordinate-string is 'Threth-Veld-Korrai' |
| Drathameer | 5 | 0 | 3 | the wizard-aliens' world; the bible calls the name provisional and likely to change |
| Asari | 6 | 0 | 1 | the Asari Vol — a swarm-class psychic alien species |

*The Lan-kary & The Lan-kar (The Augmented Elite) // Overview* states it directly: "Lan-kar names are
GIVEN BY SAA. They are not Velakhar names. They do not follow Valkry conventions." *The Kharvurn //
Open Items & Threads* adds that "Vesari and Olethan are placeholders" from the Vanished's language.

### B.2 Imperial and other names that rhyme with Valkry

No statement anywhere connects these to the Velakhar tongue. Several are close enough to Valkry
words to matter in a rename: `Tharkuun` against `Marthuun` and `Vaelthuun`; `Korrath` against
`korth`; `Sarath` against `Drath`; `Halgard` against `Halven` and `Halvethun`.

| Name | Prose | Slug | Clog | What it is |
|---|---|---|---|---|
| Cindrel | 91 | 14 | 33 | Imperial ruling House; the Cindrel Imperium |
| Nyralis | 29 | 3 | 6 | Imperial Great House, water-world |
| Korrath | 12 | 1 | 2 | Imperial Great House, extreme industrial |
| Sarath | 6 | 1 | 0 | Imperial Great House, disgraced core |
| Tharkuun | 5 | 1 | 1 | Imperial Great House, semi-core |
| Varadan | 6 | 1 | 0 | Imperial Great House, frontier oath-keepers |
| Virell | 9 | 1 | 1 | Imperial Great House, frontier military culture |
| Halgard | 24 | 2 | 2 | the Halgardi homeworld |
| Halgardi | 47 | 2 | 2 | House Cindrel's army |
| Cyranus | 14 | 2 | 1 | throne-world of House Cindrel |
| Dyonosys | 11 | 0 | 11 | the Dyonosys System, placeholder name for the Founding Years setting |

