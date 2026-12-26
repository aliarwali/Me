"""Builds the clip for the title blow: painted hand swings down (cut out of the picture), hits at frame HIT, then the generated clip runs on."""
import cv2,numpy as np,os,shutil,sys
S,O=sys.argv[1:3];HIT=25;N=47
fr=[cv2.imread(f'{S}/{i+1:04d}.png') for i in range(49)];a=fr[0];H,W=a.shape[:2];s=1.;SH=np.array([-8,0])  # clip = painting cropped by 8 px on each side
def cut(rect,fg,bg):
    m=np.full((H,W),cv2.GC_BGD,np.uint8);x,y,w,h=[int(v*s) for v in rect];m[y:y+h,x:x+w]=cv2.GC_PR_BGD
    for p in fg:cv2.fillPoly(m,[(np.array(p)+SH).astype(int)],cv2.GC_FGD)
    for p in bg:cv2.fillPoly(m,[(np.array(p)+SH).astype(int)],cv2.GC_BGD)
    cv2.setRNGSeed(1);cv2.grabCut(a,m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
    q=np.isin(m,(1,3)).astype(np.uint8);n,l,st,_=cv2.connectedComponentsWithStats(q);return (l==1+np.argmax(st[1:,4])).astype(np.uint8)
hand=cut((280,0,440,660),[[(470,120),(640,90),(719,150),(719,330),(600,470),(560,600),(430,620),(390,560),(330,500),(330,330)]],[])
low=cut((0,540,460,600),[[(30,720),(200,660),(330,660),(420,740),(400,870),(250,940),(60,900)]],[])
P=lambda m,p,v:cv2.fillPoly(m,[(np.array(p)+SH).astype(int)],v)
# parts the automatic cut misses: round pebble, finger tip, the fingers behind it
low[:int(640*s),int(236*s):]=0
cv2.ellipse(hand,(492,498),(156,124),-62,0,360,1,-1);P(hand,[(296,330),(300,470),(312,560),(328,573),(350,566),(368,535),(390,430)],1);P(hand,[(625,470),(662,488),(668,530),(660,585),(640,606),(612,606),(585,590),(600,530)],1)
hand=cv2.morphologyEx(hand,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
low=cv2.erode(low,np.ones((3,3),np.uint8),iterations=1)
k=np.ones((3,3),np.uint8);big=cv2.dilate(hand,k,iterations=9)
# quiet dark background: everything but the lower hand and stone is filled from far blurred surroundings
glow=np.zeros((H,W),np.uint8);cv2.ellipse(glow,(int(360*s),int(590*s)),(int(270*s),int(290*s)),0,0,360,1,-1)
P(glow,[(420,640),(700,640),(700,960),(455,940)],1);hole=((big>0)|(glow>0))&(low==0);w=(~(cv2.dilate(hole.astype(np.uint8),k,iterations=12)>0)&(cv2.dilate(low,k,iterations=28)==0)).astype(np.float32);g=lambda x,r:cv2.GaussianBlur(x,(0,0),r)
fill=sum(g(a.astype(np.float32)*w[...,None],r)*c for r,c in((60,1),(220,.02)))/(sum(g(w,r)*c for r,c in((60,1),(220,.02)))+1e-6)[...,None]
hf=g(hole.astype(np.float32),14)[...,None];base=a*(1-hf)+fill*hf
lf=g(cv2.erode(low,k).astype(np.float32),1.2)[...,None];base=base*(1-lf)+a*(.80)*lf
af=g(cv2.erode(hand,k).astype(np.float32),1.2)
shutil.rmtree(O,ignore_errors=True);os.makedirs(O);px=(int(330*s),int(640*s))
yy,xx=np.mgrid[:H,:W];rad=np.exp(-(((xx-405*s)**2+(yy-640*s)**2)/(2*(230*s)**2)))[...,None]
def pose(u):   # u=1 lifted, 0 touching
    M=cv2.getRotationMatrix2D((W*1.15,H*.12),-10*u,1);M[:,2]+=(26*u*s,-150*u*s);return M
for i in range(N):
    if i<HIT:
        f=lambda j:(1-.10*np.cos(j/14*3.14)-.05) if j<15 else max(0.,1-((j-14)/(HIT-14))**2.2)
        acc=0
        for q in np.linspace(-.5,.4,5):   # motion blur
            M=pose(max(0,f(i+q)) if i>0 else f(0));h=cv2.warpAffine(a.astype(np.float32)*.9,M,(W,H),borderMode=cv2.BORDER_REPLICATE);m=cv2.warpAffine(af,M,(W,H),borderMode=cv2.BORDER_REPLICATE)[...,None]
            acc=acc+base*(1-m)+h*m
        x=acc/5
    else:
        j=i-HIT;x=fr[min(48,int(j*1.7))].astype(np.float32);e=np.exp(-j/3.2);x=x*(1+.5*e*rad)+np.array([90,190,255.])*e*rad*.9
        d=9*np.exp(-j/3.)*np.cos(j*2.3);x=cv2.warpAffine(x,np.float32([[1,0,d*.4],[0,1,d]]),(W,H),borderMode=cv2.BORDER_REFLECT)
    cv2.imwrite(f'{O}/{i+1:04d}.png',np.clip(x,0,255).astype(np.uint8))
