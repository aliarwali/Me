"""Sound of episode 2 «الوليمة الكبرى»: logo motif, oud theme, frame drum, choir, ambience and effects, all synthesised here."""
import sys,os
D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[D+'/../..',D+'/../../yemen',D]
from score import *
import numpy as np
from scenes import S7,S8,S9,S9b,S10
TL,at,END,M,X=begin(D+'/build/ep');L={x['id']:x['dur'] for x in TL};e=lambda i:at[i]+L[i]
def noise(t,d,lo,hi,g,wob=.3,edge=.5):n=int(d*SR);q=np.arange(n)/SR;add(X,t,band(n,lo,hi)*(1-wob+wob*np.sin(2*np.pi*.23*q+t))*np.minimum(1,np.minimum(q/edge,(d-q)/edge)),g)
def low(t,d=2.6,f=38,g=1):n=tt(d);add(X,t,np.sin(2*np.pi*(f*n+10*(1-np.exp(-n*7))))*np.exp(-n*1.8)*np.minimum(1,n*60),g)
def moo(t,f=118,d=1.7,g=.3):
    n=tt(d);p=f*(.86+.22*np.sin(np.pi*n/d)**.8)*(1+.006*np.sin(2*np.pi*5.1*n));ph=2*np.pi*np.cumsum(p)/SR;x=np.zeros(len(n))
    for h in range(1,17):q=p*h;x+=np.sin(h*ph)*(np.exp(-((q-330)/150)**2)+.45*np.exp(-((q-820)/220)**2)+.05)/h**.5
    x*=np.minimum(1,n/.22)*np.minimum(1,(d-n)/.5);x/=np.abs(x).max()
    for a,b in((0,1),(.27,.28),(.55,.12)):add(X,t+a,x,g*b)
def crackle(t,d,g=.3,rate=22):
    noise(t,d,90,520,g*.8)
    for _ in range(int(d*rate)):add(X,t+R.uniform(.1,d-.1),band(int(.015*SR),1500,8000)*np.exp(-tt(.015)[:int(.015*SR)]*300),g*R.uniform(.1,.9))
def crowd(t,d,g=.12):
    """Murmur of many people: vowels without words."""
    n=int(d*SR);q=np.arange(n)/SR;x=np.zeros(n)
    for k in range(10):f=R.uniform(110,260);m=np.clip(np.sin(2*np.pi*R.uniform(1.6,3.2)*q+R.uniform(0,6))*np.sin(2*np.pi*R.uniform(.13,.4)*q+R.uniform(0,6)),0,1);c=R.uniform(420,760);ph=2*np.pi*f*q+1.5*np.sin(2*np.pi*R.uniform(.3,.8)*q);x+=m*sum(np.sin(h*ph)*np.exp(-((f*h-c)/190)**2) for h in range(1,8))
    add(X,t,x/np.abs(x).max()*np.minimum(1,q/.6)*np.minimum(1,(d-q)/.6),g)
def birds(t,d,g=.05,n=9):
    for _ in range(n):
        a=t+R.uniform(.2,max(.3,d-.8));f=R.uniform(2600,4200)
        for j in range(R.integers(2,5)):q=tt(.09);add(X,a+j*.13,np.sin(2*np.pi*(f*q+R.uniform(-3000,5000)*q*q))*np.sin(np.pi*q/.09)**2,g*R.uniform(.4,1))
def squelch(t,g=.6):n=int(.42*SR);q=np.arange(n)/SR;add(X,t,band(n,140,900)*np.exp(-q*9)*np.minimum(1,q*60)*(1+.6*np.sin(2*np.pi*(26-30*q)*q)),g);add(X,t,knock(82,.2),g*.9)
def motif(t,g=1,end=False):
    """Series motif: four rings of the window light up, four steps of Hijaz, then the choir opens."""
    for j,(m,a) in enumerate(((0,.35),(2,.77),(4,1.19),(7,1.61))):add(M,t+a,oud(H[m],2.2),.95*g);add(M,t+a,bellt(H[m]+24,2.4),.16*g);add(M,t+a,dum(),.5*g)
    for a in(1.61,1.95,2.12):add(M,t+a,tek(),.25*g)
    add(M,t+1.9,choir((50,57,62,66),2.6 if not end else 3.2),.75*g);add(M,t+1.9,dum(),1.1*g);low(t+1.9,2.8,36,.9);add(X,t,whoosh(1.6,300,2600),.35);add(M,t+2.35,oud(H[8],2.4),.8*g);add(M,t+2.75,oud(H[7],2.4),.7*g)
def melody(i,P,g=.6):
    for a,m in P:
        if a<L[i]-.15:add(M,at[i]+a,oud(H[m],2),g)
# 1 family meal
crowd(at[1],L[1]+.3,.20);noise(at[1],L[1],200,1500,.06);birds(at[1],L[1],.03,5)
for a in(1.1,2.3,3.2,4.4):add(X,at[1]+a,bellt(98,.25),.05)
melody(1,((.1,0),(.55,2),(1.0,4),(1.9,3),(2.35,2),(3.2,4),(3.65,5),(4.1,4),(5.0,2)));drums(at[1]+.1,e(1)-.2,.26,96)
motif(at[2])
# 3 title
crackle(at[3],L[3],.12,8);crowd(at[3],L[3],.10);low(at[3]+.35,3.4,34,1);moo(at[3]+4.2,104,1.7,.12);drone(at[3],e(3)+.3,.7,(38,45,50,57));melody(3,((.4,7),(1.2,6),(1.9,4),(3.4,5),(4.2,4),(5.2,2)),.7);drums(at[3]+.35,e(3),.34,92)
# 4 green valley
noise(at[4],L[4],900,4200,.14);birds(at[4],L[4],.07,12);moo(at[4]+.6,122,1.7,.28);moo(at[4]+3.4,98,1.9,.18);melody(4,((.2,4),(.8,5),(1.3,7),(2.2,6),(2.8,5),(3.4,4),(4.3,3),(4.9,2)));drone(at[4],e(4)+.3,.3,(50,57))
# 5 alone
noise(at[5],L[5],160,900,.42);moo(at[5]+4.6,92,1.8,.12);drone(at[5],e(5)+.3,.5,(38,45));melody(5,((.5,3),(1.9,2),(3.4,1),(5.0,0)),.65)
for a in np.arange(.2,L[5]-.3,.55):add(X,at[5]+a,knock(R.uniform(70,95),.1),.10)
# 6 meeting: joy
crowd(at[6],L[6],.20);birds(at[6],L[6],.05,7);moo(at[6]+2.2,126,1.5,.18);drums(at[6]+.1,e(6)-.1,.5,100,True);melody(6,((.1,4),(.45,5),(.8,7),(1.5,6),(1.9,7),(2.6,8),(3.2,7),(3.8,5),(4.4,4),(5.2,5),(5.8,4)),.7);drone(at[6],e(6)+.3,.45,(50,57,62))
# 7 feast
crackle(at[7],L[7],.40);crowd(at[7],L[7],.26);drums(at[7]+.05,e(7)-.1,.6,100,True);melody(7,((.1,7),(.5,8),(.9,7),(1.3,6),(2.0,5),(2.6,4),(3.2,5),(3.8,4),(4.6,2)),.75)
# 8 skulls go into the mud, one after another
noise(at[8],L[8],120,700,.22);squelch(at[8]+1.0,.6);drone(at[8],e(8)+.3,.7,(38,45,50));low(at[8]+.1,3,34,.8)
from clips import ORDER_T
for j,a in enumerate(ORDER_T):
    if j%2==0 and at[8]+S7+a<e(8)-.2:squelch(at[8]+S7+a,.34 if j else .8)
low(at[8]+S7+ORDER_T[-1]+.35,3,34,1.1);melody(8,((S7+.3,0),(S7+1.3,1),(S7+2.3,2),(S7+3.3,4)),.6)
# 9 what does it mean
noise(at[9],S8,70,420,.30);drone(at[9],at[9]+S8+.4,.6,(38,44));melody(9,((.5,2),(1.7,1),(2.9,0)),.55)
drone(at[9]+S8,e(9)+.3,.75,(50,57,62,66));crowd(at[9]+S8,L[9]-S8,.10);melody(9,((S8+.2,4),(S8+.9,5),(S8+1.6,7),(S8+2.6,8),(S8+3.4,7)),.7)
# 10 earth, flood, discovery
noise(at[10],S9+.3,200,2600,.34);noise(at[10]+S9-.2,L[10]-S9+.2,120,2200,.55,.2);low(at[10]+S9,3,36,.9);noise(at[10]+S9b,L[10]-S9b,200,900,.1)
for a in np.arange(S9b+.1,L[10]-.3,.42):add(X,at[10]+a,whoosh(.3,2500,7500),.16)
drone(at[10],e(10)+.3,.5,(38,45,50));melody(10,((S9b,4),(S9b+.6,5),(S9b+1.2,7)),.7)
# 11 back at the table
crowd(at[11],L[11],.18);melody(11,((.1,0),(.55,2),(1.0,4),(1.9,3),(2.35,2),(3.2,4),(3.7,5),(4.2,7),(5.0,8)),.7);drums(at[11]+.1,e(11),.4,96);drone(at[11],e(11)+.3,.5,(50,57,62));birds(at[11]+S10,L[11]-S10,.04,5)
# 12 next, then the closing logo
noise(at[12],L[12],160,900,.28);birds(at[12],L[12],.04,5);drone(at[12],e(12)+.2,.5,(38,45,50));melody(12,((.3,7),(1.2,6),(2.1,4),(3.0,5)),.6)
motif(at[13],1.05,True)
k.finish(.036)
