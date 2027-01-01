# daily swing: ground heat conduction + lowest air layer, tuned against two real Earth cases
import numpy as np
def run(Smax,day,Ps,g,em,TI,Tm,alb=.22,wind=3.,evap=.25,days=40):
    sig=5.67e-8;rho=Ps/(287*Tm);cp=1005;c=1.6e6;kk=(TI**2)/c
    dz=.02;n=50;T=np.full(n,Tm);Ta=Tm;dt=120.;N=int(day*3600/dt);trans=.80*(1 if Ps>9e4 else 1.05)
    eq=0
    for dd in range(days):
        rt=[];rg=[]
        for i in range(N):
            ph=2*np.pi*(i/N);cz=max(0,-np.cos(ph));Sg=Smax*trans**(1/max(cz,.08))*cz if cz>0 else 0
            Hc=rho*cp*(.004 if T[0]>Ta else .0012)*wind*(T[0]-Ta)
            hl=1200. if T[0]>Ta else 150.
            net=(1-alb)*Sg*(1-evap)+em*sig*Ta**4-.96*sig*T[0]**4-Hc+eq
            f=kk*(T[:-1]-T[1:])/dz
            T[0]+=dt*(net-f[0])/(c*dz/2);T[1:-1]+=dt*(f[:-1]-f[1:])/(c*dz);T[-1]+=dt*f[-1]/(c*dz)
            Ta+=dt*(Hc/(rho*cp*hl)) ;rt.append(Ta+.4*(T[0]-Ta));rg.append(T[0])
        # large-scale balance keeps the daily mean air temperature at Tm
        eq+=2.0*(Tm-np.mean(rt))
    return np.ptp(rt),np.ptp(rg),np.mean(rt)-273.15,min(rt)-273.15,max(rt)-273.15,min(rg)-273.15
for n,a in dict(EarthPlain=(1361,24,101325,9.8,.80,1300,288.),EarthDesert=(1361,24,96000,9.8,.74,900,293.),Altiplano4000m=(1361,24,62500,9.8,.66,1000,281.)).items():print(n,np.round(run(*a),1))
for n,a in dict(coastal=(1157,25,55000,14.71,.66,1500,279.),dry_ground=(1157,25,55000,14.71,.62,1000,279.),dusty_snowfree=(1157,25,55000,14.71,.60,700,279.),snow=(1157*.45/.78,25,55000,14.71,.60,350,263.)).items():print(n,np.round(run(*a),1))
print("same ground, Earth air",np.round(run(1157,25,101325,9.8,.74,1000,279.),1))
