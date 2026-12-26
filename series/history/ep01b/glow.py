"""Background of the two logo shots: night blue with soft coloured window light that slowly turns. glow.py OUT FRAMES"""
import sys,os,cv2,numpy as np
o,n=sys.argv[1],int(sys.argv[2]);os.makedirs(o,exist_ok=True);w,h=270,480;y,x=np.mgrid[:h,:w].astype(np.float32);g=np.clip(y/h,0,1)[...,None]
base=np.float32([62,30,18])*(1-g)+np.float32([26,16,30])*g;L=[((70,190,255),-.9,.55),((60,70,225),-.35,.62),((150,150,40),.35,.62),((205,95,45),.9,.55)]
for i in range(n):
    t=i/24;im=base.copy()
    for (c,a,r) in L:
        an=a+.12*np.sin(t*.6+a*3);cx=135+np.sin(an)*170;cy=205+np.cos(an)*230;d=np.hypot((x-cx)/95,(y-cy)/120);im+=np.float32(c)[None,None]*(.34*np.exp(-d*d)*min(1,t/1.4))[...,None]
        ray=np.exp(-((np.arctan2(x-135,y-205)-an)/.09)**2)*np.clip((np.hypot(x-135,y-205)-60)/120,0,1)*np.clip(1.4-np.hypot(x-135,y-205)/260,0,1);im+=np.float32(c)[None,None]*(.20*ray*min(1,max(0,t-.8)))[...,None]
    im=cv2.resize(im,(1080,1920),interpolation=cv2.INTER_CUBIC)+np.random.default_rng(i).normal(0,1.2,(1920,1080,1));cv2.imwrite(f'{o}/{i+1:04d}.png',np.clip(im,0,255).astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,1])
