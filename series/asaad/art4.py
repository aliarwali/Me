"""Painted portraits for "As'ad al-Kamil": softly shaded faces lit by fire on one side and moonlight on the other. Head centre (0,0)."""
import random,math
from art import grad
def rg(i,st,cx=.5,cy=.5,r=.5): return f'<radialGradient id="{i}" cx="{cx}" cy="{cy}" r="{r}">'+''.join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o,c,a in st)+'</radialGradient>'
FACE='M-92 -62C-100 -168 100 -168 92 -62C96 6 84 66 60 104C42 134 22 146 0 146C-22 146 -42 134 -60 104C-84 66 -96 6 -92 -62Z'
DEFS4='<defs>'+''.join(f'<filter id="s{n}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="{n}"/></filter>' for n in(2,4,8,14,24))+f'<clipPath id="fc"><path d="{FACE}"/></clipPath>'+\
 grad('kred',[(0,'#7d1420'),(.5,'#5a0d1a'),(1,'#22060f')])+grad('kcape',[(0,'#5a0f1c'),(1,'#16050d')])+grad('au',[(0,'#fff0b8'),(.3,'#e8ae42'),(.65,'#a4651c'),(1,'#5b2f0d')])+grad('au2',[(0,'#5b2f0d'),(.35,'#d8973a'),(.6,'#ffe9a6'),(1,'#7a4412')],False)+grad('wool',[(0,'#d6c2a0'),(1,'#5c4a3c')])+grad('robe1',[(0,'#6b4a35'),(1,'#1c1114')])+grad('robe2',[(0,'#d8cbb4'),(1,'#4c4248')])+'</defs>'
SK={'k':('#a8683f','#7a4327','#3d1c14'),'c':('#b57a4d','#85502f','#44231a'),'s':('#a06a48','#74452e','#3a1f1a'),'z':('#cf8a58','#9c5e3a','#54291f')}
def eye(x,look,down,blink,s,age,lid=0):
    if blink:return f'<path d="M{x-27} -20Q{x} -2 {x+27} -20" stroke="#1a0a08" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M{x-26} -34Q{x} -44 {x+26} -34" stroke="#2a1210" stroke-width="4" fill="none" opacity=".5"/>'
    i=f'e{int(x)+99}{lid}';t=-40+lid
    return f'<clipPath id="{i}"><path d="M{x-28} -18Q{x-6} {t} {x+28} -21Q{x+4} -1 {x-28} -18Z"/></clipPath><g clip-path="url(#{i})"><rect x="{x-32}" y="-44" width="64" height="48" fill="#e9dcc6"/><circle cx="{x+look}" cy="{-21+down}" r="13.5" fill="#3b1c0e"/><circle cx="{x+look}" cy="{-21+down}" r="12" fill="#6a3a1a"/><circle cx="{x+look}" cy="{-21+down}" r="6.5" fill="#0c0504"/><rect x="{x-32}" y="-48" width="64" height="{17+lid}" fill="#1a0806" opacity=".55" filter="url(#s4)"/><circle cx="{x+look+5}" cy="{-26+down}" r="3.6" fill="#ffe9b8"/></g><path d="M{x-30} -17Q{x-6} {t-3} {x+31} -22" stroke="#120706" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M{x-24} -13Q{x+4} 3 {x+27} -18" stroke="#3a1a14" stroke-width="2.5" fill="none" opacity=".7"/><path d="M{x-27} -38Q{x-4} {t-19} {x+28} -38" stroke="#2a1210" stroke-width="3.5" fill="none" opacity=".55"/>'
def hair(path_pts,n,seed,L,c,w=3.2,o=.9,sp=.35):
    R=random.Random(seed);r=''
    for _ in range(n):
        x,y,a=R.choice(path_pts);x+=R.uniform(-9,9);y+=R.uniform(-9,9);a+=R.uniform(-sp,sp);l=L*R.uniform(.55,1.15);b=a+R.uniform(-.5,.5);r+=f'<path d="M{x:.0f} {y:.0f}q{l*.5*math.cos(b):.0f} {l*.5*math.sin(b):.0f} {l*math.cos(a):.0f} {l*math.sin(a):.0f}" stroke="{R.choice(c)}"/>'
    return f'<g fill="none" stroke-width="{w}" stroke-linecap="round" opacity="{o}">{r}</g>'
def mouthp(m,lip): return {'0':f'<path d="M-30 74Q-12 68 0 71Q12 68 30 74Q0 80 -30 74Z" fill="#2a0c0c"/><path d="M-26 77Q0 92 26 77Q0 82 -26 77Z" fill="{lip}"/>','1':f'<path d="M-29 73Q0 62 29 73Q16 94 0 94T-29 73Z" fill="#1e0808"/><path d="M-19 72Q0 67 19 72L16 77Q0 74 -16 77Z" fill="#e6d6c0"/><path d="M-22 87Q0 103 22 87Q0 94 -22 87Z" fill="{lip}"/>','2':f'<path d="M-30 71Q0 56 30 71Q22 110 0 110T-30 71Z" fill="#1e0808"/><path d="M-20 69Q0 62 20 69L17 76Q0 72 -17 76Z" fill="#e6d6c0"/><path d="M-14 101Q0 92 14 101Q0 109 -14 101Z" fill="#8a3a34"/><path d="M-22 101Q0 118 22 101Q0 110 -22 101Z" fill="{lip}"/>'}[m]
def head(kind,mouth='0',blink=False,look=0,down=0,frown=0,lid=0):
    a,b,c=SK[kind];age={'k':.35,'c':0,'s':1,'z':0}[kind];cols={'k':('#0e0708','#1c0f0d','#2c1812'),'c':('#160b09','#2a1711'),'s':('#e8e0d2','#c9beb0','#a89c92','#f6f0e4'),'z':('#120a0c','#241414','#3a2018')}[kind]
    o=f'<path d="M-98 -36C-116 -44 -118 16 -90 26Z M98 -36C116 -44 118 16 90 26Z" fill="{b}"/><path d="{FACE}" fill="{b}"/><g clip-path="url(#fc)">'
    o+=f'<ellipse cx="34" cy="-20" rx="84" ry="130" fill="{a}" filter="url(#s24)"/><path d="M-110 -180H-34C-60 -60 -50 60 -24 160H-110Z" fill="{c}" opacity=".85" filter="url(#s24)"/><ellipse cx="54" cy="24" rx="26" ry="17" fill="#e79a5c" opacity=".55" filter="url(#s14)"/><ellipse cx="14" cy="-96" rx="50" ry="17" fill="#e0a068" opacity=".5" filter="url(#s14)"/>'
    for x in(-44,46):o+=f'<ellipse cx="{x}" cy="-28" rx="36" ry="21" fill="{c}" opacity=".7" filter="url(#s8)"/>'
    o+=f'<path d="M-88 34Q-62 46 -48 84L-60 140H-110Z M88 40Q66 52 54 90L70 140H110Z" fill="{c}" opacity=".6" filter="url(#s8)"/></g>'
    o+=f'<path d="M-15 -34C-20 0 -25 20 -30 32C-28 46 -12 44 0 50C-4 20 -8 -10 -6 -40Z" fill="{c}" opacity=".75" filter="url(#s4)"/><path d="M5 -40C8 -8 12 14 15 28Q12 40 3 42Q-1 10 0 -40Z" fill="#f0b078" opacity=".6" filter="url(#s4)"/><path d="M-27 32Q-24 45 -11 41Q0 50 12 41Q25 44 26 31" stroke="#35150f" stroke-width="4.5" fill="none" stroke-linecap="round" opacity=".85"/><path d="M26 14Q32 26 25 36" stroke="{c}" stroke-width="3.5" fill="none" opacity=".8"/>'
    if age:
        o+=f'<g stroke="{c}" fill="none" stroke-linecap="round" opacity="{.35+.4*age}"><path d="M-36 38Q-56 56 -54 80M37 38Q57 56 55 80" stroke-width="5" filter="url(#s2)"/><path d="M-50 -92Q0 -104 52 -90M-42 -76Q0 -86 46 -74" stroke-width="3.5"/><path d="M-72 2Q-50 14 -26 6M74 2Q52 14 28 6" stroke-width="3.5"/></g>'
        if age==1:o+=f'<g stroke="{c}" fill="none" stroke-width="3" opacity=".7"><path d="M-78 -22l-14 -8M-78 -14l-16 2M80 -22l14 -8M80 -14l16 2M-74 12Q-50 26 -28 16M76 12Q52 26 30 16M-46 -108Q0 -118 48 -106"/></g>'
    for x in(-44,46):o+=eye(x,look,down,blink,kind,age,lid)
    f=frown;br=cols[0] if kind!='s' else '#d8cfc2'
    for s in(-1,1):o+=f'<path d="M{s*14+1} {-52+f*2}C{s*34} {-70+f} {s*62} {-70} {s*84} {-46}C{s*62} {-58} {s*36} {-56+f} {s*14+1} {-41+f*2}Z" fill="{br}"/>'+hair([(s*q,-54-6*math.sin((q-14)/22)+f*(1-(q-14)/70),(-.5 if s>0 else -2.64)) for q in range(16,80,5)],26,7+s,15,cols,2.6,.9,.25)
    # beard, then the mouth on top
    if kind=='k':
        o+='<path d="M-93 -14C-86 30 -64 48 -40 54Q-18 48 0 57Q18 48 40 54C64 48 86 30 93 -14C98 70 74 146 44 178Q18 206 0 208Q-18 206 -44 178C-74 146 -98 70 -93 -14Z" fill="#0f0808"/>'+hair([(x,60+abs(x)*-.1+q*30,1.57-x*.006) for x in range(-78,79,9) for q in range(4)],210,3,36,cols,3)+'<path d="M56 40C78 60 84 90 62 146" stroke="#b5602a" stroke-width="9" fill="none" opacity=".35" filter="url(#s8)"/><ellipse cx="0" cy="83" rx="33" ry="20" fill="#5e2f1e" opacity=".55" filter="url(#s8)"/>'
        o+=''.join(f'<path d="M0 60Q{s*20} 52 {s*42} 78Q{s*22} 70 0 68Z" fill="#0f0808"/>' for s in(-1,1))
    elif kind=='s':
        o+='<path d="M-94 -20C-88 34 -64 50 -40 54Q-18 48 0 57Q18 48 40 54C64 50 88 34 94 -20C108 90 92 200 52 280Q22 326 0 340Q-22 326 -52 280C-92 200 -108 90 -94 -20Z" fill="#8f857f"/>'+hair([(x*(1-q*.09),58-abs(x)*.12+q*38,1.57-x*.0035) for x in range(-84,85,8) for q in range(7)],430,5,62,cols,3.4,.95,.16)+'<path d="M-60 60C-86 140 -60 220 -20 300" stroke="#3a4a7a" stroke-width="40" fill="none" opacity=".3" filter="url(#s14)"/><path d="M62 60C90 140 62 220 26 290" stroke="#ffb468" stroke-width="16" fill="none" opacity=".5" filter="url(#s8)"/><ellipse cx="0" cy="83" rx="31" ry="18" fill="#6a3f30" opacity=".8" filter="url(#s4)"/>'+hair([(s*q,58+q*.2,(1.0 if s>0 else 2.14)) for s in(-1,1) for q in range(3,40,4)],70,9,26,cols,3.2)
    elif kind=='c':o+=hair([(x,96-abs(x)*.55+q*12,1.57-x*.008) for x in range(-66,67,7) for q in range(3)],170,3,15,cols,2.4,.75)+hair([(s*q,59+q*.12,(.7 if s>0 else 2.44)) for s in(-1,1) for q in range(3,30,3)],46,9,14,cols,2.6,.85)
    o+=mouthp(mouth,{'c':'#a35542','z':'#b5634e'}.get(kind,'#8e4638'))
    o+=f'<path d="{"M92 -62C95 -30 94 -8 91 14" if kind in "ks" else "M92 -62C96 6 84 66 60 104"}" stroke="#ffb05a" stroke-width="9" fill="none" opacity=".6" filter="url(#s4)"/><path d="{"M-92 -62C-95 -30 -94 -8 -91 14" if kind in "ks" else "M-92 -62C-96 6 -84 66 -60 104"}" stroke="#6f86d8" stroke-width="8" fill="none" opacity=".35" filter="url(#s4)"/>'
    return DEFS4+hat(kind,0)+o+hat(kind,1)
def hat(kind,front):
    if kind=='k':
        if not front:return '<path d="M-112 -70C-128 20 -126 110 -150 190Q-90 210 -70 120L-84 -60Z M112 -70C128 20 126 110 150 190Q90 210 70 120L84 -60Z" fill="#120909"/>'+hair([(s*108,-40+q*28,1.57-s*.12) for s in(-1,1) for q in range(8)],110,2,60,('#0e0708','#251411','#3a2016'),4)
        o='<path d="M-108 -84Q0 -142 108 -84L104 -40Q0 -104 -104 -40Z" fill="#2a0508" opacity=".6" filter="url(#s8)"/><path d="M-110 -96L-128 -214L-84 -166L-66 -250L-30 -182L0 -286L30 -182L66 -250L84 -166L128 -214L110 -96Q0 -150 -110 -96Z" fill="url(#au)" stroke="#3d1f0a" stroke-width="4" stroke-linejoin="round"/><path d="M-110 -100Q0 -156 110 -100L104 -58Q0 -114 -104 -58Z" fill="url(#au2)" stroke="#3d1f0a" stroke-width="4"/>'
        for x,y,r,c in((0,-132,15,'#c3202e'),(-52,-121,10,'#1f9a86'),(52,-121,10,'#1f9a86'),(-86,-104,8,'#c3202e'),(86,-104,8,'#c3202e')):o+=f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="#3d1f0a" stroke-width="4"/><circle cx="{x+r*.3:.0f}" cy="{y-r*.35:.0f}" r="{r*.3:.0f}" fill="#fff" opacity=".8"/>'
        o+=''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="#ffe9a6" stroke="#3d1f0a" stroke-width="3"/>' for x,y in((-128,-218),(-66,-254),(0,-292),(66,-254),(128,-218)))+'<path d="M30 -182L66 -250L84 -166L128 -214L112 -110" stroke="#fff3c0" stroke-width="4" fill="none" opacity=".45" filter="url(#s2)"/>'
        return o
    if kind=='z':
        if not front:return '<path d="M-104 -70C-122 -20 -112 24 -92 44H92C112 24 122 -20 104 -70Z" fill="#0d0709"/>'
        o='<path d="M-106 0C-138 -110 -112 -200 -26 -208C40 -232 108 -196 114 -132C130 -90 120 -36 105 2C104 -36 98 -64 88 -88C56 -70 30 -78 12 -98C-10 -72 -44 -70 -62 -90C-76 -68 -92 -56 -95 -36Z" fill="#110a0d"/>';R=random.Random(6);P=[]
        for _ in range(190):x=R.uniform(-104,108);y=-196+(x/112)**2*110+R.uniform(0,95)*(1-.4*abs(x)/110);P.append((x,y,1.45-x*.007))
        o+=hair(P,240,5,34,('#110a0d','#2a1618','#43261f','#1a0f12'),4.5,.95,.5)+hair([(60+i*6,-190+i*i*1.1,1.0+i*.05) for i in range(9)],30,8,30,('#b56a34','#e09a52'),3,.8,.3)
        return o
    if not front:return '<path d="M-112 -70C-128 20 -116 90 -92 120H92C116 90 128 20 112 -70Z" fill="#1a0f12"/>' if kind=='c' else '<path d="M-122 -60C-156 60 -160 190 -196 300C-120 250 120 250 196 300C160 190 156 60 122 -60Z" fill="#4a4250"/><path d="M118 -40C148 60 150 180 184 286C160 262 140 256 122 254C126 160 118 60 100 -10Z" fill="#c9a884" opacity=".6" filter="url(#s8)"/>'
    base,hi,lo=('#b0432c','#ef9052','#4a1418') if kind=='c' else('#d9cdb8','#fff0d0','#5d5668')
    o=f'<path d="M-104 -70Q0 -118 104 -70L100 -44Q0 -92 -100 -44Z" fill="#160807" opacity=".6" filter="url(#s8)"/><path d="M-116 -70C-150 -190 -70 -238 4 -236C84 -238 148 -186 116 -70Q0 -128 -116 -70Z" fill="{base}"/><path d="M-116 -70C-150 -190 -70 -238 -20 -236C-70 -180 -70 -120 -60 -92Q-96 -84 -116 -70Z" fill="{lo}" opacity=".75" filter="url(#s14)"/>'
    for i,(p,w) in enumerate((('M-118 -78Q-20 -150 116 -96',5),('M-126 -110Q-20 -180 124 -130',5),('M-122 -146Q-10 -204 118 -164',5),('M-100 -186Q0 -222 98 -198',4),('M-60 -96Q40 -190 104 -196',6),('M-90 -92Q10 -168 122 -148',4))):o+=f'<path d="{p}" stroke="{lo}" stroke-width="{w}" fill="none" opacity=".75"/><path d="{p}" transform="translate(3 -9)" stroke="{hi}" stroke-width="{w-1}" fill="none" opacity=".5"/>'
    return o+f'<path d="M114 -74C140 -170 96 -226 30 -234" stroke="{hi}" stroke-width="8" fill="none" opacity=".9" filter="url(#s2)"/>'+(f'<path d="M100 -92C140 -40 136 40 158 120L118 128C112 40 104 -20 86 -84Z" fill="{base}" stroke="{lo}" stroke-width="3"/>' if kind=='c' else '')
def body(kind):
    """Shoulders and chest, y from 90 to 900."""
    if kind=='z':
        import art
        z=art.zain();return DEFS4+z[:z.index('<path d="M-94 -20Q-122')]+'<path d="M-100 250C-60 400 -60 520 -40 660M100 250C70 400 70 520 60 660" stroke="#120a18" stroke-width="30" fill="none" opacity=".35" filter="url(#s14)"/><path d="M-60 100Q0 190 60 100V160Q0 230 -60 160Z" fill="#2a100c" opacity=".55" filter="url(#s8)"/><path d="M150 236C250 280 306 390 318 640" stroke="#ffb05a" stroke-width="12" fill="none" opacity=".6" filter="url(#s4)"/>'
    R=random.Random(4);a,b,c=SK[kind];neck=f'<path d="M-52 80H52V220Q0 270 -52 220Z" fill="{b}"/><path d="M-60 90Q0 190 60 90V150Q0 220 -60 160Z" fill="#1a0908" opacity=".7" filter="url(#s8)"/>'
    rob={'k':'kred','c':'robe1','s':'robe2'}[kind];o=neck+f'<path d="M-52 196C-130 226 -240 236 -290 320C-340 440 -350 640 -360 900H360C350 640 340 440 290 320C240 236 130 226 52 196Q0 262 -52 196Z" fill="url(#{rob})"/>'
    fold='';dark,lt={'k':('#1c040a','#e0503a'),'c':('#120a0c','#c08050'),'s':('#2b2630','#fff0d0')}[kind]
    for i in range(15):x=-300+i*43+R.randint(-10,10);fold+=f'<path d="M{x*.62:.0f} {270+abs(x)*.18:.0f}C{x*.8:.0f} 450 {x*1.04+R.randint(-30,30):.0f} 650 {x*1.15:.0f} 920" stroke="{dark}" stroke-width="{R.randint(9,22)}" fill="none" opacity=".5" filter="url(#s8)"/><path d="M{x*.62+14:.0f} {276+abs(x)*.18:.0f}C{x*.8+16:.0f} 450 {x*1.04+18:.0f} 650 {x*1.15+16:.0f} 920" stroke="{lt}" stroke-width="5" fill="none" opacity="{.10+.28*max(0,i-6)/8:.2f}" filter="url(#s4)"/>'
    o+=fold
    if kind=='k':
        o+='<path d="M-70 214C-170 250 -300 262 -372 372C-430 520 -430 720 -440 900H-214C-230 700 -200 440 -70 214Z M70 214C170 250 300 262 372 372C430 520 430 720 440 900H214C230 700 200 440 70 214Z" fill="url(#kcape)"/><path d="M-70 214C-200 440 -230 700 -214 900 M70 214C200 440 230 700 214 900" stroke="url(#au)" stroke-width="22" fill="none"/>'
        o+='<path d="M230 280C310 306 350 380 384 560" stroke="#ff9a52" stroke-width="16" fill="none" opacity=".55" filter="url(#s8)"/>'
        for i,(r,y) in enumerate(((112,214),(150,236),(190,262))):o+=f'<path d="M{-r} {y}Q0 {y+148+i*34} {r} {y}L{r-10} {y+36}Q0 {y+186+i*34} {-r+10} {y+36}Z" fill="url(#au2)" stroke="#3d1f0a" stroke-width="4"/>'+''.join(f'<path d="M{-r+12+(2*r-24)*k/12:.0f} {y+20+(148+i*34)*.5*(1-(2*k/12-1)**2):.0f}v13" stroke="#5b2f0d" stroke-width="5"/>' for k in range(1,12))
        o+='<circle cy="394" r="30" fill="url(#au)" stroke="#3d1f0a" stroke-width="5"/><circle cy="394" r="15" fill="#c3202e"/><circle cx="5" cy="389" r="4" fill="#fff"/>'
    elif kind=='c':o+='<path d="M-52 196L-10 420L52 196" stroke="#2a1512" stroke-width="16" fill="none"/><path d="M190 256C262 290 306 420 326 640" stroke="#ff9a52" stroke-width="14" fill="none" opacity=".6" filter="url(#s8)"/>'
    else:o+='<path d="M190 256C262 290 306 420 330 640" stroke="#ffc27a" stroke-width="16" fill="none" opacity=".7" filter="url(#s8)"/>'
    return DEFS4+o
