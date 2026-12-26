"""Fast decoder (taew2_2, MIT) for wv/*.pt -> wv/NAME_SEED/0001.png. Plain re-implementation of the TAEHV decoder."""
import torch,sys,glob,os,time;import torch.nn.functional as F;from safetensors.torch import load_file;from PIL import Image
S={k[8:]:v.float() for k,v in load_file('tae/m.safetensors').items() if k.startswith('decoder.')}
cv=lambda x,n,p=1:F.conv2d(x,S[n+'.weight'],S.get(n+'.bias'),padding=p)
def mem(x,n,C):
    p=torch.cat([C.get(n,torch.zeros_like(x[:1])),x[:-1]]);C[n]=x[-1:].clone();q=torch.cat([x,p],1);y=F.relu(cv(q,n+'.conv1'));y=F.relu(cv(y,n+'.conv2'));return F.relu(cv(y,n+'.conv3')+x)
def decode(z):
    """One latent frame at a time (four pictures), so memory stays small."""
    C={}
    for t in range(z.shape[2]):
        x=F.relu(cv(torch.tanh(z[0,:,t][None].float()/3)*3,'conv_in'))
        for b in range(3):
            for m in range(3):x=mem(x,f'blocks.{b}.mem_blocks.{m}',C)
            x=F.interpolate(x,scale_factor=2);x=cv(x,f'blocks.{b}.time_grow',0);c=S[f'blocks.{b}.conv_out.weight'].shape[1];x=cv(x.reshape(-1,c,*x.shape[2:]),f'blocks.{b}.conv_out')
        yield F.pixel_shuffle(cv(F.relu(x),'conv_out'),2)[3 if t==0 else 0:].clamp(0,1)
if __name__=='__main__':
    torch.set_num_threads(2)
    for f in sys.argv[1:] or sorted(glob.glob('wv/*.pt')):
        d=f[:-3]
        if os.path.isdir(d):continue
        t=time.time();os.makedirs(d);i=0
        with torch.no_grad():
            for y in decode(torch.load(f)):
                for q in (y*255).round().byte().permute(0,2,3,1).numpy():i+=1;Image.fromarray(q).save(f'{d}/{i:04d}.png',compress_level=1)
        print(d,i,round(time.time()-t),flush=True)
