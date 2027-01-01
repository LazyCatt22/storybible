# Brief for everyone building the new Valkry

Read this first. Where it disagrees with an older file, this wins. Order of authority: the author's
rulings here, then `01-sound.md` for the shape of words, then `02-grammar.md` for sentences.

## What the author said after hearing the first scene

- It is "in the right direction", but "it still feels short as in the speech written is robotic".
  **People must talk at natural length.** Most lines so far were three to six words.
- **Soldiers talk like people.** "Soldiers themselves were civilians at some point in their lives.
  People who talk like that are rare." He finds the clipped, rule-bound soldier impractical. Keep the
  tone: hard, dry, contained, final. Drop the idea that soldiers avoid *can*, *but*, *more than* and
  *in order to*. Section 10 and 11.4 of `02-grammar.md` are being rewritten for this.
  The bare clipped form survives only inside a formal exchange: a challenge at a gate, an order and
  its answer, an oath.
- **Feeling must be in the words.** The app's voice takes no acting directions. It can only vary pace
  and pause. So anger, tenderness, dread and teasing have to be carried by what is said: word choice,
  repetition, broken-off starts, questions, what the speaker avoids.

## What natural length looks like

A turn is often one or two sentences of eight to eighteen words, mixed with short ones. People join
thoughts, change their mind, give reasons, add detail nobody asked for. Use the joining words:
`khe` although, `so` if, `tho` when, `go` because, `de` in order to, `lo` that/which, chained verbs,
and one new particle:

**`se`: and.** It closes a clause and says more is coming. *A se, B*: A, and B. It joins clauses that
happen together or one after the other, and may be used several times in a row. Nouns are joined with
`khu`. The creed and the oaths do not use it; they set clauses side by side.

    Ve' krend ve krelk se, la mavvul ve nold se, sommul ve vad.
    I door PAST open AND at stove PAST sit AND sleep PAST come
    "I opened the door and sat down by the stove, and sleep came."

## Fixed

Every word marked *Attested* in `valkry/DICTIONARY.md` and every line in Part One of
`valkry/CORPUS.md`. Never invent customs, places, history, named people or institutions. If a word
would assert something about how the Velakhar live, choose the neutral sense or list it as a
question for the author.

## Changes since `01-sound.md` was written

- A day is `grelth` and weariness is `ullorm`. A hundred is `deddekh`.
- `taken.txt` lists every form in use. Do not coin one again.

## Where things stand now (read this if you are building on the finished vocabulary)

- The language has about 1,900 words. **`all-words.txt`** lists every one: form, part of speech,
  meaning. `lexicon.json` has the examples and derivations. The five files in `words/` are the raw
  lists and hold forms that were later dropped or changed: do not use them. `taken.txt` is the list the
  word-builders started from; it is not complete.
- Check any line with `validate("...", "talk")` in `checker/v2.py`; `bad(...)` of the result is empty
  when the line is right.
- The author heard two scenes at natural length, `valkry/app/scenes/kitchen.json` and `wall.json`, and
  said yes, they sound like people with feelings. They are the standard to match.
- Rulings: the Velakhar have strong drink (`gathrelk`). Aunts and uncles are named by side:
  `sadommun` mother's sister, `mosovvon` mother's brother, `thasovvon` father's sister, `kothaddal`
  father's brother. Valkry is used for argument, in the Senate too.
- Working assumptions he has been told of and not objected to: a word for *forgive* exists and none for
  sorry, thank you or praise; kissing and flirting are joked about, and love itself is not said; no
  innocent word for singing or dancing; ordinary people swear lightly by the Quiet; the dead are
  carried (`dorn`), and plain remembering is for the living; soldiers grumble about a sergeant.
- Still his to settle, so do not decide them: named kinds of animal; what soldiers call people who do
  not serve; whether priests talk plainly away from a rite; which dead are burned and which are buried;
  whether Devansh speaks Valkry.
