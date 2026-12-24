"""Shared dialogue generator. say(lines, model, outdir): lines = {id: (character, text)}."""
import os,wave,subprocess
from piper import PiperVoice,SynthesisConfig
# character: (pitch factor, speaking length, extra filter)
C={'farda':(.86,1.0,'bass=g=5:f=140,aecho=0.9:0.5:38:0.13'),'zain':(1.24,1.0,'treble=g=2'),'shamsa':(1.44,1.08,'treble=g=2,vibrato=f=6:d=0.12'),'nouri':(.94,1.22,'bass=g=3:f=160,vibrato=f=4.5:d=0.08'),
'rannan':(1.1,1.22,'highpass=f=180,equalizer=f=1500:t=q:w=1:g=4,vibrato=f=5:d=0.1'),'salem':(1.0,.95,'bass=g=2:f=150')}
def say(L,model,out):
    os.makedirs(out,exist_ok=True);v=PiperVoice.load(model);sr=v.config.sample_rate
    for k,(c,t) in L.items():
        p,ln,fx=C[c]
        with wave.open(f'{out}/{k}.raw.wav','wb') as w:v.synthesize_wav(t,w,syn_config=SynthesisConfig(length_scale=ln,noise_scale=.5,noise_w_scale=.333))
        af=f'asetrate={int(sr*p)},aresample=44100,atempo={1/p**.8:.4f},{fx},silenceremove=start_periods=1:start_threshold=-45dB,loudnorm=I=-16:TP=-2:LRA=7'
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{out}/{k}.raw.wav','-af',af,'-ar','44100','-ac','1',f'{out}/{k}.wav'],check=True);os.remove(f'{out}/{k}.raw.wav')
