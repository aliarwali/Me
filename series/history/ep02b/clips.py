"""Cuts and slows the moving pictures into build/seq/sN (1080x1920, 24 fps). ORDER_T: seconds, after the cut in shot 8, at which the forty skulls go into the ground."""
import sys,os,json,subprocess,shutil
import numpy as np
D=os.path.dirname(os.path.abspath(__file__))
ORDER_T=[0]+[round(.55+2.9*(j/38)**.8,3) for j in range(39)]
if __name__=='__main__':
    C=sys.argv[1]   # folder with CLIP/0001.png ...
    for k,c,a,n in json.load(open(D+'/build/ep/build/use.json')):
        if sys.argv[2:] and str(k) not in sys.argv[2:]:continue
        o=f'{D}/build/seq/s{k}';t=f'{D}/build/seq/_t{k}'
        if a==0:shutil.rmtree(o,ignore_errors=True)
        shutil.rmtree(t,ignore_errors=True);os.makedirs(o,exist_ok=True);os.makedirs(t)
        have=len(os.listdir(f'{C}/{c}'));fps=min(24,24*(have-1)/n)
        I='null' if fps==24 else 'minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none'
        subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',f'{fps:.4f}','-i',f'{C}/{c}/%04d.png','-vf',I+f',tpad=stop=30:stop_mode=clone,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,unsharp=5:5:0.45','-frames:v',str(n),'-q:v','2',t+'/%04d.jpg'],check=True)
        f=sorted(os.listdir(t));assert len(f)==n,(k,c,len(f),n)
        for j,x in enumerate(f):os.rename(f'{t}/{x}',f'{o}/{a+j+1:04d}.jpg')
        os.rmdir(t);print(k,c,'have',have,'need',n,'slow x%.2f'%(24/fps),flush=True)
