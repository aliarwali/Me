"""3D locations for "As'ad al-Kamil", modelled and lit in code and rendered with Blender (bpy, Cycles).
Usage: world.py OUTDIR SHOT --test [t]      one quick frame at position t (0..1)
       world.py OUTDIR SHOT SECONDS FPS W H SAMPLES [first last step]"""
import bpy,sys,math,random,os
import numpy as np
from mathutils import Vector
import addon_utils
pi=math.pi;DET=4
# ---------- noise ----------
def perlin(x,y,seed=0):
    R=np.random.default_rng(seed);p=np.concatenate([R.permutation(256)]*2);an=R.uniform(0,2*pi,256);xi=np.floor(x).astype(int);yi=np.floor(y).astype(int);xf=x-xi;yf=y-yi;f=lambda t:t*t*t*(t*(t*6-15)+10)
    def g(i,j):h=an[p[p[(xi+i)&255]+((yi+j)&255)]];return np.cos(h)*(xf-i)+np.sin(h)*(yf-j)
    u,v=f(xf),f(yf);return (g(0,0)*(1-u)+g(1,0)*u)*(1-v)+(g(0,1)*(1-u)+g(1,1)*u)*v
def fbm(x,y,o=6,seed=0,ridge=False):
    s=0;a=1;n=0
    for i in range(o):
        k=perlin(x*2**i,y*2**i,seed+i);s=s+a*((1-np.abs(k)*2)**2 if ridge else k*1.4);n+=a;a*=.5
    return s/n
# ---------- scene ----------
def reset(sky,sun,fog,exposure=0):
    """sky: [(position, colour)] from below the horizon to the zenith; sun: (azimuth, elevation, colour, strength, halo); fog: (colour, distance, base height, thickness)."""
    global FOG,S;FOG=fog
    bpy.ops.wm.read_factory_settings(use_empty=True);addon_utils.enable('cycles',default_set=True);S=bpy.context.scene;S.render.engine='CYCLES';c=S.cycles;c.use_denoising=True;c.max_bounces=2;c.diffuse_bounces=1;c.glossy_bounces=1;c.transparent_max_bounces=6;c.use_adaptive_sampling=False;c.seed=1
    S.render.use_persistent_data=True;S.view_settings.view_transform='AgX'
    for l in('AgX - Medium High Contrast','AgX - Punchy'):
        try:S.view_settings.look=l;break
        except TypeError:pass
    S.view_settings.exposure=exposure;S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=95
    a,e,col,st,halo=sun;d=Vector((math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),math.sin(e)));w=bpy.data.worlds.new('w');S.world=w;w.cycles.sampling_method='NONE';w.use_nodes=True;N=w.node_tree;n=N.nodes;n.clear();lk=N.links.new
    tc=n.new('ShaderNodeTexCoord');sp=n.new('ShaderNodeSeparateXYZ');lk(tc.outputs['Generated'],sp.inputs[0]);mr=n.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=-.2;mr.inputs['From Max'].default_value=1;lk(sp.outputs[2],mr.inputs[0]);rp=ramp(n,sky);lk(mr.outputs[0],rp.inputs[0])
    dt=n.new('ShaderNodeVectorMath');dt.operation='DOT_PRODUCT';dt.inputs[1].default_value=d;lk(tc.outputs['Generated'],dt.inputs[0]);cl=n.new('ShaderNodeMath');cl.operation='MAXIMUM';cl.inputs[1].default_value=0;lk(dt.outputs['Value'],cl.inputs[0]);out=n.new('ShaderNodeOutputWorld');last=None
    for pw,g in((9,halo*.35),(90,halo),(2600,halo*14)):
        q=n.new('ShaderNodeMath');q.operation='POWER';q.inputs[1].default_value=pw;lk(cl.outputs[0],q.inputs[0]);b=n.new('ShaderNodeBackground');b.inputs[0].default_value=(*col,1);mm=n.new('ShaderNodeMath');mm.operation='MULTIPLY';mm.inputs[1].default_value=g;lk(q.outputs[0],mm.inputs[0]);lk(mm.outputs[0],b.inputs[1])
        if last is None:bg=n.new('ShaderNodeBackground');lk(rp.outputs[0],bg.inputs[0]);last=bg
        ad=n.new('ShaderNodeAddShader');lk(last.outputs[0],ad.inputs[0]);lk(b.outputs[0],ad.inputs[1]);last=ad
    lk(last.outputs[0],out.inputs[0])
    L=bpy.data.lights.new('sun','SUN');L.energy=st;L.color=col;L.angle=.02;o=add('sun',L);o.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler()
    cd=bpy.data.cameras.new('cam');S.camera=add('cam',cd);cd.clip_end=5000;return S
def add(name,data,loc=(0,0,0),rot=(0,0,0),s=1):
    o=bpy.data.objects.new(name,data);S.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;o.scale=(s,s,s) if not hasattr(s,'__len__') else s;return o
def ramp(n,stops):
    r=n.new('ShaderNodeValToRGB');e=r.color_ramp.elements
    while len(e)<len(stops):e.new(.5)
    for x,(p,c) in zip(e,stops):x.position=p;x.color=(*c,1)
    return r
def cam(loc,at,fov=45,focus=None,f=2.8,roll=0):
    c=S.camera;c.location=loc;q=(Vector(at)-Vector(loc)).to_track_quat('-Z','Y');c.rotation_euler=q.to_euler();c.data.angle=math.radians(fov);c.data.dof.use_dof=focus is not None
    if focus:c.data.dof.focus_distance=focus;c.data.dof.aperture_fstop=f
def fire(loc,e=300,r=.3,c=(1,.45,.13)):
    l=bpy.data.lights.new('fire','POINT');l.energy=e;l.color=c;l.shadow_soft_size=r;return add('fire',l,loc)
def mat(name,c1,c2=None,scale=1.,bump=.4,rough=.92,metal=0,emit=0,stripes=None,strata=0,image=None,fogk=1):
    """Rock, cloth or metal with noise variation, plus distance and height haze mixed straight into the shader."""
    m=bpy.data.materials.new(name);m.use_nodes=True;N=m.node_tree;n=N.nodes;n.clear();lk=N.links.new;c2=c2 or c1;geo=n.new('ShaderNodeNewGeometry');tc=n.new('ShaderNodeTexCoord');P=n.new('ShaderNodeBsdfPrincipled');P.inputs['Roughness'].default_value=rough;P.inputs['Metallic'].default_value=metal
    nz=n.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=scale;nz.inputs['Detail'].default_value=DET;nz.inputs['Roughness'].default_value=.62
    if strata:
        mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.18,.18,strata);lk(geo.outputs['Position'],mp.inputs[0]);lk(mp.outputs[0],nz.inputs['Vector'])
    else:lk((geo.outputs['Position'] if scale<3 else tc.outputs['Object']),nz.inputs['Vector'])
    r=ramp(n,[(.32,c1),(.68,c2)]);lk(nz.outputs[0],r.inputs[0]);col=r.outputs[0]
    if stripes:   # woven bands along the UV v axis
        uv=n.new('ShaderNodeSeparateXYZ');lk(tc.outputs['UV'],uv.inputs[0]);wv=n.new('ShaderNodeMath');wv.operation='MULTIPLY';wv.inputs[1].default_value=stripes[0];lk(uv.outputs[0],wv.inputs[0]);fr=n.new('ShaderNodeMath');fr.operation='FRACT';lk(wv.outputs[0],fr.inputs[0]);rr=ramp(n,stripes[1]);rr.color_ramp.interpolation='CONSTANT';lk(fr.outputs[0],rr.inputs[0]);mx=n.new('ShaderNodeMixRGB');mx.blend_type='MULTIPLY';mx.inputs[0].default_value=.35;lk(rr.outputs[0],mx.inputs[1]);lk(col,mx.inputs[2]);col=mx.outputs[0]
    h=nz.outputs[0]
    if image:     # carved inscription: dark cut letters on the UV map
        im=n.new('ShaderNodeTexImage');im.image=bpy.data.images.load(image[0]);im.extension='CLIP';lk(tc.outputs['UV'],im.inputs[0]);mx=n.new('ShaderNodeMixRGB');mx.inputs[2].default_value=(*image[1],1);k=n.new('ShaderNodeMath');k.operation='MULTIPLY';k.inputs[1].default_value=image[2];lk(im.outputs[0],k.inputs[0]);lk(k.outputs[0],mx.inputs[0]);lk(col,mx.inputs[1]);col=mx.outputs[0]
        dp=n.new('ShaderNodeMath');dp.operation='MULTIPLY_ADD';dp.inputs[1].default_value=-1.1;lk(im.outputs[0],dp.inputs[0]);lk(nz.outputs[0],dp.inputs[2]);h=dp.outputs[0]
        if image[3]:P.inputs['Emission Strength'].default_value=image[3];em=n.new('ShaderNodeMixRGB');em.inputs[1].default_value=(0,0,0,1);em.inputs[2].default_value=(1,.55,.15,1);lk(im.outputs[0],em.inputs[0]);lk(em.outputs[0],P.inputs['Emission Color'])
    lk(col,P.inputs['Base Color'])
    if bump:b=n.new('ShaderNodeBump');b.inputs['Strength'].default_value=bump;b.inputs['Distance'].default_value=.6/scale;lk(h,b.inputs['Height']);lk(b.outputs[0],P.inputs['Normal'])
    if emit:P.inputs['Emission Color'].default_value=(*c1,1);P.inputs['Emission Strength'].default_value=emit
    fc,D,z0,th=FOG;cd=n.new('ShaderNodeCameraData');sz=n.new('ShaderNodeSeparateXYZ');lk(geo.outputs['Position'],sz.inputs[0])
    def M(op,a,b=None):
        q=n.new('ShaderNodeMath');q.operation=op
        for i,v in enumerate((a,b)):
            if v is None:continue
            if isinstance(v,(int,float)):q.inputs[i].default_value=v
            else:lk(v,q.inputs[i])
        return q.outputs[0]
    hz=M('MINIMUM',M('EXPONENT',M('MULTIPLY',M('SUBTRACT',sz.outputs[2],z0),-1/th)),6);k=M('SUBTRACT',1,M('EXPONENT',M('MULTIPLY',M('MULTIPLY',cd.outputs['View Distance'],-fogk/D),M('ADD',hz,.18))))
    E=n.new('ShaderNodeEmission');E.inputs[0].default_value=(*fc,1);mixs=n.new('ShaderNodeMixShader');lk(k,mixs.inputs[0]);lk(P.outputs[0],mixs.inputs[1]);lk(E.outputs[0],mixs.inputs[2]);o=n.new('ShaderNodeOutputMaterial');lk(mixs.outputs[0],o.inputs[0]);return m
def grid(name,X,Y,Z,m,uv=None,smooth=True):
    a,b=X.shape;v=np.stack((X,Y,Z),-1).reshape(-1,3);i=np.arange(a*b).reshape(a,b);f=np.stack((i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]),-1).reshape(-1,4);me=bpy.data.meshes.new(name);me.vertices.add(len(v));me.vertices.foreach_set('co',v.astype(np.float32).ravel());me.loops.add(f.size);me.loops.foreach_set('vertex_index',f.ravel().astype(np.int32));me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(0,f.size,4,dtype=np.int32));me.update(calc_edges=True)
    if smooth:me.polygons.foreach_set('use_smooth',np.ones(len(f),bool))
    if uv is not None:l=me.uv_layers.new();l.data.foreach_set('uv',np.stack(uv,-1).reshape(-1,2)[f.ravel()].astype(np.float32).ravel())
    me.materials.append(m);return add(name,me)
# ---------- models ----------
class Mesh:
    def __init__(s):s.v=[];s.f=[];s.m=[]
    def box(s,x0,y0,z0,x1,y1,z1,m=0,top=0):
        b=len(s.v);t=top;s.v+=[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0+t,y0+t,z1),(x1-t,y0+t,z1),(x1-t,y1-t,z1),(x0+t,y1-t,z1)];s.f+=[tuple(b+i for i in q) for q in((0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))];s.m+=[m]*6
    def lathe(s,prof,m=0,n=28,fold=0,k=9,c=(0,0),ell=1.,tw=0):
        b=len(s.v)
        for j,(r,z) in enumerate(prof):
            for i in range(n):
                a=2*pi*i/n;q=r*(1+fold*math.cos(k*a+tw*z)*(1-j/len(prof)));s.v.append((c[0]+q*math.cos(a),c[1]+q*ell*math.sin(a),z))
        for j in range(len(prof)-1):
            for i in range(n):s.f.append((b+j*n+i,b+j*n+(i+1)%n,b+(j+1)*n+(i+1)%n,b+(j+1)*n+i));s.m.append(m)
    def tube(s,p,q,r0,r1,m=0,n=10):
        p,q=Vector(p),Vector(q);d=(q-p).normalized();u=d.orthogonal().normalized();w=d.cross(u);b=len(s.v)
        for c,r in((p,r0),(q,r1)):s.v+=[tuple(c+u*r*math.cos(2*pi*i/n)+w*r*math.sin(2*pi*i/n)) for i in range(n)]
        s.f+=[(b+i,b+(i+1)%n,b+n+(i+1)%n,b+n+i) for i in range(n)]+[tuple(range(b+n,b+2*n))];s.m+=[m]*(n+1)
    def done(s,name,mats,smooth=True):
        me=bpy.data.meshes.new(name);me.from_pydata(s.v,[],s.f)
        for x in mats:me.materials.append(x)
        me.polygons.foreach_set('material_index',s.m);me.polygons.foreach_set('use_smooth',[smooth]*len(s.f));me.update();return me
def tower(h,w,seed,M):
    """Yemeni tower house: bands, arched lit windows, white parapet. M: wall, plaster, light, dark."""
    R=random.Random(seed);t=Mesh();t.box(-w/2,-w/2,-30,w/2,w/2,h,0,.12);fl=int(h/3.1)
    for i in range(1,fl+1):
        z=i*3.1
        if z<h-.5:t.box(-w/2-.02,-w/2-.02,z,w/2+.02,w/2+.02,z+.22,1)
    for i in range(fl):
        for sd in range(4):
            for q in((-.28,.28) if w<7 else(-.32,0,.32)):
                a=i*3.1+1.0;x=q*w;ww=.42;hh=1.25;m=2 if R.random()<.55 and i>1 else 3;e=w/2+.03-.1*a/max(h,1)
                for (g,mm,dd) in((.16,1,0),(0,m,.05)):
                    A=(x-ww-g,a-g,x+ww+g,a+hh+g*2.4)
                    if sd==0:t.box(A[0],-e-dd,A[1],A[2],-e+.3,A[3],mm)
                    elif sd==1:t.box(A[0],e-.3,A[1],A[2],e+dd,A[3],mm)
                    elif sd==2:t.box(-e-dd,A[0],A[1],-e+.3,A[2],A[3],mm)
                    else:t.box(e-.3,A[0],A[1],e+dd,A[2],A[3],mm)
    n=5
    for i in range(n):
        u=-w/2+.1+i*(w-.2)/n
        for y in(-w/2+.08,w/2-.4):t.box(u,y,h,u+w/n*.55,y+.32,h+.9,1);t.box(y,u,h,y+.32,u+w/n*.55,h+.9,1)
    return t.done(f'tower{seed}',M,False)
def person(kind,M,seed=0):
    """Robed figure about 1.8 m tall facing -Y. M: cloth, second cloth, skin, gold, metal, dark."""
    R=random.Random(seed);p=Mesh();p.lathe([(.36,0),(.34,.25),(.29,.7),(.24,1.05),(.25,1.25),(.24,1.42),(.10,1.52),(.07,1.56)],0,36,.13,9,ell=.8,tw=.8);p.lathe([(.262,1.0),(.268,1.04),(.262,1.09)],3 if kind=='king' else 5,28,ell=.82)
    p.lathe([(.001,1.5),(.075,1.53),(.105,1.62),(.11,1.70),(.09,1.79),(.04,1.835),(.001,1.84)],2,20,ell=1.08)
    swing=R.uniform(-.1,.1)
    if kind=='soldier':
        p.lathe([(.135,1.68),(.13,1.76),(.09,1.87),(.03,1.96),(.001,2.02)],4,20);p.tube((.27,-.02,1.38),(.34,-.28,1.12),.07,.05,0);p.tube((.34,-.28,1.12),(.34,-.30,1.14),.055,.05,2);p.tube((.35,-.30,0),(.35,-.30,2.65),.018,.018,5);p.tube((.35,-.30,2.65),(.35,-.30,2.95),.05,.002,4)
        p.tube((-.27,0,1.38),(-.33,-.24,1.1),.07,.055,0);b=len(p.v);p.lathe([(.30,0),(.27,.05),(.06,.09),(.05,.13),(.001,.14)],4,22)
        for i in range(b,len(p.v)):x,y,z=p.v[i];p.v[i]=(-.34+x,-.30-z,1.05+y)
    else:
        for i,(r,z) in enumerate(((.135,1.72),(.15,1.765),(.14,1.81))):p.lathe([(r*.8,z-.045),(r,z-.02),(r,z+.02),(r*.75,z+.05)],1,20,.05,6,tw=20)
        for sx in(-1,1):p.tube((sx*.25,0,1.38),(sx*.32,-.06+swing*sx,1.0),.075,.07,0);p.tube((sx*.32,-.06+swing*sx,1.0),(sx*.31,-.14+swing*sx,.82),.045,.035,2)
    if kind=='king':
        p.lathe([(.14,1.70),(.145,1.80),(.16,1.86)],3,24)
        for i in range(8):a=2*pi*i/8;p.tube((.15*math.cos(a),.15*math.sin(a),1.85),(.17*math.cos(a),.17*math.sin(a),1.98),.03,.004,3,6)
    if kind in('king','chief'):   # long cape behind
        b=len(p.v);n,mm=26,12
        for j in range(mm):
            q=j/(mm-1);z=1.46-1.42*q
            for i in range(n):u=i/(n-1)*2-1;a=u*(1.25+.35*q);r=.27+.30*q+.035*math.sin(i*1.5+q*2)*(.3+q);p.v.append((r*math.sin(a),r*math.cos(a)*(.9+.5*q),z))
        for j in range(mm-1):
            for i in range(n-1):p.f.append((b+j*n+i,b+j*n+i+1,b+(j+1)*n+i+1,b+(j+1)*n+i));p.m.append(3 if j==mm-2 else 1)
    return p.done(kind+str(seed),M)
def banner(M,seed=0):
    t=Mesh();t.tube((0,0,0),(0,0,5.4),.035,.03,5);n=16;b=len(t.v)
    for i in range(n):
        u=i/(n-1)
        for v in(0,1):t.v.append((u*2.0,.22*math.sin(u*7+seed)*u,5.2-v*1.25-.12*u*math.sin(u*5+seed)))
    for i in range(n-1):t.f.append((b+2*i,b+2*i+2,b+2*i+3,b+2*i+1));t.m.append(1)
    return t.done('banner'+str(seed),M)
def cloths(c,g=(.75,.48,.12)):
    """Material set for people: main cloth, second cloth."""
    return [mat('c',c[0],tuple(x*.8 for x in c[0]),7,.18),mat('c2',c[1],tuple(x*.8 for x in c[1]),7,.18),mat('skin',(.32,.16,.09),(.24,.11,.06),20,0,.6),mat('gold',g,g,20,.1,.28,1),mat('steel',(.45,.42,.38),(.25,.22,.2),20,.2,.35,1),mat('dark',(.06,.035,.025),(.03,.02,.015),20,.2)]
def tent(M):
    t=Mesh();t.lathe([(3.2,0),(2.9,.9),(1.5,2.3),(.12,3.4),(.02,3.7)],0,24,.05,8);t.box(-.55,-3.25,0,.55,-2.6,1.5,2,.12);return t.done('tent',M)
# ---------- places ----------
DUSK=[(0,(.16,.05,.05)),(.17,(.75,.24,.08)),(.26,(.42,.13,.14)),(.45,(.09,.05,.16)),(1,(.012,.014,.06))]
DAWN=[(0,(.35,.18,.16)),(.17,(1.0,.52,.24)),(.28,(.62,.30,.27)),(.5,(.16,.16,.34)),(1,(.03,.05,.17))]
NIGHT=[(0,(.02,.02,.05)),(.17,(.045,.05,.13)),(.35,(.018,.024,.075)),(1,(.004,.006,.026))]
HERE=os.path.dirname(os.path.abspath(__file__))
def cliff(img,glow=0,cut=(.05,.02,.015),kk=.92,cx=0,cz=10.5,w=17,h=8.2,near=False):
    global DET
    if near:DET=9
    """Sandstone wall with ledges; the inscription sits on a smoothed panel."""
    x,z=np.meshgrid(np.linspace(-70,70,620),np.linspace(-2,52,330),indexing='ij');led=fbm(x*.02,z*.42,4,5)*2.6+fbm(x*.07,z*.05,6,9,True)*-7+fbm(x*.35,z*.5,4,3)*.9;m=np.clip(1.35-np.maximum(np.abs(x-cx)/(w*.5+1.5),np.abs(z-cz)/(h*.5+1.2)),0,.3)/.3;m=m*m*(3-2*m);flatv=-2.6+fbm(x*.8,z*.8,3,2)*.10;y=led*(1-m)+flatv*m+(z/52)**2*6;y+=np.clip(np.abs(x)-38,0,99)*.35
    top=34+fbm(x[:,:1]*.045,x[:,:1]*0+3,5,8)*12;zz=np.minimum(z,top);y=y+np.maximum(z-top,0)*3
    grid('cliff',x,y,zz,mat('rock',(.52,.23,.105),(.30,.12,.062) if near else (.27,.105,.055),1.7 if near else .5,1.0 if near else .55,strata=.42 if near else 1.5,image=(img,cut,kk,glow)),uv=((x-cx)/w+.5,(z-cz)/h+.5))
def sand(z=0,amp=.8,c1=(.55,.29,.13),c2=(.40,.19,.085),size=260,y0=-200,y1=60,f=.02,n=420,seed=4):
    x,y=np.meshgrid(np.linspace(-size,size,n),np.linspace(y0,y1,n),indexing='ij');q=fbm(x*f,y*f,5,seed)*amp+np.sin((x*.35+y*1.0)*2.4+fbm(x*.1,y*.1,3,1)*6)*.028;grid('sand',x,y,z+q,mat('sand',c1,c2,.35,.25))
def ridge(y,h,seed,c1,c2,w=900,d=260,f=.006,z=-10,n=360,cx=0):
    x,yy=np.meshgrid(np.linspace(cx-w,cx+w,n),np.linspace(y,y+d,n//2),indexing='ij');e=np.sin(np.clip((yy-y)/d,0,1)*pi)**.7;q=fbm(x*f,yy*f*1.6,7,seed,True)*h*e;grid('ridge',x,yy,z+q,mat('ridge'+str(seed),c1,c2,.12,.6,strata=.12))
def masal(t,sec,o):
    if o is None:
        reset(DUSK,(-2.1,.36,(1,.50,.22),3.4,.4),((.34,.13,.11),330,0,6),.35);cliff(HERE+'/build/inscription_part.png',cut=(.10,.035,.02),kk=.7,near=True);globals().update(DET=4);sand();A=cloths(((.10,.07,.12),(.35,.04,.04)));B=cloths(((.42,.03,.035),(.40,.02,.03)));C=cloths(((.45,.36,.26),(.5,.12,.06)));R=random.Random(3);so=person('soldier',A);ki=person('king',B);ro=person('robe',C);bn=[banner(B,i) for i in range(3)];o={'b':[]}
        add('king',ki,(0,-15.5,.1),(0,0,pi+.12),1.12)
        for i,(x,y) in enumerate(((-2.4,-14.6),(2.5,-14.4),(4.1,-15.2))):add('r',ro,(x,y,.05),(0,0,pi+R.uniform(-.3,.3)))
        for i in range(46):
            sd=-1 if i%2 else 1;x=sd*(6.5+(i//2%8)*1.35)+R.uniform(-.15,.15);y=-16.5-(i//16)*1.7+R.uniform(-.2,.2);add('s',so,(x,y,.05),(0,0,pi+R.uniform(-.12,.12)),R.uniform(.96,1.05))
        for i,x in enumerate((-15,-10.5,-6,6,10.5,15)):o['b'].append(add('b',bn[i%3],(x,-15.2,0),(0,0,0),1.25))
        for x in(-12,-7.3,7.3,12):fire((x,-5.2,2.6),650,.25);add('f',fl_mesh(),(x,-5.2,2.35))
        W=mat('wood',(.16,.08,.04),(.09,.045,.02),8,.4);sc=Mesh()
        for x in(-6.5,-2.2,2.2,6.5):sc.tube((x,-4.3,-.5),(x,-4.0,11.5),.12,.10)
        for z in(4.0,7.6,11.0):sc.tube((-7,-4.1,z),(7,-4.1,z),.09,.09);sc.box(-6.9,-4.3,z,6.9,-3.1,z+.10)
        add('sc',sc.done('scaf',[W]));add('carver',person('robe',C,2),(1.6,-3.6,7.7),(0,0,pi));fire((2.6,-4.2,9.2),260,.15);return o
    e=t*t*(3-2*t);cam((-7+7*e,-52+13*e,2.2+5.5*e),(0,-4,8.6+1.4*e),47-3*e)
    for i,b in enumerate(o['b']):b.rotation_euler=(0,0,.14*math.sin(sec*2.1+i))
def fl_mesh():
    t=Mesh();t.lathe([(.05,0),(.22,.18),(.20,.4),(.08,.75),(.005,1.05)],0,12);t.tube((0,0,-2.3),(0,0,.05),.05,.07,1);return t.done('flame',[mat('flame',(1,.38,.07),emit=14),mat('pole',(.1,.05,.03))])
def zafar(t,sec,o):
    if o is None:
        reset(DAWN,(-1.95,.24,(1,.62,.32),5.2,.5),((.80,.46,.34),1500,-40,13),.15);R=random.Random(11);n=460
        x,y=np.meshgrid(np.linspace(-230,230,n),np.linspace(-230,230,n),indexing='ij');r=np.hypot(x*.85,y);h=64*np.exp(-(r/70)**2.6)-52+fbm(x*.014,y*.014,7,21,True)*46*np.clip(r/85,0.0,1)+fbm(x*.05,y*.05,5,4)*5*np.clip(r/40,.12,1);ter=np.floor(h/3.2)*3.2;h=np.where((r>38)&(r<110),h*.35+(ter+np.clip((h-ter)/3.2*5,0,1)*3.2)*.65,h);grid('peak',x,y,h,mat('peak',(.42,.25,.13),(.13,.15,.05),.25,.6,strata=.5))
        H=lambda a,b:h[min(n-1,max(0,int((a+230)/460*(n-1)))),min(n-1,max(0,int((b+230)/460*(n-1))))]
        M=[mat('wall',(.44,.25,.14),(.30,.155,.085),.8,.3),mat('plaster',(.80,.70,.55),(.66,.55,.42),2,.1),mat('light',(1,.52,.16),emit=5),mat('hole',(.05,.03,.03))];T=[tower(a,b,i,M) for i,(a,b) in enumerate(((13,6),(17,6.5),(21,7),(25,7.6),(15,8),(29,8)))]
        P=[]
        for _ in range(4000):
            a=R.uniform(0,2*pi);q=50*R.random()**.6;x0,y0=q*math.cos(a)*1.1,q*math.sin(a)
            if q<13 or any((x0-u)**2+(y0-w)**2<72 for u,w in P):continue
            P.append((x0,y0));k=T[R.choice((0,1,2,4) if q>30 else(1,2,3,5))];add('t',k,(x0,y0,H(x0,y0)-.5),(0,0,R.choice((0,.2,-.15,.4))),R.uniform(.85,1.05))
            if len(P)>105:break
        pal=Mesh();z0=H(0,0);pal.box(-11,-9,-20,11,9,20,0,.6);pal.box(-7,-6,20,7,6,34,0,.4);pal.box(-3.6,-3.2,34,3.6,3.2,45,0,.3)
        for a in(-11,8):
            for b in(-9,6):pal.box(a,b,-20,a+3.4,b+3.4,28,0,.25);pal.box(a-.15,b-.15,27.4,a+3.55,b+3.55,28.6,1)
        for (w,d,z,k) in((11,9,5,7),(11,9,11,7),(11,9,16,7),(7,6,24,4),(7,6,30,4),(3.6,3.2,39,2)):
            pal.box(-w-.05,-d-.05,z-1.8,w+.05,d+.05,z-1.45,1)
            for i in range(k):
                u=-w+1.4+i*(2*w-2.8)/max(1,k-1)
                for s in(-1,1):e=d-.3;pal.box(u-.75,s*e-.35,z-.2,u+.75,s*e+.35,z+2.6,1);pal.box(u-.5,s*e-.42,z,u+.5,s*e+.42,z+2.2,2)
        for (w,d,z) in((11,9,20),(7,6,34),(3.6,3.2,45)):
            for i in range(int(w)):
                u=-w+.6+i*2
                for s in(-1,1):pal.box(u,s*(d-.5)-.3,z,u+1,s*(d-.5)+.3,z+1.3,1)
        add('palace',pal.done('palace',M,False),(0,0,z0));fire((0,-14,z0+4),9000,2);
        for i,(yy,hh) in enumerate(((260,95),(480,170),(820,280))):ridge(yy,hh,31+i,(.20,.12,.12),(.13,.08,.10),1100,320,.004,-62)
        return {}
    e=t*t*(3-2*t);a=-.62+.62*e;r=172-40*e;cam((math.sin(a)*r,-math.cos(a)*r,34+26*e),(0,0,14+6*e),42)
def army(t,sec,o):
    if o is None:
        reset(DUSK[:1]+[(.17,(1.0,.42,.12)),(.27,(.70,.24,.13)),(.5,(.22,.10,.20)),(1,(.03,.03,.10))],(.04,.085,(1,.55,.24),6.5,.75),((.80,.33,.13),190,0,5),.1);sand(0,3.0,size=240,y0=-60,y1=300,f=.012);R=random.Random(5);A=[cloths(c) for c in(((.12,.06,.07),(.4,.04,.03)),((.30,.05,.04),(.4,.04,.03)),((.10,.10,.17),(.4,.04,.03)))];so=[person('soldier',a) for a in A];B=cloths(((.42,.03,.035),(.45,.02,.03)));bn=[banner(B,i) for i in range(4)];o={'s':[],'b':[]}
        for c in range(-9,10):
            if c==0:continue
            for q in range(46):
                x=c*1.55+(1.6 if c>0 else -1.6)+R.uniform(-.18,.18);y=-2+q*2.0+R.uniform(-.25,.25);o['s'].append((add('s',R.choice(so),(x,y,0),(0,0,R.uniform(-.06,.06)),R.uniform(.95,1.06)),x,y,R.uniform(0,6.28)))
                if c in(-6,-2,3,7) and q%7==2:o['b'].append((add('b',R.choice(bn),(x+.6,y+.8,0),(0,0,0),1.15),x+.6,y+.8,R.uniform(0,6)))
        o['k']=[add('k',person('king',B),(0,-5,0),(0,0,0),1.18)]+[add('c',person('chief',A[2],i),(x,-3.2,0),(0,0,0),1.05) for i,x in enumerate((-1.3,1.3))]
        for i,(yy,hh) in enumerate(((150,40),(230,85))):ridge(yy,hh,51+i,(.24,.10,.07),(.15,.07,.06),420,160,.010,-6)
        return o
    v=1.15*sec
    G=lambda x,y:3.0*fbm(np.array([x*.012]),np.array([y*.012]),5,4)[0]
    for ob,x,y,p in o['s']:q=sec*6+p;ob.location=(x,y-v,G(x,y-v)+.05*abs(math.sin(q)));ob.rotation_euler=(.03*math.sin(q*2),.045*math.sin(q),0)
    for ob,x,y,p in o['b']:ob.location=(x,y-v,G(x,y-v));ob.rotation_euler=(0,.03*math.sin(sec*3+p),.25*math.sin(sec*1.7+p))
    for i,ob in enumerate(o['k']):x,y=((0,-5),(-1.3,-3.2),(1.3,-3.2))[i];q=sec*5.4+i;ob.location=(x,y-v,G(x,y-v)+.04*abs(math.sin(q)));ob.rotation_euler=(0,.03*math.sin(q),0)
    e=t*t*(3-2*t);cam((2.6-2.6*e,-17.5-v*.55,1.3+9.5*e),(0,4-v*.4,2.2+.2*e),44)
def valley(night=True,dawn=False,moon=-.75):
    if dawn:reset(DAWN,(-2.35,.62,(1,.70,.44),4.4,.35),((.72,.40,.30),300,0,9),.2)
    else:reset(NIGHT,(moon,.62,(.52,.64,1.0),1.9,.10),((.055,.065,.15),210,0,9),.95)
    x,y=np.meshgrid(np.linspace(-190,190,430),np.linspace(-130,250,430),indexing='ij');r=np.hypot(x*.95,(y-10)*.62);h=np.clip((r-30)/80,0,1)**1.25*(26+42*fbm(x*.016,y*.016,7,14,True))+fbm(x*.06,y*.06,5,3)*.7*np.clip((r-10)/14,0,1);grid('valley',x,y,h,mat('valley',(.36,.22,.14),(.20,.115,.08),.3,.5));return x,y,h
def kaaba(roof=True):
    """The House as a plain stone cube, as the old sources describe it before the later rebuildings."""
    t=Mesh();R=random.Random(2);w,d,h=5.2,4.6,8.2;t.box(-w,-d,-.5,w,d,h,0);rows=14
    for j in range(rows):
        z=j*h/rows
        for sd,(W0) in(('x',w),('y',d)):
            u=-W0
            while u<W0-.05:
                L=min(R.uniform(.9,1.9),W0-u);e=R.uniform(.02,.12);g=.035
                for s in(-1,1):
                    if sd=='x':t.box(u+g,min(s*d,s*(d+e)),z+g,u+L-g,max(s*d,s*(d+e)),z+h/rows-g,R.choice((0,0,1)))
                    else:t.box(min(s*w,s*(w+e)),u+g,z+g,max(s*w,s*(w+e)),u+L-g,z+h/rows-g,R.choice((0,0,1)))
                u+=L
    t.box(1.6,-d-.16,0,3.4,-d+.2,3.0,2);return add('house',t.done('house',[mat('st',(.30,.235,.18),(.20,.15,.115),1.5,.4),mat('st2',(.37,.29,.22),(.26,.20,.15),1.5,.4),mat('door',(.09,.045,.025),(.05,.025,.015),4,.4)],False))
def camp(H,R,n,rad,C,c=(0,10),lights=9):
    T=[tent([mat('tn'+str(i),a,tuple(q*.7 for q in a),3,.2),mat('x',(.2,.1,.05)),mat('glow',(1,.45,.12),emit=2.2)]) for i,a in enumerate(((.42,.31,.21),(.30,.09,.07),(.22,.17,.15)))]
    for i in range(n):
        a=R.uniform(0,2*pi);q=R.uniform(*rad);x,y=c[0]+q*math.cos(a),c[1]+q*math.sin(a)*1.4;add('tent',R.choice(T),(x,y,H(x,y)-.1),(0,0,R.uniform(0,6)),R.uniform(.7,1.05))
        if i<lights:fire((x+2.6,y-3,H(x+2.6,y-3)+.9),420,.3);add('f',fl_mesh(),(x+2.6,y-3,H(x+2.6,y-3)+.1),(0,0,0),.8)
def hh(x,y,h):
    def f(a,b):i=int(np.clip((a-x[0,0])/(x[-1,0]-x[0,0])*(x.shape[0]-1),0,x.shape[0]-1));j=int(np.clip((b-y[0,0])/(y[0,-1]-y[0,0])*(x.shape[1]-1),0,x.shape[1]-1));return float(h[i,j])
    return f
def makkah(t,sec,o):
    if o is None:
        x,y,h=valley();H=hh(x,y,h);R=random.Random(8);kaaba();C=cloths(((.45,.38,.30),(.4,.33,.26)));A=cloths(((.10,.07,.12),(.35,.04,.04)));B=cloths(((.42,.03,.035),(.45,.02,.03)));camp(H,R,16,(24,40),C,(0,14),7)
        for p in((-7.5,-7,0),(7.5,-7,0)):fire((p[0],p[1],1.6),900,.3);add('f',fl_mesh(),(p[0],p[1],1.4))
        z=H(0,-74);o={'z':z};add('k',person('king',B),(-1.1,-70,H(-1.1,-70)-.03),(0,0,pi-.1),1.15);so=person('soldier',A)
        for i in range(16):a=(-1 if i%2 else 1)*(2.2+i//2*1.05)-1.1;yy=-70.3-R.uniform(0,.8);add('s',so,(a,yy,H(a,yy)-.03),(0,0,pi+R.uniform(-.2,.2)))
        return o
    e=t*t*(3-2*t);z=o['z'];cam((-3.2+2.6*e,-83+3.0*e,z+4.0+2.6*e),(0,-18+8*e,z*.55+1.0-6*e),38)
def tawaf(t,sec,o):
    if o is None:
        x,y,h=valley(moon=-2.5);H=hh(x,y,h);R=random.Random(8);kaaba();camp(H,R,16,(26,42),None,(0,14),7);cs=[cloths(c) for c in(((.45,.38,.30),(.4,.33,.26)),((.24,.17,.13),(.42,.34,.25)),((.32,.24,.16),(.2,.09,.06)))];pp=[person('robe',c,i) for i,c in enumerate(cs*2)];wh=person('robe',cloths(((.86,.80,.70),(.82,.76,.66))),9);o={'p':[],'k':add('k',wh,s=1.06)}
        for i in range(84):q=R.uniform(10.4,17.5);o['p'].append((add('p',R.choice(pp),s=R.uniform(.92,1.04)),q,R.uniform(0,2*pi),R.uniform(.9,1.1)*1.25/q,R.uniform(0,6)))
        for a in range(4):p=(8.6*math.cos(a*pi/2+.72),7.6*math.sin(a*pi/2+.72));fire((p[0],p[1],2),800,.35);add('f',fl_mesh(),(p[0],p[1],1.6),(0,0,0),1.2)
        return o
    def put(ob,q,a,p):ob.location=(q*math.cos(a),q*math.sin(a),.04*abs(math.sin(sec*5+p)));ob.rotation_euler=(0,.03*math.sin(sec*5+p),a+pi)   # counter-clockwise, the House on the left
    for ob,q,a,w,p in o['p']:put(ob,q,a+w*sec,p)
    put(o['k'],9.6,-1.9+.16*sec,0);e=t*t*(3-2*t);an=-1.75+.30*e;r=43-10*e;cam((r*math.cos(an),r*math.sin(an),24-12*e),(0,-1.5*e,1.6+.8*e),44)
def drape(p,sec,amp=1.):
    """Unrolls the striped Yemeni cloth down the four walls; p: 0 rolled at the roof, 1 fully down."""
    w,d,h=5.42,4.82,8.35;n,m=240,46;per=[];
    for i in range(n+1):
        u=i/n*2*(2*w+2*d)
        if u<=2*w:per.append((-w+u,-d,0,-1))
        elif u<=2*w+2*d:per.append((w,-d+u-2*w,1,0))
        elif u<=4*w+2*d:per.append((w-(u-2*w-2*d),d,0,1))
        else:per.append((-w,d-(u-4*w-2*d),-1,0))
    q=np.array(per);U=np.repeat(np.linspace(0,1,n+1)[:,None],m,1);V=np.repeat(np.linspace(0,1,m)[None],n+1,0);L=.25+(h-.35)*p*(1+.05*np.sin(U*31+1)*(1-p)*4*p);z=h-V*L;f=(.05+.17*V**1.4*amp)*(.6+np.sin(U*2*pi*34+np.sin(V*3+U*9)*.9+sec*.9)*.95+np.sin(U*2*pi*13+sec*1.7+V*4)*.35*amp);roll=.34*(1-p)*np.exp(-((1-V)/.07)**2)+.55*amp*np.sin(sec*2.3+U*18)*V**3*(.25+.5*(1-p));f=np.maximum(f+roll,.03)
    return q[:,0:1]+q[:,2:3]*f,q[:,1:2]+q[:,3:4]*f,z,(U,1-V*p)
CL=(8*2.0,[(0,(.20,.012,.018)),(.40,(.80,.48,.13)),(.46,(.06,.02,.03)),(.54,(.80,.48,.13)),(.60,(.20,.012,.018)),(.80,(.62,.50,.34)),(.84,(.20,.012,.018))])
def cloth_mat():return mat('kiswa',(1,1,1),(.72,.72,.72),6,.12,.72,stripes=CL)
def setcloth(o,p,sec,amp=1.):
    X,Y,Z,uv=drape(p,sec,amp)
    if 'cl' not in o:
        o['cl']=grid('kiswa',X,Y,Z,cloth_mat(),uv);t=Mesh();t.box(-5.5,-4.9,8.22,5.5,4.9,8.44,0);add('top',t.done('top',[mat('topc',(.20,.012,.018),(.12,.008,.012),6,.2)],False))
    me=o['cl'].data;me.vertices.foreach_set('co',np.stack((X,Y,Z),-1).astype(np.float32).ravel());me.update()
def kiswa(t,sec,o):
    if o is None:
        x,y,h=valley(dawn=True);kaaba();R=random.Random(4);cs=[cloths(c) for c in(((.45,.38,.30),(.4,.33,.26)),((.24,.17,.13),(.42,.34,.25)))];pp=[person('robe',c,i) for i,c in enumerate(cs*2)];o={}
        add('k',person('robe',cloths(((.86,.80,.70),(.82,.76,.66))),9),(-2.2,-11.6,0),(0,0,pi-.12),1.08)
        for i in range(34):
            a=-pi/2+R.uniform(-1.25,1.25);q=R.uniform(11.5,17)
            if abs(a+pi/2)<.32:continue
            add('p',R.choice(pp),(q*math.cos(a),q*math.sin(a),0),(0,0,a-pi/2+pi+pi),R.uniform(.92,1.04))
        setcloth(o,0,0);return o
    p=min(1,max(0,(sec-.7)/3.0));p=p*p*(3-2*p);setcloth(o,p,sec);e=t*t*(3-2*t);cam((-7.5+3*e,-21.5-1.5*e,1.5+.7*e),(0,0,4.6-.5*e),50)
def kiswa2(t,sec,o):
    if o is None:
        x,y,h=valley(dawn=True);H=hh(x,y,h);kaaba();R=random.Random(4);cs=[cloths(c) for c in(((.45,.38,.30),(.4,.33,.26)),((.24,.17,.13),(.42,.34,.25)),((.86,.80,.70),(.8,.74,.64)))];pp=[person('robe',c,i) for i,c in enumerate(cs*2)];o={'p':[]};camp(H,R,18,(30,46),None,(0,14),0)
        for i in range(90):q=R.uniform(9.5,20);o['p'].append((add('p',R.choice(pp),s=R.uniform(.92,1.04)),q,R.uniform(0,2*pi),R.uniform(.9,1.1)*1.25/q,R.uniform(0,6)))
        setcloth(o,1,0,.6);return o
    for ob,q,a,w,p in o['p']:ob.location=(q*math.cos(a+w*sec),q*math.sin(a+w*sec),.04*abs(math.sin(sec*5+p)));ob.rotation_euler=(0,.03*math.sin(sec*5+p),a+w*sec+pi)
    setcloth(o,1,sec,.6);e=t*t*(3-2*t);an=-1.95+.35*e;r=23+24*e;cam((r*math.cos(an),r*math.sin(an),4+13*e),(0,0,3.6+1*e),44)
# still backgrounds for the dialogue shots
def st_carve(t,sec,o):
    if o is None:reset(DUSK,(-2.1,.36,(1,.50,.22),2.3,.3),((.30,.12,.10),260,0,7),.2);cliff(HERE+'/build/inscription_part.png',cut=(.10,.035,.02),kk=.7,near=True);sand();fire((-6.5,-6.2,8.4),1500,.3);fire((7.5,-6.6,6.2),900,.3);return {}
    cam((-1.6,-17,8.2),(.4,-2,10.2),46)
def st_camp(t,sec,o):
    if o is None:x,y,h=valley();H=hh(x,y,h);R=random.Random(21);camp(H,R,60,(14,60),None,(0,34),26);return {}
    cam((0,-46,17),(0,30,8.5),42)
def st_sage(t,sec,o):
    if o is None:x,y,h=valley();H=hh(x,y,h);R=random.Random(8);kaaba();camp(H,R,14,(26,42),None,(0,14),6);fire((-8,-8,1.8),1500,.3);fire((8,-8,1.8),1500,.3);return {}
    cam((-4,-27,2.6),(2.5,0,5.2),42)
def st_today(t,sec,o):
    if o is None:reset(DAWN,(-2.15,.40,(1,.68,.40),4.0,.4),((.62,.36,.28),420,0,6),.3);cliff(HERE+'/build/inscription.png',cut=(.09,.035,.02),kk=.8,near=True);sand();return {}
    cam((-3.4,-34,2.8),(1.5,-2,9.6),44)
def st_line(t,sec,o):
    if o is None:reset(DAWN,(-2.05,.42,(1,.66,.38),4.2,.4),((.62,.36,.28),900,0,5),.35);cliff(HERE+'/build/inscription.png',cut=(.06,.022,.014),kk=.9,near=True);return {}
    cam((2.6,-16.2,11.4),(4.9,-2.6,12.5),44)
SH=dict(masal=masal,zafar=zafar,army=army,makkah=makkah,tawaf=tawaf,kiswa=kiswa,kiswa2=kiswa2,st_carve=st_carve,st_camp=st_camp,st_sage=st_sage,st_today=st_today,st_line=st_line)
if __name__=='__main__':
    out,name=sys.argv[1:3];F=SH[name];o=F(0,0,None);r=S.render;os.makedirs(out,exist_ok=True)
    if sys.argv[3]=='--test':
        t=float(sys.argv[4]) if len(sys.argv)>4 else .6;F(t,t*7,o);r.resolution_x,r.resolution_y=540,960;S.cycles.samples=20;r.filepath=f'{out}/{name}_{t}.jpg';bpy.ops.render.render(write_still=True);sys.exit()
    sec,fps,w,h,sp=float(sys.argv[3]),int(sys.argv[4]),*map(int,sys.argv[5:8]);n=max(1,round(sec*fps));a,b,st=map(int,sys.argv[8:11]) if len(sys.argv)>8 else(0,n,1);r.resolution_x,r.resolution_y=w,h;S.cycles.samples=sp;os.makedirs(f'{out}/{name}',exist_ok=True)
    for i in range(a,min(b,n),st):
        p=f'{out}/{name}/{i:04d}.jpg'
        if os.path.exists(p):continue
        F(i/max(1,n-1),i/fps,o);r.filepath=p;bpy.ops.render.render(write_still=True)
