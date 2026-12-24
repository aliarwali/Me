"""Reusable 2D characters and sets for the series. Every function returns SVG text."""
import random,math,os
DEFS=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'defs.svgfrag')).read()
DEFS=DEFS.replace('</defs>','''<linearGradient id="night" x2="0" y2="1"><stop stop-color="#081a30"/><stop offset="1" stop-color="#2d6478"/></linearGradient>
<linearGradient id="floor" x2="0" y2="1"><stop stop-color="#4a6570"/><stop offset="1" stop-color="#16262e"/></linearGradient>
<linearGradient id="ncoat" x2="1" y2=".2"><stop stop-color="#4b2f20"/><stop offset="1" stop-color="#87593a"/></linearGradient></defs>''')
def g(c,x=0,y=0,s=1,r=0,px=0,py=0,o=1):
    """Place art so that its own point (px,py) lands on (x,y)."""
    return f'<g opacity="{o}" transform="translate({x} {y}) rotate({r}) scale({s}) translate({-px} {-py})">{c}</g>'
def page(*c,vig=1): return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920" width="1080" height="1920">'+DEFS+''.join(c)+f'<rect width="1080" height="1920" fill="url(#vig)" opacity="{vig}"/></svg>'
def drawer(x,y,w=168,h=116):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="url(#dr)" stroke="#2c170d" stroke-width="7"/><rect x="{x+12}" y="{y+11}" width="{w-24}" height="{h-22}" rx="6" fill="none" stroke="#b57a48" stroke-opacity=".45" stroke-width="3"/><rect x="{x+w/2-34}" y="{y+22}" width="68" height="28" rx="3" fill="#e2c48f" stroke="url(#brass)" stroke-width="5"/><path d="M{x+w/2-25} {y+72}h50q-3 25 -25 25t-25 -25Z" fill="url(#brass)"/>'
RAIN=True   # False when rain is animated separately
def rain(n,x0,y0,x1,y1,seed=1,w=3,op=.7):
    if not RAIN:return ''
    R=random.Random(seed);o=''
    for _ in range(n):
        x=R.randint(x0,x1);y=R.randint(y0,y1);l=R.randint(18,46);o+=f'<path d="M{x} {y}l{-l*.35:.0f} {l}" stroke="#cfeaf2" stroke-opacity="{R.uniform(.25,op):.2f}" stroke-width="{w}" stroke-linecap="round"/>'
    return o
def window():
    o='<path d="M62 672V330a218 218 0 0 1 436 0V672Z" fill="#4c3325" stroke="#25140c" stroke-width="8"/><g clip-path="url(#win)"><rect x="80" y="130" width="400" height="520" fill="url(#sky)"/><circle cx="350" cy="270" r="52" fill="#f6edc4" opacity=".85"/><rect x="60" y="500" width="440" height="95" rx="16" fill="#702b2b"/>'
    o+=''.join(f'<rect x="{96+i*66}" y="522" width="42" height="36" rx="5" fill="#ffd87a"/>' for i in range(6))
    return o+rain(75,80,120,490,630)+'</g><path d="M280 140V640M90 400H470" stroke="#4c3325" stroke-width="13"/><rect x="45" y="640" width="470" height="36" rx="8" fill="#6b4329"/>'
def office(win=True):
    o='<rect width="1080" height="1920" fill="url(#wall)"/>'
    for r in range(16):
        for c in range(6):
            x=20+c*176;y=20+r*124
            if win and x<500 and y<690: continue
            o+=drawer(x,y)
    return o+(window() if win else '')
def desk(y=1545):
    R=random.Random(4);o=f'<rect y="{y}" width="1080" height="{1930-y}" fill="url(#desk)"/><path d="M0 {y}H1080" stroke="#f0b064" stroke-width="10"/>'
    for i in range((1920-y)//24):
        yy=y+35+i*23;x=R.randint(0,700);o+=f'<path d="M{x} {yy}q{R.randint(80,180)} {R.randint(-8,8)} {R.randint(240,420)} 0" stroke="#35190a" stroke-opacity=".35" stroke-width="4" fill="none"/>'
    return o
def bell(): return '<ellipse cx="560" cy="1730" rx="105" ry="22" fill="#1a0a04" opacity=".5" filter="url(#s2)"/><path d="M478 1712Q480 1630 560 1630T642 1712Z" fill="url(#brass)" stroke="#6b430f" stroke-width="6"/><rect x="462" y="1708" width="196" height="24" rx="12" fill="#8a561a"/><circle cx="560" cy="1620" r="13" fill="url(#brass)"/><path d="M508 1690Q514 1652 548 1648" stroke="#fff3c0" stroke-width="8" fill="none" stroke-linecap="round"/>'
def books(): return '<g transform="rotate(-6 200 1740)"><rect x="60" y="1690" width="270" height="56" rx="7" fill="#1f5a63" stroke="#0e2d33" stroke-width="6"/><rect x="78" y="1636" width="240" height="54" rx="7" fill="#93372f" stroke="#45130f" stroke-width="6"/><path d="M100 1636v54M290 1636v54M84 1690v56M306 1690v56" stroke="#e8c26a" stroke-width="7"/></g>'
def suitcase(): return '<g transform="rotate(7 900 1800)"><rect x="745" y="1735" width="400" height="230" rx="22" fill="#6f3d22" stroke="#2c170d" stroke-width="9"/><path d="M835 1735v230" stroke="#3a1d0e" stroke-width="26"/><rect x="900" y="1780" width="120" height="66" rx="6" fill="#edd4a2" stroke="#8a6030" stroke-width="4"/><path d="M920 1803h80M920 1823h55" stroke="#8a6030" stroke-width="5"/></g>'
def lamp(x=150,y=1545): return f'<circle cx="{x+95}" cy="{y-240}" r="330" fill="url(#glow)" opacity=".55"/><rect x="{x-62}" y="{y-6}" width="124" height="26" rx="12" fill="#8a561a"/><path d="M{x} {y}C{x-70} {y-170} {x-40} {y-330} {x+70} {y-330}" stroke="#a86a1c" stroke-width="15" fill="none"/><path d="M{x+10} {y-262}Q{x+30} {y-372} {x+110} {y-362}T{x+190} {y-250}Z" fill="url(#brass)" stroke="#6b430f" stroke-width="6"/><ellipse cx="{x+100}" cy="{y-254}" rx="68" ry="13" fill="#fff3c0"/>'
def glow(x,y,r,o=.6): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#glow)" opacity="{o}"/>'
def dim(o=.45,c='#05121f'): return f'<rect width="1080" height="1920" fill="{c}" opacity="{o}"/>'
def dust(x,y,n=40,seed=2):
    R=random.Random(seed);o=''
    for _ in range(n):
        t=R.uniform(0,6.28);r=R.uniform(90,460);o+=f'<circle cx="{x+r*math.cos(t):.0f}" cy="{y+r*math.sin(t):.0f}" r="{R.uniform(2,6):.1f}" fill="#fff0b5" opacity="{R.uniform(.3,.9):.2f}"/>'
    return o

# ---------- Zain: own space, head centre ~(370,960), body to y=2100 ----------
ZM={'open':'<path d="M320 1052Q374 1072 430 1048Q424 1115 376 1115T320 1052Z" fill="#6d1f1c" stroke="#5a2a1a" stroke-width="5"/><path d="M329 1057Q374 1073 421 1053L418 1070Q374 1086 333 1072Z" fill="#fff"/><path d="M345 1101Q376 1080 406 1101Q376 1122 345 1101Z" fill="#e0675a"/>',
'smile':'<path d="M322 1058Q376 1102 428 1054" stroke="#5a2a1a" stroke-width="9" fill="none" stroke-linecap="round"/>',
'talk':'<path d="M342 1062Q376 1050 410 1062Q406 1100 376 1100T342 1062Z" fill="#6d1f1c" stroke="#5a2a1a" stroke-width="5"/><path d="M356 1093Q376 1080 396 1093Q376 1104 356 1093Z" fill="#e0675a"/>',
'soft':'<path d="M345 1070Q376 1084 408 1068" stroke="#5a2a1a" stroke-width="8" fill="none" stroke-linecap="round"/>'}
ZB={'up':'M262 912Q290 874 340 884M406 884Q455 872 484 910','flat':'M262 906Q300 884 340 896M406 896Q447 882 484 904','kind':'M260 914Q296 892 340 882M406 882Q452 890 486 912'}
def zain(mouth='open',brow='up',look=(13,-14),arm=False,tilt=7,blink=False):
    lx,ly=look
    o='<path d="M165 2100C145 1390 180 1240 265 1195H470C575 1235 610 1390 603 2100Z" fill="url(#coat)" stroke="#111831" stroke-width="8"/><path d="M372 1230V2100" stroke="#111831" stroke-width="6"/>'
    for y in range(1330,2090,80):
        for x in(330,414):o+=f'<circle cx="{x}" cy="{y}" r="15" fill="url(#brass)" stroke="#6b430f" stroke-width="3"/>'
    o+='<path d="M222 1330Q205 1500 214 2100" stroke="#111831" stroke-width="6" fill="none"/>'
    if arm:o+='<path d="M500 1262C590 1260 612 1160 618 1068" fill="none" stroke="#111831" stroke-width="112" stroke-linecap="round"/><path d="M500 1262C590 1260 612 1160 618 1068" fill="none" stroke="#33446f" stroke-width="97" stroke-linecap="round"/><path d="M563 1056L673 1070" stroke="#1c2747" stroke-width="34" stroke-linecap="round"/><path d="M583 1035C573 990 588 958 613 948L627 900Q640 884 650 903L645 950Q676 965 667 1008L659 1043Z" fill="url(#skin)" stroke="#75402a" stroke-width="6" stroke-linejoin="round"/><path d="M611 972l3 30M631 972l1 30" stroke="#75402a" stroke-width="4" stroke-linecap="round"/>'
    else:o+='<path d="M545 1330Q562 1500 553 2100" stroke="#111831" stroke-width="6" fill="none"/>'
    o+=f'<path d="M325 1100h90v110h-90Z" fill="#b87049"/><g transform="rotate({tilt} 370 960)"><ellipse cx="216" cy="985" rx="34" ry="45" fill="#c57d53" stroke="#75402a" stroke-width="6"/><ellipse cx="526" cy="985" rx="32" ry="44" fill="#e3a071" stroke="#75402a" stroke-width="6"/><path d="M225 930C225 800 515 800 517 930C525 1070 455 1142 371 1142S217 1070 225 930Z" fill="url(#skin)" stroke="#75402a" stroke-width="6"/>'
    hair=[(230,900,48),(222,850,50),(255,800,56),(310,765,58),(375,750,62),(440,765,57),(495,805,52),(520,857,46),(512,900,32),(290,832,48),(350,818,50),(410,828,44),(462,842,42)]
    o+=''.join(f'<circle cx="{x}" cy="{y}" r="{r+5}" fill="#24130d"/>' for x,y,r in hair)
    o+=''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#432619"/><path d="M{x-r*.45:.0f} {y+r*.1:.0f}a{r*.5:.0f} {r*.5:.0f} 0 1 1 {r*.85:.0f} {r*.25:.0f}" stroke="#7d4c2d" stroke-width="7" fill="none" stroke-linecap="round"/>' for x,y,r in hair)
    for x in(302,442):o+=f'<path d="M{x-42} 972Q{x} 1008 {x+42} 972" stroke="#4a2517" stroke-width="11" fill="none" stroke-linecap="round"/>' if blink else f'<ellipse cx="{x}" cy="972" rx="44" ry="51" fill="#fffaf0" stroke="#4a2517" stroke-width="6"/><circle cx="{x+lx}" cy="{972+ly}" r="28" fill="#6b3818"/><circle cx="{x+lx*1.1}" cy="{972+ly*1.1}" r="16" fill="#1c0d07"/><circle cx="{x+lx+10}" cy="{972+ly-12}" r="9" fill="#fff"/>'
    o+=f'<path d="{ZB[brow]}" stroke="#321a10" stroke-width="15" fill="none" stroke-linecap="round"/><path d="M365 1003Q381 1031 397 1007" stroke="#8b4d30" stroke-width="8" fill="none" stroke-linecap="round"/>{ZM[mouth]}<ellipse cx="264" cy="1040" rx="30" ry="18" fill="#ee7a55" opacity=".4"/><ellipse cx="482" cy="1036" rx="30" ry="18" fill="#ff8a5a" opacity=".45"/>'
    o+=''.join(f'<circle cx="{x}" cy="{y}" r="4" fill="#a45d38"/>' for x,y in((250,1022),(270,1031),(288,1021),(460,1020),(480,1029),(497,1018)))+'</g>'
    o+='<path d="M420 1190L470 1420L385 1432L358 1200Z" fill="#cf8d1f" stroke="#6b430f" stroke-width="7" stroke-linejoin="round"/>'+''.join(f'<path d="M{392+i*14} {1430-i*2}l4 34" stroke="#e5a838" stroke-width="8" stroke-linecap="round"/>' for i in range(6))
    return o+'<path d="M205 1165C250 1115 500 1110 545 1160C566 1215 510 1250 380 1250S186 1220 205 1165Z" fill="#e3a42f" stroke="#6b430f" stroke-width="7"/><path d="M235 1185Q380 1225 520 1176M255 1215Q380 1243 495 1210" stroke="#a96d15" stroke-width="7" fill="none" stroke-linecap="round"/>'

# ---------- Farda: own space, base ~(795,1600), top 1122 ----------
FM={'scream':'<path d="M704 1283Q800 1235 896 1275Q900 1372 812 1376Q712 1372 704 1283Z" fill="#54111d" stroke="#b02a3a" stroke-width="13"/><path d="M750 1352Q806 1312 858 1348Q812 1374 750 1352Z" fill="#e0675a"/>',
'dry':'<path d="M716 1312Q806 1282 890 1296" stroke="#54111d" stroke-width="30" fill="none" stroke-linecap="round"/><path d="M716 1312Q806 1282 890 1296" stroke="#c9364a" stroke-width="15" fill="none" stroke-linecap="round"/>',
'talk':'<path d="M716 1292Q806 1262 888 1284Q880 1334 806 1338Q728 1334 716 1292Z" fill="#54111d" stroke="#b02a3a" stroke-width="13"/>',
'small':'<ellipse cx="806" cy="1306" rx="34" ry="30" fill="#54111d" stroke="#b02a3a" stroke-width="13"/>'}
def farda(mouth='scream',lids=0,shadow=True):
    o='<ellipse cx="800" cy="1608" rx="150" ry="24" fill="#1a0a04" opacity=".55" filter="url(#s2)"/>' if shadow else ''
    o+='<g clip-path="url(#sock)"><rect x="620" y="1100" width="340" height="530" fill="#f5e3c3"/>'
    for i in range(6):
        y=1105+i*88;o+=f'<path d="M620 {y+14}Q795 {y-20} 960 {y+14}V{y+56}Q795 {y+22} 620 {y+56}Z" fill="#cc3040"/>'
    for r in range(37):
        o+='<path d="'+''.join(f'M{640+c*20} {1115+r*14}l6 7l6 -7' for c in range(16))+'" stroke="#5e1523" stroke-opacity=".17" stroke-width="3" fill="none"/>'
    o+='<path d="M620 1560H960" stroke="#dcc19a" stroke-width="5"/><rect x="620" y="1100" width="340" height="530" fill="url(#sockshade)"/></g><use href="#sp" fill="none" stroke="#5e1523" stroke-width="8"/>'+FM[mouth]
    for x,y,r,c,d in((752,1200,49,'#2f86c4','#174a74'),(860,1196,33,'#8a4a24','#4c2410')):
        o+=f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{d}" stroke-width="7"/><circle cx="{x}" cy="{y}" r="{r*.7:.0f}" fill="none" stroke="{d}" stroke-opacity=".6" stroke-width="4"/>'
        q=r*.24
        for i,j in((-q,-q),(q,-q),(-q,q),(q,q)):o+=f'<circle cx="{x+i:.0f}" cy="{y+j:.0f}" r="{r*.12:.0f}" fill="#1c0d07"/>'
        o+=f'<path d="M{x-q} {y-q}L{x+q} {y+q}M{x+q} {y-q}L{x-q} {y+q}" stroke="#fff3d6" stroke-width="5"/>'
        if lids:
            k=r+6;h=k*(1-2*lids);w=math.sqrt(k*k-h*h);o+=f'<path d="M{x-w:.0f} {y-h:.0f}A{k} {k} 0 {1 if h<0 else 0} 1 {x+w:.0f} {y-h:.0f}Z" fill="#cc3040" stroke="#5e1523" stroke-width="6"/>'
    return o+'<circle cx="853" cy="1478" r="32" fill="#e2bd83" stroke="#4c2410" stroke-width="5" stroke-dasharray="11 8"/>'

# ---------- Shamsa: own space, canopy centre (0,0) ----------
def _sf(mouth,look,brow,dx=55,y=-72,k=1,blink=False):
    lx,ly=look;o=''
    for x in(-dx,dx):o+=f'<path d="M{x-36*k} {y}Q{x} {y+32*k} {x+36*k} {y}" stroke="#7c4708" stroke-width="{9*k}" fill="none" stroke-linecap="round"/>' if blink else f'<ellipse cx="{x}" cy="{y}" rx="{39*k}" ry="{46*k}" fill="#fffdf2" stroke="#7c4708" stroke-width="5"/><circle cx="{x+lx}" cy="{y+ly}" r="{21*k}" fill="#4a2510"/><circle cx="{x+lx+8*k}" cy="{y+ly-10*k}" r="{8*k}" fill="#fff"/>'
    b={'worry':(-52,-74),'brave':(-64,-66),'happy':(-66,-66)}[brow]
    e,i=y+b[0]*k,y+b[1]*k
    o+=f'<path d="M{-dx-34*k} {e}Q{-dx} {min(e,i)-14*k} {-dx+27*k} {i}M{dx+34*k} {e}Q{dx} {min(e,i)-14*k} {dx-27*k} {i}" stroke="#7c4708" stroke-width="{10*k}" fill="none" stroke-linecap="round"/>'
    m=y+66*k
    o+={'wide':f'<ellipse cx="0" cy="{m}" rx="{21*k}" ry="{19*k}" fill="#7c2f14"/><ellipse cx="0" cy="{m+9*k}" rx="{12*k}" ry="{7*k}" fill="#e0675a"/>','o':f'<path d="M{-19*k} {m}Q0 {m-22*k} {19*k} {m}Q0 {m+13*k} {-19*k} {m}Z" fill="#7c2f14"/>','sad':f'<path d="M{-22*k} {m+6*k}Q0 {m-14*k} {22*k} {m+6*k}" stroke="#7c2f14" stroke-width="{8*k}" fill="none" stroke-linecap="round"/>','smile':f'<path d="M{-30*k} {m-9*k}Q0 {m+24*k} {30*k} {m-9*k}Z" fill="#7c2f14" stroke="#7c2f14" stroke-width="6" stroke-linejoin="round"/>'}[mouth]
    return o+''.join(f'<ellipse cx="{x}" cy="{y+41*k}" rx="{19*k}" ry="{11*k}" fill="#ff8a4a" opacity=".65"/>' for x in(-dx-46*k,dx+46*k))
def shamsa(mouth='o',look=(-9,11),brow='worry',handle=True,blink=False):
    p='M-215 40 C-205 -130 -90 -205 0 -205 C90 -205 205 -130 215 40 Q180 5 143 40 Q108 5 72 40 Q36 5 0 40 Q-36 5 -72 40 Q-108 5 -143 40 Q-180 5 -215 40Z'
    o='<path d="M0 20V245c0 62 -78 62 -78 6" fill="none" stroke="#5b2f17" stroke-width="25" stroke-linecap="round"/><path d="M5 40V240" stroke="#c98146" stroke-width="7" stroke-linecap="round"/>' if handle else ''
    o+='<path d="M0 -205V-240" stroke="#5b2f17" stroke-width="17" stroke-linecap="round"/><g clip-path="url(#can)"><rect x="-230" y="-220" width="460" height="280" fill="#ffc928"/><path d="M0 -205C-120 -150 -145 -40 -143 60H-240V-220Z" fill="#eda51a"/><path d="M0 -205C120 -150 145 -40 143 60H240V-220Z" fill="#ffdc5e"/><path d="M0 -205C-55 -130 -72 -40 -72 50M0 -205C55 -130 72 -40 72 50M0 -205C-120 -150 -143 -40 -143 50M0 -205C120 -150 143 -40 143 50" stroke="#c77f10" stroke-width="5" fill="none" opacity=".65"/></g>'
    return o+f'<path d="{p}" fill="none" stroke="#7c4708" stroke-width="7" stroke-linejoin="round"/>'+_sf(mouth,look,brow,blink=blink)
def shamsa_shut(mouth='sad',look=(0,12),brow='worry',blink=False):
    """Folded, standing on her tip: base of tip at (0,300), handle at the top."""
    o='<path d="M0 -190V-318c0 -62 76 -62 76 -8" fill="none" stroke="#5b2f17" stroke-width="25" stroke-linecap="round"/><path d="M0 250V300" stroke="#5b2f17" stroke-width="18" stroke-linecap="round"/>'
    o+='<path d="M-112 -172Q-84 -205 -56 -178Q-28 -210 0 -180Q28 -210 56 -178Q84 -205 112 -172C132 -30 74 130 0 262C-74 130 -132 -30 -112 -172Z" fill="#ffc928" stroke="#7c4708" stroke-width="7" stroke-linejoin="round"/><path d="M-108 -165C-122 -30 -70 120 0 250C-46 110 -64 -30 -56 -172Q-84 -196 -108 -165Z" fill="#eda51a"/><path d="M108 -165C122 -30 70 120 0 250C46 110 64 -30 56 -172Q84 -196 108 -165Z" fill="#ffdc5e"/>'
    o+='<path d="M-42 160L43 158L35 178L-33 180Z" fill="#c77f10" stroke="#7c4708" stroke-width="5" stroke-linejoin="round"/><circle cx="1" cy="169" r="8" fill="#fff3c0" stroke="#7c4708" stroke-width="4"/>'
    return o+_sf(mouth,look,brow,44,-60,.86,blink)

# ---------- Uncle Nouri: own space, feet at (0,0), about 900 tall ----------
def nouri(face='search',arm='down',talk=0):
    o='<ellipse cx="0" cy="4" rx="170" ry="22" fill="#041018" opacity=".5" filter="url(#s2)"/><path d="M-70 -150V-20M70 -150V-20" stroke="#2c2a30" stroke-width="76"/><path d="M-122 0Q-120 -46 -66 -46Q-28 -46 -28 0ZM28 0Q28 -46 72 -46Q120 -46 124 0Z" fill="#33190e" stroke="#170a05" stroke-width="6"/>'
    o+='<path d="M-170 -110C-172 -330 -150 -500 -92 -560H92C150 -500 172 -330 170 -110Q0 -82 -170 -110Z" fill="url(#ncoat)" stroke="#25140c" stroke-width="8"/><path d="M0 -545V-98" stroke="#25140c" stroke-width="6"/>'+''.join(f'<circle cx="26" cy="{y}" r="11" fill="#2b170d"/>' for y in(-440,-350,-260))+'<path d="M-92 -560L0 -440L92 -560Z" fill="#7d2f35" stroke="#25140c" stroke-width="6"/>'
    def sleeve(d): return f'<path d="{d}" fill="none" stroke="#25140c" stroke-width="82" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#704831" stroke-width="68" stroke-linecap="round"/>'
    hand=lambda x,y:f'<circle cx="{x}" cy="{y}" r="34" fill="url(#skin)" stroke="#75402a" stroke-width="6"/>'
    o+=sleeve('M-128 -480Q-176 -380 -166 -270')+hand(-166,-222)
    if arm=='up':o+=sleeve('M126 -480Q220 -450 212 -590')+hand(210,-642)
    elif arm=='brow':o+=sleeve('M126 -480Q250 -520 176 -668')+hand(132,-716)
    else:o+=sleeve('M128 -480Q176 -380 166 -270')+hand(166,-222)
    o+='<ellipse cx="-128" cy="-700" rx="26" ry="36" fill="#c57d53" stroke="#75402a" stroke-width="6"/><ellipse cx="128" cy="-700" rx="26" ry="36" fill="#e3a071" stroke="#75402a" stroke-width="6"/><path d="M-124 -770C-124 -850 124 -850 124 -770V-660C124 -570 60 -530 0 -530S-124 -570 -124 -660Z" fill="url(#skin)" stroke="#75402a" stroke-width="6"/>'
    o+='<path d="M-126 -690C-136 -560 -70 -490 0 -490S136 -560 126 -690Q104 -640 58 -650Q0 -676 -58 -650Q-104 -640 -126 -690Z" fill="#f1efe9" stroke="#8f8b84" stroke-width="6" stroke-linejoin="round"/><path d="M-78 -560q14 26 34 36M-20 -540q14 20 34 24M50 -556q-6 24 -22 36" stroke="#bcb7ae" stroke-width="6" fill="none" stroke-linecap="round"/>'
    if face=='smile':o+='<path d="M-78 -724Q-52 -758 -26 -724M26 -724Q52 -758 78 -724" stroke="#3a1d10" stroke-width="10" fill="none" stroke-linecap="round"/>'+(f'<ellipse cx="0" cy="-608" rx="{34-talk*3}" ry="{8+talk*11}" fill="#7a2a24" stroke="#5a2a1a" stroke-width="6"/>' if talk else '<path d="M-42 -622Q0 -580 42 -622Z" fill="#7a2a24" stroke="#5a2a1a" stroke-width="6" stroke-linejoin="round"/>')+'<path d="M-90 -772Q-56 -796 -22 -778M22 -778Q56 -796 90 -772" stroke="#e4e0d8" stroke-width="18" fill="none" stroke-linecap="round"/>'
    else:o+=''.join(f'<ellipse cx="{x}" cy="-728" rx="25" ry="29" fill="#fffaf0" stroke="#4a2517" stroke-width="5"/><circle cx="{x-9}" cy="-722" r="14" fill="#3a1d10"/>' for x in(-52,52))+'<path d="M-24 -606Q0 -624 24 -606" stroke="#5a2a1a" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M-90 -764Q-56 -786 -22 -794M22 -794Q56 -786 90 -764" stroke="#e4e0d8" stroke-width="18" fill="none" stroke-linecap="round"/>'
    o+='<path d="M-20 -704Q0 -672 24 -704" fill="#e3a071" stroke="#a8623f" stroke-width="7" stroke-linecap="round"/><path d="M-138 -792C-146 -900 146 -900 138 -792Z" fill="#6b7780" stroke="#2b343a" stroke-width="7"/><path d="M-162 -790Q0 -838 162 -790Q0 -758 -162 -790Z" fill="#4d5860" stroke="#2b343a" stroke-width="7"/>'
    return o
def platform(train=True):
    o='<rect width="1080" height="1920" fill="url(#night)"/><circle cx="820" cy="260" r="80" fill="#f6edc4" opacity=".55"/><path d="M0 860V640H90V560H190V700H300V610H380V520H470V690H610V600H700V740H840V630H930V560H1010V690H1080V860Z" fill="#0a2030"/>'
    if train:
        o+='<rect x="-60" y="850" width="960" height="250" rx="40" fill="#702b2b" stroke="#2b0f12" stroke-width="9"/><rect x="-60" y="1035" width="960" height="24" fill="#d9a441"/>'+''.join(f'<rect x="{30+i*170}" y="895" width="118" height="100" rx="14" fill="#ffd87a" stroke="#3e1518" stroke-width="8"/>' for i in range(5))
    o+='<rect y="1100" width="1080" height="60" fill="#0a161d"/><rect y="1150" width="1080" height="770" fill="url(#floor)"/><rect y="1150" width="1080" height="30" fill="#e2c14b"/>'
    o+=''.join(f'<path d="M{540+(i-3)*150} 1180L{540+(i-3)*420} 1920" stroke="#0d1c24" stroke-opacity=".5" stroke-width="5"/>' for i in range(7))+''.join(f'<path d="M0 {y}H1080" stroke="#0d1c24" stroke-opacity=".5" stroke-width="5"/>' for y in(1260,1390,1570,1800))
    o+='<ellipse cx="290" cy="1480" rx="190" ry="26" fill="#9fd0dc" opacity=".28"/><ellipse cx="820" cy="1690" rx="220" ry="32" fill="#9fd0dc" opacity=".24"/>'
    return o+'<circle cx="955" cy="560" r="330" fill="url(#glow)" opacity=".75"/><path d="M955 1330V600" stroke="#141d22" stroke-width="22"/><rect x="915" y="1310" width="80" height="36" rx="8" fill="#141d22"/><path d="M915 600L930 505H980L995 600Z" fill="#ffe9a8" stroke="#141d22" stroke-width="10"/><path d="M905 505H1005L955 455Z" fill="#141d22"/>'
def bench(x=300,y=1330): return f'<path d="M{x-150} {y}V{y-90}M{x+150} {y}V{y-90}" stroke="#141d22" stroke-width="18"/><rect x="{x-190}" y="{y-110}" width="380" height="30" rx="8" fill="#8a5530" stroke="#2c170d" stroke-width="6"/><rect x="{x-190}" y="{y-200}" width="380" height="48" rx="8" fill="#8a5530" stroke="#2c170d" stroke-width="6"/>'
def open_drawer(x,y,k=1,lit=True,inside='',part='all'):
    """Pulled-out drawer; (x,y) is the middle of the front's top edge."""
    c=('#fff0b0','#ffe08a') if lit else ('#0a0d12','#8a5a30')
    b=f'<path d="M-120 -74H120L160 6H-160Z" fill="{c[0]}" stroke="#2c170d" stroke-width="7"/>{inside}'
    f=f'<rect x="-165" y="0" width="330" height="190" rx="14" fill="url(#dr)" stroke="#2c170d" stroke-width="9"/><path d="M-160 3H160" stroke="{c[1]}" stroke-width="8"/><rect x="-144" y="20" width="288" height="150" rx="9" fill="none" stroke="#e3a35d" stroke-opacity=".6" stroke-width="5"/><rect x="-60" y="38" width="120" height="46" rx="5" fill="#f0d6a3" stroke="url(#brass)" stroke-width="7"/><path d="M-46 112H46Q40 156 0 156T-46 112Z" fill="url(#brass)"/>'
    return g({'all':b+f,'back':b,'front':f}[part],x,y,k)

# ---------- Episode 2: Rannan the alarm clock, own space, dial centre (0,0), feet at y=205 ----------
def rannan(mouth='flat',eyes='half',cap=True,brow=0,blink=False):
    if blink and eyes!='shut':eyes='shut'
    o='<path d="M-92 128L-128 200M92 128L128 200" stroke="#1d4d4a" stroke-width="30" stroke-linecap="round"/>'
    for d in(-1,1):o+=f'<path d="M{d*70} -140L{d*92} -176" stroke="#1d4d4a" stroke-width="18"/><g transform="translate({d*96} -182) rotate({d*30})"><path d="M-66 22A66 60 0 0 1 66 22Z" fill="url(#brass)" stroke="#6b430f" stroke-width="7" stroke-linejoin="round"/><path d="M-40 4Q-30 -22 -6 -26" stroke="#fff3c0" stroke-width="8" fill="none" stroke-linecap="round"/><circle cy="-42" r="9" fill="#a86a1c"/></g>'
    o+='<path d="M0 -150V-205" stroke="#1d4d4a" stroke-width="14"/><rect x="-24" y="-226" width="48" height="26" rx="10" fill="#8a561a" stroke="#4c2f0c" stroke-width="5"/>'
    o+='<circle r="168" fill="#35a89a" stroke="#12403d" stroke-width="9"/><path d="M-140 -60A152 152 0 0 1 -30 -149" stroke="#a6ece0" stroke-width="12" fill="none" stroke-linecap="round"/><circle r="132" fill="#fff4da" stroke="#1d6d64" stroke-width="8"/>'
    for i in range(12):
        t=i*math.pi/6;a,b=(100,120) if i%3==0 else (110,120);o+=f'<path d="M{a*math.sin(t):.1f} {-a*math.cos(t):.1f}L{b*math.sin(t):.1f} {-b*math.cos(t):.1f}" stroke="#8b5a2b" stroke-width="{9 if i%3==0 else 5}" stroke-linecap="round"/>'
    for x in(-44,44):
        if eyes=='shut':o+=f'<path d="M{x-29} -28Q{x} -4 {x+29} -28" stroke="#3a2414" stroke-width="9" fill="none" stroke-linecap="round"/>'
        else:
            o+=f'<ellipse cx="{x}" cy="-32" rx="31" ry="37" fill="#fff" stroke="#3a2414" stroke-width="5"/><circle cx="{x}" cy="-26" r="17" fill="#3a2414"/><circle cx="{x+6}" cy="-34" r="6" fill="#fff"/>'
            if eyes=='half':o+=f'<path d="M{x-33} -30A32 40 0 0 1 {x+33} -30Z" fill="#f0c99a" stroke="#3a2414" stroke-width="5" stroke-linejoin="round"/>'
    o+=f'<path d="M-72 {-80+brow}Q-46 -94 -20 {-80-brow}M72 {-80+brow}Q46 -94 20 {-80-brow}" stroke="#5a3a1c" stroke-width="8" fill="none" stroke-linecap="round"/>'
    # the clock hands are his moustache
    o+='<path d="M0 20Q-34 2 -70 24Q-34 38 0 28Q34 38 84 18Q34 2 0 20Z" fill="#3a2414"/><circle cy="23" r="11" fill="url(#brass)" stroke="#3a2414" stroke-width="4"/>'
    o+={'flat':'<path d="M-20 60Q0 53 20 60" stroke="#7a2a24" stroke-width="8" fill="none" stroke-linecap="round"/>','sleep':'<ellipse cy="62" rx="13" ry="11" fill="#7a2a24"/>','talk':'<ellipse cy="62" rx="24" ry="14" fill="#7a2a24"/><ellipse cy="69" rx="13" ry="6" fill="#e0675a"/>','wide':'<ellipse cy="68" rx="32" ry="25" fill="#7a2a24"/><ellipse cy="80" rx="19" ry="10" fill="#e0675a"/>','smile':'<path d="M-32 50Q0 88 32 50Z" fill="#7a2a24" stroke="#7a2a24" stroke-width="6" stroke-linejoin="round"/>'}[mouth]
    o+='<ellipse cx="-88" cy="18" rx="18" ry="11" fill="#ff8a5a" opacity=".5"/><ellipse cx="94" cy="24" rx="18" ry="11" fill="#ff8a5a" opacity=".5"/>'
    if cap==True:o+=nightcap()
    if cap=='captain':o+=g(captain_cap(),0,-150,1.15,-6)
    return o
def nightcap(): return '<path d="M-118 -122C-92 -290 60 -330 196 -196C214 -178 224 -150 222 -120C180 -168 140 -170 112 -128Z" fill="#5a4fa3" stroke="#28214f" stroke-width="8" stroke-linejoin="round"/><path d="M-70 -196L-10 -140M-8 -248L62 -142M72 -264L122 -166" stroke="#8f84d6" stroke-width="14"/><path d="M-130 -118Q0 -178 122 -122" stroke="#efe9ff" stroke-width="36" stroke-linecap="round" fill="none"/><circle cx="222" cy="-108" r="30" fill="#efe9ff" stroke="#28214f" stroke-width="6"/>'
def captain_cap(): return '<path d="M-128 -20C-170 -110 -90 -128 0 -128S170 -110 128 -20Z" fill="#24604a" stroke="#0f2c22" stroke-width="8"/><path d="M-128 -22Q0 -58 128 -22L122 16Q0 -18 -122 16Z" fill="#123a2c" stroke="#0f2c22" stroke-width="6"/><path d="M-116 14Q0 -22 116 14Q60 52 0 52T-116 14Z" fill="#16211d" stroke="#0a120f" stroke-width="6"/><circle cy="-66" r="24" fill="url(#brass)" stroke="#6b430f" stroke-width="5"/><path d="M-10 -66H10M0 -76V-56" stroke="#6b430f" stroke-width="5"/>'
# ---------- Captain Salem: own space, head centre (0,0), shoulders down to y=420 ----------
def salem(mouth='flat',eyes='open',cap=True,blink=False):
    if blink and eyes=='open':eyes='shut'
    o='<path d="M-250 430C-250 250 -170 175 -70 160H70C170 175 250 250 250 430Z" fill="#2c7257" stroke="#0f2c22" stroke-width="9"/><path d="M-62 160L0 260L62 160Z" fill="#fff4da" stroke="#0f2c22" stroke-width="6"/><path d="M-16 232L0 214L16 232L22 330L0 360L-22 330Z" fill="#b5353c" stroke="#5a1418" stroke-width="5"/>'+''.join(f'<path d="M{x-52} 212h104" stroke="url(#brass)" stroke-width="15" stroke-linecap="round"/>' for x in(-172,172))+'<circle cx="78" cy="320" r="13" fill="url(#brass)"/><circle cx="78" cy="390" r="13" fill="url(#brass)"/>'
    o+='<path d="M-55 100h110v80Q0 214 -55 180Z" fill="#b87049"/><ellipse cx="-146" cy="10" rx="30" ry="42" fill="#c57d53" stroke="#75402a" stroke-width="6"/><ellipse cx="146" cy="10" rx="30" ry="42" fill="#e3a071" stroke="#75402a" stroke-width="6"/><path d="M-146 -40C-150 -160 150 -160 146 -40C158 80 96 152 0 152S-158 80 -146 -40Z" fill="url(#skin)" stroke="#75402a" stroke-width="6"/>'
    for x in(-54,54):
        if eyes=='open':o+=f'<ellipse cx="{x}" cy="-12" rx="33" ry="39" fill="#fffaf0" stroke="#4a2517" stroke-width="5"/><circle cx="{x}" cy="-8" r="18" fill="#3a1d10"/><circle cx="{x+7}" cy="-16" r="6" fill="#fff"/>'
        elif eyes=='wide':o+=f'<circle cx="{x}" cy="-16" r="46" fill="#fffaf0" stroke="#4a2517" stroke-width="6"/><circle cx="{x}" cy="-14" r="13" fill="#3a1d10"/>'
        elif eyes=='happy':o+=f'<path d="M{x-30} -2Q{x} -40 {x+30} -2" stroke="#3a1d10" stroke-width="10" fill="none" stroke-linecap="round"/>'
        else:o+=f'<path d="M{x-30} -14Q{x} 12 {x+30} -14" stroke="#3a1d10" stroke-width="10" fill="none" stroke-linecap="round"/>'
    b=-84 if eyes=='wide' else -66
    o+=f'<path d="M-94 {b+8}Q-54 {b-16} -22 {b+4}M94 {b+8}Q54 {b-16} 22 {b+4}" stroke="#2b170d" stroke-width="15" fill="none" stroke-linecap="round"/>'
    o+={'flat':'<path d="M-20 106Q0 112 20 106" stroke="#7a2a24" stroke-width="8" fill="none" stroke-linecap="round"/>','sleep':'<ellipse cy="110" rx="17" ry="14" fill="#7a2a24"/>','talk':'<ellipse cy="110" rx="30" ry="17" fill="#7a2a24"/><ellipse cy="118" rx="17" ry="7" fill="#e0675a"/>','wide':'<ellipse cy="114" rx="38" ry="27" fill="#7a2a24"/><ellipse cy="126" rx="22" ry="11" fill="#e0675a"/>','smile':'<path d="M-38 98Q0 138 38 98Z" fill="#7a2a24" stroke="#5a2a1a" stroke-width="5"/>'}[mouth]
    o+='<path d="M0 62C-28 40 -92 52 -118 96C-80 108 -30 104 0 82C30 104 80 108 118 96C92 52 28 40 0 62Z" fill="#2b170d" stroke="#140a05" stroke-width="5"/><ellipse cy="42" rx="30" ry="24" fill="#e69a6b" stroke="#a8623f" stroke-width="6"/><ellipse cx="-100" cy="46" rx="24" ry="14" fill="#ee7a55" opacity=".45"/><ellipse cx="100" cy="46" rx="24" ry="14" fill="#ee7a55" opacity=".45"/>'
    return o+(g(captain_cap(),0,-88,1.22) if cap else '<path d="M-150 -40C-160 -190 160 -190 150 -40Q120 -112 60 -118Q0 -100 -60 -118Q-120 -112 -150 -40Z" fill="#2b170d" stroke="#140a05" stroke-width="6"/>')
def cab_inside(): return '<rect x="150" y="470" width="780" height="760" fill="#7a4a2a"/><rect x="150" y="470" width="780" height="300" fill="#8f5a33"/><circle cx="540" cy="700" r="520" fill="url(#glow)" opacity=".8"/>'+''.join(f'<circle cx="{x}" cy="600" r="46" fill="#fff4da" stroke="#4c2f0c" stroke-width="10"/><path d="M{x} 600l{dx} {dy}" stroke="#b5353c" stroke-width="8" stroke-linecap="round"/>' for x,dx,dy in((260,18,-24),(820,-22,-18)))
def cab_front():
    """Close view of the engine's side with one big window cut out."""
    o='<path fill-rule="evenodd" d="M-200 330Q-200 250 -120 250H1200Q1280 250 1280 330V1500H-200ZM230 500Q170 500 170 560V1110Q170 1170 230 1170H850Q910 1170 910 1110V560Q910 500 850 500Z" fill="#8c3030" stroke="#2b0f12" stroke-width="12"/><rect x="-200" y="1330" width="1500" height="44" fill="#d9a441"/><rect x="-200" y="400" width="1500" height="22" fill="#d9a441"/><rect x="170" y="500" width="740" height="670" rx="60" fill="none" stroke="#d9a441" stroke-width="24"/><rect x="130" y="1160" width="820" height="50" rx="16" fill="#6b4329" stroke="#2c170d" stroke-width="8"/>'
    return o+''.join(f'<circle cx="{x}" cy="{y}" r="11" fill="#d9a441"/>' for x in range(40,1080,125) for y in(290,1430))+'<rect y="1500" width="1080" height="70" fill="#1b0d0f"/><rect y="1560" width="1080" height="400" fill="url(#floor)"/><rect y="1560" width="1080" height="30" fill="#e2c14b"/>'
def train(cars=2,twin=False):
    """Side view; each car is 1500 wide starting at x=0, window row y=895..1015."""
    o=''
    for c in range(cars):
        x=c*1540;o+=f'<rect x="{x-50}" y="1040" width="70" height="22" fill="#1b0d0f"/><rect x="{x}" y="800" width="1500" height="300" rx="42" fill="#8c3030" stroke="#2b0f12" stroke-width="10"/><rect x="{x}" y="1040" width="1500" height="26" fill="#d9a441"/>'+''.join(f'<rect x="{x+60+i*205}" y="860" width="150" height="130" rx="16" fill="#ffd87a" stroke="#3e1518" stroke-width="9"/>' for i in range(7))+''.join(f'<circle cx="{x+q}" cy="1108" r="42" fill="#1b0d0f" stroke="#5b5b60" stroke-width="8"/>' for q in(180,330,1170,1320))
    if twin:o+='<svg x="'+str((cars-1)*1540+60+5*205+5)+'" y="865" width="140" height="120" viewBox="655 1100 290 249">'+farda('small',0,False)+'</svg>'
    return o
def blanket(): return '<path d="M-330 210C-350 90 -250 -60 -110 -110C10 -190 160 -130 220 -30C330 30 350 130 335 210Z" fill="#a94f6d" stroke="#4d1c31" stroke-width="9" stroke-linejoin="round"/>'+''.join(f'<rect x="{x}" y="{y}" width="86" height="76" rx="8" fill="{c}" stroke="#4d1c31" stroke-opacity=".5" stroke-width="5" stroke-dasharray="12 8" transform="rotate({r} {x} {y})"/>' for x,y,c,r in((-200,20,'#e3a42f',-12),(-60,-70,'#3f8f95',6),(70,30,'#e8d6b0',-5),(170,60,'#5a4fa3',14),(-90,100,'#cc3040',3)))
def lamppost(): return '<path d="M955 1330V600" stroke="#141d22" stroke-width="22"/><rect x="915" y="1310" width="80" height="36" rx="8" fill="#141d22"/><path d="M915 600L930 505H980L995 600Z" fill="#ffe9a8" stroke="#141d22" stroke-width="10"/><path d="M905 505H1005L955 455Z" fill="#141d22"/>'
