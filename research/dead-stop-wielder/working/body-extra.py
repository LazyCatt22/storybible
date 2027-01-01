import math
bsa=lambda m,h:.007184*m**.425*h**.725
for m,h in((72,164),(72,175),(110,164)): print("skin",m,h,round(bsa(m,h),2),"m2, per kg",round(bsa(m,h)/m,4))
keep={4000:.82,4500:.76,5000:.69}
def vmax(lean,tot,h): return 46*74*(lean/64)**.75*keep[h]/tot  # ml/kg
P=lambda h:760*(1-2.25577e-5*h)**5.25588
for g,h in((1.5,4000),(1.65,4500),(1.8,5000)):
  for nm,m,l in(("him",72,62.5),("sketch 110kg",110,90)):
    v=vmax(l,m,h); rest=3.5*(1+.15*(g-1)); c=rest+8*g
    sp=(.38*v-rest)/g/8*4     # km/h at 38% of max, cost ~ linear in speed
    vo2=.38*v*m/1000; ve=vo2*26*(713/(P(h)-47))**.85
    bmr=(500+22*l)*1.1; d=(8+8*(1+.55*g)+8*(1+1.45*g))/24
    print(g,h,nm,"VO2max home",round(v,1),"walk4 %",round(100*c/v),"all-day speed",round(sp,1),"VE",round(ve),"food work",round(bmr*d,-1),"idle",round(bmr*(8+16*(1+.55*g))/24,-1),"weighs-like",round(m*g),"lift 1RM",round((180+44)/g-44))
print("same man on Earth VO2max",round(46*74*(62.5/64)**.75/72,1),"5km/h %",round(100*(3.5+10)/47.2))
v=3.0*1000/60; print("steps at 118/min -> step cm",round(v/118*100))
