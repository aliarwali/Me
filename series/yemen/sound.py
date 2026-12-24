"""Score and effects for the Yemen film: solo oud, frame drum, low choir; silence when the dam falls."""
import sys,os
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.dirname(D))
import soundkit as k
from soundkit import *
TL,at,END=k.start(D);M,X=k.music,k.fx;L={x['id']:x['dur'] for x in TL}
def oud(m,d=1.6,b=.5):
    """Karplus-Strong double-course plucked string."""
    o=np.zeros(int(d*SR))
    for c in(1,1.003):
        n=int(SR/(hz(m)*c));e=np.zeros(len(o));e[:n]=np.convolve(R.uniform(-1,1,n+8),np.ones(9)/9,'valid')[:n];p=e[:n]
        for i in range(0,len(o),n):o[i:i+n]+=p[:len(o)-i];p=.997*(b*p+(1-b)*np.roll(p,1))
    o*=np.minimum(1,(d-tt(d))*12);return o/np.abs(o).max()
def dum(g=1):
    t=tt(.6);return g*np.sin(2*np.pi*(62*t+9*(1-np.exp(-t*22))))*np.exp(-t*8)+.12*R.standard_normal(len(t))*np.exp(-t*90)
def tek():
    n=int(.14*SR);return band(n,900,5200)*np.exp(-tt(.14)[:n]*45)
def choir(ms,d,g=1):
    t=tt(d);e=np.minimum(1,t/1.2)*np.minimum(1,(d-t)/1.0);x=np.zeros(len(t))
    for m in ms:
        for c in(.997,1,1.004):
            f=hz(m)*c;ph=2*np.pi*f*t+.25*np.sin(2*np.pi*4.8*t+c*900)
            for h in range(1,9):
                q=f*h;x+=np.sin(h*ph)*(np.exp(-((q-520)/260)**2)+.55*np.exp(-((q-950)/300)**2)+.25/h)/h**.4
    return g*x*e/np.abs(x).max()
# Hijaz on D
H=[50,51,54,55,57,58,60,62,63,66,67,69]
P1=[(0,7),(.5,8),(.75,7),(1.25,6),(1.75,5),(2.25,4),(3.25,5),(3.5,4),(4,3),(4.5,2),(5,1),(5.5,0)]
P2=[(0,4),(.5,5),(.75,4),(1,3),(1.5,4),(2,7),(2.75,6),(3,5),(3.5,4),(4,2),(4.5,3),(5,1),(5.5,0)]
def phrase(t0,t1,P,g=.5,st=1.0,oct=0):
    t=t0
    while t<t1-.4:
        for a,i in P:
            if t+a*st<t1-.3:add(M,t+a*st,oud(H[i]+oct),g*R.uniform(.8,1.05))
        t+=6.5*st
def drums(t0,t1,g=.5,bpm=92,fill=False):
    b=60/bpm/2;t=t0;i=0
    while t<t1-.1:
        j=i%8
        if j in(0,3):add(M,t,dum(),g*1.2)
        if j in(2,4,6) or (fill and j in(5,7)):add(M,t,tek(),g*.55)
        t+=b;i+=1
def drone(t0,t1,g=.2,ms=(38,45)): add(M,t0,choir(ms,t1-t0),g)
phrase(at[1]+.3,at[2],P1,.5,1.15);drone(at[1],at[3],.16)
phrase(at[2],at[3],P2,.45,1.15)
drums(at[3],at[4]-.3,.55);phrase(at[3]+.3,at[4],P1,.42);drone(at[3],at[4],.32)
phrase(at[4],at[5],P2,.5,.8,12);drone(at[4],at[5],.2,(50,57,62))
drone(at[5],at[6],.34,(38,45,50,54));phrase(at[5]+1,at[6],P1,.35,1.3)
drums(at[6],at[7]-.2,.5,96,True);phrase(at[6],at[7],P2,.5,.9);drone(at[6],at[7],.18)
for t0,c in((at[7],(38,50,57,62,66)),(at[7]+L[7]/2,(43,50,55,62,67))):add(M,t0,choir(c,L[7]/2+.5),.8)
drums(at[7],at[8],.8,96,True)
for i in range(4):add(M,at[7]+i*L[7]/4,dum(1.3),1)
drone(at[8],at[8]+3,.35,(38,39))                      # tension, then nothing until he speaks
phrase(at[8]+6.0,at[9],[(0,0),(1.2,4)],.45,1.1)
drums(at[9]+3.2,at[10]-.4,.5,96);phrase(at[9]+.2,at[10],P1,.5,.9);drone(at[9],at[10],.36,(38,50,57,62))
phrase(at[10]+.2,at[11],P2,.38,1.25)
add(M,at[11]+3.1,choir((50,57,62,66),at[12]-at[11]-2.4),.6)
drone(at[12],at[12]+5,.35,(38,50,57));add(M,at[12]+4.9,choir((38,50,57,62,66,69),L[12]-4.9+1),.95);drums(at[12]+4.9,at[13],.7,92,True);phrase(at[12]+.2,at[12]+4.6,P1,.42,1.1)
add(M,at[13],dum(1.4),1.1);add(M,at[13],choir((38,50,57,62),L[13]-.2),.6)
for a,i in((.3,7),(.9,5),(1.4,4),(2,1),(2.6,0)):add(M,at[13]+a,oud(H[i],2),.55)
# effects
def bed(t0,d,lo,hi,g): n=int(d*SR);add(X,t0,band(n,lo,hi)*np.minimum(1,np.minimum(np.arange(n),n-np.arange(n))/(SR*.7)),g)
bed(at[1],L[1],120,700,.16);bed(at[3],L[3],90,1500,.42);bed(at[3]+5.1,L[3]-5.1,300,5000,.3);bed(at[4]+.7,L[4]-.7,700,5000,.13);bed(at[6],L[6],100,600,.2);bed(at[7],L[7],250,1200,.18);bed(at[12],L[12],120,700,.13)
for i in range(6):add(X,at[2]+1+i*.75,bellt((74,75,78,79,81,86)[i],1.8),.16)
bed(at[8],3.1,40,220,.6);add(X,at[8]+1,knock(70,.4),.7);add(X,at[8]+1.9,knock(60,.4),.8)
n=int(3.2*SR);add(X,at[8]+3,band(n,30,900)*np.exp(-np.linspace(0,4.2,n)),1.5);add(X,at[8]+3,dum(2),1.4)
for i in range(16):add(X,at[8]+3+i*.11,knock(R.uniform(50,120),.25),R.uniform(.3,.8))
bed(at[8]+3.3,3.0,150,2500,.4);bed(at[8]+5.6,L[8]-5.6,150,600,.07)
bed(at[9],3,50,300,.35)
for h in(.5,.95,1.4,1.85,2.3,2.75):
    t=tt(.5);add(X,at[11]+h,sum(np.sin(2*np.pi*f*t)*np.exp(-t*r) for f,r in((2730,16),(4310,24),(6120,34)))*.4+knock(240,.5)[:len(t)]*.5,.6)
add(X,at[11]+3.2,whoosh(1.6,300,5000),.3);add(X,at[11]+3.2,bellt(74,3),.3)
k.finish()
