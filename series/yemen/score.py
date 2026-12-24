"""Oud, frame drum and choir shared by the Yemen films. begin(episode_dir) first, then play into its music and effects tracks."""
import soundkit as k
from soundkit import *
def begin(ep):
    global M,X
    r=k.start(ep);M,X=k.music,k.fx;return r[0],r[1],r[2],M,X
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
def bed(t0,d,lo,hi,g): n=int(d*SR);add(X,t0,band(n,lo,hi)*np.minimum(1,np.minimum(np.arange(n),n-np.arange(n))/(SR*.7)),g)
