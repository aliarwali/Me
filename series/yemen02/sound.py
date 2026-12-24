"""Score and effects for film 2."""
import sys,os
D=os.path.dirname(os.path.abspath(__file__));R0=os.path.dirname(D);sys.path[:0]=[R0,R0+'/yemen']
from score import *
import numpy as np
TL,at,END,M,X=begin(D);L={x['id']:x['dur'] for x in TL}
Q=[(0,4),(.75,5),(1,4),(1.5,3),(2.5,4),(3,7),(4,6),(4.5,5),(5,4),(6,3)]   # the queen's theme
# music
drone(at[1],at[2],.3,(38,45));
for a in(.5,1.1,1.7,2.3,2.9,3.4):add(M,at[1]+a+.33,dum(1.2),.9)
add(M,at[2],choir((38,50,57,62,66),L[2]+.4),.75);phrase(at[2]+.9,at[3],Q,.5,.95)
phrase(at[3]+.2,at[4],P2,.5,.95);drums(at[3],at[4]-.3,.35);drone(at[3],at[4],.3,(38,50,57))
add(M,at[4],choir((43,50,55,62,67),L[4]+.3),.75)
phrase(at[5]+.2,at[6],Q,.42,1.1,12);drone(at[5],at[6],.18,(50,57))
drums(at[6],at[7]-.2,.75,88,True);drone(at[6],at[7],.35,(38,45))
drone(at[7],at[8],.5,(38,39,45));
for i in range(9):add(M,at[7]+i*.78,dum(1),.5+.05*i)
drone(at[8],at[9],.55,(38,41,45,50));phrase(at[8]+1.2,at[9],[(0,5),(1,4),(2,3),(3,1),(4,0)],.4,1.2)
drums(at[9],at[9]+2.8,.5,100,True);phrase(at[9],at[9]+3,P1,.45,.8);phrase(at[9]+3.3,at[10],[(0,3),(1,2),(2,1),(3,0)],.42,1)
phrase(at[10]+.3,at[11],Q,.5,1.15);drone(at[10],at[11],.3,(38,45,50));drums(at[10]+4.5,at[11],.35,76)
drone(at[11],at[12]+.4,.4,(50,57,62,63))                       # suspense; her answer comes over near silence
add(M,at[12]+3.0,choir((38,50,57,62,66),L[12]-3.0+.5),.6)
phrase(at[13]+.2,at[14],Q,.4,1.0,12);drone(at[13],at[14],.2,(50,57,62))
drone(at[14],at[14]+3.4,.3,(38,45));add(M,at[14]+3.2,choir((38,50,57,62,66,69),L[14]-3.2+.6),.95)
phrase(at[15]+.2,at[15]+3.6,P1,.42,1.1);add(M,at[15]+3.6,choir((38,50,57,62,66),L[15]-3.6+.5),.9);drums(at[15]+3.7,at[16],.65,92,True)
add(M,at[16],dum(1.4),1.1);add(M,at[16],choir((38,50,57,62),L[16]-.2),.6)
for a,i in((.3,7),(.9,5),(1.4,4),(2,1),(2.6,0)):add(M,at[16]+a,oud(H[i],2),.55)
# effects
def steel(d=1.4):
    t=tt(d);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*r) for f,r in((2130,5),(3370,7),(5210,10)))/3
def chirp():
    x=np.zeros(int(1.3*SR))
    for i in range(3):
        t=tt(.15);n=np.sin(2*np.pi*560*t)*np.sin(np.pi*t/.15)**2;a=int(i*.24*SR);x[a:a+len(n)]+=n   # the hoopoe's "hoop-hoop-hoop"
    return x
for a in(.5,1.1,1.7,2.3,2.9,3.4):add(X,at[1]+a,whoosh(.35,600,6000),.35);add(X,at[1]+a+.33,steel(),.3)
bed(at[1],L[1],100,600,.18);bed(at[4],L[4],120,600,.14)
for i in range(16):add(X,at[5]+.2+i*.14+i*.02,whoosh(.13,200,1500),.22)
add(X,at[5]+.7,chirp(),.4);add(X,at[5]+3.2,whoosh(1.4,500,3500),.25);add(X,at[5]+4.7,bellt(78,2),.25);add(X,at[16]+.8,chirp(),.35)
for i in range(4):add(X,at[6]+1.8+i*.1,steel(1),.24)
def fire(t0,d,g):
    bed(t0,d,60,900,g)
    for _ in range(int(d*14)):add(X,t0+R.uniform(0,d-.1),tek()*R.uniform(.2,1),g*.7)
fire(at[7],L[7],.25);fire(at[8],L[8],.5)
bed(at[9],L[9],120,700,.18);bed(at[10],L[10],100,500,.2)
for i in range(5):add(X,at[9]+.2+i*.55,bellt(86+(i%2)*2,.5),.1)
for i in range(6):add(X,at[9]+3.8+i*.6,bellt(86+(i%2)*2,.5),.08)
for i in range(12):add(X,at[10]+.3+i*.7,bellt(81+(i%2)*2,.6),.07)
add(X,at[11]+.7,whoosh(1.2,300,5000),.35);add(X,at[11]+1.6,bellt(74,3),.3)
bed(at[13],L[13],500,4000,.1)
for i in range(8):add(X,at[13]+.4+i*.8,bellt(86+[0,3,5,2][i%4],1.4),.1)
bed(at[14],L[14],90,450,.15);add(X,at[14]+3.2,bellt(74,3),.3)
k.finish()
