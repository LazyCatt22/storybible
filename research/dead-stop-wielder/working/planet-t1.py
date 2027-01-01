import numpy as np
from ebm import run
d=np.radians
E=run(1361/1.0*1.0,d(23.44),.0167,d(283),.58,203.3,2.09,.295,.60,365.25,10)
def show(r):
    i=[np.argmin(abs(r['lat']-l)) for l in(0,15,25,35,45,60,75,88)]
    print("mean %.1f"%r['mean'],"ann",[round(r['Tann'][j],0) for j in i],"land max",[round(r['land'][:,j].max()) for j in i],"min",[round(r['land'][:,j].min()) for j in i],r['yrs'])
print("EARTH");show(E)
for S in(.72,.76,.8,.84,.88,.92):
  for T0 in(15,-60):
    a=np.sqrt(.32/S);P=365.25*np.sqrt(a**3/.8)
    r=run(1361*S,d(24),.05,d(270),.17,213.3,2.09,.28,.50,P,T0)
    print(S,T0,round(a,3),round(P));show(r)
