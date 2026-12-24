"""Generates the dialogue with Piper. Usage: voices.py MODEL.onnx OUTDIR"""
import sys,os,wave,subprocess
from piper import PiperVoice,SynthesisConfig
# id: (character, text)
L={'01':('farda','لا تَفْتَحْ هٰذا الدُّرْج، يا زين!'),'02':('zain','إِنَّها مُجَرَّدُ مِظَلَّه!'),'03':('zain','هُنا نُعيدُ الأَشْياءَ الضّائِعَةَ إِلى أَصْحابِها.'),
'04':('shamsa','صاحِبي فَوْق، لٰكِنَّها تُمْطِر!'),'05':('farda','مِظَلَّه، تَخافُ المَطَر؟ شَيْءٌ رائِعٌ حَقًّا.'),'06':('shamsa','لَقَدْ طارَتْ بي الرّيح، فَتَرَكَني.'),
'07':('zain','لَمْ يَتْرُكْكِ أَبَدًا. ما زالَ يَبْحَثُ عَنْكِ.'),'08':('shamsa','إِنَّهُ، مُبَلَّل!'),'10':('nouri','تَأَخَّرْتِ يا شَمْسَه، يا عَنيدَه.'),
'11a':('zain','وَمَنْ يَنْتَظِرُكَ أَنْت؟'),'11b':('farda','لا أَحَد. أَنا جَوْرَبٌ مُسْتَقِلّ.'),'12':('farda','مُسْتَحيل.')}
# character: (pitch factor, speaking length, extra filter)
C={'farda':(.86,1.0,'bass=g=5:f=140,aecho=0.9:0.5:38:0.13'),'zain':(1.24,1.0,'treble=g=2'),'shamsa':(1.44,1.08,'treble=g=2,vibrato=f=6:d=0.12'),'nouri':(.94,1.22,'bass=g=3:f=160,vibrato=f=4.5:d=0.08')}
if __name__=='__main__':
    m,out=sys.argv[1:];os.makedirs(out,exist_ok=True);v=PiperVoice.load(m);sr=v.config.sample_rate
    for k,(c,t) in L.items():
        p,ln,fx=C[c]
        with wave.open(f'{out}/{k}.raw.wav','wb') as w:v.synthesize_wav(t,w,syn_config=SynthesisConfig(length_scale=ln,noise_scale=.5,noise_w_scale=.333))
        af=f'asetrate={int(sr*p)},aresample=44100,atempo={1/p**.8:.4f},{fx},silenceremove=start_periods=1:start_threshold=-45dB,loudnorm=I=-16:TP=-2:LRA=7'
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{out}/{k}.raw.wav','-af',af,'-ar','44100','-ac','1',f'{out}/{k}.wav'],check=True);os.remove(f'{out}/{k}.raw.wav')
