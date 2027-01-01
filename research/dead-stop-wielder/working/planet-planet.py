import numpy as np, math
from ebm import run
G=6.6743e-11;ME=5.9722e24;RE=6.371e6;MS=1.98892e30;AU=1.495979e11;k=1.380649e-23;amu=1.66054e-27;R0=8.314462;g0=9.80665
def P(*a):print(*a)
mm=133.322
P("=== 1 BULK");M=2.27;cmf=.40
Rr=(1.07-.21*cmf)*M**(1/3.7);R=1.23*RE
P("Zeng R",Rr,"adopt 1.23"); gs=G*M*ME/R**2;P("g",gs,gs/g0,"density",M*ME/(4/3*math.pi*R**3),"Earth",ME/(4/3*math.pi*RE**3))
vesc=math.sqrt(2*G*M*ME/R);P("vesc km/s",vesc/1e3,"R km",R/1e3,"circumf",2*math.pi*R/1e3,"area/E",(R/RE)**2,"geoheat ratio M/R2",M/1.23**2)
P("range of radius +-2% -> g",M/(1.23*1.02)**2,M/(1.23*.98)**2)
P("=== 2 STAR/ORBIT");Ms=.80;L=.32;T=4970;Rs=math.sqrt(L)*(5772/T)**2;S=.85;a=math.sqrt(L/S);e=.05
yr=2*math.pi*math.sqrt((a*AU)**3/(G*Ms*MS));day=25*3600;yd=yr/86400
P("Rs",Rs,"a",a,"yr days",yd,"local days",yr/day,"S W/m2",S*1361)
n=2*math.pi/yr;vm=2*math.pi*a*AU/yr
vp=vm*math.sqrt((1+e)/(1-e));va=vm*math.sqrt((1-e)/(1+e));P("vorb mean/peri/aph km/s",vm/1e3,vp/1e3,va/1e3,"Earth 29.78 ratio",vm/29784.7)
P("flux peri/aph",S/(1-e)**2,S/(1+e)**2,"ratio",((1+e)/(1-e))**2,"dist",a*(1-e),a*(1+e))
P("sun angular deg",2*math.degrees(math.asin(Rs*6.957e8/(a*AU))),"earth .533")
sid=1/(1/day+1/yr);w=2*math.pi/sid;ve=w*R;P("sidereal h",sid/3600,"spin eq m/s",ve,"at 10,15,18",[ve*math.cos(math.radians(x)) for x in(10,15,18)],"Earth 465.1 ratio",ve/465.1,"g loss eq",ve**2/R,"g_eq",(gs-ve**2/R)/g0)
P("max radial angle deg (e)",math.degrees(math.atan(e/math.sqrt(1-e*e))))
P("noon / midnight speed at equator km/s",(vm-ve)/1e3,(vm+ve)/1e3)
P("KE MJ/kg",.5*vm**2/1e6,"TNT x",.5*vm**2/4.184e6,"earth",.5*29784.7**2/4.184e6)
P("drop below horizon after 1 s, m",vm**2/(2*R))
P("=== 3 AIR");Ps=55000.
x=dict(O2=.24,CO2=.0018);x['Ar']=.028;x['N2']=1-sum(x.values());mu=dict(O2=31.998,N2=28.014,Ar=39.948,CO2=44.01)
Mu=sum(x[i]*mu[i] for i in x);P(x,"Mu",Mu,"partials kPa",{i:x[i]*Ps/1e3 for i in x},"Ps atm",Ps/101325,"mmHg",Ps/mm)
col=Ps/gs;cE=101325/g0;P("column kg/m2",col,"ratio",col/cE);area=4*math.pi*R**2;AE=4*math.pi*RE**2;matm=col*area;P("atm mass",matm,"ratio Earth",matm/(cE*AE))
mN=x['N2']*28.014/Mu*matm;mNE=.7808*28.014/28.965*cE*AE;P("N2 mass",mN,"Earth",mNE,"ratio",mN/mNE,"per kg planet ratio",mN/mNE/M)
P("naive scaled P atm = g^2:",(M/1.23**2)**2)
Westh=lambda h:math.exp(6.63268-.1112*h-.00149*h*h)
pio=lambda PB,f=.2095:f*(PB-47)
def eqalt(pi):
    lo,hi=0,10
    for _ in range(60):
        m=(lo+hi)/2
        if pio(Westh(m))>pi:lo=m
        else:hi=m
    return lo
for n_,h in(("sea",0),("La Paz",3.64),("El Alto",4.15),("5000",5.0),("La Rinconada5100",5.1),("5300",5.3),("Aucanq 5950",5.95),("Everest",8.848)):P(" Earth",n_,"PB",round(Westh(h)),"PIO2",round(pio(Westh(h)),1))
pi0=pio(Ps/mm,x['O2']);P("planet PIO2 mmHg",pi0,"equiv alt km",eqalt(pi0),"dry PO2 kPa",x['O2']*Ps/1e3,"Earth sea",21.23)
# lapse
def es(T):return 611.2*math.exp(17.67*(T-273.15)/(T-29.65))
Rd=R0/Mu*1e3;cp=1005;Lv=2.5e6
def moist(T,p,g):
    r=.622*es(T)/(p-es(T));return g*(1+Lv*r/(Rd*T))/(cp+Lv*Lv*r*.622/(Rd*T*T))
P("dry lapse",gs/cp*1e3,"moist at 5C",moist(278,Ps,gs)*1e3,"Earth moist 15C",moist(288,101325,g0)*1e3)
lap=.0105;T0=278.;H=Rd*T0/gs;P("adopt lapse K/km",lap*1e3,"scale height km",H/1e3,"Earth 288K",287.05*288.15/g0/1e3)
Pz=lambda z:Ps*(1-lap*z/T0)**(gs/(Rd*lap))
for z in(0,250,500,600,700,1000,1500,2000,3000,4000,5900):
    p=Pz(z);pi=pio(p/mm,x['O2']);P(" z",z,"P kPa",round(p/1e3,1),"PIO2",round(pi,1),"feels like Earth km",round(eqalt(pi),2),"T drop",round(lap*z,1))
def zfor(pi):
    lo,hi=-5000,12000
    for _ in range(60):
        m=(lo+hi)/2
        if pio(Pz(m)/mm,x['O2'])>pi:lo=m
        else:hi=m
    return lo
for h in(5.1,5.3,5.95,8.0,8.848):P(" Earth alt",h,"reached at z",round(zfor(pio(Westh(h)))))
zr=zfor(pio(Westh(5.1)));P("feels-like climb rate: Earth m per real m",(5100-1000*eqalt(pi0))/zr)
P("climb needed from 2.25 atm to .543 atm (isothermal 278K) km",H*math.log(2.2513/.5428)/1e3)
P("max relief 8.85/1.5",8.85/(gs/g0))
rho=Ps/(Rd*T0);rE=101325/(287.05*288.15);P("rho",rho,"ratio",rho/rE)
Tc=100.;
def boil(p):
    lo,hi=0,120
    for _ in range(50):
        m=(lo+hi)/2
        if 133.322*10**(8.07131-1730.63/(233.426+m))<p:lo=m
        else:hi=m
    return lo
P("boil C sea",boil(Ps),"at top of settlement",boil(Pz(zr)))
P("CO2 frost point K at",x['CO2']*Ps,"Pa", 3167.8/(23.102-math.log(x['CO2']*Ps/100*1.0)) )
P("=== 4 ESCAPE")
r=R+5e5
for sp,m in(("H",1.008),("N",14.007),("O",15.999)):
  for Tx in(1000,2000):
    lam=G*M*ME*m*amu/(k*Tx*r);U=math.sqrt(2*k*Tx/(m*amu));nexo=1e14 if sp!="H" else 1e11
    F=nexo*U/(2*math.sqrt(math.pi))*(1+lam)*math.exp(-lam);P(sp,Tx,"lambda",round(lam,1),"loss kg/s",F*4*math.pi*r*r*m*amu)
for q in(1.4,4.2):P("ion-type loss",q,"kg/s over 5 Gyr frac of air",q*5e9*3.156e7/matm)
P("=== 5 FEEL");g=gs
for h in(1.2,10,100):P("fall",h,"t",math.sqrt(2*h/g),math.sqrt(2*h/g0),"v",math.sqrt(2*g*h),math.sqrt(2*g0*h))
P("first second m",g/2,g0/2)
vt=lambda g,rh,m=75,CA=.7:math.sqrt(2*m*g/(rh*CA));P("terminal person",vt(g,rho),vt(g0,rE),vt(g,rho)/vt(g0,rE))
P("LD50 12.1 ->",12.1*g0/g,"15.2->",15.2*g0/g,"head 1.6m speed",math.sqrt(2*g*1.6),math.sqrt(2*g0*1.6))
def throw(v,m,d,Cd,g,rh,h=1.8):
    best=(0,0)
    for A in range(20,56):
        x_,y=0,h;vx,vy=v*math.cos(math.radians(A)),v*math.sin(math.radians(A));dt=.002;c=.5*rh*Cd*math.pi*d*d/4/m
        while y>0:
            s=math.hypot(vx,vy);vx-=c*s*vx*dt;vy-=(g+c*s*vy)*dt;x_+=vx*dt;y+=vy*dt
        best=max(best,(x_,A))
    return best
P("ball 145g 30m/s",throw(30,.145,.074,.4,g,rho),throw(30,.145,.074,.4,g0,rE));P("stone 1kg 18m/s",throw(18,1,.09,.5,g,rho),throw(18,1,.09,.5,g0,rE))
P("arrow-ish skip; jump 45cm/40cm push ->",(.85/(g/g0)-.4))
P("pendulum/walk speed factor",math.sqrt(g/g0))
P("wind push ratio",rho/rE,"wind for same push as 20 m/s",20*math.sqrt(rE/rho),"snow-lift friction speed ratio",math.sqrt(g/g0*rE/rho),"flake fall ratio same","katabatic",math.sqrt(g/g0),"conv heat loss ratio",(rho/rE)**.55)
P("slab snow depth ratio",g0/g,"ice basal melt depth m (-40C)",2.3*39/(.087*1.5),"earth",2.3*39/.087)
P("sound c at 0C",math.sqrt(1.4*Rd*273.15),"pressure ratio dB",20*math.log10(rho/rE))
def iso(f,T,p,rh):
    pr=p/101325;T0=293.15;psat=10**(-6.8346*(273.16/T)**1.261+4.6151);h=rh*psat/pr
    frO=pr*(24+4.04e4*h*(.02+h)/(.391+h));frN=pr*(T/T0)**-.5*(9+280*h*math.exp(-4.170*((T/T0)**(-1/3)-1)))
    return 8.686*f*f*(1.84e-11/pr*(T/T0)**.5+(T/T0)**-2.5*(.01275*math.exp(-2239.1/T)/(frO+f*f/frO)+.1068*math.exp(-3352/T)/(frN+f*f/frN)))*1000
for f in(250,500,1000,2000,4000,8000):P(" absorb dB/km",f,"planet -5C",round(iso(f,268,Ps,60),1),"Earth -5C",round(iso(f,268,101325,60),1),"Earth 15C",round(iso(f,288,101325,60),1))
tau=lambda lam:.008735*lam**-4.08
c=col/cE
for lam in(.40,.45,.55,.70):P(" Rayleigh",lam,tau(lam),tau(lam)*c)
# equivalent Earth height for column
P("sky: same air overhead as Earth at P atm",c,"height km ~ISA",44.3308*(1-(c)**.190263))
pl=lambda l,T:1/(l**5)/(math.exp(.0143878/(l*T))-1)
def frac(l1,l2,T):
    l=np.linspace(l1,l2,400)*1e-9;y=1/l**5/(np.exp(.0143878/(l*T))-1);return ((y[1:]+y[:-1])/2*np.diff(l)).sum()
dil=(Rs*6.957e8/(a*AU))**2/((6.957e8/AU)**2)
P("UVB 290-320 BB ratio",dil*frac(290,320,T)/frac(290,320,5772),"UVA",dil*frac(320,400,T)/frac(320,400,5772),"visible 400-700 energy",dil*frac(400,700,T)/frac(400,700,5772),"dilution check S",dil*(T/5772)**4)
P("tree height limit",122*g0/g,130*g0/g)
P("heart-brain 30cm extra mmHg",1060*.30*(g-g0)/mm,"total",1060*.3*g/mm)
P("=== 6 meteor: column rock metres planet/Earth",col/2700,cE/2700)
P("=== 7 GROUND CLIMATE");D=.58*(col/cE)/(1.23**2)*((7.2921e-5/w)**2);P("D scaled",D,"use .15")
d=np.radians
r=run(1361*S,d(25),e,d(270),.15,213.3,2.09,.28,.46,yd,15)
P("mean",r['mean'])
for l in(0,10,-10,15,-15,20,-20,30,-30,45,-45,60,-60,85,-85):
    j=np.argmin(abs(r['lat']-l));P(f" lat {r['lat'][j]:.0f} land ann {r['land'][:,j].mean():.0f} min {r['land'][:,j].min():.0f} max {r['land'][:,j].max():.0f} sea ann {r['sea'][:,j].mean():.0f}")
m=np.abs(r['lat'])[r['Tann']>0];P("warm band to",m.max(),"fraction area",(r['Tann']>0).mean(),"x Earth area",(r['Tann']>0).mean()*1.23**2)
# season lengths
