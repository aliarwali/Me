"""Writes subtitles.srt and the Arabic dossier of episode 2 from the finished edit. Usage: build.py OUT_DIR (after scenes.py)"""
import sys,os,re,json,html
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D);O=sys.argv[1];os.makedirs(O,exist_ok=True)
from lines import N
film=json.load(open(D+'/build/ep/build/film.json'));TL=json.load(open(D+'/build/ep/build/timeline.json'));NT=dict(N)
T=lambda x:'%02d:%02d:%02d,%03d'%(x//3600,x//60%60,x%60,int(x%1*1000));L=[]
for s,t in zip(film,TL):L+=[[t['start']+u['a'],t['start']+u['b'],u['t'].replace('|',' ')] for u in s['subs']]
for a,b in zip(L,L[1:]):a[1]=min(a[1],b[0])
open(O+'/subtitles.srt','w').write('\n'.join(f'{i}\n{T(a)} --> {T(b)}\n{x}\n' for i,(a,b,x) in enumerate(L,1)))
plain=lambda s:''.join(c for c in s if not('\u064b'<=c<='\u0652' and c not in '\u064b\u064c\u064d\u064f\u0651') and c!='\u0670');e=html.escape;mm=lambda s:'%d:%04.1f'%(s//60,s%60)
SC=[
('تجويف جافّ في وادٍ حضرمي في الحاضر. جماجم بلا قرون تبرز من جدار ترابي نحتته السيول.','حضرموت · 2004 | حلقةُ الجماجم','عثر فريق المسح على الجماجم سنة 2004 وهي تنجرف من مجرى صغير، ونُقّب الموقع سنة 2005. رُسمت بلا قرون لأن القرون لم تبقَ.'),
('خريطة تضاريس تقترب من هضاب حضرموت.','وادي صنا · حضرموت','بلا حدود. النقطة تقريبية: لم أجد إحداثيات منشورة.'),
('الحلقة كاملة عند الغروب: قرون متشابكة، ثم ترتفع الكاميرا فيظهر الشكل البيضوي.','نحو 4400 ق.م','العدد «نحو 40» كما في الدراسة. البيضوي بحجم المنصة الحجرية المجاورة (نحو 2 × 2.5 م)، بفجوة غربية وصفٍّ ثانٍ جزئي شرقًا. شكل القرون غير معروف.'),
('وادٍ مخضرّ بعد المطر، قطيع ورعاة يمشون معه.','وادٍ أكثر خضرة','الخضرة من ملخص دراسة نباتية. الملابس واللون والنبات تخيّل.'),
('الحلقة من الأعلى، ثم تنزل الكاميرا إلى الجمجمة الوسطى.','أبقارٌ مسنّة · إناث غالبًا | ثورٌ على الأرجح','الجنس من قياس نصف الجماجم تقريبًا. الجمجمة 39 في الوسط أعرض من غيرها، «وعلى الأرجح ذكر».'),
('سنّ بقرة تضيء فيه أربع طبقات نموّ، ثم أربعة مسارات ملوّنة تلتقي في نقطة.','ما تحفظه الأسنان | أربع مناطق على الأقل','«أربعة مواضع على الأقل خارج وادي صنا» بحسب نظائر الأسنان. المسارات والألوان تخيّلية: المواضع نفسها غير معروفة.'),
('أمسية: نيران متباعدة وجماعات جالسة وواقفة.','لقاءٌ ووليمة · تفسير الباحثين','الاجتماع والوليمة تفسير لا مشاهدة. لم تُعثر على بقية العظام في الموقع. النيران بعيدة عن الحلقة لأن الجماجم بلا أثر حرق.'),
('يُفصل الفك السفلي عن الجمجمة، ثم تُغرس الجماجم واحدةً بعد أخرى في طين رطب.','غُرست في الطين معًا','نزع الفك والغرس في طين لين دفعةً واحدة من التقرير. لا نُظهر الذبح.'),
('ساعة زرقاء: ظلال بشرية واقفة خلف الحلقة.','لماذا؟ لا نعلم يقينًا','الغرض مجهول. توثيق الروابط والتفاوض على المراعي تفسير الباحثين.'),
('زين اليوم في وادٍ جاف، ثم الحلقة.','أثرٌ بلا كتابة','زين مضيف معاصر صامت، لا شخصية تاريخية.'),
('بيوت حجرية بيضوية على مدرّجات جبلية عند الفجر.','الحلقة القادمة: قرى المرتفعات','تمهيد. الشكل العام من أوصاف مواقع العصر البرونزي، والتفاصيل تخيّل.')]
STY='cinematic stylised 3D, warm low sun, muted ochre, wet brown mud, soft haze, vertical 9:16, lower quarter calm for subtitles'
PR=[('Present-day dry gully in a Hadramawt canyon; weathered hornless cattle skulls, nose down, eroding from a silty bank one metre high. Slow sideways push-in.','no horns, no complete skeletons, no digging tools, no people'),
('','خريطة لا رسم مولَّد: تضاريس بلا حدود ولا أعلام.'),
('Oval ring of about forty cattle skulls set nose down in wet mud, foreheads facing inward, horns up and interlocking, small gap in the west, one broader skull in the centre, dusk, limestone cliffs, about 4400 BC. Crane up from horn level.','no wall-mounted skulls, no blood, no fire inside the ring, no buildings, no zebu hump'),
('Green wadi floor after rain, long-horned humpless cattle, a few herders in plain hide wraps walking behind them, layered cliffs. Slow push.','no camels, no saddles, no woven patterned cloth, no villages, no metal'),
('Top-down view of the skull ring, then descent to the single broad skull in the centre. Smooth crane down.','no symbols drawn on the ground, no altar'),
('Single cattle molar on a dark ground, four growth bands glow one after another; then four small herds cross a relief landscape along coloured dotted trails to one point.','no place names, no exact routes, no modern roads'),
('Evening gathering on a wadi floor: separate small fires, people in plain hide wraps sitting and standing, seen from a distance. Slow push.','no readable faces, no slaughter shown, no tents, no pottery, no camels'),
('A lower jaw separates from a cattle skull; then skulls press one after another into soft wet mud. Low static camera.','no gore, no tools with metal'),
('Blue hour, still human silhouettes standing behind the skull ring. Slow pull back.','no masks, no priest costume, no raised weapons, no glowing magic'),
('Present day: Zain stands silently in a dry canyon; cut to the ring.','no ancient costume, no picking up objects'),
('Low oval dry-stone houses on terraced highland slopes at dawn, third millennium BC. Slow rise.','no tower houses, no minarets, no mud-brick towers, no palaces')]
S_={'M':('Martin & Roe 2020، الفصل 11 في Landscape History of Hadramawt','https://discovery.ucl.ac.uk/id/eprint/10106173/','قرأت المقدمة وعرض الموقع والمناقشة والخاتمة. المصدر الأساسي للحلقة.'),
'K':('Kennedy et al. 2023، PLOS ONE (مستطيل حجري شرق العلا)','https://pmc.ncbi.nlm.nih.gov/articles/PMC10016714/','قرأت المقاطع التي تتناول وادي صنا، ومنها التأريخ.'),
'G':('Groucutt et al. 2020، The Holocene','https://pmc.ncbi.nlm.nih.gov/articles/PMC7575307','قرأت المقاطع المتعلقة.'),
'H':('Henton et al. 2014، Journal of Anthropological Archaeology 33','https://www.sciencedirect.com/science/article/abs/pii/S0278416513000767','لم أفتح الورقة. نتائجها منقولة عن Martin & Roe.'),
'Y':('دراسة جحور الوبر، Journal of Biogeography','https://onlinelibrary.wiley.com/doi/full/10.1111/jbi.14226','عبر ملخص البحث فقط.'),
'D':('مواقع العصر البرونزي في ذمار وخولان','https://hal.archives-ouvertes.fr/hal-02192833','عبر ملخصات البحث فقط. تُدرس قبل الحلقة 3.')}
CL=[('نحو 40 جمجمة، 35 منها صالحة للدراسة، في حلقة بيضوية','ثابت. مصادر أخرى تقول 42، لكن المنقّبين يقولون إن العدّ الدقيق مستحيل لأن المجرى جرف بعضها','M'),
('العمر نحو 4400 ق.م','ثابت تقريبًا. حدّ أقدم 4457–4263 ق.م في مصدر، و6526–6123 قبل الحاضر في آخر','K'),
('أبقار بالغة أكثرها مسنّ، إناث على الأرجح، والوسطى ذكر على الأرجح','مُرجَّح من القياسات','M'),
('رعت في أربعة مواضع على الأقل، وتشابه غذاؤها في الأسابيع الأخيرة','نتيجة تحليل، منقولة','H'),
('اجتماع جماعات ووليمة','تفسير الباحثين. رقم «آلاف المشاركين» المتداول تقدير خلافي، فلم أستعمله','M'),
('نُزعت الفكوك السفلى، وغُرست الجماجم في طين لين دفعةً واحدة','ثابت بحسب التنقيب','M'),
('توثيق الروابط والتفاوض على المراعي','تفسير، والنص يقول «ربما»','M'),
('الوادي أكثر خضرة من اليوم','مدعوم بملخص دراسة نباتية','Y'),
('بيوت حجرية في المرتفعات بعد أكثر من ألف سنة','ثابت إجمالًا: قرى من مطلع الألف الثالث ق.م','D')]
W_=sum(len(x.split()) for _,x in N);total=TL[-1]['start']+TL[-1]['dur'];css=re.search(r'<style>.*?</style>',open(D+'/../ep01/template.html').read(),re.S).group(0)
board=''.join(f'<article><div class="tm" dir="ltr">{mm(t["start"])} – {mm(t["start"]+t["dur"])}</div><p class="nar">{plain(NT[str(i+1)])}</p><dl><dt>الصورة</dt><dd>{e(v)}</dd><dt>على الشاشة</dt><dd>{e(s)}</dd><dt>الدقة</dt><dd>{e(n)}</dd></dl></article>' for i,(t,(v,s,n)) in enumerate(zip(TL,SC)))
prm=''.join(f'<article><b>المشهد {i}</b>'+(f'<div class="en" dir="ltr" lang="en"><p>{e(p)}</p><p><b>Style:</b> {STY}</p><p><b>Exclude:</b> {e(x)}</p></div>' if p else f'<p>{e(x)}</p>')+'</article>' for i,(p,x) in enumerate(PR,1))
doc=f'''<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>طبقات اليمن – الحلقة الثانية</title>{css}</head><body><main>
<h1>حلقةُ الجماجم</h1><p class="d">طبقات اليمن، الحلقة الثانية</p>
<h2>1. هوية الحلقة</h2><dl><dt>الرقم</dt><dd>2</dd><dt>الفترة</dt><dd>العصر الحجري الحديث، نحو 4400 ق.م</dd><dt>السؤال</dt><dd>لماذا غرس رعاة وادي صنا نحو أربعين جمجمة بقر في حلقة؟</dd><dt>الوعد</dt><dd>نقرأ من العظام والأسنان ما يمكن معرفته عن لقاءٍ قديم، ونقول بوضوح أين يتوقف الدليل.</dd></dl>
<h2>2. النص النهائي</h2><div class="script">{''.join('<p>'+plain(x)+'</p>' for _,x in N)}</div><p class="d">{W_} كلمة. المدة المقيسة للفيديو {total:.1f} ثانية. النص أقصر من 160 كلمة عمدًا، ليبقى الإلقاء هادئًا تحت 90 ثانية.</p>
<h2>3. المشاهد الموقوتة</h2>{board}
<h2>4. أوصاف الصور بالإنجليزية</h2>{prm}
<h2>5. الإنتاج المجاني</h2><ul><li>المشاهد: نماذج مكتوبة بالكود ومُخرجة في Blender. لا صور جاهزة.</li><li>الراوي: صوت مولَّد محليًا بنموذج Chatterbox (رخصة MIT).</li><li>المؤثرات والموسيقى: مصنوعة بالكود لهذه الحلقة.</li><li>التجميع: ffmpeg. الترجمة في ملف subtitles.srt.</li><li>تفاصيل الرخص في ASSETS.md داخل مجلد الحلقة.</li><li>يبقى للبشر: سماع النطق، ومراجعة مختص بآثار حضرموت قبل النشر.</li></ul>
<h2>6. المصادر والتدقيق</h2>{''.join(f'<article><b>{e(c)}</b><br>{e(v)}<br><a href="{S_[k][1]}">{S_[k][0].split("،")[0]}</a></article>' for c,v,k in CL)}<ul>{''.join(f'<li><a href="{u}">{e(n)}</a><br><span class="d">{e(x)}</span></li>' for n,u,x in S_.values())}</ul>
<p><b>لم يُحسم:</b></p><ul><li>الكتابة العربية لاسم الموقع (Shiʿb Kheshiya) لم أجدها في مصدر عربي، فذكرت وادي صنا فقط.</li><li>الفصل 10، وهو تقرير التنقيب نفسه، لم أصل إليه.</li><li>الموسم: دراسة الأسنان ترجّح أواخر الصيف بعد الأمطار، وتقرير الغرس يرجّح الشتاء. لذلك لم أذكر موسمًا.</li></ul>
<h2>7. الاستمرارية</h2><ul><li><b>قبلها:</b> «شظيةٌ في وادي سُردُد»، نحو 55 ألف سنة. ختمت بعودة المطر ودخول الماشية.</li><li><b>بعدها:</b> «قرى المرتفعات»، من الألف الثالث ق.م.</li><li><b>تصحيح:</b> خريطة السلسلة ذكرت 42 جمجمة. الرقم المعتمد الآن «نحو 40».</li><li><b>البصري:</b> عبارة «رسم تخيّلي» على كل إعادة بناء، وملابس الرعاة لفائف جلد بلا زخرفة، وزين في الحاضر فقط.</li></ul></main></body></html>'''
open(O+'/dossier.html','w').write(doc);print(W_,'words',round(total,2),'s',len(L),'subtitles')
