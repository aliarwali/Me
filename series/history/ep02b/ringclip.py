"""The counted ring: forty skulls (39 around, one in the centre) set one by one into the painted mud, then buried again.
Usage: ringclip.py MUD.png SKULL.png OUTDIR ring|bury|still SECONDS   (SKULL on plain blue)"""
import sys,os,cv2
import numpy as np
from clips import ORDER_T
mud,sk,out,mode,sec=sys.argv[1:6];sec=float(sec);W,H=1080,1920;R=np.random.default_rng(4)
bg=cv2.imread(mud);r=max(W/bg.shape[1],H/bg.shape[0]);bg=cv2.resize(bg,None,fx=r,fy=r,interpolation=cv2.INTER_LANCZOS4);a=(bg.shape[1]-W)//2;b=(bg.shape[0]-H)//2;bg=bg[b:b+H,a:a+W].astype(np.float32)
s=cv2.imread(sk).astype(np.float32)
# key: blue far above the other channels
k=s[...,0]-np.maximum(s[...,1]*.55+s[...,2]*.45,s[...,2]);k0=np.percentile(k[:40],50);al=np.clip(1-(k/k0-.18)/.45,0,1);al=cv2.GaussianBlur(al,(0,0),.8)
s[...,0]=np.minimum(s[...,0],np.maximum(s[...,1],s[...,2])*.98)      # remove blue spill
n,lab,st,_=cv2.connectedComponentsWithStats((al>.5).astype(np.uint8));j=1+np.argmax(st[1:,4]);al=al*cv2.dilate((lab==j).astype(np.uint8),np.ones((5,5)))
y0,y1=np.where(al.max(1)>.4)[0][[0,-1]];x0,x1=np.where(al.max(0)>.4)[0][[0,-1]];s=s[y0:y1+1,x0:x1+1];al=al[y0:y1+1,x0:x1+1];h0,w0=al.shape
CX,CY,RX,RY=[float(v) for v in os.environ.get('RING','545,1120,350,185').split(',')];SC=float(os.environ.get('SKSC','.262'))
P=[(CX,CY-10,1.38,0,1.0)]+[None]*39
for i in range(39):
    t=np.pi/2+(2*np.pi*i/39)+R.normal(0,.02);rr=1+R.normal(0,.025);x=CX+RX*rr*np.cos(t);y=CY+RY*rr*np.sin(t);d=.70+.42*(y-(CY-RY))/(2*RY);P[i+1]=(x,y,d*R.uniform(.92,1.06),-np.cos(t)*13+R.normal(0,4),R.uniform(.72,1.06))
def put(im,p,drop,bury,alpha=1):
    """Skull with its nose in the mud: rotate, scale, squash toward the ground, hide the part below the mud line."""
    x,y,sc,rot,li=p;hh=SC*W/w0*sc*.62;M=cv2.getRotationMatrix2D((w0/2,h0*.80),rot,hh)
    w=int(w0*hh*1.5)+8;h=int(h0*hh*1.5)+8;M[0,2]+=w/2-w0/2;M[1,2]+=h*.78-h0*.80
    c=cv2.warpAffine(s,M,(w,h),flags=cv2.INTER_AREA);m=cv2.warpAffine(al.astype(np.float32),M,(w,h),flags=cv2.INTER_AREA)
    line=h*.78-bury*h*.75;yy=np.arange(h)[:,None]+2.5*np.sin(np.arange(w)*.11+x)[None]+1.2*np.sin(np.arange(w)*.27+y)[None];m=m*np.clip((line+drop*0-yy)/3+.5,0,1) if drop<=0 else m*np.clip((line+drop-yy)/3+.5,0,1)
    g=.30+.70*np.clip((line-np.arange(h))/(h*.42),0,1)**.8;c=c*(li*g)[:,None,None]*np.array([.80,.93,1.03])
    X=int(round(x-w/2));Y=int(round(y-h*.78-drop));sx=max(0,-X);sy=max(0,-Y);ex=min(w,W-X);ey=min(h,H-Y)
    if ex<=sx or ey<=sy:return
    sh=np.roll(cv2.GaussianBlur(m,(0,0),max(2,w*.028)),(int(w*.015),int(w*.02)),(0,1))*alpha*.8   # contact shade on what stands behind
    m=(m*alpha)[sy:ey,sx:ex,None];q=im[Y+sy:Y+ey,X+sx:X+ex];q[:]=q*(1-sh[sy:ey,sx:ex,None]);q[:]=q*(1-m)+c[sy:ey,sx:ex]*m
def shadow(im,p,o):
    x,y,sc,_,_=p;e=np.zeros((H//4,W//4),np.float32);w=SC*W*sc*.62;cv2.ellipse(e,(int(x/4+w*.05),int((y+4)/4)),(max(2,int(w*.26/4)),max(2,int(w*.09/4))),0,0,360,1,-1);e=cv2.resize(cv2.GaussianBlur(e,(0,0),2.2),(W,H));im*=(1-.62*o*e)[...,None]
O=sorted(range(40),key=lambda i:P[i][1])
E=lambda u:np.clip(u,0,1)
def frame(t):
    im=bg.copy()
    for i in range(40):
        u=E((t-ORDER_T[i])/.32)
        if u>0:shadow(im,P[i],u)
    for i in O:
        u=E((t-ORDER_T[i])/.32)
        if u<=0:continue
        put(im,P[i],(1-u**2)*150*P[i][2],0,E(u*3))
        v=(t-ORDER_T[i]-.30)/.4      # mud splash
        if 0<v<1:
            for q in range(9):
                an=np.pi*(q+.5)/9;x=P[i][0]+np.cos(an)*70*v**.6;y=P[i][1]-np.sin(an)*60*v*(1-v)*2.2+14*v;cv2.circle(im,(int(x),int(y)),max(1,int(6*(1-v))),(38,52,74),-1,cv2.LINE_AA)
    return im
os.makedirs(out,exist_ok=True)
def cam(im,z,cx,cy):
    M=np.float32([[z,0,W/2-z*cx],[0,z,H/2-z*cy]]);M[0,2]=min(0,max(W-z*W,M[0,2]));M[1,2]=min(0,max(H-z*H,M[1,2]));return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
def save(im,i,ext='png'):cv2.imwrite(f'{out}/{i:04d}.{ext}',np.clip(im,0,255).astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,1])
if mode=='still':save(frame(99),1);sys.exit()
N=round(sec*24)
if mode=='ring':
    for i in range(N):u=i/(N-1);z=1.42-.40*(u*u*(3-2*u));save(cam(frame(i/24),z,CX,CY-60),i+1)
if mode=='bury':
    # the ground rises over the finished ring while the green valley dries out
    hv=cv2.cvtColor(np.clip(bg,0,255).astype(np.uint8),cv2.COLOR_BGR2HSV).astype(np.float32);g=cv2.GaussianBlur(np.clip((hv[...,0]-23)/6,0,1)*np.clip((95-hv[...,0])/8,0,1)*np.clip((hv[...,1]-60)/50,0,1),(0,0),1.5)
    hv[...,0]=hv[...,0]*(1-g)+19*g;hv[...,1]*=1-.42*g;hv[...,2]=np.minimum(245,hv[...,2]*(1+.55*g)+10*g);dry=cv2.cvtColor(np.clip(hv,0,255).astype(np.uint8),cv2.COLOR_HSV2BGR).astype(np.float32)
    el=np.hypot((np.arange(W)[None]-CX)/(RX*1.42),(np.arange(H)[:,None]-CY-10)/(RY*1.62));pit=np.clip((1.05-el)/.25,0,1)[...,None]     # wet mud becomes pale silt
    gr=cv2.cvtColor(np.clip(dry,0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(np.float32);tex=gr-cv2.GaussianBlur(gr,(0,0),9);fine=cv2.GaussianBlur(R.normal(0,1,(H,W)).astype(np.float32),(0,0),1.1)*16
    big=cv2.resize(R.random((14,8)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);silt=np.float32([104,150,192])*(.80+.22*big+(.35*tex+fine)/255.)[...,None];dry=dry*(1-pit)+silt*pit
    dn=cv2.resize(R.random((24,40)).astype(np.float32),(W*2+400,H),interpolation=cv2.INTER_CUBIC);dn=np.clip(dn*1.5-.6,0,1)
    for i in range(N):
        u=i/(N-1);v=u*u*(3-2*u);im=bg*(1-v)+dry*v
        for j in O:
            if v<.97:shadow(im,P[j],1-v);put(im,P[j],0,min(1,v*1.08))
        d=dn[:,int(i*7):int(i*7)+W,None]*np.clip(1.6-el,0,1)[...,None]*.5*np.sin(np.pi*u);save(cam(im*(1-d)+np.float32([165,200,228])*d,1.02+.10*u,CX,CY),i+1)
