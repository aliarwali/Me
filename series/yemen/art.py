"""Artwork for the Yemen film: indigo-and-gold 2D style. Functions return SVG text."""
import random,math
def grad(i,stops,v=True): return f'<linearGradient id="{i}" x2="{0 if v else 1}" y2="{1 if v else 0}">'+''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in stops)+'</linearGradient>'
DEFS='<defs>'+grad('night',[(0,'#060818'),(.45,'#171a45'),(.75,'#4a2c5c'),(1,'#a8553f')])+grad('dusk',[(0,'#1b1244'),(.35,'#6e2748'),(.62,'#d9622c'),(.8,'#ffbf55'),(1,'#ffe2a0')])+grad('dawn',[(0,'#1c1d52'),(.4,'#7d3f6b'),(.68,'#e88149'),(.85,'#ffcf7a'),(1,'#fff0c4')])+grad('storm',[(0,'#0a0c1e'),(.5,'#2b2440'),(1,'#7a4a3a')])+grad('day',[(0,'#1e3a66'),(.45,'#a8705a'),(.75,'#f5b45c'),(1,'#ffe7ac')])
DEFS+=grad('wall',[(0,'#33191f'),(.6,'#70402f'),(1,'#c07a45')],False)+grad('stone',[(0,'#3a2730'),(.55,'#7d5640'),(1,'#d99a55')],False)+grad('slab',[(0,'#6d5248'),(1,'#35262d')])+grad('skin',[(0,'#6b3a28'),(.5,'#a9653e'),(1,'#e3a064')],False)+grad('skin2',[(0,'#5a3226'),(.5,'#96593a'),(1,'#d4905a')],False)+grad('thobe',[(0,'#6a6488'),(.55,'#cbb9b0'),(1,'#fff1d2')],False)+grad('jacket',[(0,'#0d1026'),(.7,'#1d2550'),(1,'#4a4470')],False)+grad('red',[(0,'#3a0c1e'),(.6,'#8a1f2e'),(1,'#d8553a')],False)+grad('gold',[(0,'#fff0b0'),(.5,'#f0b43c'),(1,'#9a5a17')])+grad('water',[(0,'#ffd98a'),(.25,'#5f9aa0'),(1,'#173a5a')])+grad('dune1',[(0,'#e08a3c'),(1,'#7a3328')])+grad('dune2',[(0,'#a84f30'),(1,'#3d1a2a')])+grad('dune3',[(0,'#5e2a30'),(1,'#170c1c')])+grad('green',[(0,'#d5b548'),(.3,'#6f8a3a'),(1,'#1f4030')])+grad('beard',[(0,'#8d8894'),(1,'#fff6e2')],False)
DEFS+='<radialGradient id="glow"><stop stop-color="#fff0b8"/><stop offset=".25" stop-color="#ffc75a" stop-opacity=".62"/><stop offset="1" stop-color="#ff8a2a" stop-opacity="0"/></radialGradient><radialGradient id="vig" cx=".5" cy=".48" r=".78"><stop offset=".5" stop-color="#04040f" stop-opacity="0"/><stop offset="1" stop-color="#04040f" stop-opacity=".88"/></radialGradient>'
DEFS+='<pattern id="shawl" width="44" height="44" patternUnits="userSpaceOnUse" patternTransform="rotate(18)"><rect width="44" height="44" fill="#8a1f2e"/><path d="M0 22H44M22 0V44" stroke="#f0b43c" stroke-width="5"/><path d="M0 0L44 44M44 0L0 44" stroke="#3a0c1e" stroke-width="3"/><rect x="17" y="17" width="10" height="10" fill="#fff0c8"/></pattern><pattern id="turb" width="36" height="30" patternUnits="userSpaceOnUse" patternTransform="rotate(-14)"><rect width="36" height="30" fill="#d9c7a8"/><path d="M0 6H36" stroke="#8a1f2e" stroke-width="6"/><path d="M0 19H36" stroke="#1d2550" stroke-width="4"/></pattern><pattern id="emb" width="26" height="26" patternUnits="userSpaceOnUse"><path d="M13 2L24 13L13 24L2 13Z" fill="none" stroke="#f0b43c" stroke-width="3"/><circle cx="13" cy="13" r="3" fill="#ffe7a0"/></pattern>'
DEFS+='<filter id="grain" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".75" numOctaves="2" seed="4"/><feColorMatrix values="0 0 0 0 .05  0 0 0 0 .02  0 0 0 0 .05  0 0 0 1.1 -.42"/></filter><filter id="rough" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".018 .03" numOctaves="4" seed="9"/><feColorMatrix values="0 0 0 0 .07  0 0 0 0 .03  0 0 0 0 .06  0 0 0 2.4 -1.05"/></filter><filter id="spirit" color-interpolation-filters="sRGB"><feColorMatrix values=".5 .8 .2 0 .42  .36 .54 .12 0 .17  .12 .2 .06 0 .03  0 0 0 1 0"/></filter><filter id="b6"><feGaussianBlur stdDeviation="6"/></filter><filter id="b18" x="-1.5" y="-1.5" width="4" height="4"><feGaussianBlur stdDeviation="18"/></filter></defs>'
def g(c,x=0,y=0,s=1,r=0,px=0,py=0,o=1): return f'<g opacity="{o}" transform="translate({x} {y}) rotate({r}) scale({s}) translate({-px} {-py})">{c}</g>'
def flipx(c): return f'<g transform="scale(-1 1)">{c}</g>'
def sky(k): return f'<rect x="-100" y="-100" width="1280" height="2120" fill="url(#{k})"/>'
def stars(n=130,ym=950,seed=3):
    R=random.Random(seed);return ''.join(f'<circle cx="{R.randint(0,1080)}" cy="{int(R.random()**1.4*ym)}" r="{R.uniform(.8,3.2):.1f}" fill="#fff2cf" opacity="{R.uniform(.25,.95):.2f}"/>' for _ in range(n))
def glow(x,y,r,o=1): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#glow)" opacity="{o}"/>'
def sun(x,y,r): return glow(x,y,r*4.2,.9)+f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff3c8"/>'
def rays(x,y,n=14,L=1700,o=.16): return ''.join(f'<path d="M{x} {y}L{x+L*math.cos(a):.0f} {y+L*math.sin(a):.0f}L{x+L*math.cos(a+.09):.0f} {y+L*math.sin(a+.09):.0f}Z" fill="#ffd98a" opacity="{o}"/>' for a in [i*2*math.pi/n+.07 for i in range(n)])
def grain(): return '<rect width="1080" height="1920" filter="url(#grain)" opacity=".55"/>'
def mount(y,amp,col,seed,step=90):
    R=random.Random(seed);p=[(-120,y)];x=-120
    while x<1220:x+=R.randint(step//2,step*2);p.append((x,y-R.randint(0,amp)))
    return f'<path d="M-120 2000L'+'L'.join(f'{a} {b}' for a,b in p)+f'L1300 2000Z" fill="{col}"/>'
def zig(x,y,w,n,h,st='#f7e3bd',sw=3,o=.85): return f'<path d="M{x} {y}'+''.join(f'l{w/n/2:.1f} {-h}l{w/n/2:.1f} {h}' for _ in range(n))+f'" fill="none" stroke="{st}" stroke-width="{sw}" opacity="{o}"/>'
GL=['#ff5a3c','#ffd257','#3fb7a5','#4a7bd0','#ff9a3c']
def qam(x,y,w):
    """Arched stained-glass fanlight over a window; (x,y) is the middle of the arch base."""
    r=w/2;o=f'<rect x="{x-r-3}" y="{y}" width="{w+6}" height="{w*.95}" fill="#f7e3bd"/><rect x="{x-r+3}" y="{y+5}" width="{w-6}" height="{w*.85}" fill="#ffbf55"/><path d="M{x} {y+5}v{w*.85}M{x-r+3} {y+w*.45}h{w-6}" stroke="#5a2f22" stroke-width="{max(2,w*.07):.1f}"/><path d="M{x-r-4} {y+1}a{r+4} {r+4} 0 0 1 {w+8} 0Z" fill="#f7e3bd"/>'
    for i in range(5):
        a,b=math.pi*(1+i/5),math.pi*(1+(i+1)/5);o+=f'<path d="M{x} {y-1}L{x+r*math.cos(a):.1f} {y-1+r*math.sin(a):.1f}A{r} {r} 0 0 1 {x+r*math.cos(b):.1f} {y-1+r*math.sin(b):.1f}Z" fill="{GL[i]}" stroke="#f7e3bd" stroke-width="{max(1.2,w*.035):.1f}"/>'
    return o
def house(x,b,w,fl,seed=0,lit=1):
    R=random.Random(seed);f=w*.5;h=fl*f;o=f'<path d="M{x} {b}L{x+w*.03} {b-h}H{x+w*.97}L{x+w} {b}Z" fill="url(#wall)" stroke="#1d0f18" stroke-width="3"/>'
    n=7
    for i in range(n):o+=f'<path d="M{x+w*.03+i*w*.94/n:.1f} {b-h}v{-w*.07}l{w*.94/n/2:.1f} {-w*.05}l{w*.94/n/2:.1f} {w*.05}v{w*.07}Z" fill="#f7e3bd" opacity=".9"/>'
    for i in range(1,fl):
        y=b-h+i*f;o+=zig(x+w*.03,y,w*.94,9,w*.055,sw=max(1.5,w*.016))+f'<path d="M{x+w*.02} {y+w*.03}H{x+w*.98}" stroke="#f7e3bd" stroke-width="{max(1.5,w*.018):.1f}" opacity=".85"/>'
    for i in range(fl):
        y=b-h+i*f+f*.42
        if i<fl-2:
            for q in((.25,.75) if w<150 else (.2,.5,.8)):
                q=x+w*q
                if R.random()<lit:o+=qam(q,y,w*.15)
                else:o+=f'<rect x="{q-w*.06}" y="{y-w*.05}" width="{w*.12}" height="{w*.17}" fill="#22121c" stroke="#f7e3bd" stroke-width="2"/>'
        else:
            for q in(.3,.7):o+=f'<rect x="{x+w*q-w*.025}" y="{y}" width="{w*.05}" height="{w*.15}" fill="#1a0d16"/>'
    return o
def minaret(x,b,h,w=46): return f'<path d="M{x-w/2} {b}V{b-h}H{x+w/2}V{b}Z" fill="url(#wall)" stroke="#1d0f18" stroke-width="3"/>'+''.join(zig(x-w/2,b-h*k,w,5,12) for k in(.2,.4,.6,.8,.95))+f'<rect x="{x-w*.8}" y="{b-h-16}" width="{w*1.6}" height="20" fill="#f7e3bd"/><rect x="{x-w*.34}" y="{b-h-80}" width="{w*.68}" height="66" fill="url(#wall)"/><path d="M{x-w*.42} {b-h-78}a{w*.42} {w*.55} 0 0 1 {w*.84} 0Z" fill="#fff0cf"/><path d="M{x} {b-h-100}v-34" stroke="#f0b43c" stroke-width="5"/>'
def sanaa(b=1500,seed=1,lit=.85):
    R=random.Random(seed);o='<g opacity=".55">';x=-40
    while x<1100:w=R.randint(80,120);o+=house(x,b-90,w,R.randint(7,10),R.random(),.7);x+=w+R.randint(-4,14)
    o+='</g>'+minaret(775,b,720);x=-70
    while x<1100:w=R.randint(150,215);o+=house(x,b+60,w,R.randint(5,8),R.random(),lit);x+=w+R.randint(-6,26)
    return o
# ---------- Musnad letters in a 50x100 box, redrawn from the Unicode Old South Arabian shapes ----------
MU={'S':'M25 0V45M0 100V45H50V100','B':'M0 100V0H50V100','A':'M5 0V24H28V55M0 100V55H50V100','M':'M50 0V100M50 0L4 25L42 50L4 75L50 100','R':'M10 0Q50 10 50 50T10 100','H':'M0 0V50H50V0M25 0V100','Y':'M25 46A22 23 0 1 1 25.1 46M25 46V100','N':'M0 0V50H50V100','E':'M25 4A24 46 0 1 0 25.1 4','Q':'M25 26A24 24 0 1 0 25.1 26M25 0V26M25 74V100','T':'M0 0L50 100M50 0L0 100','D':'M0 0H50V100H0ZM0 50H50','Z':'M0 0H50L0 100H50Z','|':'M25 -6V106'}
def mus(word,x,y,h,col,sw=11,extra=''):
    """Right-to-left word; (x,y) is its top right corner."""
    k=h/100;return ''.join(f'<path transform="translate({x-(i+1)*72*k+22*k:.1f} {y}) scale({k})" d="{MU[c]}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="square" stroke-linejoin="miter" {extra}/>' for i,c in enumerate(word))
WORDS=[('SBA',960,560),('MRB',620,560),('MEN',960,760),('QTBN',640,760),('HDRMT',960,960),('HMYR',480,960)]
def carved(word,x,y,h=130): return mus(word,x+4,y+5,h,'#c99a6a',9,'opacity=".5"')+mus(word,x,y,h,'#1a0f18',11)
def lit(word,x,y,h=130): return mus(word,x,y,h,'#ff9a2a',30,'filter="url(#b18)"')+mus(word,x,y,h,'#ffc24a',14)+mus(word,x,y,h,'#fff3cc',6)
def slab(x=60,y=440,w=960,h=1000,cr=1): return f'<path d="M{x+14} {y+10}L{x+w*.4} {y}L{x+w-20} {y+16}L{x+w} {y+h*.5}L{x+w-12} {y+h}L{x+w*.5} {y+h-14}L{x} {y+h-4}L{x+10} {y+h*.4}Z" fill="url(#slab)" stroke="#d99a55" stroke-width="7"/><path d="M{x+44} {y+44}H{x+w-44}V{y+h-44}H{x+44}Z" fill="none" stroke="#1a0f18" stroke-width="7" opacity=".7"/>'+f'<svg x="{x+8}" y="{y+12}" width="{w-22}" height="{h-24}"><rect width="100%" height="100%" filter="url(#rough)"/></svg>'
# ---------- Zain: portrait. Head centre (0,0), chest to y=640 ----------
def _eye(x,look,blink,k=1):
    if blink:return f'<path d="M{x-27*k} -10Q{x} 6 {x+27*k} -10" stroke="#1a0d12" stroke-width="8" fill="none" stroke-linecap="round"/>'
    return f'<path d="M{x-28*k} -9Q{x} {-36*k} {x+28*k} -10Q{x} {8*k} {x-28*k} -9Z" fill="#f7e8cf"/><circle cx="{x+look}" cy="-13" r="{12.5*k}" fill="#2a120c"/><circle cx="{x+look+4}" cy="-18" r="4" fill="#fff3cc"/><path d="M{x-31*k} -7Q{x} {-38*k} {x+31*k} -10" stroke="#1a0d12" stroke-width="7.5" fill="none" stroke-linecap="round"/>'
def _mouth(m,c='#6b2a22'):
    return {'0':f'<path d="M-31 70Q-15 72 0 71Q16 73 33 65" stroke="#4a1a18" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M-20 85Q0 93 20 85" stroke="{c}" stroke-width="7" fill="none" stroke-linecap="round" opacity=".7"/>','1':f'<path d="M-29 72Q0 60 29 72Q16 90 0 90T-29 72Z" fill="#3a1014" stroke="{c}" stroke-width="7"/><path d="M-15 71Q0 67 15 71" stroke="#f7e8cf" stroke-width="5" fill="none"/>','2':f'<path d="M-29 70Q0 54 29 70Q22 104 0 104T-29 70Z" fill="#3a1014" stroke="{c}" stroke-width="7"/><path d="M-17 70Q0 63 17 70" stroke="#f7e8cf" stroke-width="6" fill="none"/><path d="M-13 95Q0 86 13 95" stroke="#b5523f" stroke-width="7" fill="none"/>'}[m]
def zain(mouth='0',blink=False,look=2,brow=0):
    o='<path d="M-330 660C-330 380 -260 270 -120 222H120C260 270 330 380 330 660Z" fill="url(#jacket)" stroke="#080816" stroke-width="7"/><path d="M-86 214L-40 660H52L88 214Z" fill="url(#thobe)"/><path d="M4 260V660" stroke="#8a7f92" stroke-width="5"/>'+''.join(f'<circle cx="4" cy="{y}" r="7" fill="url(#gold)"/>' for y in(300,370,440,510,580))
    o+='<path d="M-120 224L-70 660H-34L-84 214ZM120 224L84 660H48L90 214Z" fill="url(#emb)"/><path d="M-120 224L-70 660M120 224L84 660" stroke="#f0b43c" stroke-width="5"/>'
    o+='<path d="M-58 90H60V226Q0 280 -58 226Z" fill="url(#skin)"/><path d="M-58 118Q0 172 60 118V150Q0 200 -58 146Z" fill="#3a1a18" opacity=".55"/><path d="M-94 214Q0 300 94 214L82 262Q0 326 -84 262Z" fill="#fff1d2" stroke="#8a7f92" stroke-width="4"/>'
    o+='<path d="M-338 660C-350 420 -290 270 -150 212L-70 236C-160 330 -190 470 -196 660Z" fill="url(#shawl)" stroke="#1d0a14" stroke-width="7"/><path d="M-232 660C-226 480 -190 340 -112 232" stroke="#1d0a14" stroke-width="7" fill="none" opacity=".6"/>'
    o+='<path d="M-94 -20Q-122 -34 -114 10Q-108 42 -86 40Z" fill="#6b3a28"/><path d="M94 -20Q124 -36 116 10Q110 44 86 40Z" fill="#dd9a60"/><path d="M-94 -40C-98 -140 98 -140 94 -40C96 34 74 92 38 122Q0 144 -38 122C-74 92 -96 34 -94 -40Z" fill="url(#skin)"/><path d="M-94 -40C-96 34 -74 92 -38 122Q-20 132 -4 134C-44 90 -56 20 -50 -60C-54 -90 -90 -90 -94 -40Z" fill="#2a1020" opacity=".3"/>'
    for x in(-43,43):o+=_eye(x,look,blink)
    o+=f'<path d="M-80 {-47-brow}Q-50 {-68-brow} -18 {-43+brow}M80 {-47-brow}Q50 {-68-brow} 18 {-43+brow}" stroke="#140a10" stroke-width="13" fill="none" stroke-linecap="round"/><path d="M8 -20Q14 14 25 30Q16 44 0 42Q-14 44 -20 32" stroke="#5a2a20" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M12 -30Q18 4 27 24" stroke="#ffd08a" stroke-width="5" fill="none" opacity=".6" stroke-linecap="round"/>'+_mouth(mouth)
    o+='<path d="M-108 4C-132 -100 -112 -186 -30 -196C20 -222 92 -204 110 -140C130 -100 122 -40 106 6C104 -36 98 -62 84 -84C62 -66 34 -70 16 -92C0 -66 -36 -60 -56 -80C-68 -62 -88 -58 -94 -40Z" fill="#120b16"/>'+''.join(f'<path d="{d}" stroke="{c}" stroke-width="6" fill="none" stroke-linecap="round" opacity=".85"/>' for d,c in(('M20 -188Q70 -186 92 -138','#c9824a'),('M50 -150Q86 -132 104 -80','#a86238'),('M-10 -170Q24 -150 28 -110','#5a3440'),('M-70 -160Q-40 -150 -34 -104','#3a2436'),('M-100 -110Q-84 -100 -80 -74','#3a2436'),('M80 -176Q116 -140 114 -70','#ffc06a')))
    return o+'<path d="M94 -30C96 34 74 92 40 120" stroke="#ffcf80" stroke-width="5" fill="none" opacity=".8" stroke-linecap="round"/>'
def jadd(mouth='0',blink=False,look=-3):
    o='<path d="M-340 660C-340 390 -260 280 -120 230H120C260 280 340 390 340 660Z" fill="#4a3028" stroke="#120a10" stroke-width="7"/><path d="M-90 220L-50 660H60L92 220Z" fill="url(#thobe)"/><path d="M120 230L96 660M-120 230L-88 660" stroke="#a8764a" stroke-width="10"/><path d="M-60 80H60V240Q0 280 -60 240Z" fill="url(#skin2)"/>'
    o+='<path d="M-96 -30C-100 -130 100 -130 96 -30C98 40 76 100 38 130Q0 150 -38 130C-76 100 -98 40 -96 -30Z" fill="url(#skin2)"/><path d="M-96 -30C-98 40 -76 100 -38 130C-60 70 -62 0 -54 -60Z" fill="#2a1020" opacity=".32"/>'
    for x in(-43,43):o+=_eye(x,look,blink,.86)
    o+='<path d="M-74 14Q-52 24 -26 16M74 14Q52 24 26 16M-90 -8L-104 -20M-88 4L-104 2M90 -8L104 -20M88 4L104 2M-40 -92Q0 -84 40 -92M-46 -76Q0 -66 46 -76" stroke="#4a241c" stroke-width="4" fill="none" stroke-linecap="round" opacity=".8"/><path d="M-80 -42Q-50 -66 -18 -44M80 -42Q50 -66 18 -44" stroke="#efe6da" stroke-width="15" fill="none" stroke-linecap="round"/><path d="M8 -20Q16 18 30 34Q16 52 0 48Q-16 52 -24 36" stroke="#4a241c" stroke-width="7" fill="none" stroke-linecap="round"/>'
    o+='<path d="M-98 10C-110 110 -80 210 0 232C80 210 112 110 98 10C90 50 74 62 54 60Q26 44 0 58Q-26 44 -54 60C-74 62 -90 50 -98 10Z" fill="url(#beard)"/>'+''.join(f'<path d="M{x} {y}q{dx} 40 {dx//2} 76" stroke="#8d8894" stroke-width="4" fill="none" opacity=".6"/>' for x,y,dx in((-66,80,14),(-34,110,10),(0,124,0),(34,110,-10),(66,80,-14)))+g(_mouth(mouth),0,16,.9)
    return o+'<path d="M-122 -44C-150 -190 -40 -226 10 -220C110 -222 148 -140 122 -44C70 -96 -70 -96 -122 -44Z" fill="url(#turb)" stroke="#1d0a14" stroke-width="7"/><path d="M-124 -60C-60 -130 50 -150 128 -92M-112 -120C-50 -180 40 -190 104 -156" stroke="#1d0a14" stroke-width="6" fill="none" opacity=".55"/><path d="M104 -100Q190 -80 166 60Q140 40 110 -30Z" fill="url(#turb)" stroke="#1d0a14" stroke-width="6"/><path d="M96 -20C98 20 92 60 84 86" stroke="#ffcf80" stroke-width="5" fill="none" opacity=".7"/>'
# ---------- Zain from behind, feet at (0,0), 560 tall ----------
def back(step=0):
    a,b=(-26,24) if step==0 else (26,-24)
    o='<ellipse cy="4" rx="120" ry="16" fill="#04040f" opacity=".5"/>'+f'<path d="M-30 -110L{-32+a*.3} {-14 if a<0 else -4}M30 -110L{32+b*.3} {-14 if b<0 else -4}" stroke="#6b3a28" stroke-width="26" stroke-linecap="round"/><path d="M{-52+a*.3} {-8 if a<0 else 2}h44M{12+b*.3} {-8 if b<0 else 2}h44" stroke="#1a0d12" stroke-width="13" stroke-linecap="round"/>'
    o+='<path d="M-84 -330L-92 -78Q0 -52 92 -78L84 -330Z" fill="url(#thobe)"/><path d="M-30 -300L-38 -72M26 -300L34 -72M60 -280L70 -80" stroke="#6a6488" stroke-width="5" opacity=".55"/><path d="M-94 -420Q-132 -330 -112 -222M94 -420Q132 -330 112 -222" stroke="url(#jacket)" stroke-width="44" stroke-linecap="round" fill="none"/><path d="M-104 -430Q0 -486 104 -430L92 -262Q0 -238 -92 -262Z" fill="url(#jacket)" stroke="#080816" stroke-width="5"/><path d="M-92 -276Q0 -252 92 -276V-246Q0 -222 -92 -246Z" fill="url(#emb)" stroke="#f0b43c" stroke-width="4"/>'
    o+='<path d="M-110 -424Q-60 -478 20 -462L-20 -300Q-60 -240 -96 -226Q-126 -330 -110 -424Z" fill="url(#shawl)" stroke="#1d0a14" stroke-width="5"/><rect x="-22" y="-482" width="46" height="40" fill="#8a4f34"/><ellipse cx="2" cy="-522" rx="50" ry="58" fill="#120b16"/><path d="M-46 -540Q-50 -596 6 -594Q60 -588 54 -526" fill="#120b16"/><path d="M28 -574Q56 -548 48 -496M112 -400Q132 -320 122 -240M88 -240L94 -90" stroke="#ffcf80" stroke-width="6" fill="none" stroke-linecap="round" opacity=".9"/>'
    return o
# ---------- Rulers and people ----------
def queen(): # from behind, feet (0,0), 640 tall
    o='<path d="M-190 6C-150 -160 -110 -300 -84 -420H84C110 -300 170 -160 230 10Q20 50 -190 6Z" fill="url(#red)" stroke="#1d0a14" stroke-width="6"/><path d="M-40 -400C-60 -260 -90 -120 -110 16M10 -400C10 -260 14 -120 20 28M54 -400C74 -260 120 -110 150 18" stroke="#2a0814" stroke-width="7" fill="none" opacity=".6"/><path d="M-188 -8Q20 34 228 -4" stroke="#f0b43c" stroke-width="16" fill="none"/>'
    o+='<path d="M-96 -424Q0 -486 96 -424L88 -340Q0 -310 -88 -340Z" fill="#8a1f2e"/><path d="M-98 -426Q0 -376 98 -426L92 -388Q0 -340 -92 -388Z" fill="url(#gold)" stroke="#5a2f10" stroke-width="4"/><path d="M-62 -540C-96 -440 -118 -260 -124 -110Q0 -70 124 -110C118 -260 96 -440 62 -540Z" fill="#e8d2b0" opacity=".82"/><path d="M-30 -520C-44 -380 -56 -240 -60 -94M30 -520C44 -380 56 -240 60 -94" stroke="#a87a5a" stroke-width="5" opacity=".6"/>'
    return o+'<ellipse cy="-540" rx="60" ry="66" fill="#e8d2b0"/><path d="M-64 -566L-76 -650L-44 -614L-28 -684L0 -628L28 -684L44 -614L76 -650L64 -566Q0 -540 -64 -566Z" fill="url(#gold)" stroke="#5a2f10" stroke-width="5" stroke-linejoin="round"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="{c}"/>' for x,y,c in((0,-586,'#d8553a'),(-38,-584,'#3fb7a5'),(38,-584,'#3fb7a5')))+'<path d="M96 -330C130 -200 176 -90 216 -10" stroke="#ffcf80" stroke-width="7" fill="none" opacity=".85"/>'
def king(): # facing us, backlit, feet (0,0), 640 tall
    o='<path d="M-230 8C-190 -170 -160 -330 -110 -430H110C160 -330 190 -170 230 8Q0 40 -230 8Z" fill="url(#red)" stroke="#1d0a14" stroke-width="6"/><path d="M-86 -420L-96 -10Q0 14 96 -10L86 -420Z" fill="#241a3a"/><path d="M-96 -40Q0 -14 96 -40V-8Q0 18 -96 -8Z" fill="url(#emb)"/><path d="M-90 -260Q0 -236 90 -260V-226Q0 -202 -90 -226Z" fill="url(#gold)"/>'
    o+='<path d="M-60 -420H60L40 -300H-40Z" fill="url(#gold)" stroke="#5a2f10" stroke-width="4"/>'+''.join(f'<path d="M-46 {y}H46" stroke="#5a2f10" stroke-width="4"/>' for y in(-396,-370,-344))+'<path d="M140 -400Q190 -330 176 -260" stroke="#8a1f2e" stroke-width="50" fill="none" stroke-linecap="round"/><circle cx="178" cy="-236" r="22" fill="#96593a"/><path d="M178 0V-600" stroke="#c98a3c" stroke-width="13"/><path d="M178 -690L204 -600H152Z" fill="url(#gold)" stroke="#5a2f10" stroke-width="4"/>'
    return o+'<path d="M-52 -520C-56 -590 56 -590 52 -520C54 -470 30 -440 0 -434C-30 -440 -54 -470 -52 -520Z" fill="url(#skin2)"/><path d="M-54 -510C-56 -440 -30 -400 0 -396C30 -400 56 -440 54 -510Q40 -474 0 -476Q-40 -474 -54 -510Z" fill="#160c14"/><path d="M-38 -512q13 -14 26 0q-13 8 -26 0ZM12 -512q13 -14 26 0q-13 8 -26 0Z" fill="#f7e8cf"/><circle cx="-24" cy="-513" r="6" fill="#160c14"/><circle cx="26" cy="-513" r="6" fill="#160c14"/><path d="M-42 -526q16 -10 32 1M42 -526q-16 -10 -32 1" stroke="#160c14" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M-64 -540L-72 -624L-36 -588L0 -644L36 -588L72 -624L64 -540Q0 -560 -64 -540Z" fill="url(#gold)" stroke="#5a2f10" stroke-width="5" stroke-linejoin="round"/>'
def man(c='#5a3a3a',t='#d9c7a8',staff=False): return f'<path d="M-52 4C-48 -110 -44 -170 -30 -200H30C44 -170 48 -110 52 4Z" fill="{c}" stroke="#120a10" stroke-width="4"/><path d="M-50 -90Q0 -78 50 -90" stroke="#f0b43c" stroke-width="7" fill="none"/><ellipse cy="-222" rx="22" ry="26" fill="#8a4f34"/><path d="M-28 -226C-34 -266 34 -266 28 -226Q0 -240 -28 -226Z" fill="{t}"/><path d="M34 -180Q50 -100 50 -4" stroke="#ffcf80" stroke-width="4" fill="none" opacity=".8"/>'+('<path d="M-62 4V-250" stroke="#6b4226" stroke-width="8"/>' if staff else '')
def camel(p=0):
    L=[[(-82,-96,-112,-46,-100,0),(-62,-90,-54,-44,-40,0),(74,-100,54,-48,44,0),(94,-100,104,-52,122,0)],[(-82,-96,-72,-46,-64,0),(-62,-90,-88,-46,-86,-8),(74,-100,88,-50,92,0),(94,-100,74,-50,72,-8)]][p]
    o=''.join(f'<path d="M{a} {b}Q{c} {d} {e} {f}" stroke="{k}" stroke-width="19" fill="none" stroke-linecap="round"/>' for (a,b,c,d,e,f),k in zip(L,('#5e3324','#8a5233','#5e3324','#8a5233')))
    o+='<path d="M-196 -240Q-186 -268 -152 -268Q-128 -266 -124 -244Q-126 -196 -106 -166Q-90 -148 -66 -158Q-40 -174 -18 -214Q2 -246 26 -212Q48 -172 86 -164Q114 -156 116 -124Q116 -94 102 -86Q40 -66 -30 -74Q-96 -76 -120 -120Q-136 -160 -146 -216Q-156 -226 -190 -224Z" fill="url(#stone)" stroke="#1d0f18" stroke-width="5" stroke-linejoin="round"/><path d="M-140 -266l6 -18l10 20" fill="#7d5640" stroke="#1d0f18" stroke-width="4"/><circle cx="-160" cy="-250" r="5" fill="#120a10"/><path d="M112 -140Q134 -110 126 -70" stroke="#5e3324" stroke-width="8" fill="none"/><path d="M-152 -268Q-170 -238 -150 -222M-190 -236L-60 -170" stroke="#d8553a" stroke-width="5" fill="none"/>'
    return o+'<path d="M-62 -164Q0 -262 70 -170L78 -84Q6 -66 -62 -84Z" fill="url(#shawl)" stroke="#1d0a14" stroke-width="5"/><path d="M-60 -92l4 22M-30 -86l2 22M0 -82v22M30 -82l-1 22M60 -88l-2 22" stroke="#f0b43c" stroke-width="6"/><path d="M-44 -168Q-56 -108 -14 -104Q22 -108 12 -172Z" fill="#c99a6a" stroke="#4a2a1c" stroke-width="5"/><path d="M-40 -150Q-16 -138 12 -150" stroke="#4a2a1c" stroke-width="6"/><path d="M-30 -204h60v32h-60Z" fill="#c99a6a" stroke="#4a2a1c" stroke-width="5"/>'
def palm(seed=0,h=420):
    R=random.Random(seed);b=R.randint(-50,50);o=f'<path d="M-15 0Q{b*.3} {-h*.5} {b-7} {-h}H{b+9}Q{b*.3+22} {-h*.5} 17 0Z" fill="url(#stone)" stroke="#1d0f18" stroke-width="4"/>'+''.join(f'<path d="M{b*(i/9)**1.6-12:.0f} {-h*i/9:.0f}l13 8l13 -8" stroke="#33191f" stroke-width="4" fill="none"/>' for i in range(1,9))
    for a in(-172,-150,-124,-98,-70,-44,-22,4,-186):
        t=math.radians(a);l=R.randint(165,215);ex,ey=b+l*math.cos(t),-h+l*math.sin(t)*.75+62;mx,my=b+l*.55*math.cos(t),-h+l*.8*math.sin(t)-26;o+=f'<path d="M{b} {-h}Q{mx:.0f} {my:.0f} {ex:.0f} {ey:.0f}Q{mx+4:.0f} {my+42:.0f} {b} {-h}Z" fill="url(#green)" stroke="#16301f" stroke-width="3"/>'
    return o+''.join(f'<circle cx="{b+x}" cy="{-h+y}" r="10" fill="#d8692a"/>' for x,y in((-16,22),(0,30),(16,22),(-8,42),(9,42)))
def bush(seed=0):
    R=random.Random(seed);return ''.join(f'<ellipse cx="{R.randint(-90,90)}" cy="{-R.randint(16,86)}" rx="{R.randint(34,56)}" ry="{R.randint(24,40)}" fill="url(#green)"/>' for _ in range(11))+''.join(f'<circle cx="{R.randint(-95,95)}" cy="{-R.randint(16,96)}" r="{R.randint(8,13)}" fill="{R.choice(["#d8553a","#f0b43c","#b8324a"])}"/>' for _ in range(10))
# ---------- The dam ----------
def blocks(x,y,w,h,seed=0,bh=44):
    R=random.Random(seed);o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#stone)"/>'
    for r in range(int(h//bh)+1):
        yy=y+r*bh;xx=x-R.randint(0,60);o+=f'<path d="M{x} {yy}H{x+w}" stroke="#1d0f18" stroke-width="4" opacity=".7"/>'
        while xx<x+w:
            bw=R.randint(70,120)
            if xx>x and yy+bh<=y+h:o+=f'<path d="M{xx} {yy}v{bh}" stroke="#1d0f18" stroke-width="4" opacity=".7"/>'
            if R.random()<.3 and xx>x and xx+bw<x+w and yy+bh<=y+h:o+=f'<rect x="{xx}" y="{yy}" width="{bw}" height="{bh}" fill="#ffcf80" opacity="{R.uniform(.06,.2):.2f}"/>'
            xx+=bw
    return o+f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#120a10" stroke-width="7"/>'
def tower(x,y,w,h,seed): return blocks(x,y,w,h,seed)+blocks(x-14,y-40,w+28,44,seed+1)+mus('SBA',x+w*.5+58,y+50,66,'#ffcf80',9,'opacity=".8"')
def shibam(b,seed,n0=-40,wm=(90,135),fl=(6,9)):
    R=random.Random(seed);x=n0;o=''
    while x<1120:
        w=R.randint(*wm);f=R.randint(*fl);h=f*58;o+=f'<path d="M{x} {b}L{x+7} {b-h}H{x+w-7}L{x+w} {b}Z" fill="url(#wall)" stroke="#1d0f18" stroke-width="4"/><path d="M{x+7} {b-h}H{x+w-7}L{x+w-5} {b-h+44}H{x+5}Z" fill="#f7e3bd" opacity=".9"/>'
        for i in range(1,f):
            for q in(.24,.5,.76):o+=f'<rect x="{x+w*q-7:.0f}" y="{b-h+i*58+6}" width="14" height="27" fill="{"#ffbf55" if R.random()<.35 else "#24121b"}" stroke="#f7e3bd" stroke-width="2"/>'
        x+=w-3
    return o
def terraces(b,x0,x1,n,seed,step=62):
    R=random.Random(seed);o=''
    for i in range(n,-1,-1):
        y=b-i*step;k=i/n;a=x0+(x1-x0)*.5*k*.9;c=x1-(x1-x0)*.5*k*.9;q=R.randint(-24,24);o+=f'<path d="M{a:.0f} {y}Q{(a+c)/2+q:.0f} {y-34} {c:.0f} {y}V{y+step+30}H{a:.0f}Z" fill="url(#green)"/><path d="M{a:.0f} {y}Q{(a+c)/2+q:.0f} {y-34} {c:.0f} {y}" stroke="#ffe08a" stroke-width="5" fill="none"/><path d="M{a:.0f} {y+step-12}Q{(a+c)/2+q:.0f} {y+step-46} {c:.0f} {y+step-12}" stroke="#4a2c26" stroke-width="14" fill="none" stroke-dasharray="20 4"/>'
    return o
def cloud(seed=0):
    R=random.Random(seed);return '<g filter="url(#b18)">'+''.join(f'<ellipse cx="{R.randint(-330,330)}" cy="{R.randint(-34,34)}" rx="{R.randint(110,230)}" ry="{R.randint(28,58)}" fill="#ffe3b0" opacity=".55"/>' for _ in range(9))+'</g>'
def dustball(seed=0): 
    R=random.Random(seed);return '<g filter="url(#b18)">'+''.join(f'<circle cx="{R.randint(-150,150)}" cy="{R.randint(-110,110)}" r="{R.randint(60,130)}" fill="{R.choice(["#a8704a","#7a4a3a","#c98f5c"])}" opacity=".6"/>' for _ in range(9))+'</g>'
def banner(c='#8a1f2e'): return f'<path d="M0 0V-520" stroke="#c98a3c" stroke-width="12"/><path d="M4 -510Q90 -540 160 -505T300 -512Q280 -440 305 -372Q230 -350 160 -372T4 -360Z" fill="{c}" stroke="#1d0a14" stroke-width="5"/>'+mus('HMYR',262,-476,70,'#ffcf80',10)
def hand(): # reaching up from below; index fingertip at (0,0)
    return '<path d="M120 640C100 470 92 420 60 330C-70 300 -96 220 -92 150Q-84 122 -58 138L-34 196L-30 20Q-26 -6 0 -6T28 20L34 160L44 128Q70 104 88 134L92 176Q118 156 134 186L140 226Q164 212 176 244C190 330 200 400 250 640Z" fill="url(#skin)" stroke="#3a1a18" stroke-width="7" stroke-linejoin="round"/><path d="M34 160L36 214M92 176L90 230M140 226L134 270M-14 26Q0 14 14 26" stroke="#3a1a18" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M96 560Q180 520 244 548L276 900H110Z" fill="url(#thobe)" stroke="#4a3a4a" stroke-width="6"/><path d="M100 566Q180 526 246 556L250 590Q180 562 102 602Z" fill="url(#emb)" stroke="#f0b43c" stroke-width="4"/>'
def chisel(): return '<path d="M0 0L-17 -52L-15 -300H15L17 -52Z" fill="#8f96a8" stroke="#1a1420" stroke-width="6"/><path d="M4 -60V-290" stroke="#fff3cc" stroke-width="6"/><rect x="-23" y="-326" width="46" height="34" rx="7" fill="#5a4a4a" stroke="#1a1420" stroke-width="6"/><path d="M-70 -120Q-60 -190 10 -186Q70 -182 78 -130L150 60L60 90L30 -40Q-50 -50 -70 -120Z" fill="url(#skin)" stroke="#3a1a18" stroke-width="7" stroke-linejoin="round"/><path d="M-60 -140Q0 -124 60 -140M-64 -104Q0 -90 54 -104M-46 -72Q0 -60 40 -70" stroke="#3a1a18" stroke-width="6" fill="none"/>'
def hammer(): return '<path d="M0 30L250 170" stroke="#6b4226" stroke-width="30" stroke-linecap="round"/><path d="M-50 -34L30 -74L74 14L-6 54Z" fill="#6f7688" stroke="#1a1420" stroke-width="7" stroke-linejoin="round"/><path d="M-40 -26L26 -60" stroke="#fff3cc" stroke-width="7"/>'
def lantern(): return glow(0,0,300,.8)+'<path d="M-40 60H40L30 -44H-30Z" fill="#ffd257" stroke="#3a2010" stroke-width="8"/><path d="M0 -44V60M-46 62H46M-36 -46H36L0 -86Z" stroke="#3a2010" stroke-width="9" fill="#8a561a"/><circle cy="-100" r="16" fill="none" stroke="#8a561a" stroke-width="7"/><ellipse cy="14" rx="12" ry="24" fill="#fff8dc"/>'
def column(x,y,w,h): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#stone)" stroke="#120a10" stroke-width="5"/><rect x="{x-w*.16}" y="{y-10}" width="{w*1.32}" height="46" fill="url(#stone)" stroke="#120a10" stroke-width="5"/><rect x="{x-w*.1}" y="{y+36}" width="{w*1.2}" height="22" fill="url(#gold)"/><rect x="{x-w*.14}" y="{y+h-40}" width="{w*1.28}" height="44" fill="url(#stone)" stroke="#120a10" stroke-width="5"/>'
