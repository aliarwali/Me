"""Editorial content of the documentary series and episode 1 (used by build.py)."""
NAMES=[('طبقات اليمن','ترشيحي. كل حلقة تكشف طبقةً من الزمن كما يكشفها المنقّب: من الشظية إلى النقش إلى الوثيقة. الاسم يَعِد بالدليل لا بالمديح.'),
('ما أبقاه الأثر','يضع المصدر في المركز: ماذا بقي، وماذا يقول، وأين يصمت.'),
('سيرةُ أرض','الأوسع أفقًا، ويتّسع للناس العاديين كما يتّسع للملوك.')]
CONCEPT='''سلسلة وثائقية قصيرة تروي تاريخ الأرض التي نسميها اليوم اليمن، من أقدم أدلّة الوجود البشري إلى الحاضر. تنطلق كل حلقة من شيءٍ ملموس: حجرٍ أو نقشٍ أو سدٍّ أو رسالةٍ أو كيس بنّ، ثم تسأل سؤالًا واحدًا وتجيب عنه بما يسمح به الدليل. نفرّق بصوتٍ مسموع بين الثابت والتفسير والمختلَف فيه والرواية المتأخرة. وإذا غابت الأسماء تكلّمت المواقع والأدوات، ولا نخترع بطلًا ولا حوارًا. الأرض أوسع من الحدود الحديثة، ولذلك نتتبّع صلاتها بالقرن الأفريقي وشرق الجزيرة والمحيط الهندي.'''
ASSUME=['زين، الشاب الذي اخترته راويًا للسلسلة السابقة، يظهر هنا مضيفًا معاصرًا صامتًا في لقطة الختام فقط. لا يُقدَّم شخصيةً تاريخية، ولا يتكلم داخل الماضي. الصوت للراوي وحده.',
'الشخصيات والرسوم ثنائية الأبعاد كما اخترت، والمجسّمات ثلاثية الأبعاد للأرض والأحجار فقط.',
'الأفلام الأربعة السابقة، ومنها «أسعد الكامل»، كُتبت دراميًا وفيها حوار متخيَّل. لا تطابق معايير هذه السلسلة، فلا تُنشر ضمنها إلا بعد إعادة كتابة.']
# title, period, topic, status: r = read in full, a = abstract or search summary, p = pending
ROAD=[('ما قبل التاريخ',[
('شظيةٌ في وادي سُردُد','نحو 55 ألف سنة قبل الحاضر','أقدم إقامة بشرية مؤرَّخة بوضوح في اليمن، ومن صنع أدواتها؟','a'),
('حلقةُ الجماجم','نحو 6000–4400 ق.م','رعاة وادي صنا في حضرموت، ونحو 40 جمجمة بقر غُرست في حلقة','r'),
('قرى المرتفعات','الألفان الثالث والثاني ق.م','قرى العصر البرونزي في خولان وذمار، وبدايات الزراعة والمدرّجات','a')]),
('ممالك جنوب الجزيرة',[
('رسائل على جريد النخل','من أواخر الألف الثاني ق.م تقريبًا','خط المسند والخط اليومي (الزبور)، وما تكشفه العيدان المكتوبة','a'),
('سبأ: النقش والرواية','نحو القرنين الثامن والسابع ق.م','كرب إل وتر في نقوشه، والفرق بين أثر سبأ وقصة ملكة سبأ','a'),
('كيف سُقيت مأرب؟','من الألف الأول ق.م إلى القرن السادس م','السدّ والواحة، ومن بنى ورمّم ونظّف القنوات','a'),
('ضفّتا البحر الأحمر','مطلع الألف الأول ق.م وما بعده','الصلات بين جنوب الجزيرة ومرتفعات إريتريا وتيغراي','p'),
('تجّار مَعين','النصف الثاني من الألف الأول ق.م تقريبًا','شبكة تجارية تعمل بعيدًا عن وطنها','p'),
('قانون السوق في تمنع','النصف الثاني من الألف الأول ق.م تقريبًا','قتبان ومسلّة السوق: كيف نُظّمت التجارة','p'),
('شبوة وطريق اللبان','من الألف الأول ق.م إلى نحو 300 م','مملكة حضرموت بين الوادي وميناء قنا','p'),
('نساءٌ في النقوش','من الألف الأول ق.م إلى القرون الميلادية الأولى','مانحات ومالكات كما يظهرن في نصوص النذور','p')]),
('حمير والعصور القديمة المتأخرة',[
('صعود حمير','من أواخر القرن الثاني ق.م إلى نحو 300 م','من ظفار إلى حكم معظم جنوب الجزيرة','p'),
('إلهٌ واحد','من أواخر القرن الرابع م','تحوّل النقوش الملكية إلى التوحيد، والخلاف على طبيعته','a'),
('نجران، سنة الأزمة','نحو 518–530 م','الملك يوسف وأكسوم ونجران، مع اختلاف المؤرخين في السنوات','a'),
('نقشُ أبرهة','نحو 535–570 م وما بعدها','ترميم سدّ مأرب، ثم الحكم الساساني','a')]),
('الإسلام والعصور الوسطى',[
('اليمن والإسلام المبكر','القرن السابع م','دخول الإسلام بين الوثيقة والرواية المتأخرة','p'),
('رقوق صنعاء','القرون الأولى للهجرة','مخطوطات الجامع الكبير وما يقوله العلم عنها','p'),
('دولٌ في الجبال والسهول','القرون 9–11 م','بنو زياد وبنو يعفر وبداية الإمامة الزيدية','p'),
('السيدة الحُرّة','نحو 1086–1138 م','أروى بنت أحمد الصليحية، والحكم من جبلة','a'),
('رسائل تجار عدن','القرنان 11–12 م','أوراق الجنيزة: بضائع وسفن وتجار من أديان مختلفة','p'),
('علماء بني رسول','1229–1454 م','التجارة والزراعة والفلك في دولة تعز وزبيد','a'),
('ألوان العامرية','1454–1517 م','بنو طاهر وعمارة رداع وحِرَفيّوها','p')]),
('من العثمانيين إلى الاستعمار',[
('العثمانيون والأئمة','1538–1636 م تقريبًا','الدخول العثماني الأول والدولة القاسمية','a'),
('ميناءٌ اسمه المخا','القرنان 17–18 م','البنّ من مزارع الجبل إلى أسواق العالم، ومن حمله','a'),
('حضارمة المحيط','القرون 18–20 م','هجرة وتجارة وعلم بين حضرموت وجنوب شرق آسيا','p'),
('عدن 1839','1839–1937 م','الاحتلال البريطاني، ومدينة ميناء متعددة السكان','a'),
('شمالٌ بين حكمين','1872–1948 م','العودة العثمانية ثم المملكة المتوكلية','p'),
('صائغو الفضة','القرنان 19–20 م','حِرَف وأسواق، وحياة اليهود اليمنيين وهجرتهم','p')]),
('القرن العشرون وما بعده',[
('أيلول 1962','1962–1970 م','قيام الجمهورية والحرب الأهلية وأطرافها','a'),
('الجنوب 1967','1963–1986 م','نهاية الحكم البريطاني ودولة الجنوب وصراعاتها','a'),
('اثنتان في واحدة','1990–1994 م','الوحدة ثم حرب 1994 بروايات متعددة','a'),
('سنوات الانقسام','2011 م إلى اليوم','الاحتجاجات والحرب وكلفتها على المدنيين، بلغة محايدة','p'),
('ما الذي يبقى؟','اليوم','تراث مهدَّد، ومن يحرسه. خاتمة السلسلة','p')])]
TITLE='شظيةٌ في وادي سُردُد'
# (narration id, visual action, on-screen text, accuracy note)
SC=[
('1','يدان من الخلف أو الأعلى تطرقان حجرًا بحجر، بلا وجه. تطير شظية، ثم تبهت اليدان وتبقى الشظايا على الأرض.','قبل نحو 55,000 سنة | رسم تخيّلي','إعادة تخيّل. العمر من التأريخ الضوئي. لا نُظهر وجهًا لأن هوية الصانع مجهولة.'),
('2','خريطة تضاريس تقترب من البحر الأحمر إلى سفوح غرب اليمن الحالي. نقطة واحدة فوق وادي سردد.','شعبة دِحية · وادي سُردُد','خريطة بلا حدود سياسية. النقطة تقريبية حتى يُراجَع الموضع في الدراسة.'),
('3','مقطع أرضي بطبقات. ضوء الشمس يلمس الحبّات، ثم تُدفن، ثم يبدأ عدّاد بصري بلا أرقام.','التأريخ الضوئي للرواسب','رسم توضيحي مبسّط للمبدأ، وليس مقطع الموقع نفسه.'),
('4','نصل طويل ثم رأس مدبّب يدوران ببطء على خلفية داكنة.','نِصال ورؤوس مدبّبة','النوعان من ملخص الدراسة. الشكل عام ويُكتب عليه «شكل توضيحي».'),
('5','قطع متفرقة تتحرك وتتطابق حتى تكوّن كتلة حجر واحدة، ثم تمرّ مياه خفيفة وتزحزح بعضها قليلًا.','إعادة تركيب الشظايا','إعادة التركيب ثابتة في الدراسة. الفيضانات غيّرت الترتيب الأصلي، ولذلك نقول «قرب هذا المكان».'),
('6','سهل فيضيّ واسع جاف، شجيرات متباعدة وغبار، ومجموعة صغيرة بعيدة لا تُميَّز ملامحها.','مناخ شبه جاف','المناخ من دراسة الرواسب. النبات والمجموعة تخيّل. لا نرسم خيامًا ولا حيوانات، فالمصادر التي راجعتها تتعارض بشأن العظام.'),
('7','ظلّان بشريان متجاوران خلف ضباب، ثم يتلاشيان معًا وتبقى الشظية.','من صنعها؟ لا نعرف','مسألة مفتوحة في الدراسة. الظلّان متساويان في الحجم والإضاءة، ولا تُضاف ملامح نمطية للنياندرتال.'),
('8','عظمة إصبع صغيرة، ثم الخريطة تصعد إلى صحراء النفود في شمال الجزيرة.','النفود · أكثر من 85,000 سنة','رسم مبسّط للعظمة لا صورة الأصل. الموقع في السعودية الحالية، وليس في اليمن.'),
('9','مدخل كهف في جرف حضرمي، وداخله حصى مكسورة. علامة استفهام خفيفة بدل تاريخ.','كهف القُزة · تفسير محلّ نقاش','لا نعرض رقمًا، لأن التقديرات المنشورة متباينة جدًا. شكل الكهف تخيّل.'),
('10','في الحاضر: زين يقف عند الوادي ويتأمل حجرًا على الأرض، من دون أن يلتقطه.','تاريخٌ يبدأ بسؤال','مشهد معاصر واضح. لا يلتقط الحجر، حتى لا نشجّع على أخذ الآثار.'),
('11','مطر على وادٍ حضرمي، ثم قطيع بقر من بعيد. إظلام على أول قرن بقر.','الحلقة القادمة: حلقةُ الجماجم','تمهيد للحلقة 2. في وادي صنا نحو 40 جمجمة بقر في حلقة، نحو 4400 ق.م.')]
STY='2D layered illustration, painterly flat shapes with fine paper grain, muted ochre, basalt grey and dusk blue, vertical 9:16, lower quarter kept calm for subtitles'
PR=[
('1','Extreme close-up from above and behind of two adult hands striking a grey-brown volcanic rhyolite cobble with a rounded hammerstone, a long thin flake flying off, sandy silt ground, around 55,000 years ago, foothills of present-day western Yemen, low warm side light. Camera: slow push in, hands fade out, flakes remain.','no face, no metal, no polished axe, no arrowheads, no jewellery, no woven cloth, no huts, no text'),
('2',None,'خريطة لا رسم مولَّد: Natural Earth (ملك عام) مع تضاريس. تُحرَّك في Blender أو Kdenlive. بلا حدود ولا أعلام.'),
('3','Clean cutaway of layered sandy silt floodplain deposits; mineral grains glow while sunlit, then dim as new layers bury them. Diagram style, no numbers. Camera: vertical descent through the layers.','no dinosaur fossils, no skeletons, no treasure, no pottery, no readable text'),
('4','Two stone tools on a dark neutral background: one long parallel-sided blade and one pointed blade, fine-grained grey-pink rhyolite, visible flake scars, raking light. Camera: slow 30-degree rotation.','no fluted points, no barbed or tanged arrowheads, no polished stone, no wooden handle, no metal'),
('5','Scattered rhyolite flakes on sandy silt slide together like a puzzle into one cobble, then thin shallow water passes and nudges a few pieces. Top-down view, soft light. Camera: locked, slight zoom out.','no hands, no glue, no labels, no modern tools'),
('6','Wide semi-arid alluvial basin between steep volcanic foothills and a distant hazy lowland, sparse shrubs, wind-blown dust, a dry braided channel, four very small distant human silhouettes, late afternoon. Camera: slow lateral parallax over five layers.','no camels, no tents, no terraces, no villages, no date palms, no dense forest, no pyramids'),
('7','Two human silhouettes of equal size and dignity, side by side behind mist, no readable features, a single stone flake sharp in the foreground. Camera: rack focus from figures to flake as both dissolve.','no ape-like posture, no club, no facial features, no fur costume, no skin-colour contrast between the figures'),
('8','A single small human finger bone, an intermediate phalanx, simplified museum-style drawing on dark ground, about three centimetres long. Camera: slow push in, then cut to the map.','no full skeleton, no whole hand, no blood, no text. The map itself comes from Natural Earth'),
('9','Shallow cave mouth in a layered limestone cliff of a dry Hadramawt valley, broken pebbles on the floor in soft light, empty and quiet. Camera: slow push toward the darkness.','no paintings on the walls, no inscriptions, no torches, no people, no treasure'),
('10','Present day: Zain, a young Yemeni man in simple contemporary clothes, stands beside a dry wadi and looks down at a stone on the ground without touching it, early morning. Reuse the existing Zain character sheet. Camera: slow crane up.','no ancient costume, no weapon, no flag, no digging, no picking up objects'),
('11','Rain over a wide Hadramawt valley with layered cliffs, a small herd of cattle far away among grasses, around the sixth millennium BC, storm light. Camera: slow push, fade to black on one horn in close-up.','no camels, no saddles, no ploughs, no stone towns, no mud-brick towers, no modern cattle breeds with ear tags')]
CLAIMS=[
('إقامة بشرية في شعبة دحية 1 نحو 55 ألف سنة، في السفوح بين المرتفعات وتهامة','ثابت (تأريخ ضوئي)','D','a'),
('نصال ورؤوس مدبّبة من ريوليت محلي','ثابت','D','a'),
('تطابق قطع بعد إعادة التركيب، وفيضانات غيّرت الترتيب من دون نقل بعيد','ثابت','S','a'),
('مناخ جاف أو شبه جاف','ثابت من الرواسب','S','a'),
('تقليد محلي في صناعة الحجر','تفسير الباحثين، ومراجعة لاحقة (2022) ترى تعاقب جماعات مختلفة لا استمرارية طويلة','D','a'),
('هوية الصنّاع مجهولة: إنسان عاقل أو نياندرتال','مسألة مفتوحة. لم أجد في ما راجعته أي بقايا بشرية معلنة من الموقع','D','a'),
('عظمة إصبع لإنسان عاقل من الوسطى بالنفود، أكثر من 85 ألف سنة','ثابت بحسب الدراسة: قياس العظمة 87.6 ± 2.5 ألف سنة','G','r'),
('أدوات كهف القزة أقدم بكثير','مختلف فيه: ملخصات النشر تذكر 730 ألفًا و780 ألفًا و1.1–1.3 مليونًا و1.35–1.65 مليون سنة','A','a'),
('عودة الرطوبة ودخول الماشية','ثابت إجمالًا: الفترة الرطبة نحو 8000–4000 ق.م، ورعي في جنوب الجزيرة وشرقها أوضح نحو 6000 ق.م','M','r')]
SRC={
'D':('Delagnes et al. 2012، Journal of Human Evolution 63: 452–474','https://pubmed.ncbi.nlm.nih.gov/22766480/','اطّلعت على مضمون الملخص عبر البحث فقط. النص الكامل لم يُفتح.'),
'S':('Sitzia et al. 2012، Geoarchaeology 27(6): 471–491','https://hal.science/hal-01828557','اطّلعت على مضمون الملخص عبر البحث فقط.'),
'G':('Groucutt et al. 2018، Homo sapiens in Arabia by 85,000 years ago','https://pmc.ncbi.nlm.nih.gov/articles/PMC5935238/','فتحت النص المتاح وقرأت المقاطع المتعلقة.'),
'A':('Amirkhanov، Cave Al-Guza','https://www.academia.edu/20432429/Cave_Al_Guza_The_multilayer_site_of_Oldowan_in_South_Arabia','ملخصات نتائج البحث فقط. ولم أصل إلى نقد منشور مخصّص للموقع.'),
'M':('Groucutt et al. 2020، The Holocene (عن المستطيلات الحجرية، وفيه عرض لوادي صنا)','https://discovery.ucl.ac.uk/id/eprint/10109757/1/0959683620950449.pdf','فتحت النص وقرأت المقاطع المتعلقة.'),
'C':('Crassard et al. 2020، PLOS ONE (رؤوس المنيزة)','https://pmc.ncbi.nlm.nih.gov/articles/PMC7406013/','فتحت النص. يفيد الحلقة 2 ولم يُستعمل في نص الحلقة 1.'),
'R':('Rose et al. 2011، PLOS ONE (ظفار، وفيه إشارة إلى حضرموت)','https://pmc.ncbi.nlm.nih.gov/articles/PMC3227647/','فتحت النص. خلفية فقط.')}
