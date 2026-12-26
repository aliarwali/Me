import torch,sys;from diffusers import ZImagePipeline;from prompts import P,STY
p=ZImagePipeline.from_pretrained('z',transformer=None,vae=None,torch_dtype=torch.bfloat16)
o={}
with torch.no_grad():
    for k,v in P.items():
        o[k]=p.encode_prompt(v+STY,device='cpu',do_classifier_free_guidance=False)[0];print(k,o[k][0].shape,flush=True)
torch.save(o,'emb.pt')
