import cv2,numpy as np
R={'find_31':[([(380,378),(382,400),(390,443),(407,453),(430,448),(442,436)],10),([(403,520),(403,548)],10)],
'learn_31':[([(217,722),(220,735),(221,772)],14),([(158,800),(159,815),(161,843)],9),([(530,674),(532,720),(532,745),(534,773)],10)],
'need_31':[([(194,638),(194,658)],9),([(521,660),(521,684)],8),([(45,955),(33,980),(27,1010),(36,1038)],10)]}
for k,L in R.items():
    a=cv2.imread(f'out/{k}.png');m=np.zeros(a.shape[:2],np.uint8)
    for p,t in L:cv2.polylines(m,[np.array(p)],False,255,t)
    b=cv2.inpaint(a,m,4,cv2.INPAINT_TELEA);n=np.random.default_rng(1).normal(0,2.5,a.shape[:2])[...,None]
    b=np.where(m[...,None]>0,np.clip(b+n,0,255),b).astype(np.uint8);cv2.imwrite(f'out/{k[:-3]}_r.png',b)
