# hydrostatic two-layer planet, PREM-extrapolated BM2 EOS (Zeng+2016 parameters, from memory), checked on Earth
import numpy as np
G=6.674e-11;ME=5.972e24;RE=6.371e6
def rho(P,r0,K0):
    f=lambda x:1.5*K0*(x**(7/3)-x**(5/3))-P
    lo,hi=.99,5.
    for _ in range(60):
        m=(lo+hi)/2
        if f(m)<0: lo=m
        else: hi=m
    return r0*lo
core=(7050.,201e9);man=(3980.,206e9)
def table(p):
    Ps=np.linspace(0,3e12,6000);return Ps,np.array([rho(a,*p) for a in Ps])
Tc,Tm=table(core),table(man)
def radius(M,cmf,N=4000):
    # integrate inward from the surface in mass, shoot on R
    def resid(R,full=False):
        r=R;m=M;P=1e5;dm=M/N
        for i in range(N):
            T=Tm if m>cmf*M else Tc
            d=np.interp(P,*T)
            r3=r**3-3*dm/(4*np.pi*d)
            if r3<=0: return -(m/M)
            P+=G*m*dm/(4*np.pi*r**4); m-=dm; r=r3**(1/3)
            if m<=dm*1.5:break
        return r/R
    lo,hi=.5*RE,2.5*RE
    for _ in range(45):
        mid=(lo+hi)/2
        if resid(mid)<0.02: lo=mid
        else: hi=mid
    return mid
if __name__=="__main__":
    R=radius(ME,.325);print("Earth check R/RE",R/RE)
    for cmf in(.33,.40):
        for M in(2.1,2.2,2.27,2.35,2.42):
            R=radius(M*ME,cmf)/RE; Z=(1.07-.21*cmf)*M**(1/3.7)
            print(cmf,M,"R",round(R,4),"g",round(M/R**2,4),"| Zeng R",round(Z,4),"g",round(M/Z**2,4))
