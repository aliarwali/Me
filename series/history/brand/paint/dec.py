import torch,sys,glob,os;from diffusers import AutoencoderKL;from diffusers.image_processor import VaeImageProcessor
v=AutoencoderKL.from_pretrained('z',subfolder='vae',torch_dtype=torch.float32);P=VaeImageProcessor(vae_scale_factor=16)
for f in sorted(glob.glob('out/*.pt')):
    o=f[:-3]+'.png'
    if os.path.exists(o):continue
    x=torch.load(f).float();x=x[None] if x.dim()==3 else x
    with torch.no_grad():P.postprocess(v.decode(x/v.config.scaling_factor+v.config.shift_factor,return_dict=False)[0])[0].save(o);print(o,flush=True)
