"""Sound of documentary episode 2: ambience and effects made in code, plus a sparse original drone and oud. No recordings are used."""
import sys,os
D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[D+'/../..',D+'/../../yemen',D]
from score import *
import numpy as np
sys.path.insert(0,D)
from scenes import C6,C8,CUT
TL,at,END,M,X=begin(D+'/build/ep');L={x['id']:x['dur'] for x in TL}
def wind(i,g=.35,lo=140,hi=900,a=0,b=None):
    d=(b or L[i]+.5)-a;n=int(d*SR);t=np.arange(n)/SR;x=band(n,lo,hi)*(.55+.3*np.sin(2*np.pi*.13*t+i)+.15*np.sin(2*np.pi*.31*t+2*i));add(X,at[i]+a,x*np.minimum(1,np.minimum(t/.5,(t[-1]-t)/.5)),g)
def low(t,d=2.6,f=38,g=1):n=tt(d);add(X,t,np.sin(2*np.pi*(f*n+10*(1-np.exp(-n*7))))*np.exp(-n*1.8)*np.minimum(1,n*60),g)
def grit(t,d,n,g=.1):
    for _ in range(n):add(X,t+R.uniform(0,d),band(int(.04*SR),1200,6500)*np.exp(-tt(.04)[:int(.04*SR)]*120),g*R.uniform(.3,1))
def moo(t,f=118,d=1.7,g=.3):
    """Distant cattle call: a gliding buzz through two throat resonances."""
    n=tt(d);p=f*(.86+.22*np.sin(np.pi*n/d)**.8)*(1+.006*np.sin(2*np.pi*5.1*n));ph=2*np.pi*np.cumsum(p)/SR;x=np.zeros(len(n))
    for h in range(1,17):q=p*h;x+=np.sin(h*ph)*(np.exp(-((q-330)/150)**2)+.45*np.exp(-((q-820)/220)**2)+.05)/h**.5
    x*=np.minimum(1,n/.22)*np.minimum(1,(d-n)/.5);x/=np.abs(x).max()
    for e,a in((0,1),(.27,.28),(.55,.12)):add(X,t+e,x,g*a)
def crackle(i,g=.3,rate=22):
    n=int(L[i]*SR);t=np.arange(n)/SR;add(X,at[i],band(n,90,520)*(.7+.3*np.sin(2*np.pi*3.1*t)*np.sin(2*np.pi*.7*t))*np.minimum(1,t/.6)*np.minimum(1,(L[i]-t)/.6),g*.9)
    for _ in range(int(L[i]*rate)):add(X,at[i]+R.uniform(.1,L[i]-.1),band(int(.015*SR),1500,8000)*np.exp(-tt(.015)[:int(.015*SR)]*300),g*R.uniform(.1,.9))
def crowd(i,g=.12):
    """Murmur of many people: vowels without words."""
    n=int(L[i]*SR);t=np.arange(n)/SR;x=np.zeros(n)
    for k in range(9):f=R.uniform(105,230);m=np.clip(np.sin(2*np.pi*R.uniform(1.6,3.2)*t+R.uniform(0,6))*np.sin(2*np.pi*R.uniform(.13,.4)*t+R.uniform(0,6)),0,1);c=R.uniform(420,720);ph=2*np.pi*f*t+1.5*np.sin(2*np.pi*R.uniform(.3,.8)*t);x+=m*sum(np.sin(h*ph)*np.exp(-((f*h-c)/190)**2) for h in range(1,8))
    add(X,at[i],x/np.abs(x).max()*np.minimum(1,t/.8)*np.minimum(1,(L[i]-t)/.8),g)
def squelch(t,g=.6):
    n=int(.42*SR);q=np.arange(n)/SR;add(X,t,band(n,140,900)*np.exp(-q*9)*np.minimum(1,q*60)*(1+.6*np.sin(2*np.pi*(26-30*q)*q)),g);add(X,t,knock(82,.2),g*.9);add(X,t+.10,band(int(.1*SR),700,2600)*np.exp(-tt(.1)[:int(.1*SR)]*40),g*.35)
# 1 dry gully: wind and falling grains
wind(1,.42);grit(at[1]+.5,L[1]-1,70,.13);low(at[1]+.7,g=.7);low(at[1]+4.7,3,34,.8)
# 2 map
wind(2,.18,90,500);add(X,at[2],whoosh(2.8,120,900),.5);add(X,at[2]+1.5,bellt(74,2),.28)
# 3 the ring
wind(3,.34);low(at[3]+.1,3.2,34,1);low(at[3]+3.4,3,36,.5)
# 4 green valley: insects, hooves, cattle
wind(4,.22,200,1400);n=int(L[4]*SR);t=np.arange(n)/SR;add(X,at[4],np.sin(2*np.pi*4300*t)*np.clip(np.sin(2*np.pi*17*t),0,1)*np.clip(np.sin(2*np.pi*.9*t),0,1)*np.minimum(1,t/.8)*np.minimum(1,(L[4]-t)/.5),.035)
for i in range(int(L[4]*5)):add(X,at[4]+.1+i*.2+R.uniform(-.05,.05),knock(R.uniform(70,110),.1),R.uniform(.05,.16))
moo(at[4]+.9,122,1.8,.30);moo(at[4]+4.1,98,2.0,.20)
# 5 from above, then the centre
wind(5,.26,90,520);add(X,at[5]+3.6,whoosh(2.6,70,480),.55);low(at[5]+4.9,3.4,32,1)
# 6 growth bands light up one by one, then four herds
bed(at[6],C6,50,180,.3)
for q in range(4):add(X,at[6]+1.0+.4*q,bellt((74,77,81,84)[q],1.6),.20)
add(X,at[6]+C6-.2,whoosh(2.2,120,900),.45);wind(6,.22,140,800,C6)
for i in range(int((L[6]-C6)*7)):add(X,at[6]+C6+.2+i*.14+R.uniform(-.04,.04),knock(R.uniform(75,120),.09),R.uniform(.04,.13))
moo(at[6]+C6+2.2,108,1.5,.12)
# 7 gathering
crackle(7,.34);crowd(7,.16);moo(at[7]+2.6,92,2.0,.12)
for a in np.arange(.4,L[7]-.4,1.5):add(X,at[7]+a,dum(),.26);add(X,at[7]+a+.75,tek(),.05)
# 8 jaw comes away, then the skulls go into the mud (times as in world2.push)
bed(at[8],C8,50,180,.3);add(X,at[8]+.75,knock(310,.12),.5);add(X,at[8]+.8,knock(190,.16),.35);wind(8,.24,100,600,C8)
for q in range(9):
    a=C8+.1+.42*q+.30
    if a<L[8]-.15:squelch(at[8]+a,.62 if q%3 else .8)
# 9 blue hour
wind(9,.34,70,420);low(at[9]+.1,3.2,33,.9);crackle(9,.07,9)
# 10 today, then the ring
wind(10,.36);low(at[10]+CUT,3,36,.8)
# 11 stone on stone in the hills
wind(11,.30)
for a,f in((.9,300),(1.5,260),(2.6,330),(3.5,280),(4.4,250)):
    if a<L[11]-1.2:add(X,at[11]+a,knock(f,.10),.32);add(X,at[11]+a+.16,knock(f*1.1,.08),.10)
for a,b,ms,g in((1,2,(38,45),.45),(3,4,(38,45,50),.5),(5,6,(38,45),.4),(7,8,(38,45,50),.45),(8,9,(38,44),.4),(9,10,(38,44,50),.5),(10,11,(38,45,50),.45)):drone(at[a],at[b]+.4,g,ms)
drone(at[11],END,.6,(38,45,50,57))
for i,P in((1,((4.8,0),(5.7,1),(6.6,2))),(3,((.5,4),(1.6,3),(2.7,2),(4.4,1))),(5,((5.0,2),(6.1,1),(7.2,0))),(9,((1.0,2),(2.1,1),(3.4,0))),(10,((4.5,4),(5.5,2),(6.6,1))),(11,((2.4,3),(3.4,2),(4.6,0)))):
    for a,m in P:
        if a<L[i]-.2:add(M,at[i]+a,oud(H[m],2),.6)
k.finish(.030)
