"""Score and effects for film 3."""
import sys,os
D=os.path.dirname(os.path.abspath(__file__));R0=os.path.dirname(D);sys.path[:0]=[R0,R0+'/yemen']
from score import *
import numpy as np
TL,at,END,M,X=begin(D);L={x['id']:x['dur'] for x in TL}
T=[(0,0),(.5,1),(1,2),(1.75,3),(2.5,2),(3,4),(4,3),(4.5,2),(5,1),(5.75,0)]     # the road theme
def horn(m,d,g=1):
    t=tt(d);f=hz(m);e=np.minimum(1,t/.09)*np.minimum(1,(d-t)/.25);return g*e*sum(np.sin(2*np.pi*f*h*t)*np.exp(-.32*h)*(1-np.exp(-t*(14/h+3))) for h in range(1,11))/2.2
def march(t0,t1,g=.7):
    t=t0;i=0
    while t<t1-.1:
        add(M,t,dum(1.2),g*(1.1 if i%4==0 else .75))
        if i%4==3:add(M,t+.27,tek(),g*.6)
        add(X,t,knock(R.uniform(110,170),.09),.35);t+=.55;i+=1
# music
phrase(at[1]+.4,at[2],T,.5,1.2);drone(at[1],at[2],.2)
drone(at[2],at[3],.45,(38,45,50));add(M,at[2]+.8,horn(50,1.5),.5);add(M,at[2]+2.4,horn(57,2.2),.5);march(at[2]+.8,at[3],.5)
phrase(at[3]+.2,at[4],T,.5,1.05,12);drone(at[3],at[4],.2,(50,57))
drone(at[4],at[5],.5,(38,39,45));phrase(at[4]+1,at[5],[(0,1),(1,0),(1.5,1),(2,3),(3,1),(4,0)],.35,1.1)
drums(at[5],at[6]-.2,.6,84);phrase(at[5]+.2,at[6],P1,.45,1);drone(at[5],at[6],.25)
drums(at[6],at[7]-.2,.75,108,True);phrase(at[6],at[7],T,.55,.75,12);drone(at[6],at[7],.2,(50,57,62))
phrase(at[7]+.2,at[8],T,.42,1.2);drone(at[7],at[8],.4,(38,45,50,57));drums(at[7],at[8],.25,72)
add(M,at[8],choir((43,50,55,62),L[8]+.4),.75);phrase(at[8]+.2,at[9],P2,.45,.9,12)
add(M,at[9],choir((38,50,57,62,66),L[9]/2+.5),.8);add(M,at[9]+L[9]/2,choir((43,50,55,62,67),L[9]/2+.5),.8)
drone(at[10],at[11],.5,(38,45));add(M,at[10]+.3,horn(45,1.6),.55);add(M,at[10]+3.0,horn(50,1.2),.6);add(M,at[10]+4.3,horn(57,2.4),.65);march(at[10]+2.9,at[11],.8)
march(at[11],at[12]-.2,.55);drone(at[11],at[12],.45,(38,39,45,50))
drone(at[12],at[13],.5,(38,45,50,57));drums(at[12]+2.2,at[13],.8,96,True)
phrase(at[13]+.4,at[14],[(0,4),(1,3),(2,2),(3,1),(4,0)],.42,1.1)
phrase(at[14]+.2,at[14]+3.9,T,.45,1.1);add(M,at[14]+4,choir((38,50,57,62,66,69),L[14]-4+.6),.95);drums(at[14]+4,at[15],.6,92,True)
add(M,at[15],dum(1.4),1.1);add(M,at[15],choir((38,50,57,62),L[15]-.2),.6)
for a,i in((.3,7),(.9,5),(1.4,4),(2,1),(2.6,0)):add(M,at[15]+a,oud(H[i],2),.55)
# effects
bed(at[1],L[1],100,500,.14);add(X,at[1]+.3,bellt(86,2.4),.2)
n=int(.35*SR);add(X,at[3]+4.0,band(n,1500,7000)*np.exp(-tt(.35)[:n]*12),.35)                      # the cut
for i in range(3):add(X,at[3]+4.2+.42+i*2.38+1.0,bellt(88-i*2,1.2),.22)
for i in range(22):add(X,at[4]+.3+i*.4,whoosh(.3,180,1100),.22)
for i in range(4):add(X,at[4]+1+i*2.2,band(int(.9*SR),3500,9000)*np.sin(np.pi*np.linspace(0,1,int(.9*SR))),.14)   # hiss
for i in range(14):add(X,at[5]+.3+i*.8,bellt(81+(i%2)*2,.6),.07)
for i in range(65):add(X,at[6]+.9+i*.062,knock(420+i*7,.05),.3)
add(X,at[6]+.9+65*.062,bellt(86,2),.3)
bed(at[7],L[7],200,1300,.4);bed(at[8],L[8],80,900,.4);bed(at[8],L[8],600,3000,.12)
for i in range(4):add(X,at[8]+.5+i*1.6,whoosh(1.5,200,1500),.3)
bed(at[9],L[9],150,700,.14);bed(at[11],L[11],180,1400,.3);bed(at[12],L[12],100,600,.2);bed(at[13],L[13],200,1500,.45);bed(at[14],L[14],100,500,.12)
k.finish()
