"""Times the narration takes, then writes narration.wav, subtitles.srt and the Arabic dossier. Usage: build.py TAKES_DIR OUT_DIR"""
import sys,os,re,wave,html,subprocess,unicodedata
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
from lines import N
from content import *
T,O=sys.argv[1:3];os.makedirs(O,exist_ok=True)
LEAD,GAP,TAIL,LIM,TEMPO=.8,.45,1.5,90,1.04  # TEMPO: the takes are played 4% faster
dur=lambda f:(lambda w:w.getnframes()/w.getframerate())(wave.open(f))
find=lambda i:next(f'{r}/{i}.wav' for r,_,fs in os.walk(T) if f'{i}.wav' in fs and 'takes' not in r)
t=LEAD;A=[]
for i,x in N:d=dur(find(i))/TEMPO;A.append((i,x,t,t+d));t+=d+GAP
total=round(t-GAP+TAIL,1);assert total<=LIM,total
cut=[0]+[a[2]-GAP/2 for a in A[1:]]+[total];words=sum(len(x.split()) for _,x in N)
cmd=['ffmpeg','-y','-loglevel','error'];[cmd.extend(['-i',find(i)]) for i,*_ in A]
subprocess.run(cmd+['-filter_complex',';'.join(f'[{k}]atempo={TEMPO},adelay={int(a[2]*1000)}:all=1[a{k}]' for k,a in enumerate(A))+';'+''.join(f'[a{k}]' for k in range(len(A)))+f'amix={len(A)}:normalize=0,apad=whole_dur={total},loudnorm=I=-16:TP=-2',"-ar","44100",f'{O}/narration.mp3'],check=True)
plain=lambda s:''.join(c for c in s if not('\u064b'<=c<='\u0652' and c not in '\u064b\u064c\u064d\u064f\u0651') and c!='\u0670')
bare=lambda s:''.join(c for c in s if not '\u064b'<=c<='\u0652' and c!='\u0670')
ts=lambda s:'%02d:%02d:%02d,%03d'%(s//3600,s//60%60,s%60,round(s%1*1000)%1000)
srt=[]
for i,x,a,b in A:
    ph=[p.strip() for p in re.split(r'(?<=[،.؟:])\s+',bare(x)) if p.strip()];m=[]
    for p in ph:
        if m and len(m[-1]+p)<34:m[-1]+=' '+p
        else:m.append(p)
    n=sum(map(len,m));c=a
    for p in m:e=c+(b-a)*len(p)/n;srt.append((c,e,p));c=e
open(f'{O}/subtitles.srt','w').write('\n'.join(f'{k}\n{ts(a)} --> {ts(b)}\n{p}\n' for k,(a,b,p) in enumerate(srt,1)))
E_=html.escape;mm=lambda s:'%d:%04.1f'%(s//60,s%60)
ST={'r':('قرأته','r'),'a':('عبر ملخصات','a'),'p':('يُدقَّق لاحقًا','p')};tag=lambda k:f'<span class="t {ST[k][1]}">{ST[k][0]}</span>'
k=0;road=''
for part,eps in ROAD:
    road+=f'<h3>{part}</h3><ol start="{k+1}">'
    for a,p,c,s in eps:k+=1;road+=f'<li><b>{a}</b> <span class="d">{p}</span> {tag(s)}<br>{c}</li>'
    road+='</ol>'
NT={i:x for i,x in N}
paras=[['1','2'],['3','4','5'],['6','7'],['8','9'],['10','11']]
board=''.join(f'<article><div class="tm" dir="ltr">{mm(cut[j])} – {mm(cut[j+1])}</div><p class="nar">{plain(NT[i])}</p><dl><dt>الصورة</dt><dd>{E_(v)}</dd><dt>على الشاشة</dt><dd>{E_(s)}</dd><dt>الدقة</dt><dd>{E_(n)}</dd></dl></article>' for j,(i,v,s,n) in enumerate(SC))
prompts=''.join(f'<article><b>المشهد {i}</b>'+(f'<div class="en" dir="ltr" lang="en"><p>{E_(p)}</p><p><b>Style:</b> {STY}</p><p><b>Exclude:</b> {E_(x)}</p></div>' if p else f'<p>{E_(x)}</p>')+'</article>' for i,p,x in PR)
claims=''.join(f'<article><b>{E_(c)}</b> {tag(s)}<br>{E_(v)}<br><a href="{SRC[k][1]}">{SRC[k][0].split("،")[0]}</a></article>' for c,v,k,s in CLAIMS)
src=''.join(f'<li><a href="{u}">{E_(n)}</a><br><span class="d">{E_(w)}</span></li>' for n,u,w in SRC.values())
doc=open(D+'/template.html').read()
for a,b in dict(NAMES=''.join(f'<li><b>{a}</b><br>{b}</li>' for a,b in NAMES),CONCEPT=CONCEPT,ASSUME=''.join(f'<li>{x}</li>' for x in ASSUME),ROAD=road,COUNT=k,TITLE=TITLE,NARR=''.join('<p>'+' '.join(plain(NT[i]) for i in p)+'</p>' for p in paras),WORDS=words,TOTAL=total,BOARD=board,PROMPTS=prompts,CLAIMS=claims,SRC=src).items():doc=doc.replace('{{'+a+'}}',str(b))
assert '{{' not in doc;open(f'{O}/dossier.html','w').write(doc);print(words,'words',total,'s',k,'episodes');[print(j+1,round(cut[j],1),round(cut[j+1],1)) for j in range(len(SC))]
