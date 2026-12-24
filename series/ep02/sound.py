"""Episode 2 music and effects."""
import sys,os
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.dirname(D))
import soundkit as k
from soundkit import *
TL,at,END=k.start(D);M,X=k.music,k.fx
play(at[1],at[4],(F,Dm,Gm,C),'soft');play(at[4],at[6],(Dm,A,F,C),'fun');play(at[6],at[8],(Bb,F,Gm,C),'soft')
add(M,at[8],pad((45,52,57,61),TL[7]['dur']),.35)
play(at[10],at[11],(F,C),'fun');play(at[11],at[12],(Bb,C,F),'soft');play(at[12],at[12]+2.1,(F,C),'big')
add(M,at[12]+2.2,pad((38,45),2.4),.35);add(M,at[12]+2.2,bellt(74,3),.35);add(M,at[12]+2.2,bellt(68,3),.22);play(at[13],END-.6,(F,),'fun');add(M,END-1.4,pad(F,1.4),.25)
add(X,at[1],snore(),.5)
add(X,at[2]+.1,whoosh(.6,400,3500),.4);add(X,at[2]+.7,snore(1.3),.18);add(X,at[3]+TL[2]['dur']-1.1,snore(1.1),.4)
add(X,at[5],snore(),.28);add(X,at[5]+2.2,snore(),.15)
add(X,at[8]+.25,whoosh(.6,400,3000),.35)
add(X,at[9],ring(TL[8]['dur']),.62);add(X,at[9],knock(80,.3),.9)
for i in range(9):add(X,at[9]+i*.29,knock(R.uniform(90,150),.12),.4)
add(X,at[10]+.12,whoosh(.4,500,4000),.45);add(X,at[10]+.95,knock(130,.15),.5);add(X,at[11]+.95,knock(160,.12),.4);add(X,at[11]+1.0,bellt(84,1),.15);add(X,at[11]+TL[10]['dur']-1,snore(1),.15)
# train leaving: whistle, wheels and rumble
t=tt(1.1);add(X,at[12],(np.sin(2*np.pi*587*t)+np.sin(2*np.pi*740*t)+.7*np.sin(2*np.pi*880*t))*np.sin(np.pi*t/1.1)**.6/3,.3)
n=int(3.6*SR);add(X,at[12]+.1,band(n,40,500)*np.sin(np.pi*np.linspace(0,1,n))**.5,.35)
for i in range(14):
    for d in(0,.09):add(X,at[12]+.2+i*.25+d,knock(95,.08),.4)
add(X,at[13]+.05,bellt(91,1.6),.22)
k.finish()
