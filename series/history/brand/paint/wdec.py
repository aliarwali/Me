"""Decodes wv/*.pt to wv/NAME_SEED/0001.png ..."""
import torch,sys,glob,os,time;from diffusers import AutoencoderKLWan;from PIL import Image
v=AutoencoderKLWan.from_pretrained('w',subfolder='vae',torch_dtype=torch.bfloat16)
mn=torch.tensor(v.config.latents_mean).view(1,-1,1,1,1);sd=torch.tensor(v.config.latents_std).view(1,-1,1,1,1)
for f in sorted(glob.glob('wv/*.pt')):
    d=f[:-3]
    if os.path.isdir(d):continue
    t=time.time();x=torch.load(f)*sd+mn
    with torch.no_grad():y=v.decode(x.to(torch.bfloat16),return_dict=False)[0][0].float()
    os.makedirs(d);y=((y.clamp(-1,1)+1)*127.5).byte().permute(1,2,3,0).numpy()
    for i,q in enumerate(y,1):Image.fromarray(q).save(f'{d}/{i:04d}.png',compress_level=1)
    print(d,len(y),round(time.time()-t),flush=True)
