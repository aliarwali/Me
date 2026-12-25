"""Score and effects for film 4."""
import sys,os
D=os.path.dirname(os.path.abspath(__file__));R0=os.path.dirname(D);sys.path[:0]=[R0,R0+'/yemen']
from score import *
import numpy as np
TL,at,END,M,X=begin(D);L={x['id']:x['dur'] for x in TL};at[16]=END
T=[(0,0),(.75,2),(1,3),(1.75,4),(2.75,3),(3.25,2),(3.75,3),(4.25,1),(5.25,0)]          # the king's theme
def horn(m,d,g=1):
    t=tt(d);f=hz(m)*(1+.003*np.sin(2*np.pi*5*t)*np.minimum(1,t));e=np.minimum(1,t/.12)*np.minimum(1,(d-t)/.35);ph=2*np.pi*np.cumsum(f)/SR;return g*e*sum(np.sin(ph*h)*np.exp(-.34*h)*(1-np.exp(-t*(14/h+3))) for h in range(1,11))/2.2
def strings(ms,d,g=1):
    """Bowed ensemble: detuned saws through a soft roll-off, slow swell."""
    t=tt(d);x=np.zeros(len(t));e=np.minimum(1,t/1.4)*np.minimum(1,(d-t)/1.1)
    for m in ms:
        for c,q in((.9965,.3),(1,1.7),(1.0038,3.1)):
            f=hz(m)*c;ph=2*np.pi*f*t+.18*np.sin(2*np.pi*5.2*t+q)*np.minimum(1,t/1.5)+q
            for h in range(1,12):
                if f*h<7000:x+=np.sin(h*ph)/h/(1+(f*h/1700)**2)
    return g*x*e/np.abs(x).max()
def boom(g=1):
    t=tt(2.2);return g*np.sin(2*np.pi*(41*t+16*(1-np.exp(-t*9))))*np.exp(-t*2.1)
def march(t0,t1,g=.7,b=.55):
    t=t0;i=0
    while t<t1-.1:
        add(M,t,dum(1.2),g*(1.15 if i%4==0 else .75))
        if i%4==3:add(M,t+b/2,tek(),g*.6)
        add(X,t,band(int(.16*SR),150,1300)*np.exp(-tt(.16)[:int(.16*SR)]*24),.30);t+=b;i+=1
def fires(i,g=.1):
    bed(at[i],L[i],120,700,g);
    for _ in range(int(L[i]*7)):add(X,at[i]+R.uniform(0,L[i]-.1),band(int(.02*SR),1500,8000)*np.exp(-tt(.02)[:int(.02*SR)]*200),R.uniform(.08,.35))
def chisel(t,g=.4): add(X,t,bellt(97,.35),g*.35);add(X,t,knock(900,.05),g)
# 1-3 the rock
add(M,at[1]+.2,boom(),.9);add(M,at[1],strings((38,45,50),L[1]+.6),.55);add(M,at[1]+1.2,horn(50,2.2),.35);add(M,at[1]+3.6,horn(57,3),.35);phrase(at[1]+4,at[2],T,.3,1.1);fires(1);bed(at[1],L[1],80,500,.18)
for t in np.arange(.5,L[1]-.2,.62):chisel(at[1]+t,.35)
fires(2);drone(at[2],at[3],.25,(38,45,51));chisel(at[2]+.05,.7);chisel(at[2]+.28,.6)
fires(3);add(M,at[3],strings((38,45,50,54),L[3]+.3),.5);add(M,at[3]+.4,boom(),.9);add(M,at[3]+2.05,boom(),.9);add(M,at[3]+2.1,horn(50,1.6),.45);add(M,at[3]+3.8,horn(57,2),.5)
# 4 Zafar and the title
add(M,at[4],boom(),1.2);add(M,at[4],choir((38,50,57,62,66),4.2),.95);add(M,at[4],strings((38,45,50,54,57),L[4]+.4),.7);phrase(at[4]+.4,at[5],T,.5,1.0,12);add(M,at[4]+.2,horn(57,1.3),.4);add(M,at[4]+1.5,horn(62,2.2),.45);bed(at[4],L[4],300,1800,.16);drums(at[4]+3,at[5]-.2,.4,84)
# 5 the march
march(at[5],at[6]-.15,.95);add(M,at[5],strings((38,45,50,51),L[5]+.2),.75)
for a,m,d in((.3,50,1),(1.4,57,1.6),(3.2,55,1),(4.3,58,1),(5.3,57,1.6)):add(M,at[5]+a,horn(m,d),.6)
bed(at[5],L[5],120,900,.3)
# 6 sleepless
fires(6,.08);add(M,at[6],strings((50,53,57),L[6]+.4),.3);phrase(at[6]+.3,at[7],[(0,4),(1,3),(2.2,2),(3.2,1),(4.4,0)],.4,1.0)
# 7-9 Mecca at night
add(M,at[7],strings((38,45,50),L[7]+.4),.45);add(M,at[7]+.1,boom(),.7);bed(at[7],L[7],150,800,.22);phrase(at[7]+1,at[8],P2,.3,1.1)
fires(8,.07);drone(at[8],at[9],.35,(50,57));add(M,at[8]+.2,strings((62,66,69),L[8]),.16)
add(M,at[9],choir((50,57,62,66),L[9]+.6),.7);add(M,at[9],strings((38,45,50,54),L[9]+.4),.5);bed(at[9],L[9],200,900,.18);phrase(at[9]+.6,at[10],T,.36,1.15,12)
# 10-11 the cloth
add(M,at[10],strings((43,50,55,59,62),L[10]*.55+.6),.75);add(M,at[10]+L[10]*.55,strings((38,45,50,54,57,62),L[10]*.45+.6),.85);add(M,at[10]+.6,choir((43,55,62,67,71),L[10]-.4),.9);add(M,at[10]+.7,boom(),.9);add(X,at[10]+.6,whoosh(2.6,200,2600),.9);add(X,at[10]+1.6,whoosh(2.2,150,1500),.7);phrase(at[10]+.7,at[11],T,.5,.95,12);drums(at[10]+1.0,at[11],.55,92,True)
add(M,at[11],choir((50,57,62,66,69),L[11]+.4),.8);add(M,at[11],strings((38,45,50,54,57),L[11]+.3),.6);phrase(at[11]+.2,at[12],T,.42,1.05);bed(at[11],L[11],300,1600,.14)
# 12-15 what remains
bed(at[12],L[12],200,1700,.55);add(M,at[12]+.3,boom(),.8);phrase(at[12]+1.0,at[13],[(0,4),(1.3,3),(2.6,2),(3.9,1),(5,0)],.4,1.0);drone(at[12],at[13],.22,(38,45))
bed(at[13],L[13],200,1500,.3);drone(at[13],at[15],.3,(45,50,57));add(M,at[14],strings((50,54,57),L[14]+.6),.35);chisel(at[14]+.1,.6);phrase(at[14]+.2,at[15],T,.35,1.0,12)
add(M,at[15],boom(),1.1);add(M,at[15],choir((38,50,57,62,66,69),L[15]),1.0);add(M,at[15],strings((38,45,50,54,57,62),L[15]),.8);add(M,at[15]+.5,horn(57,1.2),.4);add(M,at[15]+1.7,horn(62,2.6),.45)
for a,i in((.3,7),(.9,5),(1.4,4),(2,2),(2.7,0)):add(M,at[15]+a+1.6,oud(H[i],2),.5)
k.finish()
