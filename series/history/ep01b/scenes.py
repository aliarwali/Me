"""Episode 1 «ضربةُ حجر»: edit, titles and subtitles. Pictures are painted locally, set in motion locally (../brand/paint), then cut here."""
import sys,os,re,json,wave,subprocess
D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[D,D+'/../../asaad',D+'/../..',D+'/../../yemen']
from film import write
from importlib.util import spec_from_file_location,module_from_spec
_s=spec_from_file_location('asaad_scenes',D+'/../../asaad/scenes.py');A=module_from_spec(_s);_s.loader.exec_module(A);A.D=D
from lines import N
E=D+'/build/ep';os.makedirs(E+'/audio',exist_ok=True);os.makedirs(E+'/build',exist_ok=True);dur={}
for a,b in((E+'/fonts','../../fonts'),(E+'/build/seq','../../seq')):os.path.lexists(a) or os.symlink(b,a)
for i,_ in N:
    o=f'{E}/audio/{i}.wav';subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{D}/audio/{i}.wav','-ar','44100','-ac','1','-c:a','pcm_s16le',o],check=True)
    with wave.open(o) as w:dur[i]=w.getnframes()/w.getframerate()
# '/' = next subtitle, '|' = line break; the wording must equal lines.py (checked below)
SUB={'1':'في اليمن، يتعلّم الصغير|الصنعة من يد الكبير.',
'2':'حكاية اليوم: / ضربةُ حجر. / في غرب اليمن، / قبل نحو خمسةٍ|وخمسين ألف سنة.',
'3':'كانت الأرض جافّة. / ومع ذلك، عاش الناس هنا، / في وادي سُردُد.',
'4':'لكن، لم يكن عندهم|حديدٌ ولا سكّين. / فكيف يقطعون؟',
'5':'كان الجواب|تحت أقدامهم: / حجرٌ من|صخور البراكين.',
'6':'ضربوا حجرًا بحجر. / فطارت شظيّةٌ طويلة، / حادّةٌ كالسكّين!',
'7':'وربما جلس الصغار|حول الكبار، / ينظرون ويتعلّمون.',
'8':'ثم رحلوا، / وغطّى الترابُ أدواتهم.',
'9':'وبعد زمنٍ طويل، / وجد الباحثون|آلاف القطع. / وجمعوا بعضها،|كقطع اللغز.',
'10':'من كانوا؟ / لا نعلم يقينًا. / لكنّ ضربتهم|ما زالت في الحجر.',
'11':'تغيّر الزمن،|وبقي المعنى: / العلم ينتقل|من يدٍ إلى يد.',
'12':'ولعلّ هذا ما تقوله لنا|ضربةُ حجر.',
'13':'في الحلقة القادمة: / الوليمةُ الكبرى.'}
bare=lambda s:''.join(re.sub('[\u064b-\u0652\u0670]','',s).replace('|',' ').replace('/',' ').split())
for i,x in N:assert bare(SUB[i])==bare(x),(i,bare(SUB[i]),bare(x))
def at(i,word):
    """Approximate second at which a word of line i is spoken, from the share of letters before it."""
    x=bare(dict(N)[i]);return dur[i]*x.index(bare(word))/len(x)
LOOK=dict(bloom=.22,grain=.05);DR='رسم تخيّلي';G=.32
def Sc(k,line,layers,caps=(),tag=DR,pre=G,post=G,d=None,**o):
    L=d or pre+dur[line]+post;c=[dict(t=tag,a=.2,b=L-.1,tag=1)] if isinstance(tag,str) else [dict(t=t,a=x,b=min(y,L-.1),tag=1) for t,x,y in tag or ()]
    c+=[dict(dict(t=t,a=x,b=min(y,L-.1),plate=1),**(z[0] if z else {})) for t,x,y,*z in caps]
    return dict(id=k,lines=[(line,pre)] if line else [],tail=post,cam=o.pop('cam','({z:1,x:540,y:960})'),layers=layers+[A.shade(o.pop('dark',.7))],look=LOOK,font='Amiri',tfont='ArefRuqaa',suby=o.pop('suby',1500),caps=c,**({'dur':d} if d else {}),**o)
Q=lambda n:dict(seq=n);M=A.motes
Cut=lambda n,sec:f'{n}@{sec:.3f}'   # joined sequences, see clips.py
S6=at('6','فَطارَتْ')+G-.12;S9=at('9','وَجَمَعوا')+G-.12;S11=at('11','العِلْمُ')+G-.3
HIT=1.05   # second in shot 7 at which stone meets stone (see sound.py)
LOGO=4.6;OUT=5.0
S=[
 Sc(1,'1',[Q('s1'),M(24,12,-10,'#ffe2b0',3)],suby=970,tag='اليوم',pre=.8,post=.75,fi=18),
 Sc(2,None,[Q('s2'),M(40,8,-22,'#ffd98a',4),dict(logo={'x':540},t0=.15)],tag=None,d=LOGO,dark=.3),
 Sc(3,'2',[Q('s3'),M(40,14,-14,'#ffd9a0',4)],[('غرب اليمن · قبل نحو 55 ألف سنة',1.9,20,dict(y=620,size=66,plate=0))],pre=.45,post=.9,title='حكايةُ اليوم',main='ضربةُ حجر',ty=490,tsub=280,tsize=170,tin=.35,tout=99),
 Sc(4,'3',[Q('s4'),M(24,14,-8,'#fff0c8',3)],[('وادي سُردُد',at('3','في')+G,20)],post=1.0),
 Sc(5,'4',[Q('s5'),M(30,20,-6,'#ffe2b0',3)],[('كيف يقطعون؟',at('4','فَكَيْفَ')+G,20)],suby=1720,post=.75),
 Sc(6,'5',[Q('s6'),M(20,12,-8,'#fff0c8',3)],[('حجرٌ بركانيّ',at('5','حَجَرٌ')+G,20,dict(y=1250))],post=1.0),
 Sc(7,'6',[Q('s7'),M(56,24,-20,'#ffd08a',4)],[('حادّةٌ كالسكّين!',at('6','حادَّةٌ')+G,20,dict(x=360))],pre=.5,post=1.4),
 Sc(8,'7',[Q('s8'),M(40,10,-60,'#ffb45a',4)],[('ربما: هكذا تعلّموا',at('7','يَنْظُرونَ')+G,20)],post=1.3),
 Sc(9,'8',[Q('s9'),M(50,50,-4,'#ffe2b0',3)],post=1.4),
 Sc(10,'9',[Q('s10')],[('آلاف القطع',at('9','آلافَ')+G-.2,S9),('كقطع اللغز',at('9','كَقِطَعِ')+G,20,dict(y=700))],tag='رسم تخيّلي',post=.8),
 Sc(11,'10',[Q('s11'),M(26,8,-10,'#b9ccff',3)],[('من كانوا؟ لا نعلم',at('10','لا')+G,20,dict(y=560))],post=.8),
 Sc(12,'11',[Q('s12'),M(24,12,-10,'#ffe2b0',3)],[('من يدٍ إلى يد',at('11','يَنْتَقِلُ')+G,20)],tag='اليوم',post=.7),
 Sc(13,'12',[Q('s13')],tag='اليوم',pre=.35,post=1.4),
 Sc(14,'13',[Q('s14'),M(20,16,-8,'#ffe9c0',3)],[('الحلقة القادمة: الوليمة الكبرى',.8,20,dict(size=74))],post=.8),
 Sc(15,None,[Q('s15'),M(40,8,-22,'#ffd98a',4),dict(logo={'x':540,'tag':'القادمة: الوليمة الكبرى'},t0=.1)],tag=None,d=OUT,dark=.3,fo=22),
]
# which moving pictures each shot uses: (clip, end second or None). clips.py turns this into build/seq/sN
USE={1:[('mason',None)],2:[('glow',None)],3:[('epic',None)],4:[('valley',None)],5:[('need',None)],6:[('find',None)],7:[('strike',S6),('blade',None)],8:[('learn',None)],9:[('left',None)],10:[('dig',S9),('puzzle',None)],11:[('who',None)],12:[('masonb',S11),('hand',None)],13:[('zain',None)],14:[('feast2',None)],15:[('glow',None)]}
if __name__=='__main__':
    write(E,S,SUB,'حكايةُ اليوم');tl=json.load(open(E+'/build/timeline.json'));T=tl[-1]['start']+tl[-1]['dur'];print('total',round(T,2));assert T<=90,T
    F={x['id']:x['n'] for x in json.load(open(E+'/build/film.json'))};p=[]
    for k,u in USE.items():
        a=0
        for c,b in u:
            e=min(F[k],round(b*24)) if b else F[k];p.append((k,c,a,e-a));a=e
    json.dump(p,open(E+'/build/use.json','w'));print(p)
