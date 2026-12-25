"""Documentary episode 1: edit, captions and subtitles. 3D shots come from world1.py via render.sh.
Every reconstructed picture carries a small label; maps have no modern borders and approximate points."""
import sys,os,re,json,wave,subprocess
D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[D,D+'/../../asaad',D+'/../..',D+'/../../yemen']
import film
from film import write,Rain
from importlib.util import spec_from_file_location,module_from_spec
_s=spec_from_file_location('asaad_scenes',D+'/../../asaad/scenes.py');A=module_from_spec(_s);_s.loader.exec_module(A);A.D=D   # reuse its painted people and layers; stills from this folder
from lines import N
LEAD,GAP,TAIL,TEMPO=.8,.45,1.5,1.04
os.makedirs(D+'/build/ep/audio',exist_ok=True);dur={}
for i,_ in N:
    o=f'{D}/build/ep/audio/{i}.wav';subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{D}/audio/{i}.wav','-af',f'atempo={TEMPO}','-ar','44100','-ac','1','-c:a','pcm_s16le',o],check=True)
    with wave.open(o) as w:dur[i]=w.getnframes()/w.getframerate()
# '/' = next subtitle, '|' = line break; wording identical to lines.py (checked below)
SUB={'1':'قبل نحو خمسةٍ وخمسين|ألف سنة، / في غرب اليمن الحالي، / ضرب أحدهم|حجرًا بحجر. / رحل، وبقيت الشظايا.',
'2':'المكان: شعبة دِحية، / في وادي سُردُد، / بين المرتفعات|وسهل تهامة.',
'3':'كيف عرفنا عمرها؟ / من الرواسب نفسها. / فحبّاتها|تختزن أثر الزمن، / منذ آخر مرة|لامسها الضوء.',
'4':'كانت الأدوات|نصالًا طويلة / ورؤوسًا مدبّبة، / من صخرٍ بركانيٍّ محلّي.',
'5':'وحين جمع الباحثون القطع، / طابق بعضها بعضًا، / كأجزاء لغزٍ واحد. / لقد كُسرت|قرب هذا المكان.',
'6':'كان المناخ شبه جافّ. / ومع ذلك|طوّر الناس هنا، / بحسب الباحثين، / تقليدًا محليًّا|في صناعة الحجر.',
'7':'فمن هم؟ لا نعرف. / ربما من نوعنا،|الإنسان العاقل، / وربما من النياندرتال. / فالحجر يخبرنا|كيف عملوا، / لا مَن كانوا.',
'8':'لكنّ عظمة إصبعٍ|من صحراء النفود، / تدلّ على أن نوعنا|بلغ شمال الجزيرة، / قبل أكثر من خمسةٍ|وثمانين ألف سنة.',
'9':'وفي كهف القُزة|بحضرموت، / أدواتٌ قد تكون|أقدم بكثير، / لكنّ تفسيرها|ما زال موضع نقاش.',
'10':'هكذا يبدأ تاريخ اليمن: / لا بملكٍ ولا بمدينة، / بل بشظية حجر، / وسؤالٍ مفتوح.',
'11':'وبعد عشرات|آلاف السنين، / سيعود المطر، / وتدخل الماشية|وديان حضرموت.'}
bare=lambda s:''.join(re.sub('[\u064b-\u0652\u0670]','',s).replace('|',' ').replace('/',' ').split())
for i,x in N:assert bare(SUB[i])==bare(x),i
LOOK=dict(bloom=.32,grain=.09);DR='رسم تخيّلي';SH='شكل توضيحي';MP='خريطة تقريبية'
def Sc(i,layers,cap=(),tag=DR,cam='({z:1,x:540,y:960})',**k):
    a=LEAD if i==1 else GAP/2;L=a+dur[str(i)]+(TAIL if i==11 else GAP/2);caps=[dict(t=tag,a=.25,b=L-.15,tag=1)] if isinstance(tag,str) else [dict(t=t,a=x,b=min(y,L-.1),tag=1) for t,x,y in tag]
    caps+=[dict(t=t,a=x,b=min(y,L-.1),**(o[0] if o else {})) for t,x,y,*o in cap]
    return dict(id=i,lines=[(str(i),a)],tail=TAIL if i==11 else GAP/2,cam=cam,layers=layers+[A.shade(.8)],look=LOOK,font='Amiri',tfont='ArefRuqaa',suby=1500,caps=caps,**k)
Q,M=A.Seq,A.motes
CUT=4.6   # scene 10 cuts from the boy to the flake
S=[
 Sc(1,[Q('knap'),M(40,22,-14,'#ffd9a0',3)],[('قبل نحو 55,000 سنة',1.0,4.6)],fi=26,title='طبقات اليمن  ·  الحلقة الأولى',main='شظيةٌ في وادي سُردُد',ty=430,tsub=540,tsize=112,tin=7.0,tout=9.9),
 Sc(2,[Q('map1')],[('شعبة دِحية · وادي سُردُد',1.7,9)],MP),
 Sc(3,[Q('strata'),M(24,8,6,'#ffd9a0',3)],[('التأريخ الضوئي للرواسب',1.6,9)],'رسم توضيحي'),
 Sc(4,[Q('tools'),M(30,10,-12,'#c9b8a0',3)],[('نِصال ورؤوس مدبّبة',.9,9)],SH),
 Sc(5,[Q('refit'),M(24,16,-10,'#ffd9a0',3)],[('إعادة تركيب الشظايا',.9,9)],SH),
 Sc(6,[Q('basin'),M(60,60,-8,'#ffcf9a',3)],[('مناخ شبه جاف',.6,5.4)]),
 Sc(7,[Q('who'),M(40,14,-6,'#ffffff',3)],[('من صنعها؟ لا نعرف',.5,4.4)]),
 Sc(8,[Q('s8')],[('النفود · أكثر من 85,000 سنة',4.6,12,dict(size=74))],[(SH,.2,3.5),(MP,3.8,12)]),
 Sc(9,[Q('cave'),M(36,14,-8,'#ffe2b8',3)],[('كهف القُزة · تفسير محلّ نقاش',.6,12,dict(size=72))]),
 Sc(10,[A.Ph('today','({x:24-40*q})'),*A.Person('z',540,900,1.62,None,look=2,down=6,sway=.8),A.Ph('stone',f'({{o:t>{CUT}?1:0,s:1.0+.05*(t-{CUT})/4,y:-20}})'),M(34,26,-14,'#ffe0b0',3)],[('تاريخٌ يبدأ بسؤال',CUT+.5,12)],cam='({z:1.03+.03*q,x:540,y:950})'),
 Sc(11,[Q('rain'),Rain(150,(-60,-60,1140,1980),None,1700,2.2)],[('الحلقة القادمة: حلقةُ الجماجم',2.6,12,dict(size=74))],fo=30),
]
for l in S[-1]['layers']:
    if 'rain' in l:l.update(col='#c9d6da',slant=.12)
if __name__=='__main__':
    E=D+'/build/ep';write(E,S,SUB,'طبقات اليمن  ·  الحلقة الأولى');tl=json.load(open(E+'/build/timeline.json'));T=tl[-1]['start']+tl[-1]['dur'];assert T<=90,T
