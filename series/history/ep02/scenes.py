"""Documentary episode 2: edit, captions and subtitles. 3D shots come from world2.py via render.sh and inbetween.sh."""
import sys,os,re,json,wave,subprocess
D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[D,D+'/../../asaad',D+'/../..',D+'/../../yemen']
import film
from film import write
from importlib.util import spec_from_file_location,module_from_spec
_s=spec_from_file_location('asaad_scenes',D+'/../../asaad/scenes.py');A=module_from_spec(_s);_s.loader.exec_module(A);A.D=D
from lines import N
LEAD,GAP,TAIL,TEMPO=.8,.60,1.8,1.0
E=D+'/build/ep';os.makedirs(E+'/audio',exist_ok=True);dur={}
for a,b in((E+'/fonts','../../fonts'),(E+'/build/seq','../../seq')):
    os.makedirs(os.path.dirname(a),exist_ok=True);os.path.lexists(a) or os.symlink(b,a)
for i,_ in N:
    o=f'{E}/audio/{i}.wav';subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{D}/audio/{i}.wav','-af',f'atempo={TEMPO}','-ar','44100','-ac','1','-c:a','pcm_s16le',o],check=True)
    with wave.open(o) as w:dur[i]=w.getnframes()/w.getframerate()
# '/' = next subtitle, '|' = line break; wording identical to lines.py (checked below)
SUB={'1':'في عام ألفين وأربعة، / ظهرت جماجم أبقار|في مجرى سيلٍ بحضرموت. / لم تكن مبعثرة.',
'2':'المكان: وادي صنا، / بين هضاب حضرموت.',
'3':'أربعون جمجمةً تقريبًا، / مغروسةٌ|في حلقةٍ بيضويّة. / عمرها أكثر|من ستة آلاف سنة.',
'4':'كان الوادي أكثر خضرةً|من اليوم، / وأهله رعاةً|يتنقّلون بقطعانهم.',
'5':'حول الحلقة أبقارٌ|أكثرها مسنّ، / يُرجَّح أنها إناث. / وفي الوسط، رأسٌ واحد: / ثورٌ على الأرجح.',
'6':'وفي الأسنان دليلٌ آخر: / رعت الأبقار في أربع|مناطق على الأقلّ، / ثم أكلت مرعًى متشابهًا / في أسابيعها الأخيرة.',
'7':'لذلك يرى الباحثون / أن جماعاتٍ متفرّقةً|اجتمعت هنا، وذبحت، / وأقامت وليمةً|على الأرجح.',
'8':'ثم أُزيلت الفكوك السفلى، / وغُرست الجماجم|في الطين الرطب، / كلّها معًا.',
'9':'لماذا؟ لا نعلم يقينًا. / ربما لتوثيق الروابط|بين الجماعات، / والاتفاق على المراعي.',
'10':'لم يترك هؤلاء الرعاة|كتابةً تشرح ما فعلوا. / تركوا حلقةً من العظام، / ولقاءً نكاد نراه.',
'11':'وبعد أكثر من ألف سنة، / سترتفع فوق الجبال|بيوتٌ من حجر.'}
bare=lambda s:''.join(re.sub('[\u064b-\u0652\u0670]','',s).replace('|',' ').replace('/',' ').split())
for i,x in N:assert bare(SUB[i])==bare(x),(i,bare(SUB[i]),bare(x))
LOOK=dict(bloom=.32,grain=.09);DR='رسم تخيّلي';SH='شكل توضيحي';MP='خريطة تقريبية'
def Sc(i,layers,cap=(),tag=DR,cam='({z:1,x:540,y:960})',**k):
    a=LEAD if i==1 else GAP/2;L=a+dur[str(i)]+(TAIL if i==11 else GAP/2);caps=[dict(t=tag,a=.25,b=L-.15,tag=1)] if isinstance(tag,str) else [dict(t=t,a=x,b=min(y,L-.1),tag=1) for t,x,y in tag]
    caps+=[dict(t=t,a=x,b=min(y,L-.1),**(o[0] if o else {})) for t,x,y,*o in cap]
    return dict(id=i,lines=[(str(i),a)],tail=TAIL if i==11 else GAP/2,cam=cam,layers=layers+[A.shade(.8)],look=LOOK,font='Amiri',tfont='ArefRuqaa',suby=1500,caps=caps,**k)
def join(name,a,cut,b):
    """One sequence made of two shots: a until frame cut, then b."""
    q=f'{D}/build/seq/{name}';os.makedirs(q,exist_ok=True)
    for f in os.listdir(q):os.unlink(f'{q}/{f}')   # only links made here
    for k in range(cut+len(os.listdir(f'{D}/build/seq/{b}'))):os.symlink(f'../{a}/{k+1:04d}.jpg' if k<cut else f'../{b}/{k-cut+1:04d}.jpg',f'{q}/{k+1:04d}.jpg')
C6,C8,CUT=4.45,2.35,4.3
if __name__=='__main__':join('s6','tooth',round(C6*24),'paths');join('s8','jaw',round(C8*24),'push')
Q,M=A.Seq,A.motes
S=[
 Sc(1,[Q('gully'),M(34,18,-8,'#ffe2b8',3)],[('حضرموت · 2004',.9,4.2)],fi=26,title='طبقات اليمن  ·  الحلقة الثانية',main='حلقةُ الجماجم',ty=430,tsub=540,tsize=128,tin=4.7,tout=dur['1']+.95),
 Sc(2,[Q('map3')],[('وادي صنا · حضرموت',1.5,9)],MP),
 Sc(3,[Q('ring'),M(40,16,-14,'#ffd9a0',3)],[('نحو 4400 ق.م',.8,12)]),
 Sc(4,[Q('valley'),M(30,14,-8,'#fff0c8',3)],[('وادٍ أكثر خضرة',.6,9)]),
 Sc(5,[Q('top'),M(24,10,-8,'#ffd9a0',3)],[('أبقارٌ مسنّة · إناث غالبًا',.6,4.4,dict(size=74)),('ثورٌ على الأرجح',5.6,14)],SH),
 Sc(6,[Q('s6')],[('ما تحفظه الأسنان',.6,C6-.2,dict(y=350)),('أربع مناطق على الأقل',C6+.3,14)],[(SH,.25,C6-.1),('مسارات تخيّلية',C6+.1,14)]),
 Sc(7,[Q('camp'),M(46,10,-46,'#ffb45a',4)],[('لقاءٌ ووليمة · تفسير الباحثين',.7,14,dict(size=72))]),
 Sc(8,[Q('s8')],[('غُرست في الطين معًا',C8+.3,14)],[(SH,.25,C8-.1),(DR,C8+.1,14)]),
 Sc(9,[Q('night'),M(30,8,-10,'#a9c4ff',3)],[('لماذا؟ لا نعلم يقينًا',.4,3.6)]),
 Sc(10,[A.Ph('dry','({x:24-40*q})'),*A.Person('z',540,900,1.62,None,look=2,down=6,sway=.8),A.Ph('last',f'({{o:t>{CUT}?1:0,s:1.0+.05*(t-{CUT})/4,y:-20}})'),M(34,22,-12,'#ffe0b0',3)],[('أثرٌ بلا كتابة',CUT+.4,14)],[('اليوم',.25,CUT-.1),(DR,CUT+.1,14)],cam='({z:1.03+.03*q,x:540,y:950})'),
 Sc(11,[Q('houses'),M(30,16,-8,'#ffe0b0',3)],[('الحلقة القادمة: قرى المرتفعات',2.2,14,dict(size=74,y=345))],fo=30),
]
if __name__=='__main__':
    write(E,S,SUB,'طبقات اليمن  ·  الحلقة الثانية');tl=json.load(open(E+'/build/timeline.json'));T=tl[-1]['start']+tl[-1]['dur'];assert T<=90,T
    F={x['id']:x['n'] for x in json.load(open(E+'/build/film.json'))}
    for s in S:
        for l in s['layers']:
            if 'seq' in l:
                n=len(os.listdir(f"{D}/build/seq/{l['seq']}")) if os.path.isdir(f"{D}/build/seq/{l['seq']}") else 0;print(s['id'],l['seq'],'needs',F[s['id']],'has',n,'' if n>=F[s['id']] else '<-- short')
