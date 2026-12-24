"""Episode 1 storyboard frames, in the approved 2D style."""
import sys,os
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.dirname(D))
from rig import *
F=lambda x,y,s=1,r=0,**k:g(farda(**k),x,y,s,r,795,1600)
Z=lambda x,y,s=1,r=0,**k:g(zain(**k),x,y,s,r,370,1200)
set3=desk()+books()+bell()+suitcase()
S={}
S[1]=page(office(),glow(790,830,470,.9),g(open_drawer(790,800,1),0,0,1),''.join(f'<path d="{d}" stroke="#ffe7a0" stroke-width="10" fill="none" stroke-linecap="round"/>' for d in('M590 800q-26 40 0 80','M555 780q-40 60 0 120','M990 800q26 40 0 80','M1025 780q40 60 0 120')),dust(790,800),desk(),books(),F(400,1680,1.25,-9,mouth='scream'),g(bell(),190,60),suitcase())
S[2]=open(os.path.join(D,'../../output/shot02_2d.svg')).read()
K=.62;RH=16*124*K
S[3]=page('<rect width="1080" height="1920" fill="url(#wall)"/>',*[g(office(False),x,y,K) for x in(-660*K-20*K,396*K-20*K,1452*K-20*K) for y in(0,RH)],g('<rect x="0" y="10" width="528" height="744" fill="url(#wall)"/>'+window(),396*K,0,K),desk(1688),lamp(150,1690),g(zain('open','up',(0,0),False,0),540,1530,.5,0,370,1200),desk(1688),g(books(),70,330,.85),g(bell(),560,1830,.6,0,560,1730),F(800,1745,.5,mouth='dry',lids=.4),g(shamsa_shut(),965,1640,.42),dust(560,1200,50),vig=.9)
S[4]=page(office(),lamp(840,1545),desk(),g(suitcase(),-660,-40),g(shamsa_shut('sad',(-14,-16)),570,1250,1.45),''.join(f'<path d="{d}" stroke="#fff3c0" stroke-width="10" fill="none" stroke-linecap="round" opacity=".8"/>' for d in('M368 1010q-26 40 0 80','M330 1120q-26 40 0 80','M770 1010q26 40 0 80','M806 1120q26 40 0 80')))
S[5]=page(office(False),dim(.3),lamp(130,1600),desk(1600),F(600,1790,1.75,3,mouth='dry',lids=.5),g(bell(),-330,60))
S[6]=page(office(False),dim(.25),lamp(70,1545),Z(330,1290,1,4,mouth='soft',brow='kind',look=(17,8)),desk(),g(shamsa_shut('sad',(-8,16)),790,1330,1.12,5),g(bell(),-330,60,1))
S[7]=page(platform(),bench(),rain(150,0,0,1100,1500,5),g(nouri('search','brow'),560,1440,.68),rain(60,0,0,1100,1900,8,5,.5),Z(230,1660,.98,mouth='talk',brow='kind',look=(17,-12)),g(shamsa_shut('o',(-10,-14),'worry'),790,1720,1.1,-4))
S[8]=page('<rect width="1080" height="1920" fill="#d8920f"/>',g(shamsa_shut('o',(0,-4),'brave'),540,1230,4.1),''.join(g('<path d="M0 -46C30 0 34 20 34 34A34 34 0 0 1 -34 34C-34 20 -30 0 0 -46Z" fill="#bfe6f2" opacity=".85"/><path d="M-14 26q0 18 14 22" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/>',x,y,k) for x,y,k in((120,420,1),(930,330,1.3),(890,1510,1.1),(190,1610,1.4),(545,180,.8),(980,900,.7))),rain(50,0,0,1100,1900,3,7,.5))
S[9]=page(platform(),dim(.2),rain(190,0,0,1100,1900,6,4),glow(540,760,620,.9),''.join(f'<path d="{d}" stroke="#e8f7fb" stroke-opacity=".75" stroke-width="12" fill="none" stroke-linecap="round"/>' for d in('M40 1230Q260 1140 420 1190T700 1120','M110 1360Q360 1260 600 1310T1010 1190','M60 560Q170 500 230 580T140 640')),g(shamsa('smile',(8,-10),'brave'),550,790,1.75,-15),''.join(g('<path d="M0 -46C30 0 34 20 34 34A34 34 0 0 1 -34 34C-34 20 -30 0 0 -46Z" fill="#bfe6f2"/>',x,y,k,r) for x,y,k,r in((140,430,.6,-50),(320,280,.7,-25),(790,300,.6,25),(980,470,.7,50),(1000,960,.5,100),(130,900,.5,-100))))
S[10]=page(platform(),bench(170,1420),rain(170,0,0,1100,1900,9,4),glow(600,820,560,.85),g(nouri('smile','up'),470,1690,1.12),g(shamsa('smile',(-10,12),'happy'),700,560,1.75,-4),g('<circle r="38" fill="url(#skin)" stroke="#75402a" stroke-width="6"/><path d="M-20 -12h34M-20 4h34" stroke="#75402a" stroke-width="4"/>',706,970))
S[11]=page(office(),dim(.5),lamp(110,1545),Z(350,1290,.95,mouth='talk',brow='kind',look=(18,4)),desk(),F(790,1690,1.12,8,mouth='dry',lids=.35),g(bell(),-60,70),vig=1)
twin=g(farda('dry',0,False),0,64,.42,0,795,1500)
S[12]=page(office(False),dim(.66),glow(690,650,420,.25),open_drawer(690,760,1.55,False,'<g clip-path="none">'+g('<g clip-path="url(#sock)"><rect x="620" y="1100" width="340" height="530" fill="#f5e3c3"/>'+''.join(f'<path d="M620 {1119+i*88}Q795 {1085+i*88} 960 {1119+i*88}V{1161+i*88}Q795 {1127+i*88} 620 {1161+i*88}Z" fill="#cc3040"/>' for i in range(6))+'<rect x="620" y="1100" width="340" height="530" fill="#05121f" opacity=".35"/></g><use href="#sp" fill="none" stroke="#5e1523" stroke-width="9"/>',10,0,.42,10,795,1330)+'</g>'),desk(1600),F(300,1850,1.45,-6,mouth='small'),vig=1)
if __name__=='__main__':
    os.makedirs(D+'/frames',exist_ok=True)
    for k,v in S.items():open(f'{D}/frames/{k:02}.svg','w').write(v)
