"""Fast decoder (taew2_2, MIT) for wv/*.pt -> wv/NAME_SEED/0001.png. Plain re-implementation of the TAEHV decoder."""
import torch,sys,glob,os,time;import torch.nn.functional as F;from safetensors.torch import load_file;from PIL import Image
S={k[8:]:v.float() for k,v in load_file('tae/m.safetensors').items() if k.startswith('decoder.')}
cv=lambda x,n,p=1:F.conv2d(x,S[n+'.weight'],S.get(n+'.bias'),padding=p)
def mem(x,n):
    q=torch.cat([x,torch.cat([torch.zeros_like(x[:1]),x[:-1]])],1);y=F.relu(cv(q,n+'.conv1'));y=F.relu(cv(y,n+'.conv2'));return F.relu(cv(y,n+'.conv3')+x)
def decode(z):
    x=z[0].permute(1,0,2,3).float();x=F.relu(cv(torch.tanh(x/3)*3,'conv_in'))
    for b in range(3):
        for m in range(3):x=mem(x,f'blocks.{b}.mem_blocks.{m}')
        x=F.interpolate(x,scale_factor=2);x=cv(x,f'blocks.{b}.time_grow',0);c=S[f'blocks.{b}.conv_out.weight'].shape[1];x=x.reshape(-1,c,*x.shape[2:]);x=cv(x,f'blocks.{b}.conv_out')
    return F.pixel_shuffle(cv(F.relu(x),'conv_out'),2)[3:].clamp(0,1)
if __name__=='__main__':
    for f in sys.argv[1:] or sorted(glob.glob('wv/*.pt')):
        d=f[:-3]
        if os.path.isdir(d):continue
        t=time.time()
        with torch.no_grad():y=(decode(torch.load(f))*255).round().byte().permute(0,2,3,1).numpy()
        os.makedirs(d)
        for i,q in enumerate(y,1):Image.fromarray(q).save(f'{d}/{i:04d}.png',compress_level=1)
        print(d,y.shape,round(time.time()-t),flush=True)
