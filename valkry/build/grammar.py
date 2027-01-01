# -*- coding: utf-8 -*-
"""Joins the old GRAMMAR.md, the sound draft, the conversation grammar and the usage notes into the
permanent grammar. Output: valkry/GRAMMAR.md. Old words are moved to their new forms wherever
they stand as Valkry (in backticks, in italics, or in an indented example)."""
import io,os,re,sys
H=os.path.dirname(os.path.abspath(__file__)); V=os.path.join(H,'..'); R=lambda p:io.open(os.path.join(V,p),encoding='utf-8').read()
sys.path.insert(0,os.path.join(V,'source/checker')); import lexicon
OLD=R('archive/v1/GRAMMAR.md'); SND=R('source/01-sound.md'); TALK=R('source/02-grammar.md'); USE=R('source/03-usage.md')
MV=dict(lexicon.MOVES); MV.update({'dekh-dekh':'deddekh'})
KEEP={'Sarth'}   # family names that look like a word
def mv(s):
    def r(m):
        x=m.group(0); n=None if x in KEEP else MV.get(x.lower()); return x if n is None else n.capitalize() if x[0].isupper() else n
    return re.sub(r"[A-Za-z'-]+",r,s)
def modern(s):
    out=[]
    for l in s.split('\n'):
        if l.startswith('    ') and not l.strip().startswith('|'):
            m=re.match(r"(\s+)(.*?)(\s{2,}\"?.*)?$",l); out.append(m.group(1)+mv(m.group(2))+(m.group(3) or '')); continue
        l=re.sub(r'`[^`]+`',lambda m:mv(m.group(0)),l); out.append(l)
    return '\n'.join(out)
def sec(t,a,b): i=t.index('\n'+a)+1; return t[i:t.index('\n'+b,i)+1]
def sub(t,*prs):
    for a,b in prs:
        assert t.count(a)==1,(t.count(a),a[:90]); t=t.replace(a,b)
    return t
def cut(t,a,b,new=''): i=t.index(a); j=t.index(b,i); return t[:i]+new+t[j:]
intro=sub(OLD[:OLD.index('## Part One')],("no melody; its sentences end on the verb and the verb takes the stress, so every clause lands\non a hard beat and then stops.","no melody; its clauses end on the verb and the verb takes the stress, so every one of them lands\non a hard beat."),
 ("Beside this file: **DICTIONARY.md** for the words, **CORPUS.md** for worked texts.","Beside this file: **DICTIONARY.md** for the words, **CORPUS.md** for the sayings, the scenes and the\nattested lines. The checker is in `source/checker/`.\n\n**Part One** is sound, **Part Two** word-building, **Part Three** the sentence, **Part Four** people\ntalking, **Part Five** register, and **Part Six** who says what to whom."))
# ---------------- Part One
p1=sec(OLD,'## Part One','### 1.5')
p1=sub(p1,("| /t/ | `t` | t, said on the teeth, no puff | start only | to, tor, tesh |","| /t/ | `t` | t, said on the teeth, no puff | start; end in Third People words | to, tor, sikat |"),
 ("| /s/ | `s` | s | start only | sa, sekh, skar |","| /s/ | `s` | s | start; end in Third People words | sa, sekh, neris |"),
 ("| /m/ | `m` | m | start only | marth |","| /m/ | `m` | m | start; end in Second People words | marth, hullom |"),
 ("| /ɾ/ | `r` | a single flick of the tongue, never rolled | never alone at a word's start | kar, tor, Tharen |","| /ɾ/ | `r` | a single flick of the tongue | rolled at the start of a Third People word, and nowhere else | kar, tor, Tharen; rivask |"),
 ("**r is a flick, not a roll.** This is the commonest consonant in the language — better than one\nsound in five — and it is a sound","**r is a flick, not a roll.** It is among the commonest consonants in the language, and it is a sound"),
 ("The rolled `rr` exists, in two words,","The rolled `rr` exists, in two old words, and a Third People word may open on a roll (1.6),"),
 ("and a Velakhar hearing it where it does not\nbelong","and a Velakhar hearing one where it does not\nbelong"))
p1=cut(p1,"**Rare consonants.**","### 1.2","**Rare consonants.** Among the inherited words /m/ occurs in one root, `marth`, /g/ in one, `gan`, and /h/ in\n`huln` and the Halven family; the absorbed peoples brought many more. /n̥/ is in `nhar` alone. `nhar`, the\nword for the Choir, is the only word in Valkry that begins with no voice in it: breath through the nose\nand nothing else. The enemy's name is the one word in the tongue that cannot be sung even in part.\n\n")
s15='''### 1.5 `i`, and what it tells you

**An `i` is always somebody else's sound.** No inherited word has one, and no First or Second People word
has one. So a word with an `i` in it is a name, or it carries the collective `-y`, or it came in late with
the Third People, who kept theirs.

The reason is in the history (2.10, H3). The change that folded `i` into `e` ran during the absorption and
then ended. Words that came in before it ended lost their `i`. Words that came in after kept it. It never
appears in a particle.

'''
lay=SND[SND.index('## 2. The inherited high layer'):SND.index('### 3.5 Making')]
lay=re.sub(r'\n---\n','\n',lay).replace('5.2 explains it','2.12 explains it'); lay=lay.replace('## 2. The inherited high layer','#### The inherited high layer').replace('## 3. The three peoples','#### The three absorbed peoples')
lay=re.sub(r'^### 3\.[1-4] ',"#### ",lay,flags=re.M).replace('### How to tell them apart','#### How to tell them apart').replace('### When they came in (sound evidence only)','#### When they came in')
lay=lay.replace(' *','').replace(' †','') if False else re.sub(r'(`[a-z]+`) (?:\\\*|\*|†)(?= \|)',r'\1',lay)
lay=re.sub(r'\n*No mark: an existing word kept\..*?\n\n','\n\n',lay,flags=re.S).replace(' (*proposal*)','').replace('It is a claim about sounds and a\n*proposal*, and it says nothing about who they were.','It is a claim about sounds,\nand it says nothing about who they were.')
lay=re.sub(r'\*\*This layer is nearly full\.\*\*.*?(?=\n\n)','**This layer is nearly full.** New high vocabulary should be compounds.',lay,flags=re.S)
s16='''### 1.6 Four kinds of word

Every Valkry word is heard as one of four kinds: inherited, or from one of three peoples the Velakhar
absorbed. **First People, Second People and Third People are working labels.** Their names, worlds and
histories have not been set down.

A syllable has exactly one vowel, always, and no word has two vowels touching. A content word ends on a
consonant; only particles, pronouns and the collective `-y` end on a vowel. `kh`, `vh`, `nh` and `ae` belong
to the inherited layer alone.

'''+lay.strip()+'''

**Across a seam,** a cluster must divide into a legal ending plus a legal beginning: `Drathskar` is *drath* +
*skar*; `Valkry` is *val* + *kry*; `Velnvurn` is *veln* + *vurn*. Valkry does not smooth its seams in new
compounds. Old ones have worn (2.10).

'''
rest=sec(OLD,'### 1.7','## Part Two')
rest=sub(rest,("Valkry writes and says long consonants: `nn`, `vv`, `rr`. They are held.","Valkry writes and says long consonants: `nn`, `vv`, `rr` in the old words, and `mm nn ll vv dd gg` in the\nmiddle of every Second People word. They are held."),
 ("`Drennar`, `Sevvurn` and `Therrad` each have one long sound in them and no long vowel at all.","`Drennar`, `Sevvurn` and `ommal` each have one long sound in them and no long vowel at all."),
 ("With the verb at the end of the sentence and the stress at the end of the word, **every\nsentence lands on a hard beat on a closed syllable.** That is the sound of the language.","With the verb at the end of the clause and the stress at the end of the word, **every clause\nlands on a hard beat on a closed syllable.** In talk one to three light closing particles may\nfollow it (T7.4), unstressed. A particle said by itself takes the beat, and the throat shuts on\nit. That is the sound of the language."),
 ("Nine rules. The first six are live; the last three are closed, and what they did survives in a\nhandful of irregular words (2.10).","Rules one to six are live; seven and eight are closed, and what they did survives in a handful of\nirregular words (2.10); nine is the law of the language."))
rest=cut(rest,"**S5 — `kh` hardens","**S6","**S5 — `kh` and `k` never fall together.** `Nothkhar`, the sailors, is *noth-KHAR*; `Nothkar`, the corvette\nclass, is *noth-KAR*. A Velakhar hears the difference between the kin and the machine. So with every word\non `-khar`, kin, a people, and `-kar`, the one who: a rasp that is never closed, against a clean stop.\nEnglish has no rasp, and an English reader should say `khar` with a breath, *hahr*.\n\n")
rest=sub(rest,("why `-har` survives only in two old words, `Sevhar` and `Drevhar`.\nEvery compound made since takes the live word:","why two old names, `Sevhar` and `Drevhar`, end on `-har`, with a few everyday\nwords worn the same way: `ganhar`, a household; `skalhar`, a city. A solemn or a new word takes\nthe live one:"),
 ("`Therrad` is\n[θɛˈrːat]. `gond` is [gɔnt]. `sald` is [salt].","`Therrad` is\n[θɛˈrːat]. `krend` is [kɾɛnt]. `sald` is [salt]."),
 (" This is also why no Valkry word is spelled with `t` or `g` at the end of a\nsyllable: the contrast is not audible there, so the spelling records where the sound came from\ninstead."," A final `t` in the spelling marks a Third People word."))
rest=rest[:rest.index("**The forms ruled in since.**")].rstrip()+"\n\n"
rest=rest.replace("Every one of these parses under 1.6: a legal beginning, a single vowel, a legal ending, and a\nlegal seam. The rules above are not a description of some of the language. They are a\ndescription of all of it.","Every one of these is heard as inherited under 1.6.")
p1=p1+s15+s16+rest+'---\n\n'
# ---------------- Part Two
p2=sec(OLD,'## Part Two','## Part Three')
p2=sub(p2,("There is no infixing, no reduplication and no vowel-change anywhere in Valkry, and no room for\nany:","There is no infixing, no reduplication and no vowel-change inside a word, and no room for any\n(a cry, a call or a bare verb may be said twice, which is a different thing: T4):"),
 ("| `-eth` | of, belonging to | the old genitive | Vaeleth, shurneth, Halvethun |","| `-eth` | of, belonging to | the old genitive | Vaeleth, shurneth, Halvethun |\n| `-rel` | a tool | the thing it is done with | skelshrel, a knife; grunthrel, a spade |\n| `-tark` | a place | the ground where it goes on | kelistark, a market; somtark, a bed |"),
 ("| `or-` | — | undone, reversed | ordren, the risen dead |","| `su-` | `su`, out of | takes an act back | suglonsh, unfasten; susommul, wake |\n| `or-` | — | undone, reversed | ordren, the risen dead |"),
 ("`du-` and `nu-` are productive","`du-`, `nu-` and `su-` are productive"),
 ("There is no ending for results and none is needed. Name the action and you have named the\noutcome.","There is no ending for results and none is needed. Name the action and you have named the\noutcome. This is open to every verb in the language (T9)."))
mk=SND[SND.index('### 3.5 Making'):SND.index('## 4. Blind test')]; mk=mk.replace('\n---\n','\n'); mk=mk[mk.index('1. Start'):].strip().replace('by the steps in 5.1','by the steps in 2.11')
p2=cut(p2,"### 2.9 Coining a word","### 2.10","### 2.9 Coining a word\n\nBuild before you coin: two words the language has, modifier first, head second. Coin a root only when the\nthing has no parts. Then:\n\n"+mk.replace("8. Build as well as coin. Common roots","8. Common roots")+"\n10. No more than four roots may share an ending. In a one-syllable root the ending is the vowel and\n    everything after it; in a longer one, everything from the last vowel but one. `-ar` has five old words\n    and is closed.\n11. Keep it at least two sounds away from every root there is, and run it through the checker.\n12. Say it aloud. If it can be sung, it is wrong.\n\nA hyphen freezes a word against all further wear. A high word may take `-eth` and `-y`; an absorbed word may\nnot.\n\n")
p2=sub(p2,("| H11 | `kh` hardens after a consonant | AFF 0 → 200, still live |\n",""),("See 1.5 — this is the change that makes `i` a reliable flag.","It ran out before the Third People came, and their `i` survives (1.5)."),
 ("why there is one inherited root with an `m` in\nit, `marth`, and no Valkry syllable ever ends in one.","why there is one inherited root with an `m` in\nit, `marth`, and no inherited syllable ends in one."),
 ("and why nothing ends in `s`.","and why no inherited word ends in `s`."))
p2=cut(p2,"**H11 — `kh` hardens.**","**H12")
wear=SND[SND.index('### 5.1 Older compounds'):SND.index('## 6. The crowding')].replace('\n---\n','\n')
wear=re.sub(r'(`[a-z]+`) (?:\\\*|\*|†)',r'\1',wear).replace("Existing compounds unless marked †, which are new. All are","These are")
wear=re.sub(r'The dictionary\'s `-har` entry says.*?\n\n','',wear,flags=re.S).replace("The teens and tens are only in the grammar (3.9), and they\nadd up perfectly, which no drilled numeral does. Proposed, for the handful said most:","The handful said most have worn:")
wear=wear.replace('| number | now | proposed | what happened |','| number | in full | said | what happened |').replace("Everything past a hundred belongs to the grammar agent.","Past a hundred, see T8.1.").replace("All are new.\n","")
wear=re.sub(r'^### 5\.(\d) ',lambda m:'### 2.%d '%(10+int(m.group(1))),wear,flags=re.M)
wear=sub(wear,("Already in the files and of the same kind: `Olethan`","Of the same kind among the names: `Olethan`"),("and the stems `korv-`, `drev-` and `-var`, which are the author's.","and the stems `korv-`, `drev-` and `-var`."),("Leave them unexplained. \n","Leave them unexplained.\n\n"))
p2=p2.replace('\n---\n','\n').rstrip()+'\n\n'+wear.strip()+'\n\n---\n\n'
# ---------------- Part Three
p3=sec(OLD,'## Part Three','## Part Four')
p3=sub(p3,("arguments, not to be used.\n","arguments, not to be used.\n\nThat is the order of one clause. How people join them into talk is Part Four.\n"),
 ("placement. `ka` still closes the clause before it: *Vesh ka, Sev?*","placement. `ka` still closes the clause before it: *Vesh ka, Sev?* A name called across a distance is\nsaid twice, and never lengthened."),
 ("| `do` | undergone | `me` | by means of |","| `do` | undergone | `me` | by means of |\n| `ga` | can | `khu` | alongside, with; and, between nouns |\n| `thu` | again; still | `vhe` | or, between nouns |"),
 ("| `te` | is (before a predicate) | `khu` | alongside, with |\n| | | `ge` | for, on behalf of |","| `te` | is (before a predicate) | `ge` | for, on behalf of |\n| `gu` | much, hard, often | `ma gu tu mu` | all, many, few, none |"),
 ("| `ko` | inferred | `tho` | when |","| `ko` | inferred | `tho` | when |\n| `tha` | it is so | `se` | and |\n| `ne` | isn't it? | `khe` | although; but |\n| `vhe` | or | `de` | in order to |"))
p3=cut(p3,"**And two that stand alone.**","### 3.4","**Alone.** `tha`, yes, and `ne`, no, may be a whole turn. So may a clause particle that leans back on what the\nlast speaker said: *Ka?* What? *Khe,* but (T3). Cries are `va`, pain; `vhu`, disgust; `hu hu`, laughter; `lu lu`,\nsoothing (T4). The pronouns are `ve'` I, `to` you, `sa` he, she or it, `le` the other one (T6.1), `du'` we; `du`\nin front of `sa`, `to` or `le` makes it several.\n\n")
p3=sub(p3,("> **order — would — tense — not — valence — VERB**","> **order — would — tense — not — causing or undergone — can — again or much — VERB**"),
 ("There is no word for *can* either. Ability and permission are not things this language discusses.","`ga` is *can*, and with it go *may*, *let* and *might* (T2.1)."))
p3=cut(p3,"This is the\nordinary way a quality sits on a noun — and it means","**Hang a clause on it**","This is the\nordinary way a quality sits on a noun for good.\n\n")
p3=sub(p3,("Three words where English spends one, and that is the point. A man who spends a whole clause\ndescribing something has decided it is worth a clause.","Three words where English spends one. People do it all the time and nobody notices."))
p3=cut(p3,"**There is no more and no most.**","### 3.7","**How much, and more than.** A state is measured by `tu`, `gu` and `gu gu`, and two things are compared with `su`\nand `gu` (T2.3, T2.4).\n\n")
p3=sub(p3,("| `khu` | alongside, in company with | `Du' khu nhar nu vesh.` \"We do not stand alongside the enemy.\" |","| `khu` | beside, with; and, between two nouns | `Du' khu nhar nu vesh.` \"We do not stand alongside the enemy.\" |"),
 ("`na helth`, the watch now standing.\n\n**Instrument","`na helth`, the watch now standing. The full rule is T8.3.\n\n**Instrument"),
 ("`khu` is a person beside\nyou. Most languages run the two together and this one will not.","`khu` is what is beside\nyou, a person or a thing. Most languages run the two together and this one will not."),
 ("    da sa drenkhar      \"his own dead\"\n","    da sa drenkhar      \"his own dead\"\n    da da ve' ommal hunnal    \"my mother's house\", with the inner owner first\n"))
p3=cut(p3,"### 3.8 This and that","### 3.9","""### 3.8 This and that

| | |
|---|---|
| `ha` | this; here, held, ours |
| `kho` | that; out there |

    ha thar             "this ground"
    kho vhen            "that world"
    ha du kar           "these soldiers"

Of a thing or a place `kho` is plain *that*. **Of a person or a world it is not neutral.** It puts them outside
the line, and said of someone inside the banner it is an insult with no insulting word in it.

*Here* is `la ha` and *there* is `la kho` (T8.2). A soldier giving a position still names the ground, `la ha
thar`, because that is the only kind of answer a wall accepts. *Now* is `na khem`, this moment, and the rest
of time is in T8.3.

""")
p3=cut(p3,"Past a hundred the language stops.","**Order.** A numeral","Eleven, twelve, thirteen and twenty have worn forms, `dekken`, `deddav`, `dettesh` and `davvekh`, and a hundred is\n`deddekh` (2.13). From there counting goes as far as anyone needs (T8.1). A number may stand alone when\nwhat it counts is known.\n\n")
p3=sub(p3,("**A request is not bare.** There is no word for please and none is wanted; a request is `mo`, and\nthe asking is in the particle.","**A request is not bare.** There is no word for please and none is wanted; a request is `mo`, and\nthe asking is in the particle. After an order with `ta`, `mo` at the end asks for it kindly: *Ta nold mo.* Do\nsit down. A bare verb said twice invites or warns: *Vad, vad!* (T4.3)."),
 ("**There is one interrogative: `ke`, which.**","The short ones that people actually say, *why?* and *where?* and *how much?*, are in T3.1. They are all built\nfrom this.\n\n**There is one interrogative: `ke`, which.**"),
 ("| where | `la ke tark`, `la ke thar` | at which ground |","| where | `la ke`, `la ke thar` | at which, at which ground |\n| how much | `ke gu` | which much |"))
p3=cut(p3,"Every answer therefore lands","A bare `nu` is not a word.","A full answer says the verb again, and lands. `Tha.` and `Ne.` are the short ones, and `Tha.` is also what a\nlistener says to show he is still there (T5). Where the question is about standing, the attested answer\noutranks them both: `Vesh ka?` takes `Vesh.`\n\n")
p3=cut(p3,"**There is no conjunction in Valkry","**A subordinate clause always comes first.**","""**In the creed, the oaths and the liturgy, clauses are set side by side** with nothing between them, and the
subject is said again in each:

    Du' gan, du' vesh, du' korth.
    "We swear, we watch, we burn."

That repetition is not clumsiness; it is what binds the three together. It is also how anyone can hear that
what is being said is not talk.

**In talk, they are joined.** `se` is *and*; `khe` grants one thing and sets another against it, which English does
with *but*; `vhe` is *or*; `de` gives an aim. All four close their clause, as `so`, `tho`, `go` and `lo` do. They
are the tools of argument too, and the wall, the market, the kitchen and the Dukhar are full of them. How
they build a long turn is T7.5.

""")
p3=sub(p3,("**A subordinate clause always comes first.** It has to. The sentence lands on its main verb, and\nnothing may follow that verb but a clause particle and a name.","**Inside one sentence a subordinate clause comes first.** It has to. The sentence lands on its main verb, and\nnothing may follow that verb but closing particles and a name. (A reason may follow as a sentence of its\nown: T7.5.)"),
 ("Valkry marks that, on every report, in a\nparticle at the end of the clause.","Valkry marks that in a\nparticle at the end of the clause."),
 ("**A report with no evidential is a report nobody is standing behind,** and a sevkar will ask for\none.","**A report with no evidential is a report nobody is standing behind,** and a sevkar will ask for\none. At home people use them when it matters how the speaker knows."),
 ("The evidentials sit after the verb and before `ka`.","The evidentials are the first of the closing particles (T7.4) and come before `ka`. One at the end covers a\nchain of `se`."),
 ("`Sa sa sekh` can only be reflexive. *He put the other one down* requires the other one to be\nnamed — `Sa kho kar sekh` — because a language spoken by people who screen strangers for years\ndoes not let you leave a third party unspecified.","`Sa sa sekh` can only be reflexive. *He put the other one down* is `Sa le sekh` (T6.1)."),
 ("| `Du' gan, du' vesh, du' korth.` | Three clauses, nothing between them. The model for all joining. |","| `Du' gan, du' vesh, du' korth.` | Three clauses, nothing between them. The model for the liturgy and the oath. |"))
# ---------------- Part Four: talk
a=TALK.index('### 1.1 The grid'); b=TALK.index('## 11. Put to use')
t=TALK[a:b]; t11='## 11. Put to use\n\n'+re.sub(r'^### 11\.(\d)',lambda m:'### 11.%d'%(int(m.group(1))-1),TALK[TALK.index('### 11.2'):TALK.index('## 12. The checker')],flags=re.M)
t='## 1. Particles, all in one place\n\n'+t[t.index('### 1.1 The grid'):]
t=t.rstrip()+'\n\n'+t11
t=t.replace('\n---\n','\n')
def refs(x):       # the draft's own numbers, in prose only
    x=re.sub(r'\bsections? (\d+(?:\.\d+)?)',lambda m:'T'+m.group(1),x)
    return re.sub(r'(?<![\dT.])\((\d+(?:\.\d+)?)((?:,| to| and) \d+(?:\.\d+)?)*\)',lambda m:'('+re.sub(r'\d+(?:\.\d+)?',lambda k:'T'+k.group(0),m.group(0)[1:-1])+')',x)
blocks=re.split(r'(```.*?```)',t,flags=re.S); t=''.join(x if x.startswith('```') else refs(x) for x in blocks)
t=re.sub(r'^## (\d+)\. ',r'### T\1. ',t,flags=re.M); t=re.sub(r'^### (\d+\.\d+) ',r'#### T\1 ',t,flags=re.M).replace('```vk duty','```').replace('```vk','```')
t=sub(t,("Ha hunnal su kho hunnal te gu [SIZE].\nthis house from that house COP much [SIZE]","Ha hunnal su kho hunnal te gu dund.\nthis house from that house COP much big"),("Yesterday, tomorrow, and the rule for the checker","Yesterday, tomorrow and the rest"),("Dekh stulth [CATTLE] ve hekh ho.\nten head [CATTLE]","Dekh stulth hoddorm ve hekh ho.\nten head cow"),("Vor terisk [WOOD] ge dekhnoth te gu gu.\nfour cord [WOOD]","Vor terisk mavnatrenth ge dekhnoth te gu gu.\nfour cord firewood"))
t=sub(t,("New forms are in bold and a dot is an empty place.","A dot is an empty place."),("Thirty-six were filled, eleven are new, and five are free:","Forty-seven are filled and five are free:"),
 ("goes inside, as GRAMMAR has it:","goes inside (3.12):"),("is the perfect GRAMMAR has always had.","is the perfect (3.4)."),("names the doing of it or what comes of it. GRAMMAR gives this","names the doing of it or what comes of it. 2.6 gives this"))
g=t.index('#### T1.1'); h=t.index('#### T1.2'); t=t[:g]+t[g:h].replace('**','')+t[h:]
p4='''## Part Four — People talking

The sections here are numbered T1, T2 and so on, and the other parts refer to them that way. Each example
gives the Valkry, then one gloss for each word, then the English.

'''+t.strip()+'\n\n---\n\n'
# ---------------- Part Five: register
p5=sec(OLD,'## Part Four','## Open questions')
p5=re.sub(r'(?<![\d.])4\.(\d+)',r'5.\1',p5).replace('## Part Four — Register','## Part Five — Register')
p5=sub(p5,("**The grammar does not vary.** The particles are the same in all five, the verb lands last in\nall five, and the stress falls where Part One puts it. Four things vary, and only four:","**The grammar does not vary.** The particles are the same in all five, the verb lands last in\nall five, and the stress falls where Part One puts it. Who reaches for which does (Part Six). Four\nthings mark a register:"),
 ("| **plain** | all the particles, nothing dropped, the common half preferred | everywhere else |","| **plain** | everything in Part Four, the common half preferred | everywhere else |"),
 ("| **cant** | fusion, subject-drop, bare-noun alarm, Standard gear-names | a wall, a squad, a deck |","| **cant** | fused words and Standard gear-names | a wall, a squad, a deck |"),
 ("What a trillion people speak. Every particle present and in order, subjects stated, nothing\ndropped. No genitive:","What a trillion people speak, and what Part Four describes: joined, interrupted, full of closing\nparticles. No genitive:"),
 ("The Marthar's register, and the one an outsider hears most and understands least. Four marks.","The Marthar's words, and the thing an outsider hears most and understands least. Soldiers were civilians\nonce and they talk like people (T10.2). Two things are theirs."))
p5=cut(p5,"**Subject-drop.** `Vesh.`","**Standard hardware.**")
p5=sub(p5,("**Standard hardware.** This is the signature","**In a formal exchange,** a challenge at a gate, an order and its answer, an oath, the subject goes and the\nline is bare. `Vesh.` carries no `ve'`. Anyone may cry a single noun (T4); a soldier reports with one: `Vol!` is the\ncall that the enemy is working on minds, and `Nhar!` is contact.\n\n**Standard hardware.** This is the signature"),
 ("Cant also keeps the shortest legal report","The formal exchange also keeps the shortest legal report"),
 ("Four pillars and a fleet share sixty-eight attested words and do not sound alike.","Four pillars and a fleet share one language and do not sound alike."),
 ("She\ndoes not praise — `Vesh.` is the whole of it — and does not repeat an instruction unless the second\nasking is better than the first.","She\ndoes not praise — `Vesh.` is the whole of it — and does not repeat an instruction unless the second\nasking is better than the first. Off duty she talks as much as anybody.") if "She\ndoes not praise" in p5 else ("does not praise — `Vesh.` is the whole of it —","does not praise — `Vesh.` is the whole of it —"),
 ("Every word in the language that\nbegins with one is a loanword: `rakh`, `ralk`, `relk`, `relth`, `rolk`, `rond`, `rulk`, `rulth`.\nA Velakhar hears it in the first syllable, every time, and `rulth` — anger — is the one that\nmatters.","Every word in the language that\nbegins with one came in with the Third People: `rivask` light, `rethak` to send, `rinat` to count, `rulth`.\nA Velakhar hears it in the first syllable, every time, and `rulth` — anger — is the one that\nmatters."),
 ("**Comparison.** No more and no most. Intensity is the clause said again, which among these people\nis already an event, and comparison is two clauses side by side with one of them negated: *we\nstand; they do not stand.* That is the whole of it.\n\n**Conjunction.** Still none, and the language does not want one. Clauses are set beside each other\nand the creed is the only model.\n\n","**A voice.** There is no innocent word for one. `vol` is the enemy's weapon, and said of a person it is an\naccusation. People say *I heard you speak* and never *I heard your voice*. Nor is there a word for singing.\n\n**Shoes, and lines.** `hesh`, to abandon, is the gravest thing one person can do to another. For a coat or a\nload left by the door the word is `lesik`.\n\n"),
 ("**Praise.** There are no adjectives (3.6) and nothing can be called good, brave or well done. The\nhighest thing","**Praise.** A thing may be called good; a person seldom is, to his face. The\nhighest thing"))
p5=p5.replace('\n---\n','\n').rstrip()+'\n\n---\n\n'
p5=sub(p5,("These also\ncarry the `i` that no content word may hold (1.5), so they fail two rules rather than one.","These also\ncarry the `i` that no inherited word may hold (1.5)."))
# ---------------- Part Six
u=USE[USE.index('\n## '):].strip() if '\n## ' in USE else USE
u=re.sub(r'(?m)^## (?:7\. Using the list|8\. Check).*?(?=^## |\Z)','',u,flags=re.S|re.M)
u=re.sub(r'^(#+) ',lambda m:'#'+m.group(1)+' ',u,flags=re.M).replace('```vk','```'); u=''.join(x if x.startswith('```') else refs(x) for x in re.split(r'(```.*?```)',u,flags=re.S)).replace('\n---\n','\n')
p6='## Part Six — Who says what to whom\n\n'+u+'\n\n---\n\n'
oq='''## Open questions

All of these are the author's.

- **The absorbed peoples.** Who the First, Second and Third People were, what they were called, and whether
  they are the peoples behind the name-groups in 5.11.
- **`korv-`, `drev-` and `-var`,** and with them `Korven`, `Drevath`, `Drennvar`; also `Sevhar`, `Tharven` and
  `Soren-en`, which have no derivation.
- **Whether `Lan-kar` is `lan` + `kar`,** nine and one.
- **How the sung `Vaelthuun` is realised.** Whether the tone rises, falls or holds.
- **`tor` and `korth`.** When a body is burned and when it is buried.
- **How one Lan-kary addresses another** inside an Order. It waits on the Order structure.
- **Which high words besides `vael`, `vesh`, `khar`, `dren` and `shurn` take `-eth`.** `sarneth`, of the name, is the
  one the liturgy will want first.
- **Priests away from a rite.** Nothing here says they talk differently from anyone else.
- **What soldiers call people who do not serve,** and whether any kind of animal has a name of its own.
- **The native script.** `kh`, `th`, `sh`, `vh` and `nh` are each one consonant and should each be one sign.
'''
out=modern(intro+p1)+modern(p2)+modern(p3)+p4+modern(p5)+p6+oq
out=re.sub(r'\n{3,}','\n\n',out)
io.open(os.path.join(V,'GRAMMAR.md'),'w',encoding='utf-8').write(out); print(out.count('\n'),'lines')
