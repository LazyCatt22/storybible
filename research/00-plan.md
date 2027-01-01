# Valkry: what the ten reports say, and the proposed build

Status: CONFIRMED by the author, all four decisions accepted. Stage one is under way. Stage two waits
for his yes on the checkpoint scene.

## The finding

The grammar holds up. The vocabulary is small, military, and too alike in sound, and almost
nobody uses it on the page.

| Test | Result today | Report |
|---|---|---|
| Twenty ordinary civilian sentences | 2 sayable, 6 clumsy, 12 impossible | 01 |
| Swadesh 207 basic-word list | 88 (42.5%) | 02 |
| Forty-turn conversation | 58 of 61 lines pass | 03 |
| Irregular words among the 214 coined since the bible | 0 | 04 |
| Fifty new things to name | 12 clean, 11 unclear, 27 impossible | 05 |
| Word forms never used in a sentence | 232 of 326 | 06 |
| Proverbs | 0 | 09 |
| One-syllable words with a near-twin | 95% | 10 |

## Where the reports disagree, and how this plan settles it

- **Patch or rebuild.** 04 and 06 say extend. 10 says keep the grammar and rebuild the common
  vocabulary. This plan follows 10, because adding words the same way would repeat the fault.
- **More words or not.** 07 says the story needs few more words. The author has asked for a
  complete language, and that decides it.
- **Is the missing *can* a fault.** 08 says yes, 01 calls it a deliberate choice. It was the
  builders' choice and not the author's, so it is decision 2 below.
- **Book One.** 07 says Book One needs almost no Valkry. It relied on the Kidnap Arc, which the
  author has said is not settled. Not used here.

## Decisions, all ruled yes

The author's condition on the first: the three peoples must feel real and cinematic, nothing
robotic, and each must be different from the others.

1. **The absorbed peoples.** Three peoples, each with its own sound, as the source of the everyday
   words. Working labels only. Their names, worlds and histories stay the author's.
2. **Can Valkry argue?** Add *can*, *but*, *more than* and *in order to*. Civilians and the Senate
   use them; soldiers on duty avoid them, and that avoidance becomes part of how soldiers sound.
   The Senate then debates in Valkry.
3. **The coined words may change.** The author's original words and lines stay fixed. Any of the
   words the agents coined can be reshaped or replaced.
4. **`-kar` and `-khar` must sound different.** Drop the sound rule that merges them.

Not needed before the build: whether Devansh speaks Valkry, which dead are burned and which are
buried, whether the Inquisition and the heresy-hunters are one body, and what the Lan-kary call
each other.

## The build

Target: about 2,000 entries, every word used in at least one sentence.

**Stage one: foundations**
1. Sound: the three peoples' sounds, longer roots, worn and irregular forms.
2. Grammar: decision 2, short questions such as a bare *why?*, cries and single-word calls,
   listener's murmurs, clearer *he/she/they*, chained verbs, measure words, stacking final
   particles, numbers past a hundred.

**Checkpoint.** One civilian scene goes to the author, to be read and heard. The rest waits for
his yes.

**Stage two: words, in parallel, each with its own share of the sound space**
3. Verbs, about 190 new.
4. Home: food, cooking, clothing, children, body, illness, kin.
5. World: animals, plants, weather, land, travel, directions.
6. Work: trade, money, tools, making, mending, measure, time.
7. Mind: feelings, thought, talk, qualities, manners, play, music.

**Stage three: use**
8. Proverbs, idioms, slang, nicknames, by-names, and how age, closeness and place change speech.
   Cultural claims come as options to approve.
9. Scenes: at least twenty passages of people talking, most of them civilians.

**Stage four: proof**
10. An agent that built none of it re-runs every test in the table above, and tries to break the
    result.

## Done means

- All twenty civilian sentences sayable.
- The Swadesh list filled, or each gap a deliberate one.
- No ending shared by more than four words.
- Every original line in the author's bible still correct, unchanged.
- The dictionary, grammar, corpus and checker agree with each other.

The app redesign follows this, built on the finished language.

## Checkpoint notes

The two foundations are `valkry/source/01-sound.md` and `02-grammar.md`. The scene is
`valkry/source/scene.json`, checked by `valkry/source/checker/scene.py`, and plays at the top of the app.

Settled between the two drafts:
- A hundred is `deddekh`, the worn form. The full `dekh-dekh` stays for ledgers, oaths and stone.
- The grammar's examples move to the reshaped vocabulary when the drafts are merged.

To settle at the merge:
- The tool ending. `-darn` rested on a word that is now `trelsh`.
- `haggulm` (weariness) and `trand` (day) contain strings that are crude in Hindi. Re-coin both.
- Two lines in the bible's Register Ladder, and its line that the `i` test "has no exceptions", came
  in with the trim and must change with the new grammar and sound.

The author's to answer, none of it blocking stage two: whether priests argue; whether the dead are
counted by name; whether the three peoples are the ones behind the recorded name-groups.

## The author's notes on the first scene

- Right direction, but the lines are short and sound robotic. Speech must run to natural length.
- He wants feeling in how lines are said. The voice takes no acting directions, only pace and pause,
  so feeling goes into the words, the pace and the silences.
- By his ear: Buttery is a man's voice; Airy and Rounded sound like the same person. Never cast those
  two in one scene.
- Soldiers talk like people. Keep the tone, drop the clipped grammar. This replaces the on-duty part
  of decision 2.
- The three peoples are not yet confirmed by ear. His "no" was about the characters' voices.
- The app becomes one page: scenes, and a character who answers his English in Valkry. No words,
  lines, drill, rules or speak tabs. The old app and its information are in `valkry/archive/`.
- He said go to the five word-building agents.

## Where the build stands

- Stage one is done and revised. Stage two is done: 1,620 new entries came in, 90 doubles were
  dropped and 52 words one sound apart were reshaped. With the old stock the language has about 1,900.
- `valkry/source/words-merged.json` is the merged list, made by `valkry/source/checker/one-off/merge.py`.
  `valkry/source/lexicon.json` is every word, made by `valkry/app/lexicon.py`.
- The app is built by `valkry/app/build.py` from `template.html`, `scenes/`, `art/` and `partner.md`.
- The tool ending is `-rel`, worn from `trelsh`. Home's two tools on `-lekh` were moved to it.
- Still to do: stage three (proverbs and slang; twenty scenes), stage four (an outside check), then
  the permanent GRAMMAR, DICTIONARY and CORPUS and the three lines in the bible.

Going ahead unless he says otherwise: a word for *forgive* stays; kissing and flirting are spoken of
lightly, love is not; no innocent word for singing or dancing; people swear lightly by the Quiet;
*remember* is for the living and for lost keys, and the dead are carried; soldiers may grumble about a
sergeant.

Waiting on him: strong drink (`gathrelk` is held back); separate names for aunts and uncles on each
side; named kinds of animal; what soldiers call people who do not serve; whether priests talk plainly
away from a rite.

## Made permanent, 1 January 2027

The author: "yes, make the new Valkry permanent once the reading is done." The outside check read every remaining
word example, found 67 more errors and passed the language once they were corrected (`valkry/source/fixes2.json`).

- `valkry/GRAMMAR.md`, `DICTIONARY.md` and `CORPUS.md` are the new language. The old ones are in `valkry/archive/v1/`.
- The working files moved from `valkry/draft/` to `valkry/source/`. The three books and the app are built from them by
  `valkry/build/all.sh`.
- The bible's `valkry` entry was changed only where it contradicted the new language. Its changelog says how.
- Ruled by delegation ("Up to you"): `vol` stays the only word for a voice.
