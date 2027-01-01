# independent recompute from the ROUNDED numbers printed in the report
import math
G=6.6743e-11;ok=lambda n,a,b,t=.01:print("OK " if abs(a/b-1)<t else "BAD",n,round(a,4),"stated",b)
M=2.27*5.9722e24;R=7836e3;g=G*M/R**2
ok("g",g/9.80665,1.50);ok("rho",M/(4/3*math.pi*R**3),6730);ok("vesc",math.sqrt(2*G*M/R)/1e3,15.2)
a=.6136*1.495979e11;y=2*math.pi*math.sqrt(a**3/(G*.8*1.98892e30));ok("year d",y/86400,196.2);ok("local days",y/90000,188.4)
v=2*math.pi*a/y;ok("v",v/1e3,34.0);ok("vp",v/1e3*math.sqrt(1.05/.95),35.8);ok("va",v/1e3*math.sqrt(.95/1.05),32.4)
ok("sunlight",.32/.6136**2,.85);ok("star R",math.sqrt(.32)*(5772/4970)**2,.763)
sid=1/(1/25+1/(y/3600));ok("spin",2*math.pi*R/(sid*3600),550);ok("sid",sid,24.87)
ok("column",55000/g,3733);ok("col ratio",55000/g/(101325/9.80665),.361);ok("air mass ratio",55000/g*4*math.pi*R**2/(101325/9.80665*4*math.pi*6.371e6**2),.547)
Mu=.24*31.998+.7302*28.014+.028*39.948+.0018*44.01;r=8314.46/Mu;ok("dens",55000/(r*278),.698);ok("H",r*278/g/1e3,5.35)
pz=lambda z:55000*(1-.0105*z/278)**(g/(r*.0105));pi=lambda p:.24*(p/133.322-47)
W=lambda h:.2095*(math.exp(6.63268-.1112*h-.00149*h*h)-47)
ok("PIO2 sea",pi(55000),87.7);ok("=Earth 4165",W(4.165),pi(55000));ok("600m=5100",pi(pz(608)),W(5.1));ok("1160=5950",pi(pz(1160)),W(5.95));ok("3020=Everest",pi(pz(3019)),W(8.848))
for z in(-200,-400):
    lo,hi=0,8
    for _ in range(50):
        m=(lo+hi)/2
        if W(m)>pi(pz(z)):lo=m
        else:hi=m
    print("basin",z,pz(z),pi(pz(z)),lo)
ok("ke TNT",.5*v*v/4.184e6,138);ok("ke vs earth",(v/29784.7)**2,1.30);ok("noon",(v-550)/1e3,33.5);ok("midnight",(v+550)/1e3,34.6)
ok("fall 50",12.1/1.5025,8.05);ok("max mtn",8.85/1.5025,5.9);ok("geoheat",2.27/1.23**2,1.50)
ok("climb pace",.72/1.5025,.48);ok("weight 75kg",75*1.5025,112.7)
ok("speed m/s rate ratio",v/29784.7,1.142);ok("spin ratio",550/465.1,1.18)
