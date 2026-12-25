"""3D shots of documentary episode 1 (Blender/Cycles), built on the toolbox of ../../asaad/world.py.
Usage: world1.py OUT SHOT --test T   |   world1.py OUT SHOT SECONDS FPS W H SAMPLES [K A B]
K A B: only the in-between frames A..B at K times the frame rate, into OUT/SHOT_sub (for fast moves).
All of it is artistic reconstruction. map.jpg: shaded relief from shadedrelief.com (see ASSETS.md), no borders."""
import sys,os,math,random
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D+'/../../asaad')
import bpy,bmesh,numpy as np,world as w
from mathutils import Vector as V,noise
from world import reset,add,cam,fire,mat,grid,Mesh,fbm,ridge,ramp,DUSK,DAWN,NIGHT
pi=math.pi;ez=lambda t:(lambda t:t*t*(3-2*t))(min(1,max(0,t)));G1=(.40,.26,.15);G2=(.27,.165,.095);RH=((.30,.215,.19),(.17,.125,.12))
WARM=[(0,(.20,.09,.05)),(.17,(1.0,.50,.20)),(.30,(.55,.30,.24)),(.55,(.14,.15,.28)),(1,(.03,.05,.14))]
DAY=[(0,(.40,.30,.22)),(.17,(.86,.66,.48)),(.32,(.50,.52,.58)),(.6,(.16,.26,.44)),(1,(.05,.11,.28))]
def rhy(n='rhy',k=1):return mat(n,tuple(k*c for c in RH[0]),tuple(k*c for c in RH[1]),3.2,.35,.62)
def ground(size=26,amp=.35,seed=3,c=(G1,G2),y0=-26,y1=60):
    x,y=np.meshgrid(np.linspace(-size,size,420),np.linspace(y0,y1,520),indexing='ij');grid('g',x,y,fbm(x*.09,y*.09,6,seed)*amp*2+fbm(x*.9,y*.9,4,seed+4)*.05,mat('g',c[0],c[1],2.2,.7));return lambda a,b:float(fbm(np.array([a*.09]),np.array([b*.09]),6,seed)[0]*amp*2)
def tomesh(o,name,m):
    d=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(d));bpy.data.objects.remove(o);me.materials.clear();me.materials.append(m);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));return add(name,me)
def pebble(r,seed,m,sq=(1,.85,.7),amp=.16,sub=4):
    b=bmesh.new();bmesh.ops.create_icosphere(b,subdivisions=sub,radius=1)
    for v in b.verts:p=v.co.copy();k=1+amp*noise.noise(p*1.1+V((seed*7.1,0,0)))+amp*.35*noise.noise(p*3+V((seed,3,0)));v.co=V((p.x*sq[0],p.y*sq[1],p.z*sq[2]))*k*r
    me=bpy.data.meshes.new('peb');b.to_mesh(me);me.materials.append(m);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));return me
def tool(L,W,T,point,seed,m):
    """A long flake: flat curved belly, back with two scar ridges, sharp edges; point: 0 blade .. 1 pointed."""
    R=random.Random(seed);n=60;S=Mesh();ph=R.uniform(0,6)
    for i in range(n+1):
        u=i/n;wd=W*(min(1,(u/.10))**.5 if u<.1 else 1)*((1-point*max(0,(u-.35)/.65)**1.4)*min(1,(1-u)/.06+.12*(1-point))**.5+.012);wd*=1+.018*math.sin(u*17+ph)+.014*math.sin(u*39+ph);th=T*(1-.55*u)*(.35+.65*min(1,wd/W));bow=.10*L*math.sin(u*pi)*.5;x=(u-.5)*L;off=.04*W*math.sin(u*7+ph)
        for yy,zz in((-1,0),(-.42+.08*math.sin(u*9+ph),.92),(.30+.07*math.sin(u*6),1),(1,0),(.35,-.10),(-.4,-.12)):S.v.append((x,off+yy*wd,bow+zz*th))
    for i in range(n):
        for j in range(6):a=i*6+j;b=i*6+(j+1)%6;S.f.append((a,a+6,b+6,b));S.m.append(0)
    S.f+=[tuple(range(6)),tuple(range(n*6,n*6+6))];S.m+=[0,0];return S.done('tool'+str(seed),[m],False)
def shards(H,n,seed,rad,m,c=(0,0)):
    R=random.Random(seed);k=[tool(R.uniform(.6,1.5),R.uniform(.16,.34),R.uniform(.08,.14),R.choice((.2,.7,.95)),seed*10+i,m) for i in range(7)];o=[]
    for i in range(n):a=R.uniform(0,2*pi);q=rad*R.random()**.6;x,y=c[0]+q*math.cos(a),c[1]+q*math.sin(a);o.append(add('sh',R.choice(k),(x,y,H(x,y)+.06),(R.uniform(-.2,.2)+(pi if R.random()<.3 else 0),R.uniform(-.15,.15),R.uniform(0,6.3)),R.uniform(.5,1)))
    return o
def grip(name,Rr,pd,over,arm,m,th=0,fat=1.):
    """Hand closed round a stone of radius Rr at the origin. pd: palm side, over: direction the fingers wrap, arm: where the forearm goes."""
    pd,over,arm=(V(q).normalized() for q in(pd,over,arm));over=(over-pd*over.dot(pd)).normalized();ax=pd.cross(over);mb=bpy.data.metaballs.new(name);mb.resolution=mb.render_resolution=.085;mb.threshold=.45;o=add(name,mb)
    def ball(p,r):e=mb.elements.new(type='BALL');e.co=p;e.radius=r*1.55
    def seg(p,q,r0,r1):
        k=max(2,int((q-p).length/(min(r0,r1)*.55)))
        for i in range(k+1):u=i/k;ball(p.lerp(q,u),r0*(1-u)+r1*u)
    A=lambda u,a,ex=.13:ax*u+(pd*math.cos(a)+over*math.sin(a))*(math.sqrt(max(.2,Rr*Rr-u*u))+ex)
    for i,u in enumerate((-.66,-.22,.22,.63)):
        L=(1.75,2.0,1.95,1.6)[i];pts=[A(u*fat,.25+L*j/7,.17 if j<2 else .13) for j in range(8)]
        for j in range(7):seg(pts[j],pts[j+1],.185-.009*j,.18-.010*j)
    pts=[A(-.78,-.15-1.25*j/5,.18) for j in range(6)]
    for j in range(5):seg(pts[j],pts[j+1],.23-.013*j,.22-.013*j)
    pc=pd*(Rr+.28)
    for u in(-.55,-.2,.15,.5):seg(pc+ax*u+over*.30,pc+ax*u*.8-over*.45+arm*.35,.27,.27)
    wr=pc+arm*1.35-over*.1;seg(pc+arm*.35,wr,.42,.31);seg(wr,wr+arm*5.5,.31,.55);return tomesh(o,name,m)
def skin():return mat('skin',(.27,.135,.075),(.20,.095,.05),9,.12,.55)
HIT=(2.3,3.7,6.35)
def knap(t,sec,o):
    if o is None:
        reset(WARM,(.42,.20,(1,.60,.30),6.0,.55),((.72,.40,.22),260,-2,9),.25);H=ground(amp=.3);m=rhy();o={'L':grip('handL',1.0,(-1,.15,-.45),(-.2,-.1,1),(-1,.35,-.42),skin())};o['L'].location=(-.35,0,2.0);o['core']=add('core',pebble(1.02,4,m,(1,.95,.92)),(-.35,0,2.0))
        o['R']=grip('handR',.70,(1,.2,.25),(-.1,.15,1),(1,.35,.40),skin(),fat=.85);o['ham']=add('ham',pebble(.72,9,mat('ham',(.36,.31,.26),(.25,.21,.18),4,.3),(1,.9,.9)))
        o['fl']=add('fl',tool(1.5,.30,.12,.35,77,m));shards(H,26,5,3.6,m,(0,-1.2));o['H']=H
        for i in range(16):x,y=random.Random(i).uniform(-9,9),random.Random(i+50).uniform(2,16);add('p',pebble(random.Random(i).uniform(.2,.7),i,m,sub=3),(x,y,H(x,y)))
        return o
    q=0;k=1
    for h in HIT:
        if h-.75<=sec<h:u=(sec-h+.75)/.75;q=math.sin(min(1,u/.62)*pi/2) if u<.62 else 1-((u-.62)/.38)**2
        elif h<=sec<h+.3:q=.16*math.sin((sec-h)/.3*pi)
    idle=.05*math.sin(sec*1.7);gone=ez((sec-7.7)/1.1);p=V((.88,-.15,3.02))+V((1.15,-.1,1.75))*q+V((0,0,idle));off=V((5.5,2,3.0))*gone
    for n in('R','ham'):o[n].location=p+off;o[n].rotation_euler=(0,-.35*q,0)
    j=.05*sum(math.exp(-(sec-h)*14)*(sec>=h) for h in HIT);o['L'].location=o['core'].location=V((-.35,0,2.0-j))+V((-5.5,2,2.4))*gone
    f=sec-HIT[2]
    if f<0:o['fl'].location=(0,0,-60);o['fl'].rotation_euler=(.9,1.45,0)
    else:u=min(f,.72);x,y=.52+1.1*u,-.55-2.4*u;z=max(o['H'](x,y)+.10,2.05+1.6*u-5.2*u*u);o['fl'].location=(x,y,z);k=min(1,u/.7);o['fl'].rotation_euler=(.9+5.4*k,1.45-1.45*k,2.2*k)
    e=ez(sec/10);d=ez((sec-7.4)/2.6);cam((-.9+1.2*e,-10.6+1.0*e-1.0*d,2.6-.2*d),(.15+.3*d,0-.9*d,2.35-1.75*d),40,10.2-.4*e,1.4)
GEO=lambda lo,la:((lo-45)*1.,(la-20)*1.)
def mapscene():
    reset(NIGHT,(-.9,.75,(1,.86,.70),2.6,.0),((.05,.06,.12),90,-3,4),.55);im=bpy.data.images.load(D+'/map.jpg');x,y=np.meshgrid(np.linspace(24,66,900),np.linspace(4,38,730),indexing='ij');px=np.array(im.pixels[:],dtype=np.float32).reshape(im.size[1],im.size[0],4);I=np.clip(((x-24)/42*(im.size[0]-1)).astype(int),0,None);J=np.clip(((y-4)/34*(im.size[1]-1)).astype(int),0,None);c=px[J,I];sea=np.clip((c[...,2]-c[...,0]-.03)*9,0,1);q=c[...,0]
    m=mat('map',(1,1,1),bump=0);N=m.node_tree;n=N.nodes;P=next(a for a in n if a.type=='BSDF_PRINCIPLED');ti=n.new('ShaderNodeTexImage');ti.image=im;tc=n.new('ShaderNodeTexCoord');hs=n.new('ShaderNodeHueSaturation');hs.inputs['Saturation'].default_value=1.25;hs.inputs['Value'].default_value=.62;gm=n.new('ShaderNodeGamma');gm.inputs[1].default_value=1.5;N.links.new(tc.outputs['UV'],ti.inputs[0]);N.links.new(ti.outputs[0],hs.inputs['Color']);N.links.new(hs.outputs[0],gm.inputs[0]);N.links.new(gm.outputs[0],P.inputs['Base Color'])
    grid('map',(x-45),(y-20),(q-.75)*.12*(1-sea)-.05*sea,m,((x-24)/42,(y-4)/34))
def marker(lo,la,c=(1,.42,.10)):
    x,y=GEO(lo,la);t=Mesh();t.lathe([(.001,.0),(.13,.0),(.13,.05),(.001,.08)],0,40);r=Mesh();r.lathe([(.90,0),(1.0,0),(1.0,.03),(.90,.03),(.90,0)],0,64);g=mat('mk',c,emit=9,fogk=0);return add('dot',t.done('dot',[g]),(x,y,.16)),add('ring',r.done('ring',[g]),(x,y,.16))
def pulse(mk,sec,a):
    k=ez((sec-a)/.5);u=((sec-a)/1.6)%1 if sec>a else 0;mk[0].scale=(k*1.15,)*3;s=k*(.18+.75*u);mk[1].scale=(s,s,max(.001,1-u))
def map1(t,sec,o):
    if o is None:mapscene();return {'m':marker(43.4,15.2)}
    e=ez(t*1.15);pulse(o['m'],sec,1.5);X,Y=GEO(43.6,15.2);cam((1.5+(X-1.5)*e,-19+(Y-3.6+19)*e,31-21.5*e),(0+X*e,1.5+(Y+.2-1.5)*e,0),46-6*e)
def map2(t,sec,o):
    if o is None:mapscene();return {'m':marker(39.4,27.4),'n':marker(43.4,15.2,(.9,.75,.5))}
    e=ez(t*1.2);pulse(o['m'],sec,1.6);pulse(o['n'],99,0);o['n'][1].scale=(0,0,0);X,Y=GEO(43.6,15.2);U,Z=GEO(40.6,24.6);cam((X+(U-X)*e,Y-3.6+(Z-9.5-Y+3.6)*e,9.5+7.5*e),(X+(U-X)*e,Y+.2+(Z+.4-Y-.2)*e,0),42)
def strata(t,sec,o):
    if o is None:
        reset(DAY,(-2.5,.60,(1,.80,.55),4.6,.3),((.62,.46,.34),900,-90,9),.25);x,z=np.meshgrid(np.linspace(-12,12,420),np.linspace(-34,0,620),indexing='ij');lq=(z+fbm(x*.12,z*.02,3,2)*1.4)/2.7;lay=np.floor(lq);R=np.random.default_rng(4);T_=R.uniform(-.22,.22,60);u_=np.clip((lq-lay-.75)/.25,0,1);u_=u_*u_*(3-2*u_);f=T_[lay.astype(int)%60]*(1-u_)+T_[(lay.astype(int)+1)%60]*u_;y=f+fbm(x*.5,z*1.5,5,3)*.30+(z/34)*-.0
        grid('cut',x,y,z,mat('cut',(.40,.30,.21),(.255,.185,.13),2.6,.8,strata=.55));gx,gy=np.meshgrid(np.linspace(-26,26,260),np.linspace(-.35,60,260),indexing='ij');grid('top',gx,gy,fbm(gx*.2,gy*.2,5,6)*.35*np.clip(gy/2,0,1),mat('top',(.55,.36,.20),(.40,.25,.14),2,.5))
        ridge(60,16,5,(.30,.19,.14),(.2,.13,.10),160,40,.03,-4,200);r=random.Random(2);PB=mat('stn',(.33,.27,.22),(.21,.17,.145),4,.4);ST=[];o={'g':[]}
        for b in range(9):
            m=mat('gr'+str(b),(1,.66,.22),emit=1);e=next(a for a in m.node_tree.nodes if a.type=='BSDF_PRINCIPLED');k=pebble(1,b,m,(1,.8,.75),.3,2);z0=-b*3.4;o['g'].append((e,b))
            for i in range(80):
                zz=z0-r.uniform(.2,3.2) if b else r.uniform(-1.3,.12);add('g',k,(r.uniform(-5.2,5.2),-.30-r.uniform(0,.10),zz),(r.random()*6,r.random()*6,0),r.uniform(.018,.065))
        for i in range(230):zz=-r.uniform(.6,33);add('st',pebble(1,i%6,PB,(1,.8,.6),.25,2) if i<6 else ST[i%6],(r.uniform(-6,6),-.18,zz),(0,r.random()*6,0),r.uniform(.05,.24)) if i>=6 else ST.append(pebble(1,i,PB,(1,.8,.6),.25,2))
        m=rhy('deep',1.25)
        for i,(a,b,s) in enumerate(((-1.6,-14.2,1.7),(1.5,-15.1,1.5),(.2,-16.3,1.2),(2.9,-13.6,.9))):add('t',tool(1.7,.3,.14,.4+.2*i,60+i,m),(a,-.42,b),(1.35,.25*i-.3,.1),s)
        for a in(-3.5,3.5):fire((a,-7,-13),520,1.2,(1,.62,.32))
        return o
    e=ez((sec-1.4)/6.0)
    for p,b in o['g']:p.inputs['Emission Strength'].default_value=(9*(1-ez((sec-1.2-b*.28)/1.2)) if b<2 else .25+5*ez((sec-2.0-b*.35)/1.6)*min(1,b/4))
    cam((.6-.6*e,-13.5+1.0*e,2.4-17.3*e),(0,0,.2-15.1*e),46)
def tools(t,sec,o):
    if o is None:
        reset([(0,(.012,.012,.018)),(1,(.03,.032,.05))],(-1.9,.55,(1,.78,.55),4.2,0),((.02,.02,.03),900,-50,9),.35);m=rhy('r',1.35);o={'a':add('a',tool(6.2,.82,.36,.12,3,m)),'b':add('b',tool(4.6,1.05,.40,1,8,m))};l=bpy.data.lights.new('k','AREA');l.energy=900;l.size=5;l.color=(.45,.60,1);k=add('k',l,(6,3,2));k.rotation_euler=(V((0,0,0))-V((6,3,2))).to_track_quat('-Z','Y').to_euler();return o
    a=-.9+1.5*t;o['a'].location=(-1.2,0,.35+.08*math.sin(sec));o['b'].location=(1.2,.2,-.15+.08*math.sin(sec+2));o['a'].rotation_euler=(a+pi/2,-pi/2+.10,0);o['b'].rotation_euler=(-a*.9+pi/2,-pi/2-.08,0);k=ez((sec-2.6)/.9);o['b'].location.x+=5*(1-k);o['a'].location.x+=1.2*(1-k);cam((0,-20.5+1.2*t,.6),(0,0,.55),34)
def pieces(m,mi):
    base=bmesh.new();bmesh.ops.create_icosphere(base,subdivisions=5,radius=1)
    for v in base.verts:p=v.co.copy();v.co=V((p.x*1.5,p.y*1.25,p.z*1.45))*(1+.16*noise.noise(p*1.2+V((5,1,2)))+.05*noise.noise(p*3))
    R=random.Random(12);sd=[V((R.uniform(-1.3,1.3),R.uniform(-1.1,1.1),R.uniform(-.5,.5))) for _ in range(15)];out=[]
    for i,s in enumerate(sd):
        b=base.copy()
        for j,u in enumerate(sd):
            if i==j:continue
            nr=(u-s);nr.z*=.35;mid=(s+u)/2;r=bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=mid,plane_no=nr,clear_outer=True);e=[x for x in r['geom_cut'] if isinstance(x,bmesh.types.BMEdge)]
            if e:
                f=bmesh.ops.contextual_create(b,geom=e)['faces']
                for x in f:x.material_index=1
        if len(b.verts)<8:continue
        c=sum((v.co for v in b.verts),V())/len(b.verts)
        for v in b.verts:v.co-=c
        me=bpy.data.meshes.new('pc');b.to_mesh(me);me.materials.append(m);me.materials.append(mi);out.append((me,c))
    return out
def refit(t,sec,o):
    if o is None:
        reset(WARM,(-1.7,.48,(1,.72,.45),4.4,.3),((.6,.38,.24),700,-9,9),.2);H=ground(amp=.12,seed=8);R=random.Random(6);o=[]
        pc=pieces(mat('rind',(.34,.235,.17),(.22,.145,.10),4,.5,.85),mat('fresh',(.36,.27,.245),(.27,.20,.185),5,.25,.55))
        for i,(me,c) in enumerate(pc):a=2*pi*i/len(pc)+R.uniform(-.2,.2);q=R.uniform(2.3,3.9);x,y=q*math.cos(a)*.82,q*math.sin(a)*1.25-.3;o.append((add('pc',me),c,V((x,y,.42)),V((R.uniform(-1.4,1.4),R.uniform(-1.4,1.4),R.uniform(-3,3))),i/len(pc)))
        shards(H,16,9,6.5,rhy());return o
    sp=.5*ez((sec-4.6)/3.6)
    for ob,c,s,r,k in o:
        u=ez((sec-.5-k*2.1)/1.7);g=V((c.x*1.03,c.y*1.03,c.z*1.03+1.45));g=V((g.x*math.cos(sp)-g.y*math.sin(sp),g.x*math.sin(sp)+g.y*math.cos(sp),g.z));p=s.lerp(g*1.0+V((0,0,0)),u);p.z+=1.5*math.sin(u*pi);ob.location=p;ob.rotation_euler=(r.x*(1-u),r.y*(1-u),r.z*(1-u)+sp*u)
    e=ez(t);cam((1.5-2.2*e,-10.5+.9*e,8.6-3.4*e),(0,-.1,.7+.5*e),42)
def blob(name,segs,m,res):
    """Organic body: chains of overlapping balls melted into one mesh. segs: (p, q, r0, r1)."""
    mb=bpy.data.metaballs.new(name);mb.resolution=mb.render_resolution=res;mb.threshold=.45;o=add(name,mb)
    for p,q,a,b in segs:
        p,q=V(p),V(q);k=max(1,int((q-p).length/(min(a,b)*.6)))
        for i in range(k+1):u=i/k;e=mb.elements.new(type='BALL');e.co=p.lerp(q,u);e.radius=(a*(1-u)+b*u)*1.5
    ob=tomesh(o,name+'m',m);me=ob.data;bpy.data.objects.remove(ob);return me
def human(m,ph=0,bulk=1.):
    """Plain walking figure without costume detail; only seen far away or as a silhouette."""
    b=bulk;s=math.sin(ph);c=math.cos(ph);g=[]
    for sd in(-1,1):
        k=s*sd;lift=max(0,c*sd)*.10;hip=(sd*.095*b,0,.90);kn=(sd*.10*b,-.20*k-.04-lift*.8,.49+lift*.3);ft=(sd*.10*b,-.30*k+.05,.08+lift);g+=[(hip,kn,.095*b,.062*b),(kn,ft,.060*b,.040*b),(ft,(ft[0],ft[1]-.17,ft[2]-.03),.042,.030)]
        sh=(sd*.170*b,.01,1.40);el=(sd*.29*b,.13*k+.03,1.15);ha=(sd*.32*b,.20*k-.10,.90);g+=[(sh,el,.052*b,.040*b),(el,ha,.038*b,.032*b),(ha,(ha[0],ha[1]-.05,ha[2]-.08),.038,.030),((sd*.07*b,.01,1.47),sh,.066*b,.056*b),((sd*.075*b,0,1.36),(sd*.065*b,0,1.12),.105*b,.085*b),((sd*.065*b,0,1.12),(sd*.075*b,0,.90),.085*b,.10*b),((sd*.07*b,0,.96),(sd*.09*b,-.01,.84),.105*b,.095*b)]
    g+=[((0,0,1.48),(0,-.02,1.60),.058*b,.052*b),((0,-.015,1.70),(0,-.02,1.75),.098,.102),((0,-.03,1.64),(0,-.03,1.66),.07,.075),((0,.03,1.74),(0,.05,1.62),.10,.07)];return blob('hu',g,m[0],.032)
def hmats():return [mat('sk',(.19,.10,.06),(.14,.07,.04),9,.1),mat('hide',(.24,.15,.085),(.15,.09,.05),6,.4),mat('hair',(.02,.014,.01),(.03,.02,.015),20,.4)]
def bush(m,seed):
    R=random.Random(seed);p=Mesh()
    for i in range(70):a=R.uniform(0,2*pi);e=R.uniform(.35,1.4);L=R.uniform(.5,1.1);d=V((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)))*L;p.tube((0,0,0),tuple(d),.022,.008,0,4);q=d*.75;p.tube(tuple(q),tuple(q+V((R.uniform(-.3,.3),R.uniform(-.3,.3),R.uniform(.05,.3)))),.045,.004,1,4)
    return p.done('bush'+str(seed),m)
def basinland(day=False):
    if day:reset(DAY,(-2.2,.62,(1,.86,.66),4.2,.25),((.62,.54,.48),620,0,22),.15)
    else:reset(WARM,(-1.35,.21,(1,.66,.40),6.2,.5),((.74,.48,.31),560,0,14),.45)
    x,y=np.meshgrid(np.linspace(-210,210,520),np.linspace(-40,380,520),indexing='ij');ch=14*np.sin(y*.022+.4)+7*np.sin(y*.05);dd=np.abs(x-ch);edge=np.clip((np.abs(x*.9)+np.maximum(y-190,0)*.55-52)/70,0,1);h=edge**1.2*(30+74*fbm(x*.011,y*.011,7,33,True))+fbm(x*.03,y*.03,5,3)*2.0-2.3*np.exp(-(dd/7)**4)+np.where(dd<8,fbm(x*.25,y*.06,3,8)*.35,0);sl=np.array(h);grid('land',x,y,h,mat('land',(.44,.275,.155),(.27,.165,.10),.22,.6))
    H=w.hh(x,y,sl);R=random.Random(3);bm=[mat('tw',(.16,.10,.06),(.11,.07,.04),6,.2),mat('lf',(.20,.19,.09),(.13,.13,.06),6,.2)];B=[bush(bm,i) for i in range(5)];pm=mat('pb',(.34,.24,.17),(.22,.155,.12),4,.4);K=[pebble(1,i,pm,sub=2) for i in range(5)]
    for i in range(420):
        a,b=R.uniform(-48,48),-18+R.random()**1.5*180;c=14*math.sin(b*.022+.4)+7*math.sin(b*.05)
        if abs(a-c)>8:add('b',R.choice(B),(a,b,H(a,b)-.05),(0,0,R.uniform(0,6)),R.uniform(.7,1.9))
    for i in range(500):b=-24+R.random()**1.6*120;c=14*math.sin(b*.022+.4)+7*math.sin(b*.05);a=c+R.gauss(0,7);add('k',R.choice(K),(a,b,H(a,b)),(R.random()*6,0,R.random()*6),R.uniform(.10,.42))
    for i,(yy,hg) in enumerate(((330,95),(520,150))):ridge(yy,hg,71+i,(.24,.16,.13),(.16,.11,.10),900,260,.005,-12)
    return H
def basin(t,sec,o):
    if o is None:
        H=basinland();m=hmats();M=[human(m,2*pi*i/8) for i in range(8)];o={'H':H,'M':M,'p':[]}
        for i,(a,b,s) in enumerate(((0,0,1.0),(1.5,1.7,.94),(2.9,-.2,1.03),(4.3,1.5,.68),(5.3,.2,.96),(7.4,1.2,1.0))):o['p'].append((add('h',M[0]),a,b,s,i*1.7))
        return o
    for ob,a,b,s,p in o['p']:
        X=5.5+a*1.1-1.15*sec;Y=34+b;ob.location=(X,Y,o['H'](X,Y)-.02);ob.data=o['M'][int((sec*1.15*1.25+p)*8/1.6)%8];ob.rotation_euler=(0,0,-pi/2);ob.scale=(s*1.15,)*3
    e=t;cam((6-5*e,-16+3*e,6.2+.6*e),(1.5-2*e,40,5.4),40)
def who(t,sec,o):
    if o is None:
        reset([(0,(.20,.20,.22)),(.17,(.62,.60,.58)),(.4,(.34,.38,.44)),(1,(.12,.16,.24))],(.12,.16,(1,.86,.70),3.2,.55),((.50,.50,.51),24,0,9),.05);H=ground(40,.22,12,((.24,.17,.12),(.15,.105,.08)),-10,70);m=hmats();o={'a':[human(m,2*pi*i/8,1.0) for i in range(8)],'b':[human(m,2*pi*i/8,1.10) for i in range(8)],'H':H};o['p']=[add('A',o['a'][0]),add('B',o['b'][0])];add('fl',tool(1.5,.27,.12,.45,21,rhy('rr',1.2)),(.1,-7.55,H(.1,-7.55)+.17),(.35,-.05,.45),.62);shards(H,7,3,1.5,rhy('r2'),(.2,-6.6));return o
    for i,ob in enumerate(o['p']):
        v=.15+1.9*ez((sec-3.6)/3.5)*max(0,sec-3.4);y=-.5+v+max(0,sec-3.4)*.9;x=(-.72,.72)[i]*(1+.02*y);mv=sec>3.0;ob.data=o['ab'[i]][(int(sec*7+i*4)%8) if mv else (0,4)[i]];ob.location=(x,y,o['H'](x,y));ob.rotation_euler=(0,0,pi);ob.scale=(1.06,)*3
    f=8.7+(-7.0)*ez((sec-4.2)/2.2);cam((.15-.25*t,-9.55+.12*t,.72),(0,0,1.02-.10*ez((sec-4)/4)),44,f,.55)
def bone(t,sec,o):
    if o is None:
        reset([(0,(.012,.012,.018)),(1,(.03,.032,.05))],(-1.9,.6,(1,.80,.60),4.4,0),((.02,.02,.03),900,-50,9),.25);b=bmesh.new();n,k=80,48;vs=[]
        for i in range(n+1):
            u=i/n;x=(u-.5)*6;wd=.78*(1-u)**1.7*.62+.50+.22*math.exp(-((u-.93)/.085)**2)+.28*math.exp(-((u-.04)/.09)**2);wd*=min(1,math.sqrt(max(0,1-max(0,(u-.93)/.07)**2))+.001)*min(1,math.sqrt(max(0,1-max(0,(.05-u)/.05)**2))+.001);ht=.72*wd*(1-.10*math.sin(u*pi));row=[]
            for j in range(k):a=2*pi*j/k;g=1-(.20*math.exp(-((u-.95)/.09)**2))*math.exp(-(math.cos(a)/.3)**2);p=V((x,wd*math.cos(a)*1.05,ht*math.sin(a)*g*(.80 if math.sin(a)<0 else 1)-.28*math.sin(u*pi)*.5));p+=V((0,1,1))*.02*noise.noise(p*2.4);row.append(b.verts.new(p))
            vs.append(row)
        for i in range(n):
            for j in range(k):b.faces.new((vs[i][j],vs[i+1][j],vs[i+1][(j+1)%k],vs[i][(j+1)%k]))
        me=bpy.data.meshes.new('bone');b.normal_update();bmesh.ops.recalc_face_normals(b,faces=b.faces[:]);b.to_mesh(me);me.materials.append(mat('bn',(.56,.44,.30),(.34,.245,.155),3.2,.25,.6));me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o={'b':add('b',me)};l=bpy.data.lights.new('k','AREA');l.energy=800;l.size=5;l.color=(.45,.60,1);k_=add('k',l,(6,3,2));k_.rotation_euler=(V((0,0,0))-V((6,3,2))).to_track_quat('-Z','Y').to_euler();return o
    o['b'].rotation_euler=(.5+.9*t,-pi/2+.28,.2);cam((0,-17+2.4*ez(t),.2),(0,0,0),33)
def cave(t,sec,o):
    if o is None:
        reset(DAY,(-2.0,.62,(1,.82,.60),3.6,.25),((.62,.50,.41),420,0,14),.05);x,z=np.meshgrid(np.linspace(-46,46,900),np.linspace(-3,46,560),indexing='ij');led=fbm(x*.03,z*.42,4,5)*1.7+fbm(x*.07,z*.05,6,9,True)*-5+fbm(x*.4,z*.5,4,3)*.6;q=((x-.6)/(6.2+.8*np.sin(z*1.3)))**2+((z-2.0)/(5.4+.6*np.sin(x*.9+1)))**2;k=np.clip((1.18-q)/.62,0,1);k=k*k*(3-2*k);y=led+(z/46)**2*9+k*(13+2*fbm(x*.3,z*.3,4,8));grid('cl',x,y,z,mat('lime',(.40,.30,.21),(.25,.175,.12),.7,.7,strata=1.3))
        gx,gy=np.meshgrid(np.linspace(-46,46,360),np.linspace(-60,22,360),indexing='ij');g=lambda a,b:fbm(a*.10,b*.10,5,4)*.8+np.clip((b+9)/9,0,1)*.7;grid('fl',gx,gy,g(gx,gy),mat('fl',(.47,.32,.20),(.32,.21,.13),1.2,.6));R=random.Random(5);m=mat('pb',(.42,.31,.22),(.27,.19,.13),4,.5);K=[pebble(1,i,m,(1,.8,.6),.3,2) for i in range(6)]
        for i in range(420):a,b=R.gauss(.6,7),R.uniform(-34,9);add('p',R.choice(K),(a,b,float(g(np.array([a]),np.array([b]))[0])+.02),(R.random()*6,R.random()*6,0),R.uniform(.06,.30) if R.random()<.94 else R.uniform(.5,1.1))
        shards(lambda a,b:float(g(np.array([a]),np.array([b]))[0]),30,2,2.6,mat('ch',(.36,.27,.20),(.22,.16,.12),4,.4),(.2,-13));n=90;dk=mat('void',(.035,.023,.016),(.012,.008,.006),2,.2,fogk=0);v=Mesh();v.v=[(.6,8.2,2)]+[(.6+9*math.cos(2*pi*i/n),8.2,2+8*math.sin(2*pi*i/n)) for i in range(n)];v.f=[(0,i+1,(i+1)%n+1) for i in range(n)];v.m=[0]*n;add('void',v.done('void',[dk]));return {}
    e=ez(t);cam((-3.2+2.8*e,-31+11*e,2.6+.2*e),(.6,2,4.8-1.2*e),46)
def cow(m,ph=0,seed=0):
    g=[((0,-.72,1.16),(0,.10,1.10),.34,.37),((0,.10,1.10),(0,.72,1.18),.37,.33),((0,-.62,1.40),(0,-.80,1.36),.20,.20),((0,.62,1.36),(0,.86,1.30),.20,.16),((0,-.90,1.28),(0,-1.28,1.42),.22,.15),((0,-.95,1.05),(0,-1.15,1.18),.15,.12),((0,-1.32,1.46),(0,-1.42,1.38),.125,.115),((0,-1.42,1.38),(0,-1.70,1.10),.10,.068)]
    for sx in(-1,1):
        g+=[((sx*.12,-1.27,1.46),(sx*.28,-1.22,1.42),.036,.03)]
        for yy,k in((-.70,0),(.74,pi)):
            q=math.sin(ph+k+(pi if sx>0 else 0));up=max(0,math.cos(ph+k+(pi if sx>0 else 0)))*.10;hk=.08 if yy>0 else -.02;g+=[((sx*.17,yy,1.02),(sx*.17,yy-q*.10+hk,.58),.15 if yy>0 else .125,.068),((sx*.17,yy-q*.10+hk,.58),(sx*.17,yy-q*.20,.10+up),.060,.044),((sx*.17,yy-q*.20,.10+up),(sx*.17,yy-q*.20-.05,.05+up),.052,.05)]
    g+=[((0,.98,1.34),(0,1.05,.80),.046,.042),((0,1.05,.80),(0,1.06,.58),.055,.042)];me=blob('cow',g,m[0],.05);p=Mesh()
    for sx in(-1,1):
        q=[(sx*.09,-1.32,1.56),(sx*.26,-1.33,1.62),(sx*.40,-1.38,1.76),(sx*.43,-1.46,1.95),(sx*.38,-1.52,2.10)]
        for i in range(4):p.tube(q[i],q[i+1],.042-.009*i,.033-.009*i,1,10)
    ho=p.done('horns',m);b=bmesh.new();b.from_mesh(me);n=len(b.faces);b.from_mesh(ho);b.to_mesh(me);me.materials.append(m[1]);return me
def rain(t,sec,o):
    if o is None:
        reset([(0,(.10,.11,.11)),(.17,(.42,.44,.44)),(.35,(.20,.23,.26)),(1,(.07,.09,.12))],(-1.3,.55,(1,.93,.82),2.6,.2),((.34,.38,.38),330,0,20),.95);x,y=np.meshgrid(np.linspace(-170,170,480),np.linspace(-40,420,640),indexing='ij');v=np.abs(x+46*np.sin(np.maximum(y,0)*.0135))+fbm(x*.022,y*.022,5,6)*26;u=np.clip((v-30)/34,0,1);tal=np.clip(u/.45,0,1)*.34;fc=np.clip((u-.45)/.16,0,1);h=74*(tal+.66*fc*fc*(3-2*fc))+fbm(x*.05,y*.05,5,11)*5*np.clip(u*3,0,1)+fbm(x*.09,y*.09,4,2)*1.3*np.clip(u*4,.25,1);c=mat('cl',(.36,.27,.19),(.22,.165,.12),.35,.6,strata=1.1);grid('val',x,y,h,c);H=w.hh(x,y,h);gm=mat('gr',(.21,.24,.08),(.12,.155,.05),.5,.6);grid('grass',x,y,np.where(u<.03,h+.10,h-2.5),gm);R=random.Random(2)
        gb=[bush([mat('tw',(.10,.09,.05)),mat('lf',(.17,.22,.07),(.11,.15,.05),6,.2)],i) for i in range(4)]
        for i in range(520):a,b=R.uniform(-34,34),-20+R.random()**1.5*150;add('b',R.choice(gb),(a,b,H(a,b)),(0,0,R.random()*6),R.uniform(.35,.9))
        cs=[[mat('hd'+str(i),a,tuple(.7*q for q in a),1.6,.1),mat('horn',(.50,.43,.32),(.30,.25,.18),6,.1,.5),mat('hf',(.05,.035,.03))] for i,a in enumerate(((.20,.095,.045),(.075,.05,.04),(.36,.27,.19)))];o={'M':[[cow(m,2*pi*i/8,s) for i in range(8)] for s,m in enumerate(cs)],'p':[],'H':H}
        while len(o['p'])<22:
            a,b=R.uniform(-9,15),R.uniform(10,40)
            if max(H(a+q,b) for q in(-5,-2,0,2))<.9:o['p'].append((add('c',o['M'][0][0]),R.randrange(3),a,b,R.uniform(.85,1.08),R.random()*8,R.uniform(-.25,.25)))
        o['p'].append((add('c',o['M'][0][0]),0,3.4,-2.5,1.08,0,0));return o
    for ob,k,a,b,s,p,r in o['p']:X=a-.55*sec;ob.location=(X,b,o['H'](X,b)+.08);ob.data=o['M'][k][int(sec*4+p)%8];ob.rotation_euler=(0,0,-pi/2+r*.6);ob.scale=(s,)*3
    e=ez(t);cam((1.5-1.5*e,-17+4.5*e,3.4-.5*e),(1-.6*e,24,4.8-1.0*e),42)
def today(t,sec,o):
    if o is None:basinland(True);return {}
    cam((3,-14,4.4),(1.5,40,5.4),42)
def stone(t,sec,o):
    if o is None:
        reset(DAWN,(-1.9,.30,(1,.72,.46),5.2,.4),((.66,.42,.32),60,0,5),.35);H=ground(amp=.12,seed=21);add('fl',tool(1.7,.33,.14,.75,33,rhy('rr',1.35)),(0,-3,H(0,-3)+.17),(.45,-.06,.5));R=random.Random(4);m=mat('pb',(.42,.30,.21),(.27,.19,.13),5,.5);K=[pebble(1,i,m,(1,.85,.65),.25,3) for i in range(6)]
        for i in range(150):x,y=R.uniform(-5,5),R.uniform(-6,14);(abs(x)>1.1 or abs(y+3)>.8) and add('p',R.choice(K),(x,y,H(x,y)+.01),(R.random()*6,R.random()*6,0),R.uniform(.03,.17))
        return {}
    cam((.5,-7.4,1.9),(.02,-2.6,.35),38,4.7,1.2)
SH=dict(stone=stone,knap=knap,map1=map1,map2=map2,strata=strata,tools=tools,refit=refit,basin=basin,who=who,bone=bone,cave=cave,rain=rain,today=today);DUR=dict(knap=10.1,map1=5.2,strata=7.9,tools=6.1,refit=8.4,basin=8.7,who=9.5,bone=3.6,map2=5.3,cave=7.7,rain=7.3,today=1,stone=1)
def run(SH,DUR):
    out,name=sys.argv[1:3];F=SH[name];o=F(0,0,None);S=w.S;r=S.render;os.makedirs(out,exist_ok=True)
    if sys.argv[3]=='--test':
        for a in sys.argv[4:]:t=float(a);F(t,t*DUR[name],o);r.resolution_x,r.resolution_y=360,640;S.cycles.samples=8;r.filepath=f'{out}/{name}_{t}.jpg';bpy.ops.render.render(write_still=True)
        return
    sec,fps,W_,H_,sp=float(sys.argv[3]),int(sys.argv[4]),*map(int,sys.argv[5:8]);n=max(1,round(sec*fps));r.resolution_x,r.resolution_y=W_,H_;S.cycles.samples=sp;os.makedirs(f'{out}/{name}',exist_ok=True)
    if len(sys.argv)>8:
        K,A,B=map(int,sys.argv[8:11]);os.makedirs(f'{out}/{name}_sub',exist_ok=True)
        for j in range(A,B+1):
            p=f'{out}/{name}_sub/{j:04d}.jpg'
            if j%K==0 or os.path.exists(p):continue
            F(j/K/(n-1),j/K/fps,o);r.filepath=p;bpy.ops.render.render(write_still=True)
        return
    for i in range(n):
        p=f'{out}/{name}/{i:04d}.jpg'
        if os.path.exists(p):continue
        F(i/max(1,n-1),i/fps,o);r.filepath=p;bpy.ops.render.render(write_still=True)
if __name__=='__main__':run(SH,DUR)
