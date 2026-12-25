"""Film 4: As'ad al-Kamil. 3D-lit locations (world.py) with painted characters (art4.py)."""
import sys,os,base64
D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[D,os.path.dirname(D),os.path.dirname(D)+'/yemen']
import film
from film import write
import art
from art import glow
from art4 import *
film.DEFS=art.DEFS
BOX=(-120,-120,1320,2160)
def jpg(n):
    p=f'{D}/build/still/{n}.jpg';return 'data:image/jpeg;base64,'+(base64.b64encode(open(p,'rb').read()).decode() if os.path.exists(p) else '/9j/')
Seq=lambda n,off=0:dict(seq=n,off=off)
Ph=lambda n,fx=None:dict(imgs={'a':jpg(n)},b=BOX,x=540,y=960,s=1,r=0,p=(540,960),fx=fx)
def L(st,b,p,x,y,s=1,fx=None,pick=None,mouth=None,r=0,blend=None,k=1.15): return dict(imgs={i:film.svg(v,b,min(s*k,3)) for i,v in (st if isinstance(st,dict) else {'a':st}).items()},b=b,x=x,y=y,s=s,r=r,p=p,fx=fx,pick=pick,mouth=mouth,blend=blend)
def Fire(x,y,r,o=.6,col=None,sp=1): return L(glow(0,0,300,1),(-300,-300,600,600),(0,0),x,y,r/300,f'({{o:{o}*(.78+.13*Math.sin(t*{11*sp}+1)+.09*Math.sin(t*{23*sp}))}})',blend='screen',k=.6)
def motes(n,vx=20,vy=-50,col='#ffb45a',size=4,box=(-100,0,1180,1920)): return dict(motes=n,vx=vx,vy=vy,col=col,size=size,box=box)
shade=lambda o=.75:L(f'<defs><linearGradient id="dn" x2="0" y2="1"><stop offset="0" stop-color="#06030a" stop-opacity=".25"/><stop offset=".22" stop-color="#06030a" stop-opacity="0"/><stop offset=".66" stop-color="#06030a" stop-opacity="0"/><stop offset="1" stop-color="#06030a" stop-opacity=".9"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#dn)" opacity="{o}"/>',(0,0,1080,1920),(540,960),540,960,k=.5)
HB=(-250,-320,500,700);BB=(-450,60,900,860)
def Person(kind,x,y,s,line=None,sway=1,turn=0,**kw):
    """Body breathes, head follows a beat later with its own slow drift and a nod on stressed syllables."""
    b=L(body(kind),BB,(0,420),x,y+420*s,s,f'({{x:Math.sin(t*.7)*{5*sway},sy:1+Math.sin(t*1.7)*.006}})')
    kw2=dict(kw);st={}
    for m in('012' if line else '0'):
        for bl in('','b'):st[m+bl]=head(kind,m,bool(bl),**kw2)
    h=L(st,HB,(0,150),x,y+150*s,s,f'({{x:Math.sin(t*.7-.35)*{9*sway},y:Math.sin(t*1.7-.4)*3+e*{5*s:.1f},r:{turn}+Math.sin(t*.55+.6)*{1.5*sway}+Math.sin(t*1.3)*.4+e*1.1}})',mouth=line)
    return [b,h]
crown=DEFS4+hat('k',1)
LOOK=dict(bloom=.40,grain=.10)
C='1' ;F="Amiri";T="ArefRuqaa"
mound='<defs><linearGradient id="md" x2="0" y2="1"><stop offset="0" stop-color="#a5673f"/><stop offset=".25" stop-color="#6d3c26"/><stop offset="1" stop-color="#1d0e10"/></linearGradient></defs><path d="M-120 120C60 60 170 20 330 34C480 48 560 6 720 30C880 54 1000 90 1200 60V900H-120Z" fill="url(#md)"/><path d="M-120 120C60 60 170 20 330 34C480 48 560 6 720 30C880 54 1000 90 1200 60" stroke="#ffc48a" stroke-width="7" fill="none" opacity=".7" filter="url(#s4)"/>'+''.join(f'<path d="M-120 {170+i*46}Q200 {120+i*50} 520 {150+i*48}T1200 {130+i*52}" stroke="#2a1312" stroke-width="{5+i}" fill="none" opacity=".35" filter="url(#s4)"/>' for i in range(8))
def drift(n,v): return [L('<ellipse rx="420" ry="70" fill="#e0a070" opacity=".34" filter="url(#s24)"/>'+DEFS4,(-520,-170,1040,340),(0,0),540,700+i*190,1.3,f'({{x:((t*{v+i*50}+{i*700})%2600)-1300,o:.9}})',k=.4) for i in range(n)]
import random
def cloud(seed,col,hi,w=2600,h=900):
    # a bank of soft puffs, lit from above, with a solid body underneath
    R=random.Random(seed);o=''
    for row in range(4):
        for i in range(17):
            x=i*w/16+R.uniform(-60,60);r=R.uniform(80,165);y=row*85+R.uniform(-40,40)+45*__import__('math').sin(i*1.1+seed)
            o+=f'<ellipse cx="{x:.0f}" cy="{y-14:.0f}" rx="{r*1.25:.0f}" ry="{r*.62:.0f}" fill="{hi}" opacity=".20" filter="url(#s24)"/><ellipse cx="{x:.0f}" cy="{y+26:.0f}" rx="{r*1.3:.0f}" ry="{r*.62:.0f}" fill="{col}" opacity=".34" filter="url(#s24)"/>'
    return o+f'<rect x="-200" y="300" width="{w+400}" height="{h}" fill="{col}" filter="url(#s24)"/>'+DEFS4
def Clouds(y,seed,v,o,col,hi): return L(cloud(seed,col,hi),(-100,-250,2800,1300),(1300,0),540,y,1,f'({{x:-260+t*{v},y:Math.sin(t*.5+{seed})*8+70*q,o:{o}}})',k=.45)
def S_(id,lines,tail,layers,cam='({z:1,x:540,y:960})',**k): return dict(id=id,lines=lines,tail=tail,cam=cam,layers=layers+[shade(k.pop('sh',.75))],look=k.pop('look',LOOK),font=F,tfont=T,suby=1640,**k)
S=[
 S_(1,[('01',1.5)],1.0,[Seq('masal'),motes(46,30,-70)],fi=26),
 S_(2,[('02',.45)],.5,[Ph('st_carve','({x:-26*q})'),Fire(980,820,760,.55),*Person('c',500,900,1.75,'02',turn=-3,look=5,down=-5),motes(40,20,-90),Fire(1080,900,900,.28)],cam='({z:1.05+.05*q,x:540,y:950})'),
 S_(3,[('03',.55)],.8,[Ph('st_carve','({x:30-46*q})'),Fire(120,900,760,.45),*Person('k',545,930,1.62,'03',frown=6,lid=3,look=-3,sway=.7),motes(56,20,-110),Fire(1060,940,900,.3)],cam="(k=>({z:k?1.42+.06*q:1.02+.07*q,x:540,y:k?940:960}))(t>2.05)"),
 S_(4,[('04',2.9)],1.0,[Seq('zafar'),Clouds(1400,3,24,.9,'#b98a86','#ffe0c4'),Clouds(1600,8,52,.95,'#8d6470','#f3bfa6'),motes(24,14,-16,'#ffe0b0',3)],title='أهل المسند  ·  الحلقة الرابعة',main='أسعد الكامل',ty=300,tsub=128,tsize=165,tout=3.3),
 S_(5,[('05',.8)],.9,[Seq('army')]+drift(3,90)+[motes(70,130,-16,'#ffd09a',4)]),
 S_(6,[('06',.9)],1.0,[Ph('st_camp','({x:-30*q})'),*Person('k',540,960,1.62,'06',frown=-3,lid=7,look=-7,down=4,sway=.6,turn=-2),Fire(1040,1250,900,.42,sp=.7),motes(30,10,-60)],cam='({z:1.0+.28*q,x:540,y:960-20*q})'),
 S_(7,[('07',.8)],1.0,[Seq('makkah'),motes(26,8,-30,'#ffcf90',3)]),
 S_(8,[('08',.6)],.9,[Ph('st_sage','({x:20-40*q})'),*Person('s',520,850,1.6,'08',lid=4,look=4,sway=.7,turn=2),Fire(1040,1000,860,.4,sp=.8),motes(30,10,-60)],cam='({z:1.03+.12*q,x:540,y:950})'),
 S_(9,[('09',.7)],.9,[Seq('tawaf'),motes(30,10,-40,'#ffcf90',3)]),
 S_(10,[('10',1.0)],1.4,[Seq('kiswa'),motes(30,24,-20,'#ffe6b8',3)]),
 S_(11,[('11',.55)],.45,[Seq('kiswa2'),motes(24,24,-14,'#ffe6b8',3)],fo=14),
 S_(12,[('12',1.1)],.9,[Ph('st_today','({x:24-48*q})'),L(crown,(-190,-320,380,320),(0,-60),500,1390,1.75,'({r:-19+Math.sin(t*.8)*.25})'),L(DEFS4+mound,(-120,0,1320,900),(0,0),0,1370,1,'({y:-34*q})')]+drift(5,170)+[motes(110,260,-20,'#ffd6a0',4)],cam='({z:1.24-.2*q,x:530,y:1230-240*q})',fi=14),
 S_(13,[('13a',.5)],.55,[Ph('st_today','({x:-20*q})'),*Person('z',540,890,1.62,'13a',look=2,sway=1),Fire(1000,700,760,.3,sp=.3),motes(40,70,-20,'#ffe0b0',4)],cam='({z:1.03+.05*q,x:540,y:950})'),
 S_(14,[('13b',.6)],1.1,[Ph('st_line','({x:60-120*q,s:1.04+.05*q})'),motes(50,60,-24,'#ffe0b0',4)],cam='({z:1.03,x:540,y:960})'),
 S_(15,[('13c',.8)],3.0,[Seq('kiswa2',-1),motes(26,24,-14,'#ffe6b8',3)],fo=36),
]
SUB={'01':'قبل ألفٍ وستمئة عام، / وقف ملكٌ يمنيٌّ|في قلب الجزيرة، / وأمر أن يُكتب اسمه|على الجبل.','02':'ماذا أكتبُ يا مولاي؟','03':'اُكتب: أسعد. / ملكُ سبأ، وذي ريدان، / وحضرموت، ويمنات.','04':'من ظفارِ خرج. / عاصمةِ حِمْيَر، / المعلَّقةِ فوق الجبال.','05':'وحَّد اليمن، / ثم مضى شمالًا. / وكلما فتح أرضًا، / طال اسمُه.','06':'كلُّ هذه الأرضِ لي. / فلماذا لا أنام؟','07':'وتروي كتبُ التاريخ / أنه بلغ مكة،|ومعه جيشُه.','08':'يا أيها الملك، / هذا بيتٌ|لا يملكه الملوك.','09':'فترك جيشَه خلفه، / وطاف بالبيت|كما يطوف الناس.','10':'ثم كساه بأجمل|ما نسجته اليمن.','11':'ويُروى أنه أولُ|من ألبس الكعبةَ ثوبًا.','12':'ذهب الجيش. / وذهب التاج. / وسقط القصر.','13a':'وبقي من الملكِ شيئان.','13b':'اسمُه منقوشٌ|على الجبل.','13c':'وثوبٌ على بيت الله.'}
if __name__=='__main__':
    import json
    write(D,S,SUB,'أهل المسند  ·  الحلقة الرابعة')
    f=json.load(open(D+'/build/film.json'));n={x['id']:x['n'] for x in f}
    for x in f:
        if x['id']==15:x['layers'][0]['off']=n[11]      # the last shot continues the same camera rise
        if x['id']==4:x['subs']=[dict(b,a=max(b['a'],2.9)) for b in x['subs']]
    json.dump(f,open(D+'/build/film.json','w'))
    json.dump({'masal':n[1],'zafar':n[4],'army':n[5],'makkah':n[7],'tawaf':n[9],'kiswa':n[10],'kiswa2':n[11]+n[15]},open(D+'/build/seq.json','w'))
