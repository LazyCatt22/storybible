from base import D
# roots: old -> (new, layer, gloss)
R='''dalth dur High there is
dralk krosh High to break a thing
gelk krev High to know
halth thush High to forget
kald skurth High a weapon
kalth drud High armour, plate
kanth dral High to rise, to stand up
khald skov High a blade
mald moln High a spouse
molk thol High the void
nolth thern High a year
sord hov High the sky
sorkh soln High a rite (Sacred)
tolk lurth High an elder
venth mev High before
vonth sul High after
vhakh nal High to live
vhend mun High a birth, to be born
darn trelsh First a tool
gakh kransh First a tooth
garth thrund First strength
geld grunth First to dig
gond hanth First a thing, a matter
gurkh dreld First fear, to fear
gurth skalth First a wall
dorth trand First a day
helth stend First a watch, a shift
kend krend First a door, a gate
kheld lunth First to hide
kurd klurd First stone
larkh storsh First a river
lavh tolsh First the ear
lurd larsh First the skin
merk thersh First the right side
nard tronth First pain
nek sterk First to refuse
nurd kland First metal, iron
nurkh thunsh First to fall
rakh klorsh First a wound
ralk klonth First to lift
rulk hulsh First smoke
sarth skarsh First a scar
skath skelsh First to cut, to inscribe
thand glersh First cold
thokh glonsh First to shut
thurd drunsh First a hull
torkh stalsh First to throw
tulk trulk First to pull
vand drond First a deck
velth krelk First to open
vend grald First the face
vhelk dorsh First the body
vond skenth First to find
vorkh glenth First to push
daln lonnul Second an orphan
nelk nelsh First the eye
vulth gulsh First the throat
vhorn skern High a ship
gelth kadrunth First a shield
kolth stulth First the head
dolth haggulm Second weariness
galk gavvom Second a son
gorn thaddun Second father
helk hunnal Second a house
hend hovvam Second to wait
keln hullom Second ordinary quiet
kelth tunnorm Second a season
kern dannom Second the heart
larth vallon Second water
lorn mavvul Second fire in a stove
melk sannul Second a daughter
mern ommal Second mother
molth mollum Second grief, to weep
mulk nallom Second to hear
murth gummal Second the mouth
nulth naggul Second hunger
soth lannum Second to heal, to tend
sulk mollan Second to drink, a drink
surk sommul Second sleep, to sleep
telk tullam Second a child
thelk lavvam Second cloth
thevh sovvon Second a sibling
thulk dovval Second to eat, a meal
vokh lonnom Second to want
vorn nuvvom Second mist
drolk tirik Third to run
gald hakilik Third laughter, to laugh
kaln tilisat Third a star
kelk tivast Third the banner
lond savik Third to follow
mesh sarisk Third salt
nakh neris Third a name, what one is called
nerk kalisk Third to read, a reading
nolk kelist Third to trade
relk terisk Third a cord
relth rivask Third light
rolk rethak Third to send
rond rinat Third to count
sath velit Third to see
sorth kerimat Third red
sulth hesisk Third wind
tekh telik Third to speak, to say
vurd vikask Third to flee'''
RESH={l.split()[0]:(l.split()[1],l.split()[2],' '.join(l.split()[3:])) for l in R.split('\n')}
C='''dalnkhar lonhar
dekhkar dekkar
drenmald dremmol
drentolk drenlurth
drok-helth drostend
gelkgath krevgath
gelkthend krevend
gurthkhar skalhar
kelkvhen tivastvhen
kernsevh dansevh
lekhskath lekelsh
nothvad novhad
nugelk nukrev
nukelk nutivast
nukend nukrend
nusath nuvelit
saldkar salkar
sathkar velitkar
sothkar lannumkar
vadkar vakkar
vhornkhar skernkhar'''
CRESH=dict(l.split() for l in C.split('\n'))
coined=[f for f,d in D.items() if not d['att'] and 'part' not in d['pos']]
comp=[f for f in coined if '` + `' in D[f]['rest']]
roots=[f for f in coined if f not in comp]
KEEP=[f for f in roots if f not in RESH]
NEW_SAMPLES='''First magrund a mountain
First dakrulk a hammer
First kodrelth an anvil
First gothrunsh thunder
First naskorsh hide, leather
First loskalth a dam
First motrelsh an engine
Second halunnom a blanket
Second namommal a grandmother
Second lamullan a cradle
Second hollurm bread
Second luggorm a stew
Second summorm warm
Second kullum a kitchen
Second tovvan a companion
Third sikat a coin
Third keravis a price
Third tarikit dice
Third tirivis a small bird
Third rinisk a needle
Third visanat good manners
Third resinak a rumour
Third havisat a guest
Third selikast a contract
Third salidak a bargain
Third rilithat an insult that wants an answer'''
NS=[(l.split()[0],l.split()[1],' '.join(l.split()[2:])) for l in NEW_SAMPLES.split('\n')]
EARLY=[('kuln','a hearth')]
WORN='lonhar dekkar dremmol drostend krevend skalhar dansevh lekelsh novhad salkar vakkar ganhar skalkar thalarsh kretark'.split()
