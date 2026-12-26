"""Small repairs: removes stray coloured beads on the rice (top), the tents (epic); tighter crop of the family (alone)."""
import cv2,numpy as np
im=cv2.imread('out/top_1.png');h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);H,Wd=im.shape[:2];yy,xx=np.mgrid[:H,:Wd];c=np.hypot(xx-367,yy-605)<112
m=(c&(h[...,1]>150)&(h[...,2]>60)).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5)));n,l,s,cc=cv2.connectedComponentsWithStats(m);M=np.zeros((H,Wd),np.uint8)
for j in range(1,n):
    if s[j,4]>60:cv2.circle(M,tuple(int(v) for v in cc[j]),int(max(s[j,2],s[j,3])/2+7),255,-1);print(cc[j],s[j,4])
o=im.copy()
# clone rice: seamless paste of clean rice taken from between the beads
src=im[560:590,300:330]
base=cv2.inpaint(im,M,9,cv2.INPAINT_TELEA);clean=(c&(M==0));hp=im.astype(np.float32)-cv2.GaussianBlur(im,(0,0),6).astype(np.float32);ys,xs=np.where(M>0);t=hp.copy();R=np.random.default_rng(1)
for y,x in zip(ys,xs):
    for d in((38,8),(-38,10),(8,38),(-10,-38),(46,-20),(-46,20),(60,10),(-60,0)):
        a,b=y+d[0],x+d[1]
        if clean[a,b]:t[y,x]=hp[a,b];break
    else:t[y,x]=0
k=cv2.GaussianBlur(M,(0,0),2)[...,None]/255.;o=im*(1-k)+(cv2.GaussianBlur(base,(0,0),3)+t)*k;cv2.imwrite('out/top_f.png',np.clip(o,0,255).astype(np.uint8))
a=cv2.imread('out/alone_1.png');w=590;hh=int(w*16/9);cv2.imwrite('out/alone_f.png',cv2.resize(a[H-hh-40:H-40,0:w],(720,1280),interpolation=cv2.INTER_LANCZOS4))
cv2.imwrite('v1.png',np.hstack([cv2.imread('out/top_f.png')[300:900],cv2.resize(cv2.imread('out/alone_f.png'),(338,600))]))
e=cv2.imread('out/epic_1.png');cv2.imwrite('v2.png',np.hstack([e[850:1130,0:300],e[830:1110,420:720]]))
cv2.imwrite('out/epic_f.png',cv2.resize(e[110:1221,95:720],(720,1280),interpolation=cv2.INTER_LANCZOS4))
