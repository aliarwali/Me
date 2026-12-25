"""Shared layer helpers and the film.json writer used by episodes 2 onwards."""
import os,json,wave
import numpy as np
import rig
from rig import *
rig.RAIN=False
FPS=24
def svg(c,b,k): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{b[0]} {b[1]} {b[2]} {b[3]}" width="{round(b[2]*k)}" height="{round(b[3]*k)}">{DEFS}{c}</svg>'
FULL=(0,0,1080,1920)
def flat(*c,fx=None,k=1.25): return dict(imgs={'a':svg(''.join(c),FULL,k)},b=FULL,x=540,y=960,s=1,r=0,p=(540,960),fx=fx)
def lay(states,b,p,x,y,s=1,r=0,fx=None,pick=None,mouth=None): return dict(imgs={k:svg(v,b,min(s*1.25,4)) for k,v in states.items()},b=b,x=x,y=y,s=s,r=r,p=p,fx=fx,pick=pick,mouth=mouth)
def talkers(fn,rest,mid,wide,blink=True):
    o={'0':fn(mouth=rest),'1':fn(mouth=mid),'2':fn(mouth=wide)}
    if blink:o.update({k+'b':fn(mouth=m,blink=True) for k,m in(('0',rest),('1',mid),('2',wide))})
    return o
def Zain(x,y,s=1,r=0,line=None,fx='({r:Math.sin(t*1.7)*.8,sy:1+Math.sin(t*2.4)*.004})',rest='soft',**k): return lay(talkers(lambda **m:zain(**{**k,**m}),rest,'talk','open'),(50,630,700,1480),(370,1500),x,y+300*s,s,r,fx,mouth=line)
def Farda(x,y,s=1,r=0,line=None,rest='dry',mid='talk',wide='talk',fx='({r:Math.sin(t*2+1)*1.2,sy:1+e*.05})',lids=0): return lay(talkers(lambda mouth:farda(mouth,lids),rest,mid,wide,False),(600,1090,400,560),(795,1600),x,y,s,r,fx,mouth=line)
def Shut(x,y,s=1,r=0,line=None,fx=None,rest='sad',**k): return lay(talkers(lambda **m:shamsa_shut(**{**k,**m}),rest,'o','wide'),(-160,-400,320,720),(0,300),x,y+300*s,s,r,fx,mouth=line)
def Open(x,y,s=1,r=0,line=None,fx=None,rest='smile',pick=None,**k): return lay(talkers(lambda **m:shamsa(**{**k,**m}),rest,'o','wide'),(-250,-260,500,600),(0,0),x,y,s,r,fx,pick,line)
def Rain(n,box=(0,0,1080,1920),win=None,speed=1500,w=3): return dict(rain=n,box=box,win=win,speed=speed,w=w)
WIN=dict(rain=60,box=(80,120,490,650),win=(1,0,0),speed=900,w=3)
vig=lambda o=1:flat(f'<rect width="1080" height="1920" fill="url(#vig)" opacity="{o}"/>',k=.5)
G=lambda x,y,r,o,fx=None:dict(flat(glow(x,y,r,o),k=.5),fx=fx)
D1=(-190,-90,380,300)
def Dr(part,x,y,s=1,lit=True,fx=None): return lay({'a':open_drawer(0,0,1,lit,'',part)},D1,(0,95),x,y+95*s,s,0,fx)

def chunks(t,a,b):
    """Splits a subtitle at ' / ' into parts shown one after another, timed by length."""
    P=t.split(' / ');n=sum(map(len,P));o=[]
    for p in P:e=a+(b-a)*len(p)/n;o.append(dict(t=p,a=a,b=e));n-=len(p);a=e
    return o
def write(D,S,SUB,title):
    """S: shots (see ep02/scenes.py). Times come from the audio files, so replacing a voice re-times the film."""
    def au(k):
        with wave.open(f'{D}/audio/{k}.wav') as w:return np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768,w.getframerate()
    t0=0;out=[];tl=[]
    for s in S:
        A={k:(a,)+au(k) for k,a in s['lines']};end=max((a+len(x)/sr for a,x,sr in A.values()),default=0);n=round((s.get('dur') or end+s['tail'])*FPS);env={}
        for k,(a,x,sr) in A.items():
            h=sr//FPS;r=np.array([np.sqrt((x[i:i+h]**2).mean()+1e-12) for i in range(0,len(x),h)]);r=r/np.percentile(r,92);e=np.zeros(n);i=round(a*FPS);m=min(len(r),n-i);e[i:i+m]=np.clip(r[:m],0,1);env[k]=[round(float(v),3) for v in e]
        if len(A)>1:env['+'.join(A)]=[max(v) for v in zip(*(env[k] for k in A))]
        out.append(dict(id=s['id'],n=n,main=s.get('main'),fi=s.get('fi',0),fo=s.get('fo',0),layers=s['layers'],cam=s['cam'],env=env,title=title if s.get('title') else None,suby=s.get('suby',1590),**{k:s[k] for k in('look','ty','tsub','tsize','tin','tout','caps','font','tfont') if k in s},subs=[c for k,(a,x,sr) in A.items() for c in chunks(SUB[k],a-.05,a+len(x)/sr+.25)]))
        tl.append(dict(id=s['id'],start=t0/FPS,dur=n/FPS,lines=s['lines']));t0+=n
    os.makedirs(D+'/build',exist_ok=True);json.dump(out,open(D+'/build/film.json','w'));json.dump(tl,open(D+'/build/timeline.json','w'))
    print('total',round(t0/FPS,2),[(x['id'],round(x['start'],2)) for x in tl])
