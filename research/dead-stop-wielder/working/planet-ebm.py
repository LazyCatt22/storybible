# seasonal energy balance model, land and sea columns in each latitude band
import numpy as np
def run(S,tilt,e,varpi,D,A,B,a_free,a_ice,year_d,T0,Ti=-5.,width=4.,fland=.4,n=45,years=60,out=False):
    xe=np.linspace(-1,1,n+1);x=(xe[1:]+xe[:-1])/2;dx=xe[1]-xe[0];lat=np.arcsin(x)
    sec=year_d*86400;nt=200;dt=sec/nt
    th=[] # solve Kepler
    M=2*np.pi*(np.arange(nt)+.5)/nt;E=M.copy()
    for _ in range(50):E=M+e*np.sin(E)
    nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));r=1-e*np.cos(E)
    dec=np.arcsin(np.sin(tilt)*np.sin(nu+varpi))
    H=np.arccos(np.clip(-np.tan(lat)[None]*np.tan(dec)[:,None],-1,1))
    Q=S/np.pi/r[:,None]**2*(H*np.sin(lat)*np.sin(dec)[:,None]+np.cos(lat)*np.cos(dec)[:,None]*np.sin(H))
    Cl=1.0e7;Co=2.1e8;Ci=2.0e7;nu_lo=3.
    L=np.zeros((n,n));w=(1-xe**2)/dx**2
    for i in range(n):
        if i>0:L[i,i-1]+=w[i];L[i,i]-=w[i]
        if i<n-1:L[i,i+1]+=w[i+1];L[i,i]-=w[i+1]
    I=np.eye(n);Tl=np.full(n,float(T0)) if np.isscalar(T0) else T0[0].copy();To=Tl.copy() if np.isscalar(T0) else T0[1].copy()
    alb=lambda T:a_free+(a_ice-a_free)*(.5-.5*np.tanh((T-Ti)/width))
    hist=[];prev=None
    for y in range(years):
        rec=[]
        for k in range(nt):
            C2=np.where(To>-2,Co,Ci)
            Ml=np.diag(Cl/dt+B+nu_lo/fland)-D*L if 0 else (np.eye(n)*(Cl/dt+B+nu_lo/fland)-D*L)
            Mo=np.diag(C2/dt)+np.eye(n)*(B+nu_lo/(1-fland))-D*L
            Z=-np.eye(n)*nu_lo/fland;Y=-np.eye(n)*nu_lo/(1-fland)
            MM=np.block([[Ml,Z],[Y,Mo]])
            b=np.concatenate([Cl/dt*Tl+Q[k]*(1-alb(Tl))-A,C2/dt*To+Q[k]*(1-alb(To))-A])
            s=np.linalg.solve(MM,b);Tl,To=s[:n],s[n:]
            rec.append((Tl.copy(),To.copy()))
        rec=np.array(rec);m=rec.mean()
        if prev is not None and abs(m-prev)<1e-4:break
        prev=m
    Tm=(fland*rec[:,0]+(1-fland)*rec[:,1])
    return dict(lat=np.degrees(lat),land=rec[:,0],sea=rec[:,1],mean=Tm.mean(),Tann=Tm.mean(0),Q=Q,nu=nu,yrs=y)
