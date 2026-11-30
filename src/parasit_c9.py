# -*- coding: utf-8 -*-
# (q, opts, a, q_ar, exp_ar, wrong reasons for each option in order)
_Q = [
 ("Which of the following is the intermediate host of Trematoda?",["Snail","Pig","Cattle","None"],0,"مين العائل المتوسط للمثقبات (Trematoda)؟","العائل المتوسط للمثقبات هو القوقع (snail)، وجواه الميراسيديوم بيتحول لسبوروسيست ثم ريديا ثم سيركاريا.",["الخنزير عائل متوسط للشريطية الخنزيرية T. solium مش للمثقبات.","البقر عائل متوسط لـ T. saginata.","المثقبات ليها عائل متوسط واضح وهو القوقع."]),
 ("Eggs of Trematodes except Schistosoma are characterized by being:",["Spinated","Operculated","Mature","Immature"],1,"بيض المثقبات ما عدا الشستوسوما بيتميز إنه:","بيض المثقبات (ما عدا الشستوسوما) مغطى بغطاء (operculum) بيخرج منه الميراسيديوم، أما بيض الشستوسوما فبه شوكة (spine) ومن غير غطاء.",["الشوكة صفة بيض الشستوسوما مش باقي المثقبات.","البيض مش بيتوصف بإنه ناضج؛ الصفة المميزة هي الغطاء.","نفس الحكاية: التمييز بالغطاء (operculum) مش بعدم النضج."]),
 ("The posterior end of male nematodes is:",["Straight","Curved","Forked","Blunt"],1,"نهاية جسم ذكر الأسطوانيات (الديل) بتكون:","ديل الذكر في الأسطوانيات ملتوي (curved)، وده أسرع فرق شكلي بينه وبين الأنثى اللي ديلها مستقيم.",["المستقيم ده ديل الأنثى.","التفرع مش صفة ديل الذكر في الأسطوانيات.","الوصف المعتمد هو الالتواء مش الانبطاح."]),
 ("Schistosoma lack which stage in its developmental stages?",["Miracidium","Sporocyst","Redia","Cercaria"],2,"الشستوسوما بتفتقد أنهي طور في مراحل تطورها؟","الشستوسوما بتفتقد طور الريديا (redia)؛ الميراسيديوم بيدخل القوقع ويتحول لسبوروسيست أول وثاني وبعدين سيركاريا مباشرة.",["الميراسيديوم موجود: هو اللي بيفقس من البيضة ويدخل القوقع.","السبوروسيست موجودة (أول وثاني).","السيركاريا هي الطور المعدي للإنسان، موجودة طبعاً."]),
 ("Which class of helminths is generally flattened, non-segmented and leaf-shaped?",["Trematoda","Nematoda","Acanthocephala","Cestoda"],0,"أنهي طائفة ديدان جسمها مفلطح وغير مقسم وورقي الشكل؟","المثقبات (Trematoda) جسمها مفلطح وغير مقسم وورقي الشكل (leaf-shaped).",["الأسطوانيات جسمها أسطواني مستدير المقطع.","الأكانثوسيفالا جسمها أسطواني وبها خطاطيف في المقدمة.","الشريطيات مفلطحة بس مقسمة لقطع (proglottids) وشريطية."]),
 ("Which characteristic is unique to Cestodes (tapeworms) among the helminths?",["Presence of a complete digestive system","Use of snails as an intermediate host","Possession of a scolex and proglottids","Unsegmented cylindrical body"],2,"أنهي صفة مميزة للشريطيات (Cestoda)؟","الشريطيات بتتميز بالسكوليكس (scolex) في المقدمة والقطع (proglottids) في الجسم، ومالهاش قناة هضمية أصلاً.",["بالعكس: الشريطيات مالهاش قناة هضمية خالص، بتمتص الغذاء من الأمعاء.","القوقع عائل متوسط للمثقبات مش للشريطيات.","الجسم الأسطواني غير المقسم ده وصف الأسطوانيات."]),
 ("The primary mode of human infection for Ascariasis is:",["Bite of an insect vector","Penetration of skin by filariform larvae","Ingestion of contaminated food or water","Consumption of undercooked pork or beef"],2,"الطريق الرئيسي لعدوى الإنسان بالأسكارس:","عدوى الأسكارس ببلع البيضة المعدية الناضجة مع الأكل أو الماء الملوث.",["الأسكارس مش بتنتقل بحشرة ناقلة.","اختراق الجلد باليرقة الخيطية ده للأنكلوستوما والسترونجيلويدس.","اللحوم غير المطهية بتنقل الشريطيات (T. solium و T. saginata)."]),
 ("Consumption of raw or undercooked pork containing larvae is the primary route of human infection for which helminth?",["Diphyllobothrium latum","Taenia solium","Taenia saginata","Fasciola hepatica"],1,"أكل لحم الخنزير النيء أو غير المطهي اللي فيه يرقات هو الطريق الرئيسي لأنمي دودة؟","T. solium (الشريطية الخنزيرية) بتنتقل بأكل لحم الخنزير النيء أو غير المطهي اللي فيه الحويصلة (cysticercus).",["الديفيلوبوثرريم بيتنقل بسمك الميه العذبة النيء.","T. saginata بتتنقل بلحم البقر مش الخنزير.","الفاشيولا بتتنقل بالجزر المائي الملوث بالميتاسيركاريا."]),
 ("The general term for the motile, infective larval stage of a schistosome that penetrates human skin is:",["Sporocyst","Miracidium","Cercaria","Metacercaria"],2,"الاسم العام للطور اليرقي المتحرك المعدي للشستوسوما اللي بيخترق جلد الإنسان:","السيركاريا (cercaria) هي الطور المعدي المتحرك اللي بيخترق جلد الإنسان في الميه.",["السبوروسيست طور تكاثر جوه القوقع.","الميراسيديوم بيدخل القوقع مش الإنسان.","الميتاسيركاريا طور كامن في العائل الثاني (أسماك أو نبات) في مثقبات تانية."]),
 ("The long, ribbon-like body of a tapeworm is made up of repetitive individual segments called:",["Redia","Proglottids","Microfilaria","Cercaria"],1,"جسم الشريطية الشريطي بيتكون من قطع متكررة اسمها:","قطع الشريطية اسمها proglottids، وكل قطعة فيها أعضاء تناسلية، والقطعة الناضجة (gravid) مليانة بيض.",["الريديا طور جوه القوقع.","الميكروفيلاريا يرقة الفيلاريا في الدم.","السيركاريا طور المثقبات المائي."]),
 ("The Pseudophyllidea tapeworm, Diphyllobothrium latum, is primarily transmitted to humans through the ingestion of:",["Undercooked beef","Larval cysts in contaminated soil","Raw or undercooked freshwater fish","Copepods in freshwater"],2,"شريطية السمك D. latum بتنتقل للإنسان أساساً بأكل:","الديفيلوبوثرريم لاتم بتنتقل بأكل سمك الميه العذبة النيء أو غير المطهي اللي فيه الـ plerocercoid.",["لحم البقر ينقل T. saginata.","حويصلات التربة مش طريق الديفيلوبوثرريم.","السيكلوبس عائل أول (فيه procercoid) مش الطور اللي بيعدي للإنسان."]),
 ("Humans acquire intestinal infection with the beef tapeworm (Taenia saginata) by ingesting which stage?",["Eggs","Cysticercus in muscle tissue","Coracidium","Proglottids"],1,"الإنسان بياخد عدوى T. saginata ببلع أنهي طور؟","T. saginata بتنتقل بأكل لحم البقر اللي فيه الحويصلة (cysticercus) في العضلات.",["بيض T. saginata مش الطور المعدي للإنسان، البيض للعائل المتوسط.","الكوراسيديوم طور فقس بيضة الديفيلوبوثرريم.","بلع القطع مش الطريق المعتاد للعدوى."]),
 ("One of the general characters of Cestoda is:",["Body is rounded","Having alimentary canal","Having a body cavity","Body is segmented"],3,"من الصفات العامة للشريطيات:","الشريطيات جسمها مقسم لقطع، ومفيهاش قناة هضمية ولا تجويف جسم حقيقي.",["الجسم مفلطح شريطي مش مستدير.","مالهاش قناة هضمية.","مالهاش تجويف جسم حقيقي."]),
 ("The head of the tapeworm is called:",["Proglottid","Scolex","Bothria","Strobila"],1,"رأس الشريطية اسمه:","رأس الشريطية اسمه scolex وفيه أعضاء التثبيت، والجسم كله وراه اسمه strobila.",["البروجلوتيد قطعة من الجسم مش الرأس.","البوثريا أخاديد تثبيت موجودة على السكوليكس في الـ Pseudophyllidea.","الستروبيلا هي الجسم كله ورا الرأس."]),
 ("The organ of fixation in pseudophyllidean tapeworms is called:",["Sucker","Bothria","Scolex","All of the above"],1,"أداة التثبيت في شريطيات الـ Pseudophyllidea اسمها:","التثبيت في الـ Pseudophyllidea بالبوثريا (bothria): أخاديد طولية على السكوليكس، مش أكواب عضلية.",["الممصات (suckers) في الـ Cyclophyllidea.","السكوليكس هو الرأس نفسه، وأداة التثبيت عليه هي البوثريا.","الإجابة المحددة هي البوثريا، مش كل ما سبق."]),
 ("Which of the following stages is the result from hatching of pseudophyllidean egg?",["Onchosphere","Cercaria","Coracidium","Miracidium"],2,"أنهي طور بينتج من فقس بيضة الـ Pseudophyllidea؟","بيضة الديفيلوبوثرريم بتفقس عن كوراسيديوم (coracidium) مغطى بأهداب بيعوم في الميه ويدخل السيكلوبس.",["الأونكوسفير (hexacanth) طور بيض الـ Cyclophyllidea.","السيركاريا طور المثقبات.","الميراسيديوم طور فقس بيض المثقبات."]),
 ("The following are characteristics of nematodes, except:",["They are flattened in shape","Their body has a cavity","The alimentary canal is distinct, with the mouth and the anus","They are sexually dimorphic"],0,"الصفات دي للأسطوانيات ما عدا:","الأسطوانيات جسمها أسطواني مستدير المقطع مش مفلطح، وباقي الصفات صح: تجويف جسم، قناة هضمية كاملة، وثنائية الشكل الجنسي.",["دي صفة صحيحة للأسطوانيات (pseudocoelom).","صحيحة: فم وفتحة إخراج واضحين.","صحيحة: الذكر مختلف عن الأنثى (ديل ملتوي)."]),
 ("Ascaris lumbricoides is classified as:",["Tissue nematode","Intestinal nematode","Trematoda","Cestoda"],1,"الأسكارس لومبريكويدس بيتصنف كـ:","الأسكارس دودة أسطوانية معوية (intestinal nematode) بتعيش في الأمعاء الدقيقة.",["الديدان النسيجية زي التريكينيلا والفيلاريا.","المثقبات مفلطحة ورقية وليها عائل متوسط قوقع.","الشريطيات مقسمة ومالهاش قناة هضمية."]),
 ("Mode of infection in Ascaris is:",["Penetration of skin by filariform larva","Autoinfection","Ingestion of contaminated food with infective mature egg","Inhalation"],2,"طريقة العدوى بالأسكارس:","العدوى ببلع البيضة المعدية الناضجة مع الطعام أو الماء الملوث.",["ده طريق الأنكلوستوما والسترونجيلويدس.","العدوى الذاتية مشيعة في السترونجيلويدس والهيمينوليبس مش الأسكارس.","الطريق الرئيسي هو البلع مش الاستنشاق."]),
 ("Diagnostic stage of Ascaris is characterized by:",["Operculated","Has thick shell with outer mammillations","Spinated","Contain mature larva"],1,"الطور التشخيصي للأسكارس بيتميز بأنه:","بيضة الأسكارس التشخيصية جدارها سميك ومغطى من بره بنتوءات حليبية (mammillations)، وده اللي بيميزها في الفحص.",["الغطاء صفة بيض المثقبات.","الشوكة صفة بيض الشستوسوما.","البيضة التشخيصية في البراز مش شرط تحتوي يرقة ناضجة."]),
 ("Mode of infection in pseudophyllidae is:",["Penetration of skin by cercaria","Ingestion of undercooked beef","Ingestion of undercooked fish containing plerocercoid","Ingestion of contaminated food with egg"],2,"طريقة العدوى في الـ Pseudophyllidea:","العدوى بأكل سمك غير مطهي فيه الـ plerocercoid (اليرقة المعدية للديفيلوبوثرريم).",["اختراق الجلد بالسيركاريا للشستوسوما.","لحم البقر لـ T. saginata.","بلع البيضة مش الطريق للديفيلوبوثرريم."]),
 ("Gravid segment in Cestode:",["Present in Pseudophyllidae only","Present in both Pseudophyllidae and Cyclophyllidae","Present in Cyclophyllidae only","Absent in both orders"],2,"القطعة الحاملة للبيض (gravid) في الشريطيات:","القطعة الـ gravid مميزة للـ Cyclophyllidea، أما الـ Pseudophyllidea فبتفرز البيض من فتحة بطنية (uterine pore) من غير قطع gravid.",["بالعكس: الـ Pseudophyllidea مش بتعمل قطع gravid.","الفرق بين الرتبتين إن الـ gravid في Cyclophyllidea بس.","موجودة في الـ Cyclophyllidea."]),
]

def _mk(t):
    q,opts,a,qa,ea,rs=t
    w=list(rs)
    if len(w)==len(opts)-1:
        w.insert(a,'')
    w[a]=''
    return {'q':q,'opts':opts,'a':a,'q_ar':qa,'exp_ar':ea,'wrong_ar':w,'exp_en':ea}

CHAPTER = {
 'id': 'c9',
 'title_ar': 'بنك أسئلة تصنيف الديدان',
 'title_en': 'Helminth Classification MCQs',
 'pages': [107, 110],
 'figcaps': {},
 'sections': [
  {'h_ar': 'تقسيم الديدان: الطوائف الأربع',
   'h_en': 'Classification of helminths',
   'pages': [107, 107],
   'lead_ar': 'الديدان الطفيلية بتتقسم حسب الشكل العام لطوائف، وكل طائفة ليها شكل مميز.',
   'ar': [
    'المثقبات (Trematoda): جسم مفلطح غير مقسم وورقي الشكل (leaf-shaped)، وعائلها المتوسط قوقع (snail).',
    'الشريطيات (Cestoda): جسم مفلطح مقسم لقطع، ليها سكوليكس في المقدمة وproglottids في الجسم، ومن غير قناة هضمية.',
    'الأسطوانيات (Nematoda): جسم أسطواني مستدير المقطع، فيه تجويف جسم وقناة هضمية كاملة بفم وفتحة إخراج، والذكر مختلف عن الأنثى.',
    'الأكانثوسيفالا (Acanthocephala): جسم أسطواني بمقدمة فيها خطاطيف، مش من الديدان المهمة في المنهج زي الثلاثة التانيين.',
   ],
   'tip_ar': 'مفلطح ورقي = مثقبات. مفلطح مقسم = شريطيات. أسطواني = أسطوانيات.'},
  {'h_ar': 'المثقبات: العائل المتوسط وأطوار التطور',
   'h_en': 'Trematoda: intermediate host and stages',
   'pages': [107, 108],
   'lead_ar': 'القوقع هو العائل المتوسط، والبيضة ليها غطاء، والشستوسوما بتختلف في الطور وفي شكل البيضة.',
   'ar': [
    'العائل المتوسط للمثقبات هو القوقع (snail).',
    'بيض المثقبات (ما عدا الشستوسوما) مغطى بغطاء (operculated) بيخرج منه الميراسيديوم، أما بيض الشستوسوما فبه شوكة (spinated) ومن غير غطاء.',
    'مراحل التطور في القوقع: ميراسيديوم ← سبوروسيست أول وثاني ← ريديا ← سيركاريا. الشستوسوما بتفتقد الريديا وتخرج سيركاريا مباشرة من السبوروسيست.',
    'السيركاريا هي الطور المعدي المتحرك اللي بيخترق جلد الإنسان في الميه، والميتاسيركاريا طور كامن في العائل الثاني في مثقبات تانية زي الفاشيولا.',
   ],
   'tip_ar': 'افتكر: الشستوسوما من غير ريديا وبيضها بشوكة. الباقي بيضه بغطاء.'},
  {'h_ar': 'الشريطيات: السكوليكس والقطع وطرق العدوى',
   'h_en': 'Cestoda: scolex, proglottids and routes of infection',
   'pages': [108, 109],
   'lead_ar': 'الرأس اسمه سكوليكس، والجسم مقسم لقطع، وكل نوع بيتنقل بعائله المتوسط.',
   'ar': [
    'رأس الشريطية اسمه سكوليكس (scolex) وفيه أعضاء التثبيت، والجسم كله وراه اسمه ستروبيلا (strobila)، ومتكون من قطع اسمها بروجلوتيدات (proglottids).',
    'التثبيت في الـ Pseudophyllidea بالبوثريا (bothria) وهي أخاديد طولية، وفي الـ Cyclophyllidea بالممصات (suckers).',
    'بيضة الـ Pseudophyllidea بتفقس عن كوراسيديوم (coracidium) بأهداب بيعوم في الميه ويدخل السيكلوبس، أما بيضة الـ Cyclophyllidea فبتفقس عن أونكوسفير (hexacanth).',
    'القطعة الـ gravid (الحاملة للبيض) مميزة للـ Cyclophyllidea؛ الـ Pseudophyllidea بتفرز البيض من فتحة بطنية (uterine pore).',
    'طرق العدوى: T. solium بلحم الخنزير النيء اللي فيه cysticercus، T. saginata بلحم البقر اللي فيه cysticercus، والديفيلوبوثرريم لاتم بسمك الميه العذبة النيء اللي فيه plerocercoid.',
   ],
   'tip_ar': 'خنزير = T. solium. بقر = T. saginata. سمك ميه عذبة = D. latum.'},
  {'h_ar': 'الأسطوانيات: الشكل وعدوى الأسكارس',
   'h_en': 'Nematoda: morphology and Ascaris',
   'pages': [109, 110],
   'lead_ar': 'الأسطوانيات مستديرة المقطع، وديل الذكر ملتوي، والأسكارس أشهر دودة معوية.',
   'ar': [
    'الأسطوانيات: جسم أسطواني مش مفلطح، فيه تجويف جسم (pseudocoelom)، وقناة هضمية واضحة بفم وفتحة إخراج، وثنائية الشكل الجنسي؛ ديل الذكر ملتوي والأنثى مستقيم.',
    'الأسكارس لومبريكويدس دودة أسطوانية معوية (intestinal nematode) بتعيش في الأمعاء الدقيقة، مش نسيجية زي التريكينيلا والفيلاريا.',
    'العدوى ببلع البيضة المعدية الناضجة مع طعام أو ميه ملوثة، مش اختراق جلد ولا استنشاق ولا عدوى ذاتية.',
    'الطور التشخيصي بيضة بجدار سميك مغطى من بره بنتوءات حليبية (mammillations)، وده اللي بيميزها في فحص البراز.',
   ],
   'tip_ar': 'بيضة الأسكارس = جدار سميك بنتوءات حليبية. البيضة المغطاة = مثقبات. البيضة بشوكة = شستوسوما.'},
 ],
 'quiz': [_mk(t) for t in _Q],
}
