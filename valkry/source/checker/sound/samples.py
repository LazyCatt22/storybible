from data import *
SAMPLES={'First':'klurd skalth kland trelsh tark trand thalk kransh gulsh larsh klorsh dreld thurk glersh hulsh storsh grunth thunsh magrund dakrulk kodrelth gothrunsh naskorsh loskalth motrelsh'.split(),
'Second':'ommal thaddun gavvom sannul tullam lonnul hunnal mavvul vallon dovval mollan naggul sommul lavvam mollum dannom hullom nuvvom halunnom namommal lamullan hollurm luggorm haggulm tovvan'.split(),
'Third':'kelist rinat tivast selikast salidak sikat keravis kalisk telik neris velit tirik vikask tilisat rivask hakilik kerimat sarisk hesisk terisk rilithat tarikit tirivis havisat visanat'.split()}
NUMS='dekken deddav dettesh davvekh deddekh'.split()
FOSS='vos khem nimmol tovveth theshkar olknoth veshkrend vesh-en-vesh hov-hov norrvor'.split()
BLIND=[(w,l) for w,l in [x.split(':') for x in 'selk:First vallon:Second drok:High ravilit:Third norr:High rulth:Third gokrund:First ommal:Second Drennar:High sikat:Third drond:First skov:High davvurm:Second klorsh:First rethak:Third hullom:Second korthnoth:High natisk:Third magrund:First ludoggan:Second sevh:High halunnom:Second rilithat:Third drostend:First'.split()]]
gl={w:g for w,l,g in [(a[0],a[1],a[2]) for a in RESH.values()]}
gl.update({w:g for l,w,g in NS})
