import sys;src=open('t2.py').read().split("for S in(")[0];exec(src)
for ai in(.46,):
  for S in(.80,.81,.82,.83,.84,.85,.86,.87,.88):go(S,D=.15,ai=ai)
  print('cold start');
  for S in(.86,.90,.95,1.0,1.05):go(S,D=.15,ai=ai,T0=-60)
print('tilt');go(.85,D=.15,ai=.46,tilt=15);go(.85,D=.15,ai=.46,tilt=30)
