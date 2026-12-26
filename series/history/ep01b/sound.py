"""Sound of episode 1 «ضربةُ حجر»: logo motif, oud theme, frame drum, choir, ambience and effects, all synthesised here."""
import sys,os
D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[D,D+'/../..',D+'/../../yemen']
from score import *
import numpy as np
from scenes import S6,S9,S11,HIT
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
def stone(t,g=.7,f=1500):
    """Stone on stone: a dry click with a short ring."""
    q=tt(.16);x=sum(np.sin(2*np.pi*f*r*q+r)*np.exp(-q*(55+30*j)) for j,r in enumerate((1,1.73,2.61,3.9)))+.8*band(len(q),1200,9000)*np.exp(-q*140);add(X,t,x/np.abs(x).max(),g);add(X,t,knock(170,.09),g*.7)
def chips(t,g=.2):
    for j in range(5):stone(t+.16+j*.07+R.uniform(0,.03),g*R.uniform(.3,1)*.8**j,R.uniform(2300,3600))
def water(t,d,g=.2):
    noise(t,d,500,3800,g,.25)
    for _ in range(int(d*5)):q=tt(.07);f=R.uniform(500,1300);add(X,t+R.uniform(.1,d-.2),np.sin(2*np.pi*(f*q+3500*q*q))*np.sin(np.pi*q/.07)**2,g*R.uniform(.15,.5))
def brush(t,e_,g=.16):
    for a in np.arange(t,e_,.42):add(X,a,whoosh(.3,2500,7500),g)
# 1 the old mason
noise(at[1],L[1],200,1500,.07);birds(at[1],L[1],.04,7)
for a in(1.31,2.16,3.14,4.19):   # hammer meets chisel in the picture
    if a<L[1]-.2:stone(at[1]+a,.34,1900)
melody(1,((.2,0),(.65,2),(1.1,4),(2.0,3),(2.45,2),(3.3,4),(3.75,5),(4.3,4)));drums(at[1]+.1,e(1)-.2,.24,96)
motif(at[2])
# 3 title: a huge empty valley
noise(at[3],L[3],160,900,.30);low(at[3]+.35,3.4,34,1);stone(at[3]+.35,.5,1300);drone(at[3],e(3)+.3,.7,(38,45,50,57));melody(3,((.5,7),(1.3,6),(2.0,4),(3.6,5),(4.4,4),(5.6,2),(6.8,0)),.7);drums(at[3]+.35,e(3),.30,92)
# 4 people at the water
water(at[4],L[4],.26);noise(at[4],L[4],900,4200,.08);birds(at[4],L[4],.03,4);drone(at[4],e(4)+.3,.35,(50,57));melody(4,((.3,4),(.9,5),(1.4,7),(2.4,6),(3.0,5),(3.8,4),(4.8,3),(5.5,2)))
# 5 the problem
noise(at[5],L[5],160,800,.32);drone(at[5],e(5)+.3,.6,(38,44));melody(5,((.5,3),(1.8,2),(3.1,1),(4.4,3),(5.2,1)),.6)
for a in(.4,1.5,2.7,3.9):
    if a<L[5]-.6:add(X,at[5]+a,whoosh(.5,180,1100),.24)
# 6 the stone in the stream
water(at[6],L[6],.34);squelch(at[6]+.5,.3);drone(at[6],e(6)+.3,.5,(38,45,50));melody(6,((.3,0),(1.0,2),(1.7,4),(2.6,5),(3.4,7),(4.3,8)),.7)
# 7 the strike
noise(at[7],L[7],120,700,.14);stone(at[7]+HIT,1.25,1250);chips(at[7]+HIT,.5);low(at[7]+HIT,3,36,1.1);stone(at[7]+S6-.05,.7,2100);chips(at[7]+S6,.35)
add(X,at[7]+S6+.25,bellt(98,2.2),.20);drone(at[7]+HIT,e(7)+.3,.8,(50,57,62,66));add(M,at[7]+S6,choir((50,57,62,66),2.8),.55);drums(at[7]+S6,e(7),.5,100,True);melody(7,((S6+.1,4),(S6+.5,5),(S6+.9,7),(S6+1.6,8),(S6+2.4,7)),.8)
# 8 by the fire
crackle(at[8],L[8],.34)
for a in(.9,2.0,3.1,3.45,4.6):
    if a<L[8]-.3:stone(at[8]+a,.28,R.uniform(1700,2300))
melody(8,((.2,2),(.8,4),(1.5,5),(2.4,4),(3.2,3),(4.0,2),(4.8,4)),.65);drone(at[8],e(8)+.3,.4,(50,57,62))
# 9 they leave
noise(at[9],L[9],160,1400,.5);drone(at[9],e(9)+.3,.5,(38,45));melody(9,((.5,3),(1.6,2),(2.7,1),(3.7,0)),.6)
# 10 found, and put together
noise(at[10],S9,200,900,.10);brush(at[10]+.1,at[10]+S9-.3);birds(at[10],S9,.03,3);drone(at[10],e(10)+.3,.5,(38,45,50))
for j,a in enumerate((.35,1.05,1.75,2.45)):
    if S9+a<L[10]-.2:stone(at[10]+S9+a,.34,1500+180*j)
melody(10,((.4,0),(1.3,2),(2.2,4),(S9+.35,4),(S9+1.05,5),(S9+1.75,7),(S9+2.45,8)),.7)
# 11 who were they
noise(at[11],L[11],70,420,.30);drone(at[11],e(11)+.3,.6,(38,44));melody(11,((.5,2),(1.8,1),(3.1,0),(4.4,4),(5.2,5)),.55);stone(at[11]+L[11]-1.5,.35,1300)
# 12 from hand to hand
noise(at[12],L[12],200,1500,.07);birds(at[12],L[12],.03,4)
for a in(.79,1.85):
    if a<S11:stone(at[12]+a,.28,1900)
drums(at[12]+.1,e(12),.4,96);drone(at[12]+S11-.2,e(12)+.3,.6,(50,57,62,66));melody(12,((.1,0),(.55,2),(1.0,4),(1.9,3),(2.35,2),(3.2,4),(3.7,5),(4.2,7),(5.0,8)),.7)
# 13 Zain: the meaning
noise(at[13],L[13],300,1800,.10);birds(at[13],L[13],.05,6);drone(at[13],e(13)+.3,.6,(50,57,62,66));melody(13,((.2,4),(.9,5),(1.6,7),(2.5,8),(3.2,7)),.7)
# 14 next, then the closing logo
crackle(at[14],L[14],.30);crowd(at[14],L[14],.20);drone(at[14],e(14)+.2,.4,(38,45,50));melody(14,((.3,7),(1.0,6),(1.8,4),(2.6,5),(3.4,4)),.6);drums(at[14]+.1,e(14)-.1,.4,100)
motif(at[15],1.05,True)
def master(mg=.050,fg=.62,rv=.42):
    """Stereo master: hall reverb on music and effects, ducked under the voice, voice dry in the centre."""
    k.finish(.036);n=k.N;q=np.arange(int(2.3*SR))/SR;m=k.music*mg/np.sqrt((k.music**2).mean());f=k.fx*fg*.55;out=[]
    w=int(.18*SR);c=np.cumsum(np.pad(k.voice**2,(w,w+1)));env=np.sqrt(np.maximum(0,(c[2*w:2*w+n]-c[:n])/(2*w)));duck=1-.55*np.clip(env/.06,0,1);S=2**int(np.ceil(np.log2(n+len(q))))
    for z in(11,12):
        h=np.random.default_rng(z).standard_normal(len(q))*np.exp(-q*3.1)*np.minimum(1,q/.012);H_=np.fft.rfft(h,S);fr=np.fft.rfftfreq(S,1/SR);H_*=1/(1+(fr/4200)**2)/(1+(170/np.maximum(fr,1))**2);h=np.fft.irfft(H_,S)[:n];H_/=np.sqrt((h**2).sum())
        wet=np.fft.irfft(np.fft.rfft(m+.35*f,S)*H_,S)[:n];out.append(k.voice+(m+f+rv*wet*1.6)*duck)
    x=np.stack(out,1);x=np.tanh(x/1.05*.98)*1.05;x/=max(1,np.abs(x).max()/.93);b=x-k.voice[:,None];v=env>.04;print('voice/bed dB',round(20*np.log10(np.sqrt((k.voice[v]**2).mean())/np.sqrt((b[v]**2).mean())),1),'bed alone vs voice dB',round(20*np.log10(np.sqrt((b[~v]**2).mean())/np.sqrt((k.voice[v]**2).mean())),1))
    with wave.open(D+'/build/ep/build/mix.wav','wb') as o:o.setnchannels(2);o.setsampwidth(2);o.setframerate(SR);o.writeframes((x*32767).astype('<i2').tobytes())
master()
