"""Chatterbox multilingual (MIT) on onnxruntime. speak(text, reference wav, out, exaggeration, seed, temperature)."""
import numpy as np,onnxruntime as ort,librosa,soundfile as sf,os
from tokenizers import Tokenizer
from unicodedata import normalize
B=os.environ.get('CB_DIR',os.path.dirname(os.path.abspath(__file__)))
o=ort.SessionOptions();o.intra_op_num_threads=int(os.environ.get('CB_THREADS','4'));o.log_severity_level=3
S={k:ort.InferenceSession(f'{B}/onnx/{k}.onnx',o,providers=['CPUExecutionProvider']) for k in('speech_encoder','embed_tokens','language_model_q4','conditional_decoder')}
T=Tokenizer.from_file(B+'/tokenizer.json');REF={}
def ref(p):
    if p not in REF:a,_=librosa.load(p,sr=24000);REF[p]=S['speech_encoder'].run(None,{'audio_values':a[None].astype(np.float32)})
    return REF[p]
def speak(text,voice,out,ex=.5,seed=0,temp=.7,pen=1.3,maxn=520):
    R=np.random.default_rng(seed);cond,ptok,xv,pf=ref(voice);ids=np.array([T.encode('[ar]'+normalize('NFKD',text)).ids],np.int64);pos=np.where(ids>=6561,0,np.arange(ids.shape[1])[None]-1)
    emb=lambda i,p:S['embed_tokens'].run(None,{'input_ids':i,'position_ids':p.astype(np.int64),'exaggeration':np.array([ex],np.float32)})[0]
    x=np.concatenate((cond,emb(ids,pos)),1);past={f'past_key_values.{l}.{k}':np.zeros((1,16,0,64),np.float32) for l in range(30) for k in('key','value')};n=x.shape[1];gen=[6561]
    for i in range(maxn):
        r=S['language_model_q4'].run(None,dict(inputs_embeds=x,attention_mask=np.ones((1,n),np.int64),**past));z=r[0][0,-1].astype(np.float64);u=np.array(sorted(set(gen)));z[u]=np.where(z[u]<0,z[u]*pen,z[u]/pen)
        if temp>0:
            p=z/temp;p=np.exp(p-p.max());p/=p.sum();p[p<.05*p.max()]=0;p/=p.sum();t=int(R.choice(len(p),p=p))
        else:t=int(z.argmax())
        gen.append(t)
        if t==6562:break
        for k,v in zip(past,r[1:]):past[k]=v
        n+=1;x=emb(np.array([[t]],np.int64),np.array([[i+1]]))
    g=[t for t in gen[1:] if t<6561];w=S['conditional_decoder'].run(None,{'speech_tokens':np.concatenate((ptok,np.array([g],np.int64)),1),'speaker_embeddings':xv,'speaker_features':pf})[0].squeeze();sf.write(out,w,24000);return len(w)/24000
