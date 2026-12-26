"""Text embeddings (wt.pt) and first-frame latents (wl/NAME.pt) for the video model. usage: wenc.py text|img W H"""
import torch,sys,os,glob
if sys.argv[1]=='text':
    from transformers import UMT5EncoderModel,AutoTokenizer;from wprompts import V
    tk=AutoTokenizer.from_pretrained('w/tokenizer');m=UMT5EncoderModel.from_pretrained('w/text_encoder',torch_dtype=torch.bfloat16,low_cpu_mem_usage=True);o={}
    with torch.no_grad():
        for k,(im,p) in V.items():
            x=tk([p],padding='max_length',max_length=512,truncation=True,return_tensors='pt');n=int(x.attention_mask.sum());e=m(x.input_ids,attention_mask=x.attention_mask).last_hidden_state;e[:,n:]=0;o[k]=e;print(k,n,flush=True)
    torch.save(o,'wt.pt')
else:
    from diffusers import AutoencoderKLWan;from PIL import Image;import numpy as np;from wprompts import V
    w,h=map(int,sys.argv[2:4]);v=AutoencoderKLWan.from_pretrained('w',subfolder='vae',torch_dtype=torch.float32);os.makedirs('wl',exist_ok=True)
    mn=torch.tensor(v.config.latents_mean).view(1,-1,1,1,1);sd=torch.tensor(v.config.latents_std).view(1,-1,1,1,1)
    for k in sys.argv[4:]:
        im=Image.open(V[k][0]).convert('RGB');r=max(w/im.width,h/im.height);im=im.resize((round(im.width*r),round(im.height*r)),3);a,b=(im.width-w)//2,(im.height-h)//2;im=im.crop((a,b,a+w,b+h))
        x=torch.from_numpy(np.array(im)).float().permute(2,0,1)[None,:,None]/127.5-1
        with torch.no_grad():z=v.encode(x).latent_dist.mode()
        torch.save((z-mn)/sd,f'wl/{k}.pt');print(k,z.shape,flush=True)
