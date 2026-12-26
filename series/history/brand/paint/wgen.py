"""wgen.py FRAMES name:seed ... -> wv/NAME_SEED.pt (4-step distilled sampling, first latent frame kept from the painting)"""
import torch,sys,time,os;from diffusers import WanTransformer3DModel
F0=int(sys.argv[1]);torch.set_num_threads(4);os.makedirs('wv',exist_ok=True);E=torch.load('wt.pt');t0=time.time()
m=WanTransformer3DModel.from_pretrained('w2',subfolder='transformer',torch_dtype=torch.bfloat16,low_cpu_mem_usage=True).eval();print('loaded',round(time.time()-t0),flush=True)
T=[1000.,937.5,833.333,625.]
for a in sys.argv[2:]:
    k,s=a.split(':');o=f'wv/{k}_{s}.pt';F=int(s.split('x')[1]) if 'x' in s else F0;s=s.split('x')[0]
    if os.path.exists(o):continue
    t0=time.time();z=torch.load(f'wl/{k}.pt').float();n=(F-1)//4+1;g=torch.Generator().manual_seed(int(s));sh=(1,48,n,z.shape[3],z.shape[4]);x=torch.randn(sh,generator=g);x[:,:,:1]=z
    tk=sh[3]*sh[4]//4
    with torch.no_grad():
        for i,t in enumerate(T):
            ts=torch.full((1,n*tk),t);ts[:,:tk]=0
            v=m(hidden_states=x.to(torch.bfloat16),timestep=ts,encoder_hidden_states=E[k].to(torch.bfloat16),return_dict=False)[0].float();x0=x-t/1000*v
            x=x0 if i==len(T)-1 else (1-T[i+1]/1000)*x0+T[i+1]/1000*torch.randn(sh,generator=g);x[:,:,:1]=z;print(k,i,round(time.time()-t0),flush=True)
    torch.save(x,o)
