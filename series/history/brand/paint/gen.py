"""gen.py W H STEPS name:seed ..."""
import torch,sys,time;from diffusers import ZImagePipeline,ZImageTransformer2DModel
w,h,n=map(int,sys.argv[1:4]);torch.set_num_threads(4);E=torch.load('emb.pt')
t=time.time();tr=ZImageTransformer2DModel.from_pretrained('z',subfolder='transformer',torch_dtype=torch.bfloat16,low_cpu_mem_usage=True);print('loaded',round(time.time()-t),flush=True)
p=ZImagePipeline.from_pretrained('z',transformer=tr,text_encoder=None,vae=None,tokenizer=None,torch_dtype=torch.bfloat16)
for a in sys.argv[4:]:
    k,s=a.split(':');t=time.time()
    im=p(prompt=None,prompt_embeds=[E[k][0]],height=h,width=w,num_inference_steps=n,guidance_scale=0.,generator=torch.Generator().manual_seed(int(s)),callback_on_step_end=lambda pp,i,tt,kw:(print(k,i,round(time.time()-t),flush=True),kw)[1],output_type='latent').images;torch.save(im,f'out/{k}_{s}.pt');print(k,s,round(time.time()-t),'s',flush=True)
