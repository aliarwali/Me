"""Dialogue for "As'ad al-Kamil". Makes several takes per line with Chatterbox (MIT) and keeps the one speech recognition reads best.
Usage: CB_DIR=<model folder> voices.py WHISPER_DIR OUTDIR TAKES [line ids]"""
import sys,os,re,difflib,subprocess,unicodedata,glob
import numpy as np
L={'01':('n','قَبْلَ أَلْفٍ وَسِتِّمِئَةِ عام، وَقَفَ مَلِكٌ يَمَنِيٌّ في قَلْبِ الجَزيرَة، وَأَمَرَ أَنْ يُكْتَبَ اسْمُهُ عَلى الجَبَل.'),
'02':('c','ماذا أَكْتُبُ يا مَوْلاي؟'),
'03':('k','اُكْتُبْ: أَسْعَد. مَلِكُ سَبَأ، وَذي رَيْدان، وَحَضْرَمَوْت، وَيَمَنات.'),
'04':('n','مِنْ ظَفارِ خَرَج. عاصِمَةِ حِمْيَر، المُعَلَّقَةِ فَوْقَ الجِبال.'),
'05':('n','وَحَّدَ اليَمَن، ثُمَّ مَضى شَمالًا. وَكُلَّما فَتَحَ أَرْضًا، طالَ اسْمُه.'),
'06':('k','كُلُّ هٰذِهِ الأَرْضِ لي. فَلِماذا لا أَنام؟'),
'07':('n','وَتَرْوي كُتُبُ التّاريخ، أَنَّهُ بَلَغَ مَكَّة، وَمَعَهُ جَيْشُه.'),
'08':('s','يا أَيُّها المَلِك، هٰذا بَيْتٌ لا يَمْلِكُهُ المُلوك.'),
'09':('n','فَتَرَكَ جَيْشَهُ خَلْفَه، وَطافَ بِالبَيْتِ كَما يَطوفُ النّاس.'),
'10':('n','ثُمَّ كَساهُ بِأَجْمَلِ ما نَسَجَتْهُ اليَمَن.'),
'11':('n','وَيُرْوى أَنَّهُ أَوَّلُ مَنْ أَلْبَسَ الكَعْبَةَ ثَوْبًا.'),
'12':('n','ذَهَبَ الجَيْش. وَذَهَبَ التّاج. وَسَقَطَ القَصْر.'),
'13a':('n','وَبَقِيَ مِنَ المَلِكِ شَيْئان.'),'13b':('n','اِسْمُهُ مَنْقوشٌ عَلى الجَبَل.'),'13c':('n','وَثَوْبٌ عَلى بَيْتِ الله.')}
# voice: (pitch of the reference sample, exaggeration, finishing filter)
V={'n':(.93,.5,'bass=g=3:f=130,treble=g=1.5'),'k':(.80,.65,'bass=g=5:f=120,aecho=0.9:0.6:70|110:0.10|0.06'),'c':(1.10,.5,'treble=g=1'),'s':(.86,.4,'bass=g=3:f=140,vibrato=f=4.5:d=0.06,aecho=0.9:0.6:60:0.10')}
flat=lambda t:re.sub(r'[^ا-ي ]','',''.join(c for c in unicodedata.normalize('NFKD',t) if not unicodedata.combining(c)).replace('ى','ي').replace('ة','ه')).split()
if __name__=='__main__':
    import cbtts,librosa
    from faster_whisper import WhisperModel
    M=WhisperModel(sys.argv[1],device='cpu',compute_type='int8',cpu_threads=cbtts.o.intra_op_num_threads);out=sys.argv[2];os.makedirs(out+'/takes',exist_ok=True);ids=sys.argv[4:] or list(L)
    for v,(p,_,_) in V.items():subprocess.run(['ffmpeg','-y','-loglevel','error','-i',cbtts.B+'/default_voice.wav','-af',f'asetrate={int(24000*p)},aresample=24000,atempo={min(1.15,1/p):.3f}',f'{out}/ref_{v}.wav'],check=True)
    for k in ids:
        v,t=L[k];best=(-1,)
        for s in range(int(sys.argv[3])):
            f=f'{out}/takes/{k}_{s}.wav';d=cbtts.speak(t,f'{out}/ref_{v}.wav',f,V[v][1],seed=s*17+3,temp=.55+.1*(s%3))
            a,_=librosa.load(f,sr=16000);h=' '.join(x.text for x in M.transcribe(a,language='ar',beam_size=5)[0]);w=len(flat(t));q=difflib.SequenceMatcher(None,' '.join(flat(t)),' '.join(flat(h))).ratio()-max(0,d/w-.85)*.25
            if q>best[0]:best=(q,f,h,d)
        print(k,round(best[0],2),round(best[3],1),'s',os.path.basename(best[1]),best[2],flush=True)
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',best[1],'-af',f'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,{V[v][2]},apad=pad_dur=0.15,loudnorm=I=-16:TP=-2:LRA=7','-ar','44100','-ac','1',f'{out}/{k}.wav'],check=True)
