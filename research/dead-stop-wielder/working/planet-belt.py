import math,numpy as np
from PIL import Image
im=Image.open('/home/user/storybible/concept-images/dead-stop-wielder-REFERENCE.png').convert('RGB');print(im.size);w,h=im.size
im.crop((0,0,w,h//2)).resize((1400,int(1400*(h//2)/w))).save('r1.png');im.crop((0,h//2,w,h)).resize((1400,int(1400*(h-h//2)/w))).save('r2.png')
R=7836e3
d=lambda z:math.sqrt(2*R*z)/1e3
for eye in(1.7,30,100,200):
  print('eye',eye,'horizon km',round(d(eye),1),{H:round(d(eye)+d(H)) for H in(30,60,200,500,1000,2000)})
# sizes: ice front 60 m / ice dome / mountains at distance
def app(H,D,eye):  # degrees above true horizontal, curvature
  return math.degrees(((H-eye)-(D*1e3)**2/(2*R))/(D*1e3))
for H,D,eye in((60,5,60),(60,10,60),(60,15,100),(400,30,100),(2000,60,100),(3000,80,100)):print(H,D,eye,'top elev',round(app(H,D,eye),2),'front height deg',round(math.degrees(H/(D*1e3)),2))
# sun elevation through the afternoon by latitude, decl
for lat in(-10,-15,-18):
  for dec in(0,-15,-25):
    o=[]
    for hh in(0,2,3,4,5,6):  # local hours of a 25 h day after noon
      H=2*math.pi*hh/25;s=math.sin(math.radians(lat))*math.sin(math.radians(dec))+math.cos(math.radians(lat))*math.cos(math.radians(dec))*math.cos(H)
      el=math.asin(s);az=math.degrees(math.atan2(math.sin(H)*math.cos(math.radians(dec)),math.cos(H)*math.cos(math.radians(dec))*math.sin(math.radians(lat))-math.sin(math.radians(dec))*math.cos(math.radians(lat))))
      o.append((hh,round(math.degrees(el)),round((180+az)%360),round(1/math.tan(el),1) if el>.02 else None))
    print('lat',lat,'dec',dec,'(h,elev,azimuth from N cw,shadow/height)',o)
from ebm import run
r=run(1361*.85,np.radians(25),.05,np.radians(270),.15,213.3,2.09,.28,.46,196.24,15)
for l in(-10,-15,-18,-20,15,18):
  j=np.argmin(abs(r['lat']-l));T=r['land'][:,j];print(l,round(r['lat'][j],1),'land min/mean/max',[round(x,1) for x in(T.min(),T.mean(),T.max())],'sea',[round(x,1) for x in(r['sea'][:,j].min(),r['sea'][:,j].max())],'local days >0:',round((T>0).mean()*188),'>5:',round((T>5).mean()*188),'>6.4',round((T>6.4).mean()*188))
