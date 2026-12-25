"""Sound of documentary episode 1: ambience and effects made in code, plus a very sparse original drone. No recordings are used."""
import sys,os
D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[D+'/../..',D+'/../../yemen']
from score import *
import numpy as np
TL,at,END,M,X=begin(D+'/build/ep');L={x['id']:x['dur'] for x in TL}
def stone(t,f=1500,g=1.,d=.12):
    """Two stones meeting: short inharmonic ring with a click."""
    n=tt(d+.1);x=sum(a*np.sin(2*np.pi*f*r*n+r)*np.exp(-n*k) for r,a,k in((1,1,60),(1.83,.7,75),(2.71,.5,95),(4.1,.3,130)))+.9*band(len(n),1200,9000)*np.exp(-n*150);add(X,t,x/np.abs(x).max(),g)
    for e,q in((.11,.16),(.23,.07)):add(X,t+e,x/np.abs(x).max(),g*q)
def wind(i,g=.35,lo=140,hi=900):
    n=int((L[i]+.5)*SR);t=np.arange(n)/SR;x=band(n,lo,hi)*(.55+.3*np.sin(2*np.pi*.13*t+i)+.15*np.sin(2*np.pi*.31*t+2*i));e=np.minimum(1,np.minimum(t/.5,(t[-1]-t)/.5));add(X,at[i],x*e,g)
def shimmer(t,d,g=.1):
    for _ in range(int(d*9)):add(X,t+R.uniform(0,d),bellt(R.integers(88,103),.7),g*R.uniform(.2,1))
def low(t,d=2.6,f=38,g=1):n=tt(d);add(X,t,np.sin(2*np.pi*(f*n+10*(1-np.exp(-n*7))))*np.exp(-n*1.8)*np.minimum(1,n*60),g)
# 1 the blow. Hit times match world1.HIT; the flake lands .72 s after the last
wind(1,.4)
for h,f,g in((2.3,1250,.8),(3.7,1320,.8),(6.35,1100,1.2)):stone(at[1]+h,f,g);add(X,at[1]+h,knock(170,.12),.5*g)
stone(at[1]+7.07,2300,.55,.08);stone(at[1]+7.2,2700,.25,.05);low(at[1]+6.36,g=.8)
# 2 map
wind(2,.18,90,500);low(at[2]+.05,g=.5);add(X,at[2],whoosh(2.8,120,900),.5);add(X,at[2]+1.6,bellt(74,2),.28)
# 3 down through the layers
wind(3,.14,60,260);add(X,at[3]+1.4,whoosh(5.6,60,420),.7);shimmer(at[3]+3.0,L[3]-3.2,.16)
for _ in range(60):add(X,at[3]+R.uniform(1.5,L[3]-.2),band(int(.03*SR),1800,7000)*np.exp(-tt(.03)[:int(.03*SR)]*160),R.uniform(.03,.12))
# 4 tools
bed(at[4],L[4],50,180,.3);stone(at[4]+.15,1700,.35);stone(at[4]+2.9,2050,.35)
# 5 every fragment clicks into place (15 pieces, see world1.refit)
wind(5,.22)
for i in range(15):
    t=.5+i/15*2.1+1.45
    if t<L[5]-.1:stone(at[5]+t,900+R.uniform(0,900),.42 if i<14 else .8,.07)
# 6 dry basin: wind, gravel under distant feet
wind(6,.6,180,1300)
for i in range(int(L[6]*3.4)):add(X,at[6]+.2+i*.29+R.uniform(-.03,.03),band(int(.07*SR),700,3800)*np.exp(-tt(.07)[:int(.07*SR)]*55),R.uniform(.05,.12))
# 7 who were they
wind(7,.32,70,420);low(at[7]+.1,3,34,.8);low(at[7]+4.3,3,34,.5)
# 8 the finger bone, then the map
bed(at[8],3.6,50,180,.3);add(X,at[8]+3.3,whoosh(2.4,120,900),.5);add(X,at[8]+5.2,bellt(74,2),.28);wind(8,.12,90,500)
# 9 cave: hollow air and drops with an echo
wind(9,.3,60,330)
for t in(1.0,2.7,3.5,5.3,6.6):
    for e,g in((0,.4),(.16,.16),(.33,.07)):n=tt(.16);add(X,at[9]+t+e,np.sin(2*np.pi*(900*n+2600*n*n))*np.exp(-n*32)*np.minimum(1,n*400),g)
# 10 today, then the flake
wind(10,.35);stone(at[10]+4.6,1500,.5)
# 11 the rain returns
n=int(L[11]*SR);t=np.arange(n)/SR;add(X,at[11],(band(n,900,7500)*.75+band(n,250,1200)*.5)*np.minimum(1,t/1.2)*np.minimum(1,(L[11]-t)/1.4),.75)
for _ in range(int(L[11]*26)):add(X,at[11]+R.uniform(.4,L[11]-.5),band(int(.012*SR),1500,6000)*np.exp(-tt(.012)[:int(.012*SR)]*260),R.uniform(.05,.25))
n=int(3.6*SR);q=np.arange(n)/SR;add(X,at[11]+.5,band(n,28,130)*np.minimum(1,q/.25)*np.exp(-q*1.0)*(.7+.3*np.sin(2*np.pi*2.3*q)),1.1)
# original, barely there: a held fifth and a few oud notes at the turning points
for a,b,ms,g in((1,2,(38,45),.5),(3,4,(38,45),.35),(6,7,(38,45,50),.35),(7,8,(38,44,50),.5),(9,10,(38,45),.35),(10,11,(38,45,50),.45)):drone(at[a],at[b]+.4,g,ms)
drone(at[11],END,.6,(38,45,50,57))
for i,P in((1,((7.3,0),(8.4,1),(9.2,2))),(7,((1.0,2),(2.0,1),(3.2,0))),(10,((4.7,4),(5.6,2),(6.5,1))),(11,((3.2,3),(4.2,2),(5.4,0)))):
    for a,m in P:
        if a<L[i]-.2:add(M,at[i]+a,oud(H[m],2),.6)
k.finish(.030)
