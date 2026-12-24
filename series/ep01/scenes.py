"""Describes the animated layers of episode 1 and writes build/film.json for animate.js."""
import sys,os,json,wave
import numpy as np
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.dirname(D))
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
def ln(k):
    with wave.open(f'{D}/audio/{k}.wav') as w:return w.getnframes()/w.getframerate()
SUB={'01':'لا تفتح هذا الدرج يا زين!','02':'إنها مجرد مظلة!','03':'هنا نعيد الأشياء الضائعة|إلى أصحابها.','04':'صاحبي فوق...|لكنها تمطر!','05':'مظلة تخاف المطر؟|شيء رائع حقًا.','06':'لقد طارت بي الريح...|فتركني.','07':'لم يتركك أبدًا.|ما زال يبحث عنك.','08':'إنه... مبلل!','10':'تأخرتِ يا شمسة،|يا عنيدة.','11a':'ومن ينتظرك أنت؟','11b':'لا أحد.|أنا جورب مستقل.','12':'مستحيل.'}
K=.62
rattle='((u)=>({x:Math.sin(t*63)*7*u,y:Math.sin(t*87)*4*u,r:Math.sin(t*71)*1.6*u}))(Math.max(0,Math.sin(t*2.6+.6))**2+.15)'
tremble='({x:Math.sin(t*55)*3.2,r:Math.sin(t*2)*1.2})'
pop='((q)=>({y:q<1?(1-q)*430-Math.sin(q*Math.PI)*150:Math.sin((t-.9)*3)*9,s:.45+.55*Math.min(1,q*1.15),r:q<1?(1-q)*-30:Math.sin(t*2.3)*3}))(Math.min(1,Math.max(0,(t-.15)/.6)))'
wall3=[g(office(False),x,y,K) for x in(-672,233,888) for y in(0,1230)]
S=[
 dict(id=1,lines=[('01',.9)],tail=.45,cam='({z:1.03+.14*q,x:540-10*q,y:980-40*q})',layers=[flat(office()),WIN,G(790,830,520,1,'({o:.75+.25*Math.sin(t*17)})'),Dr('back',790,800,fx=rattle),Dr('front',790,800,fx=rattle),flat(dust(790,800),fx='({y:-t*14,o:.8+.2*Math.sin(t*5)})'),flat(desk(),books(),g(bell(),190,60),suitcase()),Farda(400,1680,1.25,-9,'01','scream','talk','scream',fx='({r:-5*Math.max(0,Math.sin(t*2.6+.6))+Math.sin(t*3),x:Math.sin(t*40)*2,sy:1+e*.06})'),vig()]),
 dict(id=2,lines=[('02',1.25)],tail=.5,cam='({z:1.02+.05*q,x:560,y:940})',layers=[flat(office()),WIN,G(810,680,600,1,'({s:t<.2?.3+t*3.5:1,o:.85+.15*Math.sin(t*9)})'),Dr('back',810,765),Open(800,455,1,13,fx=pop,rest='o'),Dr('front',810,765),flat(dust(810,600,60),fx='({y:-t*18})'),Zain(370,1200,1,0,'02',arm=True,fx='({r:Math.sin(t*1.7)*1-(t<.5?3*(1-t*2):0),y:t>.2&&t<.6?-22*Math.sin((t-.2)/.4*Math.PI):0})',rest='open'),flat(desk(),books(),bell()),Farda(795,1600,1,0,None,'scream',fx='({r:Math.sin(t*3)*2,x:Math.sin(t*38)*1.6})'),flat(suitcase()),vig()]),
 dict(id=3,lines=[('03',.7)],tail=.5,cam='({z:1.75-.73*q,x:540,y:1420-450*q})',layers=[flat('<rect width="1080" height="1920" fill="url(#wall)"/>',*wall3,g('<rect y="10" width="528" height="744" fill="url(#wall)"/>'+window(),233,0,K),k=1.8),dict(WIN,win=(K,233,0),rain=45),flat(lamp(150,1690),k=1.8),dict(Zain(540,1530,.5,0,'03',look=(0,0),tilt=0,rest='smile')),flat(desk(1688),g(books(),70,330,.85),g(bell(),560,1830,.6,0,560,1730),k=1.8),Farda(800,1745,.5,0,lids=.4),Shut(965,1640,.42,fx=tremble),flat(dust(560,1200,50),fx='({y:-t*10})'),vig(.9)]),
 dict(id=4,lines=[('04',.6)],tail=.45,cam='({z:1.03+.1*q,x:555,y:1010+40*q})',layers=[flat(office()),WIN,flat(lamp(840,1545),desk(),g(suitcase(),-660,-40)),Shut(570,1250,1.45,0,'04',tremble,look=(-14,-16)),vig()]),
 dict(id=5,lines=[('05',.5)],tail=.5,cam='({z:1.04+.08*q,x:575,y:1130})',layers=[flat(office(False),dim(.3),lamp(130,1600),desk(1600),g(bell(),-330,60)),Farda(600,1790,1.75,3,'05',lids=.5,fx='({r:-3+5*Math.min(1,t/1.2)+Math.sin(t*1.6)*1.2,sy:1+e*.045})'),vig()]),
 dict(id=6,lines=[('06',.7)],tail=.6,cam='({z:1.05+.14*q,x:560,y:1180})',layers=[flat(office(False),dim(.25),lamp(70,1545)),Zain(330,1290,1,4,brow='kind',look=(17,8),fx='({r:2*Math.min(1,t)+Math.sin(t*1.4)*.6})'),flat(desk(),g(bell(),-330,60)),Shut(790,1330,1.12,5,'06','({r:Math.sin(t*1.8)*2-2,x:Math.sin(t*50)*1.2})',look=(-8,16)),vig()]),
 dict(id=7,lines=[('07',.6)],tail=.5,cam='({z:1.03+.05*q,x:530+25*q,y:1000})',layers=[flat(platform(),bench()),Rain(110,speed=1300),lay({'a':nouri('search','brow')},(-290,-900,580,950),(0,0),470,1440,.68,0,'({x:130*q,y:-Math.abs(Math.sin(t*5))*7,r:Math.sin(t*5)*1.4})'),Zain(230,1660,.98,0,'07',brow='kind',look=(17,-12)),Shut(790,1720,1.1,-4,fx='({r:Math.sin(t*1.8)*2})',rest='o',look=(-10,-14)),Rain(45,speed=2100,w=5),vig()]),
 dict(id=8,lines=[('08',.7)],tail=.7,cam='({z:1+.13*q,x:540,y:960})',layers=[flat('<rect width="1080" height="1920" fill="#d8920f"/>'),Shut(540,1230,4.1,0,'08','({x:Math.sin(t*45)*3*(1-q)})',look=(0,-4),brow='brave',rest='o'),Rain(45,speed=1700,w=7),vig()]),
 dict(id=9,lines=[],dur=4.0,cam='({z:1.1-.08*q,x:540+Math.sin(t*9)*5,y:960+Math.sin(t*11)*6})',layers=[flat(platform(),dim(.2)),Rain(130,speed=1900,w=4),G(540,760,640,.9,'({o:t<1?.1:Math.min(1,.1+(t-1)*2)})'),flat(''.join(f'<path d="{d}" stroke="#e8f7fb" stroke-opacity=".7" stroke-width="12" fill="none" stroke-linecap="round"/>' for d in('M40 1230Q260 1140 420 1190T700 1120','M110 1360Q360 1260 600 1310T1010 1190','M60 560Q170 500 230 580T400 520')),fx='({x:((t*900)%1900)-950,o:.8})'),
   dict(Shut(300,1330,1.2,0,fx='((j)=>({x:t*130,y:-Math.sin(Math.min(1,j)*Math.PI/2)*560*(t>.45?1:0)-(t<.45?Math.abs(Math.sin(t*7))*30:0),r:j*22,o:t<1?1:0}))(Math.max(0,(t-.45)/.55))',rest='o',look=(8,-10),brow='brave')),
   Open(560,800,1.75,-12,fx='((j)=>({s:j<.18?.55+j*3:1+.09*Math.exp(-(j-.18)*5)*Math.cos(j*20),x:-130*Math.max(0,1-j)+Math.sin(j*2.1)*130,y:Math.cos(j*2.4)*60-60,r:Math.sin(j*2.1)*11,o:t<1?0:1}))(t-1)',look=(8,-10),brow='brave'),Rain(35,speed=2300,w=6),vig()]),
 dict(id=10,lines=[('10',1.5)],tail=.7,cam='({z:1.12-.1*q,x:560,y:1010})',layers=[flat(platform(),bench(170,1420)),Rain(120,speed=1300),G(600,820,580,.9,'({o:Math.min(1,.3+t*.6)})'),lay({'s':nouri('search','up'),'0':nouri('smile','up'),'1':nouri('smile','up',1),'2':nouri('smile','up',2)},(-290,-900,580,950),(0,0),470,1690,1.12,0,'({r:Math.sin(t*1.6)*.7,sy:1+Math.sin(t*2.2)*.004})',pick="t<1.05?'s':null",mouth='10'),
   Open(700,560,1.75,-4,fx='((j)=>({y:-620*(1-j)*(1-j),x:Math.sin(t*3)*70*(1-j),r:(j<1?Math.sin(t*6)*9*(1-j):Math.sin(t*1.6)*1)}))(Math.min(1,t/1))',look=(-10,12),brow='happy'),flat('<g transform="translate(706 970)"><circle r="38" fill="url(#skin)" stroke="#75402a" stroke-width="6"/><path d="M-20 -12h34M-20 4h34" stroke="#75402a" stroke-width="4"/></g>',fx='({r:Math.sin(t*1.6)*.35})'),vig()]),
 dict(id=11,lines=[('11a',.5),('11b',2.75)],tail=.6,cam='({z:1.04+.1*q,x:540+60*q,y:1130})',layers=[flat(office(),dim(.5),lamp(110,1545)),dict(WIN,rain=45),Zain(350,1290,.95,0,'11a',brow='kind',look=(18,4)),flat(desk(),g(bell(),-60,70)),Farda(790,1690,1.12,4,'11b',lids=.35,fx='({r:t>2.3?6*Math.min(1,(t-2.3)*3)+Math.sin(t*1.5):Math.sin(t*1.5),sy:1+e*.05})'),vig()]),
 dict(id=12,lines=[('12',2.5)],tail=1.0,cam='({z:1.02+.16*q*q,x:560-60*q,y:1060})',layers=[flat(office(False),dim(.66)),G(690,650,420,.25),
   Dr('back',690,760,1.55,False,'({o:t<1.72?1:0})'),lay({'a':farda('dry',0,False)},(600,1090,400,560),(795,1330),700,770,.65,10,'({y:t<.5?120-t*240:t>1.15?Math.min(150,(t-1.15)*900):Math.sin(t*4)*4,r:Math.sin(t*5)*4,o:t<1.32?1:0})'),
   Dr('front',690,760,1.55,False,'({y:t>1.62?-70*Math.min(1,(t-1.62)*12):0,s:t>1.62?1-.07*Math.min(1,(t-1.62)*12):1,x:t>1.7&&t<2?Math.sin(t*90)*6*(2-t)*3:0})'),flat(desk(1600)),Farda(300,1850,1.45,-6,'12','small',fx='({r:t<1.75?-4:4*Math.exp(-(t-1.75)*4)*Math.cos(t*20)-4,sy:t>1.72&&t<1.95?1.08:1+e*.05})'),vig()]),
 dict(id=13,lines=[],dur=2.8,cam='({z:1+.04*q,x:540,y:960})',layers=[flat(office(),dim(.72)),WIN,G(540,900,620,.7),vig()],title=True),
]
# The sock twin must stay behind the drawer front: the front covers everything below its top edge.
if __name__=='__main__':
    t0=0;out=[];tl=[]
    for s in S:
        end=max((a+ln(k) for k,a in s['lines']),default=0);dur=s.pop('dur',None) or end+s.pop('tail');s.pop('tail',0)
        n=round(dur*FPS);env={}
        for k,a in s['lines']:
            with wave.open(f'{D}/audio/{k}.wav') as w:x=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768;sr=w.getframerate()
            h=sr//FPS;r=np.array([np.sqrt((x[i:i+h]**2).mean()+1e-12) for i in range(0,len(x),h)]);r=r/np.percentile(r,92)
            e=np.zeros(n);i=round(a*FPS);m=min(len(r),n-i);e[i:i+m]=np.clip(r[:m],0,1);env[k]=[round(float(v),3) for v in e]
        out.append(dict(id=s['id'],n=n,layers=s['layers'],cam=s['cam'],env=env,title=s.get('title',False),subs=[dict(t=SUB[k],a=a-.05,b=a+ln(k)+.25) for k,a in s['lines']]))
        tl.append(dict(id=s['id'],start=t0/FPS,dur=n/FPS,lines=s['lines']));t0+=n
    os.makedirs(D+'/build',exist_ok=True)
    json.dump(out,open(D+'/build/film.json','w'));json.dump(tl,open(D+'/build/timeline.json','w'))
    print('total',t0/FPS,[(x['id'],round(x['start'],2)) for x in tl])
