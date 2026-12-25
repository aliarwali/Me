"""3D shots of documentary episode 2 (Blender/Cycles), built on world1.py. Same usage as world1.py.
All of it is artistic reconstruction. Based on Martin & Roe 2020: about 40 cattle skulls set nose down in wet mud, foreheads
inward, in an oval about 2 x 2.5 m with a gap in the west, part of a second row in the east and one broader skull in the centre.
Horn shape is unknown. Scene unit of the ring shots: 4 units = 1 m."""
import sys,os
D2=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D2+'/../ep01')
import world1 as W1
from world1 import *
def skymesh(f,*args):
    """Builds a world1 location with another sky, sun and haze."""
    g=W1.reset;W1.reset=lambda *a:g(*args)
    try:return f(0,0,None)
    finally:W1.reset=g
itp=lambda u,P:float(np.interp(u,[p[0] for p in P],[p[1] for p in P]))
def skull(m,seed=0,horns=1.,wide=1.,worn=False):
    """Cattle skull without lower jaw: nose down (-Z), forehead towards -Y. m: bone, dark hollow, horn."""
    WD=((0,.080),(.05,.105),(.18,.104),(.33,.128),(.43,.100),(.55,.080),(.75,.064),(.9,.060),(1,.036));FR=((0,.035),(.1,.058),(.35,.064),(.7,.050),(.93,.036),(1,.02));BK=((0,.05),(.2,.095),(.45,.110),(.7,.080),(1,.022))
    n,k=190,160;bm=bmesh.new();rows=[];dark=set();zz=lambda u:.03-.53*u
    for i in range(n+1):
        u0=i/n;u=.12+u0*.88 if worn else u0;row=[]
        for j in range(k):
            a=2*pi*j/k;c,s=math.cos(a),math.sin(a);x=itp(u,WD)*wide*math.copysign(abs(c)**.82,c);y=itp(u,BK if s>0 else FR)*math.copysign(abs(s)**.86,s);p=V((x,y,zz(u)))
            for sx in(-1,1):
                q=V((sx*.122*wide,-.030,zz(.335)));d=(p-q).length
                if d<.043:p.x-=sx*.055*(1-(d/.043)**2);d<.031 and dark.add((i,j))
                elif d<.062:p+=V((sx*.010,-.006,0))*math.sin((d-.043)/.019*pi)
            e=math.hypot(p.x/.027,(p.z-zz(.86))/.060)
            if s<0 and e<1:p.y+=.040*(1-e*e);e<.72 and dark.add((i,j))
            p+=V((1,1,0)).normalized()*.0035*noise.noise(p*28+V((seed*3.1,0,0)))+V((0,-1,0))*.005*noise.noise(p*11+V((seed,5,0)))
            if worn and i<13:p.z-=.03*abs(noise.noise(V((c*2.2,s*2.2,seed*1.7))))*(1-i/13)
            row.append(bm.verts.new(p))
        rows.append(row)
    for i in range(n):
        for j in range(k):f=bm.faces.new((rows[i][j],rows[i+1][j],rows[i+1][(j+1)%k],rows[i][(j+1)%k]));f.material_index=1 if (i,j) in dark else 0
    bm.faces.new(rows[0][::-1]);bm.faces.new(rows[-1]);bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);R=random.Random(seed)
    tm=bpy.data.meshes.new('t');bm.to_mesh(tm);bm.free();t=Mesh()
    for sx in(-1,1):
        for q in range(6):z=zz(.50+.055*q);t.box(sx*.045-.011,.074-.006*q,z-.012,sx*.045+.011,.112-.008*q,z+.010,0,.003)
        if horns and not worn:
            v=R.uniform(-.03,.03);P=[(.075,0,0),(.17,0,.012),(.26+v,-.02,.07),(.315+v,-.05,.17),(.315+v,-.085,.28),(.275+v,-.115,.375)];pts=[V((sx*x*(wide if i<2 else 1)*(1 if i<1 else horns**.7),y*horns,z*horns)) for i,(x,y,z) in enumerate(P)];r0=.034*horns**.8;m_=28
            cr=lambda f:(lambda i,g:(pts[max(0,i-1)]*(-g+2*g*g-g**3)+pts[i]*(2-5*g*g+3*g**3)+pts[min(5,i+1)]*(g+4*g*g-3*g**3)+pts[min(5,i+2)]*(-g*g+g**3))*.5)(min(4,int(f*5)),f*5-min(4,int(f*5)))
            for i in range(m_):f0,f1=i/m_,(i+1)/m_;rr=lambda f:r0*(1-f)**.75+.0025;t.tube(tuple(cr(f0)),tuple(cr(f1)),rr(f0),rr(f1),2,12)
    e=t.done('x',m);b=bmesh.new();b.from_mesh(tm);nf=len(b.faces);b.from_mesh(e);me=bpy.data.meshes.new('skull');b.to_mesh(me)
    for x in m:me.materials.append(x)
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));return me
def dress(base,m,ph=0,sit=False):
    """Adds a plain hide wrap and hair. What these herders wore is unknown; the wrap is neutral guesswork, seen from afar."""
    t=Mesh();q=[(.150,.70),(.172,.62),(.170,.45),(.178,.30),(.235,.16),(.250,.05)] if sit else [(.110,1.47),(.195,1.40),(.200,1.22),(.182,1.05),(.205,.88),(.222,.70),(.236,.50),(.225,.49)]
    t.lathe(q,0,30,.05,7,(0,.01),.80,3)
    if sit:
        for sx in(-1,1):t.tube((sx*.10,-.02,.17),(sx*.25,-.33,.31),.125,.085,0,12)
    h=.95 if sit else 1.735;t.lathe([(.001,h+.125),(.06,h+.115),(.105,h+.065),(.122,h),(.118,h-.06),(.10,h-.10)],1,20,.06,8,(0,.022));e=t.done('dr',m[1:3]);b=bmesh.new();b.from_mesh(base);n=len(b.faces);b.from_mesh(e);me=bpy.data.meshes.new('man');b.to_mesh(me)
    for x in m:me.materials.append(x)
    ix=[f.material_index for f in me.polygons]
    me.polygons.foreach_set('material_index',[0]*n+[i+1 for i in ix[n:]]);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));return me
man=lambda m,ph=0,bulk=1.:dress(human(m,ph,bulk),m,ph)
def bonem(k=1.):return [mat('bone',tuple(k*c for c in(.62,.52,.38)),tuple(k*c for c in(.40,.30,.19)),9,.22,.62),mat('hol',(.035,.024,.016),(.02,.014,.01),9,.1),mat('hornm',(.20,.155,.11),(.085,.065,.05),7,.18,.42)]
A,B=4.1,5.1
def ringpos():
    """(x, y, angle, row): 29 in the oval with a western gap, 9 behind them in the east."""
    R=random.Random(7);o=[]
    for i in range(29):a=pi+.30+(2*pi-.60)*i/28;o.append((A*math.cos(a)+R.uniform(-.09,.09),B*math.sin(a)+R.uniform(-.09,.09),a+R.uniform(-.08,.08),0))
    for i in range(9):a=-.80+1.6*i/8;o.append(((A+1.0)*math.cos(a)+R.uniform(-.08,.08),(B+1.0)*math.sin(a)+R.uniform(-.08,.08),a+R.uniform(-.1,.1),1))
    return o
def mud(c1=(.21,.145,.095),c2=(.115,.08,.055),rough=.42,seed=4,size=60,grass=True):
    x,y=np.meshgrid(np.linspace(-size,size,560),np.linspace(-34,120,620),indexing='ij');d=np.hypot(x/A,y/B);f=lambda x,y,d:fbm(x*.12,y*.12,5,seed)*.55*np.clip(d-1.2,0,1)+fbm(x*.9,y*.9,4,seed+3)*.10;z=f(x,y,d);grid('mud',x,y,z,mat('mud',c1,c2,1.1,.55,rough));H=lambda a,b:float(f(np.array([a]),np.array([b]),np.hypot(np.array([a])/A,np.array([b])/B))[0])
    if grass:
        R=random.Random(seed);g=[]
        for s in range(5):
            t=Mesh();q=random.Random(s)
            for i in range(46):a=q.uniform(0,6.3);r=q.uniform(0,.35);L=q.uniform(.7,1.7);l=q.uniform(.1,.6);p0=(r*math.cos(a),r*math.sin(a),0);p1=(p0[0]+l*.4*math.cos(a),p0[1]+l*.4*math.sin(a),L*.6);p2=(p0[0]+l*math.cos(a),p0[1]+l*math.sin(a),L);t.tube(p0,p1,.022,.016,0,4);t.tube(p1,p2,.016,.002,0,4)
            g.append(t.done('gr'+str(s),[mat('gg',(.20,.23,.075),(.12,.14,.05),5,.2)]))
        for i in range(900):
            a=R.uniform(0,2*pi);r=9.5+R.random()**1.4*50;x,y=r*math.cos(a),r*math.sin(a)*1.1
            if y>-30 and not(abs(x)<7 and y<-7):add('g',R.choice(g),(x,y,H(x,y)-.05),(0,0,R.random()*6),R.uniform(.7,1.5))
    return H
def cliffs(c=((.33,.23,.155),(.20,.145,.105)),dist=230,seed=3):
    """Flat-topped limestone walls of a canyon, far away."""
    x,y=np.meshgrid(np.linspace(-330,330,520),np.linspace(60,520,360),indexing='ij');v=np.abs(x+30*np.sin(y*.012))*.9+np.maximum(y-dist,0)*.8+fbm(x*.014,y*.014,5,seed)*46;u=np.clip((v-92)/60,0,1);tal=np.clip(u/.5,0,1)*.40;fc=np.clip((u-.5)/.18,0,1);h=62*(tal+.60*fc*fc*(3-2*fc))+fbm(x*.04,y*.04,5,8)*5*np.clip(u*3,0,1)-1.5;grid('cliff',x,y,h,mat('cliff',c[0],c[1],.22,.7,strata=.8))
def put(o,S,p,H,depth=1.18,tilt=.13):
    x,y,a,r=p;ob=add('sk',S,(x,y,H(x,y)+depth-.0),(0,0,0),4.);ob.rotation_euler=(tilt,0,math.atan2(-math.cos(a),math.sin(a)));return ob
def skulls(H,k=1.):
    m=bonem(k);S=[skull(m,i,(1.,.9,1.08,.95)[i]) for i in range(4)];bull=skull(m,9,1.42,1.18);R=random.Random(5);o=[put(None,S[R.randrange(4)],p,H,.86+R.uniform(-.08,.08),.10+R.uniform(-.06,.1)) for p in ringpos()];b=add('bull',bull,(.15,-.1,H(0,0)+1.02),(-.05,0,.25),4.25);return o,b
DUSK2=[(0,(.10,.06,.06)),(.17,(.80,.40,.20)),(.30,(.46,.27,.27)),(.55,(.12,.14,.27)),(1,(.03,.05,.13))]
BLUE=[(0,(.03,.04,.07)),(.17,(.20,.22,.34)),(.32,(.085,.115,.23)),(.6,(.03,.045,.12)),(1,(.012,.018,.055))]
FRESH=[(0,(.20,.22,.20)),(.17,(.74,.66,.52)),(.32,(.44,.50,.56)),(.6,(.16,.28,.46)),(1,(.05,.12,.30))]
def gully(t,sec,o):
    if o is None:
        reset(DAY,(-2.15,.52,(1,.80,.55),4.6,.3),((.66,.52,.40),620,-4,14),.18);x,z=np.meshgrid(np.linspace(-26,26,720),np.linspace(-.6,6.2,300),indexing='ij');cut=np.clip((z-1.2)/5,0,1);y=fbm(x*.10,z*.05,4,2)*2.2+fbm(x*.55,z*1.1,5,3)*.55-(1-cut)**2*2.6+fbm(x*1.6,z*.25,4,9,True)*-.35;grid('bank',x,y,z,mat('bank',(.42,.30,.205),(.27,.19,.13),2.2,.8,strata=.9));Y=w.hh(x,z,y)
        gx,gy=np.meshgrid(np.linspace(-90,90,300),np.linspace(-1.2,130,300),indexing='ij');grid('top',gx,gy,6.15+fbm(gx*.12,gy*.12,5,6)*.5*np.clip(gy/3,0,1),mat('top',(.50,.35,.22),(.36,.245,.155),1.6,.5));fx,fy=np.meshgrid(np.linspace(-30,30,320),np.linspace(-30,2,220),indexing='ij');f=lambda a,b:fbm(a*.2,b*.2,5,12)*.5-.1+np.clip((b+4)/4,0,1)*.5;grid('bed',fx,fy,f(fx,fy),mat('bed',(.46,.34,.23),(.31,.22,.15),1.8,.6));cliffs();F=lambda a,b:float(f(np.array([a]),np.array([b]))[0])
        R=random.Random(3);pm=mat('pb',(.40,.31,.23),(.26,.195,.145),4,.5);K=[pebble(1,i,pm,(1,.85,.65),.28,3) for i in range(6)]
        for i in range(420):a,b=R.uniform(-16,16),-R.random()**1.3*18+.4;add('p',R.choice(K),(a,b,F(a,b)+.02),(R.random()*6,R.random()*6,0),R.uniform(.05,.34) if R.random()<.95 else R.uniform(.5,.9))
        for i in range(150):a=R.uniform(-12,12);b=R.uniform(.3,5.8);add('q',R.choice(K),(a,Y(a,b)+.02,b),(R.random()*6,0,R.random()*6),R.uniform(.04,.17))
        m=bonem(.92);S=[skull(m,20+i,0,1,True) for i in range(5)]
        for i,(a,b,tl,rz) in enumerate(((-4.9,4.55,.25,.5),(-3.35,4.35,.10,-.2),(-2.1,4.5,.22,.25),(-.75,4.30,.05,-.35),(.55,4.42,.30,.1),(1.95,4.28,.12,.45),(3.5,4.5,.2,-.3),(5.2,4.4,.15,.2))):ob=add('s',S[i%5],(a,Y(a,b-.6)-.02,b),(tl,.12*(i%3-1),rz),4.)
        for a,b,r in((-1.6,-3.0,(1.35,.3,.6)),(2.7,-3.6,(1.7,-.2,2.2))):add('s',S[1],(a,b,F(a,b)+.32),r,4.)
        return {}
    e=ez(t);cam((-5.6+6.2*e,-10.6+2.4*e,3.5+.5*e),(-1.7+2.2*e,0,3.9),44,10.5-1.9*e,2.6)
def map3(t,sec,o):
    if o is None:mapscene();return {'m':marker(49.1,15.7)}
    e=ez(t*1.15);pulse(o['m'],sec,1.5);X,Y=GEO(48.6,15.7);cam((-.5+(X+.5)*e,-15+(Y-4.2+15)*e,25-15.0*e),(-.5+(X+.5)*e,-1.2+(Y+.2+1.2)*e,0),46-4*e)
def ring(t,sec,o):
    if o is None:
        reset(DUSK2,(-1.55,.36,(1,.72,.48),7.0,.35),((.62,.44,.34),1100,0,14),.62);H=mud();cliffs(((.26,.165,.11),(.16,.105,.08)));skulls(H);return {}
    e=ez(t);a=-1.95+.62*e;r=11.0+5.6*e;cam((r*math.cos(a),r*math.sin(a),2.1+9.4*e),(0,.6-.2*e,1.7-1.2*e),46)
def valley(t,sec,o):
    if o is None:
        o=skymesh(rain,FRESH,(-2.3,.60,(1,.90,.72),5.0,.25),((.60,.62,.58),900,0,18),.75);hm=hmats();o['h']=[man(hm,2*pi*i/8) for i in range(8)];o['q']=[(add('h',o['h'][0]),a,b,s,p) for a,b,s,p in((6.6,-1.6,1.,0),(8.6,-.4,.95,2),(9.6,-1.7,.66,4),(12.2,.4,1.04,5),(14.0,-1.2,.98,1))];return o
    e=ez(t);rain(t,sec,o)
    for ob,a,b,s,p in o['q']:X=a-.95*sec;ob.location=(X,b,o['H'](X,b)+.08);ob.data=o['h'][int((sec*1.35+p)*5)%8];ob.rotation_euler=(0,0,-pi/2);ob.scale=(s*1.05,)*3
    cam((2.4-1.8*e,-16+3.5*e,3.9-.3*e),(1.2-.8*e,24,4.6-.5*e),42)
def top(t,sec,o):
    if o is None:
        reset(DUSK2,(-1.4,.62,(1,.82,.62),3.6,.0),((.3,.2,.16),2400,0,9),.35);H=mud();s,b=skulls(H);l=bpy.data.lights.new('spot','SPOT');l.spot_size=.36;l.spot_blend=.8;l.color=(1,.74,.42);k=add('spot',l,(0,-5,17));k.rotation_euler=(V((.15,-.1,.5))-V((0,-5,17))).to_track_quat('-Z','Y').to_euler();return {'l':l}
    e=ez((sec-3.9)/2.4);o['l'].energy=16000*ez((sec-4.6)/1.0);a=.10*t;cam((-.5+.9*t,-10.5+5.9*e,25.5-22.6*e+3.0*math.sin(pi*e)),(.35-.2*e,-.1,.2+.95*e),42+20*e)
def tooth(t,sec,o):
    if o is None:
        reset([(0,(.012,.012,.018)),(1,(.03,.032,.05))],(-2.55,.5,(1,.86,.70),3.4,0),((.02,.02,.03),900,-50,9),.15);b=bmesh.new();n,k=150,96;rows=[];CO=((1,.52,.16),(.30,.72,1),(.55,.95,.35),(1,.32,.42))
        for i in range(n+1):
            u=i/n;z=2.9-5.0*u;row=[]
            for j in range(k):
                a=2*pi*j/k;g=1+.20*math.cos(2*a)*.6-.20*abs(math.sin(a))**14*(1 if math.sin(a)<0 else .55)+.05*math.cos(6*a);r=1.0*(1-.20*u)*(1-.45*max(0,(u-.88)/.12)**2)*(1-.12*max(0,1-u/.05)**2);x=r*g*math.cos(a)*1.22;y=r*g*math.sin(a)*.92;p=V((x+.35*u*u,y,z))
                if u<.05:p.z+=.10*(1-u/.05)*math.cos(4*a)
                p+=V((math.cos(a),math.sin(a),0))*.022*noise.noise(V((a*2,z*6,1)));row.append(b.verts.new(p))
            rows.append(row)
        for i in range(n):
            for j in range(k):f=b.faces.new((rows[i][j],rows[i+1][j],rows[i+1][(j+1)%k],rows[i][(j+1)%k]));u=i/n;f.material_index=1+int((u-.10)/.145) if .10<u<.68 and (u-.10)%.145>.028 else 0
        c=b.verts.new((0,0,2.72));[b.faces.new((rows[0][j],rows[0][(j+1)%k],c)) for j in range(k)];b.faces.new(rows[-1]);bmesh.ops.recalc_face_normals(b,faces=b.faces[:]);me=bpy.data.meshes.new('tooth');b.to_mesh(me);en=((.66,.57,.43),(.46,.36,.24));me.materials.append(mat('en',*en,3.4,.12,.42));o={'e':[]}
        for i,q in enumerate(CO):m=mat('b'+str(i),*en,3.4,.12,.42);P=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED');P.inputs['Emission Color'].default_value=(*q,1);P.inputs['Emission Strength'].default_value=0;me.materials.append(m);o['e'].append(P)
        me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o['t']=add('tooth',me);ro=add('roots',blob('roots',[((.32+sx*.42,0,-1.6),(.36+sx*.62,0,-2.7),.50,.36) for sx in(-1,1)]+[((.36+sx*.62,0,-2.7),(.36+sx*.60,0,-3.6),.36,.10) for sx in(-1,1)],mat('ro',(.50,.40,.27),(.32,.24,.15),3.4,.3,.7),.09));ro.parent=o['t'];l=bpy.data.lights.new('k','AREA');l.energy=800;l.size=5;l.color=(.45,.60,1);k_=add('k',l,(6,3,2));k_.rotation_euler=(V((0,0,0))-V((6,3,2))).to_track_quat('-Z','Y').to_euler();return o
    for i,P in enumerate(o['e']):P.inputs['Emission Strength'].default_value=.42*ez((sec-1.0-.4*i)/.5)
    o['t'].rotation_euler=(.10,.10,-.6+1.0*t);cam((0,-16.5+1.6*ez(t),.9),(.1,0,.05),35)
PC=((1,.42,.10),(.16,.55,1),(.36,.85,.18),(1,.16,.26))
def paths(t,sec,o):
    if o is None:
        reset(DUSK2,(-1.2,.55,(1,.84,.64),3.4,0),((.3,.22,.17),2000,0,9),.12);x,y=np.meshgrid(np.linspace(-34,34,620),np.linspace(-44,44,720),indexing='ij');q=np.minimum(np.abs(x-9*np.sin(y*.10)+fbm(x*.1,y*.1,4,3)*5),np.abs(y+4-8*np.sin(x*.11+1)+fbm(x*.1,y*.1,4,5)*5));u=np.clip((q-2.0)/2.6,0,1);z=3.4*u*u*(3-2*u)+fbm(x*.13,y*.13,6,8)*2.0*u+fbm(x*.5,y*.5,4,2)*.25;grid('plat',x,y,z,mat('plat',(.42,.29,.19),(.25,.175,.12),.5,.7));H=w.hh(x,y,z);o={'s':[[],[],[],[]],'c':[],'H':H}
        P=(((-17,24),(-11,17),(-9,9),(-4,4),(-.8,1)),((17,25),(12,15),(11,8),(5,4),(1,1)),((-18,-19),(-12,-15),(-8,-7),(-4,-3),(-1,-.6)),((16,-22),(13,-14),(7,-10),(4,-3),(1,-.6)));m=mat('mk',(1,.9,.7),emit=7,fogk=0);r=Mesh();r.lathe([(1.0,0),(1.25,0),(1.25,.12),(1.0,.12),(1.0,0)],0,60);add('r',r.done('r',[m]),(0,0,H(0,0)+.35));o['P']=[]
        for i,pp in enumerate(P):
            pp=[V((a,b,0)) for a,b in pp];pts=[]
            for s in range(121):f=s/120*4;j=min(3,int(f));g=f-j;a,b,c,d=pp[max(0,j-1)],pp[j],pp[j+1],pp[min(4,j+2)];v=(a*(-g+2*g*g-g**3)+b*(2-5*g*g+3*g**3)+c*(g+4*g*g-3*g**3)+d*(-g*g+g**3))*.5;pts.append(v)
            zs=[max(H(v.x+a,v.y+b) for a in(-.4,0,.4) for b in(-.4,0,.4)) for v in pts]
            for s,v in enumerate(pts):v.z=sum(zs[max(0,s-4):s+5])/len(zs[max(0,s-4):s+5])+.30
            o['P'].append(pts);dm=mat('d'+str(i),PC[i],emit=6,fogk=0);k=pebble(1,1,dm,(1,1,.4),0,2)
            for s in range(0,121,3):o['s'][i].append((add('d',k,pts[s],s=.20),s))
            cm=[mat('c'+str(i),PC[i],emit=1.6,fogk=0)]*3;cw=cow([mat('cw'+str(i),(.30,.17,.09) if i%2 else (.62,.52,.40),(.16,.09,.05) if i%2 else (.42,.32,.22),2,.1),mat('hn',(.5,.43,.32))],i*1.3)
            for z_ in range(5):o['c'].append((add('cw',cw,s=.62),i,z_))
        return o
    f=.02+.96*ez((sec-.2)/3.4)
    for i in range(4):
        for ob,s in o['s'][i]:ob.scale=(.20 if s/120<f else 0,)*2+((.09 if s/120<f else 0),)
    for ob,i,z_ in o['c']:
        g=max(0,f-.035*z_)*120*(.90);j=min(119,int(g));a,b=o['P'][i][j],o['P'][i][j+1];p=a.lerp(b,g-j);d=b-a;n_=V((-d.y,d.x,0)).normalized();p=p+n_*(.8*(1 if z_%2 else -1));p.z=o['H'](p.x,p.y)+.05;ob.location=p;ob.rotation_euler=(0,0,math.atan2(d.y,d.x)+pi/2)
    e=ez(t);cam((3-3*e,-27+4*e,39-6*e),(0,-1.2,0),44)
def sitting(m,bulk=1.):
    g=[((0,0,.16),(0,.02,.62),.17,.15),((0,.02,.62),(0,-.02,.78),.12,.06),((0,-.03,.92),(0,-.04,.96),.098,.10)]
    for sx in(-1,1):g+=[((sx*.10,0,.14),(sx*.26,-.34,.30),.09,.065),((sx*.26,-.34,.30),(sx*.12,-.46,.06),.06,.045),((sx*.17,.02,.64),(sx*.25,-.16,.42),.05,.042),((sx*.25,-.16,.42),(sx*.10,-.36,.40),.04,.034)]
    return blob('sit',g,m[0],.034)
def camp(t,sec,o):
    if o is None:
        o=skymesh(rain,DUSK2,(.25,.035,(1,.50,.24),1.1,.55),((.46,.28,.22),420,0,16),.55)
        H=o['H'];m=hmats();st=[man(m,p) for p in(0,.5,3.3)];si=dress(sitting(m),m,0,True);R=random.Random(11);o['f']=[];em=mat('fl',(1,.42,.08),emit=26,fogk=.4);lg=mat('lg',(.06,.035,.02),fogk=1)
        for n,(fx,fy) in enumerate(((-1.6,1.5),(4.6,8.5),(-6.4,13),(9.5,19),(-1.0,22),(3.2,32),(-9,30))):
            z=H(fx,fy)+.1;o['f'].append((fire((fx,fy,z+.75),520,.22),n));k=Mesh()
            for i in range(7):a=i*.9;k.tube((.42*math.cos(a),.42*math.sin(a),.03),(.05*math.cos(a),.05*math.sin(a),.30),.045,.035,0,6)
            add('lg',k.done('lg',[lg]),(fx,fy,z));fl=[]
            for i in range(6):
                q=Mesh();q.lathe([(.001,0),(.13,.06),(.15,.18),(.10,.38),(.04,.58),(.001,.74)],0,12);fl.append(add('flm',q.done('fm',[em]),(fx+R.uniform(-.17,.17),fy+R.uniform(-.17,.17),z+.10)))
            o['f'][-1]+=(fl,);N_=9 if n else 8
            for i in range(N_):
                a=2*pi*i/N_+R.uniform(-.2,.2);r=R.uniform(1.6,2.3)
                if n==0 and -2.2<a-2*pi*(a>pi)<-.95:continue
                x,y=fx+r*math.cos(a),fy+r*math.sin(a);s_=R.random()<.62;add('pp',si if s_ else R.choice(st),(x,y,H(x,y)+.08),(0,0,math.atan2(y-fy,x-fx)-pi/2),R.uniform(.92,1.06))
        for ob,k,a,b,s,p,r in o['p']:X=a+(9 if a>0 else -10);Y=b+14;ob.location=(X,Y,H(X,Y)+.08 if max(H(X+u,Y) for u in(-3,0,3))<1.2 else -90);ob.rotation_euler=(0,0,p);ob.scale=(s,)*3
        return o
    for l,n,fl in o['f']:
        l.data.energy=520*(.85+.18*math.sin(sec*9+n*2)+.10*math.sin(sec*17+n))
        for i,q in enumerate(fl):q.scale=(1,1,.75+.38*math.sin(sec*(8+i)+i*2+n))
    e=ez(t);cam((.8-1.6*e,-10.5+2.6*e,2.5+.5*e),(.4,14,2.5),42)
def jaw(t,sec,o):
    if o is None:
        reset([(0,(.012,.012,.018)),(1,(.03,.032,.05))],(-1.9,.6,(1,.80,.60),4.0,0),((.02,.02,.03),900,-50,9),.2);m=bonem();s=add('sk',skull(m,2,1.),(0,0,.4),s=6.);g=[]
        for sx in(-1,1):g+=[((sx*.085,.10,-.08),(sx*.080,.165,-.20),.020,.026),((sx*.080,.165,-.20),(sx*.055,.150,-.36),.028,.021),((sx*.055,.150,-.36),(sx*.018,.105,-.50),.020,.014)]
        j=add('jaw',blob('jawb',[tuple(tuple(v*6 for v in q) if hasattr(q,'__len__') else q*6 for q in x) for x in g],m[0],.10),(0,0,.4));l=bpy.data.lights.new('k','AREA');l.energy=800;l.size=5;l.color=(.45,.60,1);k_=add('k',l,(6,3,2));k_.rotation_euler=(V((0,0,0))-V((6,3,2))).to_track_quat('-Z','Y').to_euler();p=add('piv',None);s.parent=p;j.parent=p;return {'p':p,'j':j}
    u=ez((sec-.55)/1.3);o['j'].location=(0,.9*u,.4-1.0*u-.0);o['j'].rotation_euler=(.35*u,0,0);o['p'].rotation_euler=(0,0,.95-.15*t);cam((0,-14.5,.2),(.15,0,-.35),38)
def push(t,sec,o):
    if o is None:
        reset(DUSK2,(-1.5,.30,(1,.70,.45),6.0,.45),((.60,.40,.28),330,0,10),.30);H=mud((.17,.115,.075),(.085,.06,.042),.24,4);cliffs(((.26,.165,.11),(.16,.105,.08)));m=bonem();S=[skull(m,i,(1.,.9,1.08,.95)[i]) for i in range(4)];o={'s':[],'H':H};R=random.Random(5);P=ringpos();o['r']=[];mm=mat('rim',(.16,.11,.072),(.085,.06,.042),2.5,.5,.22)
        P=sorted(P,key=lambda p:(p[1]-0*p[0]));order=sorted(range(len(P)),key=lambda i:-P[i][1]);late=[i for i in order if P[i][3]==0 and P[i][1]<-2.2]
        late.sort(key=lambda i:P[i][0])
        for i,p in enumerate(P):
            ob=put(None,S[R.randrange(4)],p,H,.86+R.uniform(-.08,.08),.12);d=(.1+.42*late.index(i)) if i in late else -9;o['s'].append((ob,ob.location.z,d));b=bmesh.new();bmesh.ops.create_icosphere(b,subdivisions=4,radius=1)
            for v in b.verts:q=math.hypot(v.co.x,v.co.y);v.co*=1+.25*noise.noise(v.co*2.3+V((i,0,0)))
            me=bpy.data.meshes.new('rim');b.to_mesh(me);me.materials.append(mm);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o['r'].append((add('rim',me,(p[0],p[1],H(p[0],p[1])-.05)),d))
        return o
    for ob,z,d in o['s']:u=min(1,max(0,(sec-d)/.75));k=1-(1-u)**2.2;ob.location.z=z+2.5*(1-k)+(40 if u<=0 else 0)
    for ob,d in o['r']:u=ez((sec-d-.30)/.5);ob.scale=(.62*u,.62*u,.17*u)
    e=ez(t);cam((-1.8+1.6*e,-13.6+1.0*e,3.5+.5*e),(-.2+.2*e,-2.5,1.4),42)
def night(t,sec,o):
    if o is None:
        reset(BLUE,(.35,.07,(1,.62,.40),.9,.30),((.10,.13,.23),300,0,12),1.0);H=mud();cliffs(((.12,.11,.12),(.08,.075,.09)));skulls(H,1.05);m=hmats();M=[man(m,p) for p in(0,3.2,.6,2.7)];R=random.Random(8);o={}
        for i in range(17):a=.12+(pi-.24)*i/16;r=1.95+.12*R.random();x,y=A*r*math.cos(a),B*r*.92*math.sin(a);add('h',R.choice(M),(x,y,H(x,y)),(0,0,math.atan2(y,x)-pi/2+R.uniform(-.2,.2)),4*R.choice((.66,.95,1.,1.05,.98)))
        o['f']=[fire((-26,58,3),52000,1.2),fire((30,74,3),52000,1.2)];o['k']=fire((-9,-13,9),900,3,(.45,.6,1));return o
    for i,f in enumerate(o['f']):f.data.energy=52000*(.85+.15*math.sin(sec*8+i*2)+.08*math.sin(sec*15))
    e=ez(t);cam((-1.2+2.4*e,-12.5-3.6*e,3.0+2.2*e),(0,2,3.2-.3*e),46)
def dry(t,sec,o):
    if o is None:
        o=skymesh(rain,DAY,(-2.1,.62,(1,.86,.66),4.8,.25),((.62,.54,.46),900,0,22),.75)
        for ob,*_ in o['p']:ob.location=(0,0,-90)
        for ob in list(S_().objects):
            if ob.name.startswith('grass'):ob.location=(0,0,-90)
            elif ob.name.startswith('b') and sum(map(ord,ob.name))%3:ob.location=(0,0,-90)
        for mt in bpy.data.materials:
            if mt.name.startswith('lf'):
                for n in mt.node_tree.nodes:
                    if n.type=='VALTORGB':
                        for e,c in zip(n.color_ramp.elements,((.24,.20,.09,1),(.16,.13,.06,1))):e.color=c
        return {}
    cam((1.5,-17,3.4),(1,24,5.6),42)
S_=lambda:w.S
def last(t,sec,o):
    if o is None:
        reset(DAWN,(-1.5,.34,(1,.70,.46),6.4,.4),((.62,.44,.36),700,0,12),.40);H=mud();cliffs(((.26,.165,.12),(.16,.105,.09)));skulls(H);return {}
    cam((-7.2,-7.6,2.5),(.3,.6,1.7),44,8.6,1.6)
def houses(t,sec,o):
    if o is None:
        reset(DAWN,(-2.35,.36,(1,.74,.50),6.2,.4),((.62,.50,.46),700,0,30),.55);x,y=np.meshgrid(np.linspace(-150,150,620),np.linspace(-30,330,700),indexing='ij');b=np.clip((y+6)/120,0,1)*46+fbm(x*.012,y*.012,5,4)*22+fbm(x*.05,y*.05,4,6)*3-np.abs(x-6)*.05;st=2.6;q=np.floor(b/st);f=b/st-q;z=st*(q+np.clip((f-.72)/.20,0,1))+fbm(x*.5,y*.5,3,2)*.12;grid('hill',x,y,z,mat('hill',(.36,.255,.16),(.22,.155,.105),.5,.7));H=w.hh(x,y,z);R=random.Random(4);sm=mat('st',(.38,.29,.215),(.235,.175,.135),1.7,.5);dk=mat('dk',(.03,.02,.015),fogk=1);rf=mat('rf',(.33,.235,.14),(.21,.145,.09),3.5,.7)
        def house(seed,a=3.0,c=2.1,h=2.1):
            r=random.Random(seed);p=Mesh()
            for k in range(9):
                n=int(2*pi*a/.52)
                for i in range(n):
                    an=2*pi*(i+(k%2)*.5)/n
                    if abs(an-1.5*pi)<.24 and k<7:continue
                    x,y=a*math.cos(an),c*math.sin(an);l,d_,e=r.uniform(.20,.31),r.uniform(.20,.30),r.uniform(.115,.15);ta=math.atan2(c*math.cos(an),-a*math.sin(an));z=k*h/9-.0;b_=len(p.v);p.box(-l,-d_,z,l,d_,z+2*e,0,.03)
                    for v in range(b_,len(p.v)):X,Y,Z=p.v[v];p.v[v]=(x+X*math.cos(ta)-Y*math.sin(ta),y+X*math.sin(ta)+Y*math.cos(ta),Z)
            b_=len(p.v);p.lathe([(.001,h+.36),(.7,h+.34),(1.04,h+.22),(1.08,h+.05),(1.0,h-.02)],1,40)
            for v in range(b_,len(p.v)):X,Y,Z=p.v[v];p.v[v]=(X*a*1.02,Y*c*1.04,Z+.05*math.sin(X*31+Y*17))
            p.box(-.75,-c+.32,0,.75,-c+.42,h*.8,2)
            for i in range(-6,7):p.tube((i*.42,-c*1.18*math.sqrt(max(.05,1-(i*.42/a)**2)),h+.02),(i*.42,c*1.18*math.sqrt(max(.05,1-(i*.42/a)**2)),h+.02),.06,.05,1,6)
            return p.done('hs'+str(seed),[sm,rf,dk],False)
        K=[house(1),house(2,2.5,2.0,1.9),house(3,3.5,2.3,2.2)];pl=[]
        for tr in range(9000):
            if len(pl)>=36:break
            a,c=R.uniform(-24,30),R.uniform(12,95);hz=[H(a+u,c+v) for u in(-3,0,3) for v in(-2.4,0,2.4)]
            if max(hz)-min(hz)<1.0 and all(math.hypot(a-x_,(c-y_))>7.2 for x_,y_ in pl):pl.append((a,c));add('hs',R.choice(K),(a,c,min(hz)-.05),(0,0,R.uniform(-.5,.5)),R.uniform(.9,1.1))
        g=[W1.bush([mat('tw',(.12,.09,.05)),mat('lf',(.19,.20,.08),(.12,.13,.05),6,.2)],i) for i in range(4)]
        for i in range(420):a,c=R.uniform(-60,60),R.uniform(-12,130);all(math.hypot(a-x_,c-y_)>4.4 for x_,y_ in pl) and add('b',R.choice(g),(a,c,H(a,c)-.05),(0,0,R.random()*6),R.uniform(.35,.95))
        k=pebble(1,3,sm,(1,.8,.7),.3,2)
        for i in range(700):a,c=R.uniform(-50,50),R.uniform(-22,90);add('k',k,(a,c,H(a,c)),(R.random()*6,0,R.random()*6),R.uniform(.08,.36))
        for i,(yy,hg) in enumerate(((420,150),(640,210))):ridge(yy,hg,91+i,(.24,.17,.15),(.16,.12,.115),1000,260,.005,-12)
        o={'z':H(2,-12)};return o
    e=ez(t);cam((-2+4*e,-16+5*e,o['z']+6.5+3.5*e),(2,44,16+2*e),44)
SH=dict(gully=gully,map3=map3,ring=ring,valley=valley,top=top,tooth=tooth,paths=paths,camp=camp,jaw=jaw,push=push,night=night,dry=dry,last=last,houses=houses)
DUR=dict(gully=9.5,map3=4.5,ring=9,valley=7,top=9.5,tooth=4.5,paths=5.5,camp=9,jaw=2.6,push=5,night=9,dry=1,last=1,houses=7.5)
if __name__=='__main__':run(SH,DUR)
