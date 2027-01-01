from PIL import Image; import colorsys
im=Image.open('/home/user/storybible/concept-images/dead-stop-wielder-3.png').convert('RGB')
def m(n,b):
    p=list(im.crop(b).getdata()); r=[sum(c[i] for c in p)/len(p) for i in range(3)]
    h,l,s=colorsys.rgb_to_hls(*[v/255 for v in r]); print(n,[round(v) for v in r],"hue",round(h*360),"R/G",round(r[0]/r[1],2),"light",round(l*100))
m('palm',(575,645,600,665)); m('thumb base',(600,620,620,635)); m('wrist in sleeve',(556,615,566,640)); m('fingers',(655,665,670,680))
m('ear',(378,85,392,95)); m('cheek',(425,112,440,128)); m('forehead',(450,58,475,66)); m('neck',(385,135,393,165)); m('chin',(435,178,455,190))
H=164
for n,a,b in(("height",33,1397),("chest front-to-coat back y400",241,526),("front at y500 to coat",236,509),("calf near y1085",287,434),("lower thigh y975",341,438),("knee y1010",330,420),("ankle y1230",320,409),("boot",289,554),("hand curled",568,692),("ear",72,127),("neck depth y165",355,437),("knee to sole",1005,1397),("crown to chest front",33,400),("crown to sash top",33,575),("arm to mitten tip",285,858)):
    d=b-a; print(f"{n:32s}{d:5d}px {d/H:5.2f} heads  {100*d/1364:5.1f}% of height  {d/H*23:5.1f} cm if head 23")
import math
for h,w in((166,73),(190,86)):
    hb=.195*h; hf=.72*h
    print(h,"weighs like",round(w*1.5),"brain column home",round(.77*hb*1.5),"earth",round(.77*hb),"heart mean needed",round(70+.77*hb*1.5),"foot vein home",round(.77*hf*1.5),"earth",round(.77*hf),"skin/kg",round(.007184*w**.425*h**.725/w,4))
# ellipse ribcage cross-section: ordinary vs his
for n,d,w in(("ordinary 190cm man",25,33),("his",38,33)): print(n,"area",round(math.pi*d*w/4),"round",round(math.pi*(3*(d/2+w/2)-math.sqrt((3*d/2+w/2)*(d/2+3*w/2)))))
