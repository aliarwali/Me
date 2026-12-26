"""Episode 2 «الوليمة الكبرى»: edit, titles and subtitles. Pictures are painted locally, set in motion locally (../brand/paint), then cut here."""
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
SUB={'1':'في اليمن، إذا جاء الضيوف، / اجتمع الجميع|حول طعامٍ واحد.',
'2':'حكاية اليوم: / وليمةٌ كبيرةٌ في حضرموت، / قبل أكثر من|ستة آلاف سنة.',
'3':'كان الوادي أخضر، / وعاش فيه رعاةٌ|مع أبقارهم.',
'4':'لكنّهم كانوا متفرّقين. / كلّ جماعةٍ تبحث|عن العشب والماء.',
'5':'وفي يومٍ من الأيام، / التقوا في وادي صنا. / هكذا يظنّ الباحثون.',
'6':'ذبحوا من أبقارهم، / وأكلوا معًا على الأرجح.',
'7':'ثم صنعوا شيئًا عجيبًا. / غرسوا في الطين|نحو أربعين رأسًا / من رؤوس الأبقار، / في حلقةٍ واحدة.',
'8':'ماذا تعني الحلقة؟ / لا نعلم يقينًا. / ربما كانت عهدًا: / نحن معًا، / والمرعى لنا جميعًا.',
'9':'ثم غطّاها التراب. / وبعد آلاف السنين،|كشفها السيل، / ووجدها الباحثون.',
'10':'تغيّر الزمن،|وبقي المعنى: / الطعام يجمع الناس.',
'12':'ولعلّ هذا ما تقوله لنا|الوليمة الكبرى.',
'11':'في الحلقة القادمة: / قرًى من حجرٍ|فوق الجبال.'}
bare=lambda s:''.join(re.sub('[\u064b-\u0652\u0670]','',s).replace('|',' ').replace('/',' ').split())
for i,x in N:assert bare(SUB[i])==bare(x),(i,bare(SUB[i]),bare(x))
def at(i,word):
    """Approximate second at which a word of line i is spoken, from the share of letters before it."""
    x=bare(dict(N)[i]);return dur[i]*x.index(bare(word))/len(x)
LOOK=dict(bloom=.22,grain=.05);DR='رسم تخيّلي';G=.32
def Sc(k,line,layers,caps=(),tag=DR,pre=G,post=G,d=None,**o):
    L=d or pre+dur[line]+post;c=[dict(t=tag,a=.2,b=L-.1,tag=1)] if isinstance(tag,str) else [dict(t=t,a=x,b=min(y,L-.1),tag=1) for t,x,y in tag or ()]
    c+=[dict(dict(t=t,a=x,b=min(y,L-.1),plate=1),**(z[0] if z else {})) for t,x,y,*z in caps]
    return dict(id=k,lines=[(line,pre)] if line else [],tail=post,cam=o.pop('cam','({z:1,x:540,y:960})'),layers=layers+[A.shade(o.pop('dark',.7))],look=LOOK,font='Amiri',tfont='ArefRuqaa',suby=1500,caps=c,**({'dur':d} if d else {}),**o)
Q=lambda n:dict(seq=n);M=A.motes
Cut=lambda n,sec:f'{n}@{sec:.3f}'   # joined sequences, see clips.py
S7=at('7','غَرَسوا')+G-.15;S8=at('8','رُبَّما')+G-.1;S9=at('9','وَبَعْدَ')+G-.1;S9b=at('9','وَوَجَدَها')+G-.1;S10=at('10','الطَّعامُ')+G-.1
LOGO=4.6;OUT=5.0
S=[
 Sc(1,'1',[Q('s1')],tag='اليوم',pre=.7,post=.55,fi=18),
 Sc(2,None,[Q('s2'),M(40,8,-22,'#ffd98a',4),dict(logo={'x':540},t0=.15)],tag=None,d=LOGO,dark=.3),
 Sc(3,'2',[Q('s3'),M(40,14,-40,'#ffb45a',4)],[('حضرموت · قبل أكثر من 6000 سنة',1.9,20,dict(y=620,size=66,plate=0))],pre=.45,post=1.0,title='حكايةُ اليوم',main='الوليمةُ الكبرى',ty=490,tsub=280,tsize=150,tin=.35,tout=99),
 Sc(4,'3',[Q('s4'),M(24,14,-8,'#fff0c8',3)],post=.55),
 Sc(5,'4',[Q('s5'),M(40,60,-6,'#ffe2b0',3)],post=.4),
 Sc(6,'5',[Q('s6'),M(20,12,-8,'#fff0c8',3)],[('وادي صنا · حضرموت',at('5','الْتَقَوْا')+G,at('5','هَكَذا')+G),('رأي الباحثين',at('5','هَكَذا')+G+.1,20,dict(size=78))],post=.4),
 Sc(7,'6',[Q('s7'),M(56,10,-70,'#ffb45a',4)],[('وليمةٌ كبيرة · على الأرجح',at('6','وَأَكَلوا')+G,20,dict(size=76))],post=.9),
 Sc(8,'7',[Q('s8'),M(24,12,-10,'#ffd9a0',3)],[('نحو 40 رأسًا',at('7','نَحْوَ')+G,20)],post=.7),
 Sc(9,'8',[Q('s9'),M(26,8,-10,'#b9ccff',3)],[('ماذا تعني الحلقة؟',.3,at('8','لا')+G-.05,dict(y=480)),('ربما: عهدٌ بين الناس',S8+.2,20,dict(size=76))],post=.6),
 Sc(10,'9',[Q('s10')],[('وُجدت سنة 2004',S9b+.1,20)],post=.6),
 Sc(11,'10',[Q('s11')],[('الطعام يجمع الناس',S10+.3,20,dict(y=185))],tag='اليوم',post=.55),
 Sc(12,'12',[Q('s12')],tag='اليوم',pre=.35,post=.95),
 Sc(13,'11',[Q('s13'),M(20,16,-8,'#ffe9c0',3)],[('الحلقة القادمة: قرى الجبال',.8,20,dict(size=78))],post=.5),
 Sc(14,None,[Q('s14'),M(40,8,-22,'#ffd98a',4),dict(logo={'x':540,'tag':'القادمة: قرى الجبال'},t0=.1)],tag=None,d=OUT,dark=.3,fo=22),
]
# which moving pictures each shot uses: (clip, end second or None). clips.py turns this into build/seq/sN
USE={1:[('table',None)],2:[('glow',None)],3:[('epic',None)],4:[('valley',None)],5:[('alone',None)],6:[('meet',None)],7:[('feast',None)],8:[('place',S7),('ring',None)],9:[('why',S8),('hands',None)],10:[('bury',S9),('flood',S9b),('dig',None)],11:[('top',None)],12:[('zain',None)],13:[('villages',None)],14:[('glow',None)]}
if __name__=='__main__':
    write(E,S,SUB,'حكايةُ اليوم');tl=json.load(open(E+'/build/timeline.json'));T=tl[-1]['start']+tl[-1]['dur'];print('total',round(T,2));assert T<=90,T
    F={x['id']:x['n'] for x in json.load(open(E+'/build/film.json'))};p=[]
    for k,u in USE.items():
        a=0
        for c,b in u:
            e=min(F[k],round(b*24)) if b else F[k];p.append((k,c,a,e-a));a=e
    json.dump(p,open(E+'/build/use.json','w'));print(p)
