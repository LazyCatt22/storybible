import math
G=[1.0,1.5,1.65,1.8]
# --- air: altitude-equivalent -> pressure, inspired O2 (standard atmosphere)
def P(h): return 760*(1-2.25577e-5*h)**5.25588
print("AIR"); 
for h in (0,4000,4500,5000):
    p=P(h); print(h,"m P",round(p),"mmHg, inspired PO2",round(.2095*(p-47)),"ratio to sea level",round((p-47)/713,2))
print("column of gas overhead vs Earth = P/g:")
for h in (4000,4500,5000): print(h,[round(P(h)/760/g,2) for g in G])
# --- blood pressure
print("\nBLOOD PRESSURE: heart-to-brain 30 cm (man ~164cm) & 33 cm (178 cm); want brain-level mean 70 mmHg")
for g in G:
    print(g,"extra column",round(.77*30*g),"heart mean needed",round(70+.77*30*g),"tall:",round(70+.77*33*g),"foot vein standing (115 cm below heart)",round(.77*115*g))
# --- pure scaling height
print("\nIf strength/weight kept only by shrinking: 175cm ->",[round(175/g) for g in G])
# --- gait
L=.92*.9
print("\nGAIT (Froude) leg .83 m vs Earth man .92 m")
for g in G:
    l=.92 if g==1 else .83
    print(g,"same-Froude speed x",round(math.sqrt(g*l/.92),2),"leg-swing rate x",round(math.sqrt(g*.92/l),2),"time to fall 1 m",round(math.sqrt(2/(9.81*g)),2),"impact energy x",g)
# --- walk cost vs ceiling
# VO2max home per kg: sea-level value for fit man of 49 = 46; fraction kept for adapted native
keep={4000:.82,4500:.76,5000:.69}; keepL={4000:.75,4500:.68,5000:.60}
print("\nWALK 4 km/h level: share of max aerobic power")
def walk(v,g): # ACSM: rest 3.5 + 0.1*speed(m/min); net x g
    return 3.5+0.1*v*1000/60*g*(1.0)  # conservative linear
def net(v): # Ludlow-Weyand-ish: real net cost at 4km/h ~ 8 ml/kg/min
    return 8.0
for g in G:
    c=3.5*(1+.15*(g-1))+net(4)*g
    print(g,"cost",round(c,1),{h:(round(100*c/(46*keep[h])),round(100*c/(46*keepL[h]))) for h in keep},"(native %, unadapted %)")
print("\nBODY SIZE, same model at 1.65g 4500m: aerobic max ~ lean^0.75, cost ~ mass")
for name,m,lean in (("light 60",60,54),("compact 74",74,64),("broad 95",95,80),("strongman 153",153,118)):
    vmax=46*74*(lean/64)**.75*.76/1000
    c=(3.5*(1.1)+8*1.65)*m/1000
    print(name,"kg VO2max L",round(vmax,2),"ml/kg",round(vmax*1000/m,1),"walk needs",round(c,2),"L =",round(100*c/vmax),"%")
# --- haematocrit
print("\nBLOOD thickness: O2 delivery at fixed driving pressure ~ Hct/viscosity; visc=exp(k*Hct) relative")
for H in (40,45,50,55,60,65):
    v=math.exp(.0245*(H-45)); print(H,"visc x",round(v,2),"delivery x",round(H/45/v,2),"flow x",round(1/v,2), "pressure for same flow",round(95*v))
# --- breathing
print("\nBREATHING")
def VE(vo2,h): # ventilation L/min BTPS, equivalent 25 at sea level scaled by gas density (partial compensation)
    return vo2*26*(713/(P(h)-47))**0.85
for h in (4000,4500,5000):
    print(h,"rest .28->",round(VE(.30,h),1),"walk 1.26 L/min ->",round(VE(1.26,h)),"work 1.8 ->",round(VE(1.8,h)))
for f,vt in ((25,.5),(14,.9)): print("rate",f,"tidal",vt,"total",f*vt,"useful",round(f*(vt-.15),1))
for ve in (13,50,70):
    w=ve*60/1000*(30.3-1)  # g/h: exhaled ~29C saturated 
    print("VE",ve,"water g/h",round(w))
day=(13*60*16+55*60*8)/1000*29.3; print("day water litres",round(day/1000,2))
# --- mass build-up
print("\nMASS")
for g,ht in ((1.5,166),(1.65,164),(1.8,161)):
    h=ht/100
    base=18.9*h*h          # lean of ordinary man FFMI 18.9
    extra=(g-1)*70*.25     # a quarter of the added load returns as lean (obesity analogue)
    drift=.05*base; hyp=-.05*(base+extra)
    lean=base+extra+drift+hyp; tot=lean/.87
    print(g,ht,"base",round(base,1),"load+",round(extra,1),"drift+",round(drift,1),"hypoxia",round(hyp,1),"lean",round(lean,1),"total@13%fat",round(tot),"BMI",round(tot/h/h,1),"FFMI",round(lean/h/h,1),"feels like kg on Earth",round(tot*g))
# --- food
print("\nFOOD")
bmr=(500+22*64)*1.10
for g in G[1:]:
    rest=8*1.0; light=8*(1+.55*g); work=8*(1+1.45*g); idle=8*(1+.55*g)
    d=(rest+light+work)/24; i=(rest+light+idle)/24
    print(g,"BMR",round(bmr),"work day",round(bmr*d),"x",round(d,2),"idle day",round(bmr*i),"ceiling 2.5x",round(bmr*2.5))
# --- lifting: same muscle force, load + 0.6 body
print("\nLIFT off floor, same force; Earth total 180 kg")
F=180+.6*74
for g in G: print(g,"bar/stone kg",round(F/g-.6*74))
# --- UV
print("\nUV on a face")
for h in (4000,4500,5000):
    a=1.107**(h/1000)
    def face(alb): return .5*.5+.5*.35+.5*alb   # half sky diffuse .5 + direct on vertical .35*.5 + ground
    print(h,"height x",round(a,2),"snow vs soil x",round(face(.85)/face(.04),2),"total",round(a*face(.85)/face(.04),1))
print("\nJUMP: legs pushing 2.5x home weight, .35 m push, 15% loss to speed")
for g in G[1:]:
    Fm=(1+.18/.35)*g; print(g,"home 18 cm; off-world",round((Fm-1)*.35*.85*100),"cm")
