import numpy as np
from ebm import run
d=np.radians
def line(r):
    L=r['lat'];T=r['Tann'];n=L>0
    return abs(L[np.where(T>0)[0]]).max() if (T>0).any() else 0
def go(S,D=.17,A=213.3,ai=.50,T0=15,tilt=25,af=.28,e=.05,verbose=True):
    a=np.sqrt(.32/S);P=365.25*np.sqrt(a**3/.8)
    r=run(1361*S,d(tilt),e,d(270),D,A,2.09,af,ai,P,T0)
    i=[np.argmin(abs(r['lat']-l)) for l in(0,10,-10,20,-20,30,-30)]
    print(f"S{S} D{D} A{A} ai{ai} mean {r['mean']:.1f} warmline {line(r):.0f}",*[f"{r['Tann'][j]:.0f}[{r['land'][:,j].min():.0f},{r['land'][:,j].max():.0f}]" for j in i],flush=True)
    return r
for S in(.84,.85,.86,.87,.88,.89,.90):go(S)
print("sens at .88");
go(.88,D=.12);go(.88,D=.25);go(.88,A=208.3);go(.88,A=218.3);go(.88,ai=.45);go(.88,ai=.55);go(.88,af=.26);go(.88,af=.30)
