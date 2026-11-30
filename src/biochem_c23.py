# -*- coding: utf-8 -*-
_Q = [
 ("Vitamin C deficiency leads to:",["Scurvy","Rickets","Pellagra","Night blindness","Beriberi"],0,"نقص فيتامين C يسبب:","الإسقربوط.",["","نقص D.","نقص B3.","نقص A.","نقص B1."]),
 ("Which water-soluble vitamin is a cofactor for methylmalonyl CoA isomerase?",["Vitamin B12","Biotin","B1","B2","B6"],0,"المرافق لإنزيم methylmalonyl CoA isomerase:","فيتامين B12، ونقصه يسبب تراكم methylmalonic acid.",["","للكربكسلة.","لـ TPP.","لـ FAD/FMN.","لنقل الأمين."]),
 ("Which vitamin acts as an antioxidant?",["Vitamin C","B1","B12","B9","B5"],0,"الفيتامين الذي يعمل كمضاد أكسدة:","فيتامين C.",["","مرافق لـ TPP.","مرافق لنقل الكربون.","مرافق للفولات.","جزء من CoA."]),
 ("Which vitamin is necessary for conversion of tryptophan to niacin?",["Vitamin B6","B2","B1","B12","C"],0,"الفيتامين اللازم لتحويل التريبتوفان إلى نياسين:","فيتامين B6.",["","مرافق أكسدة.","TPP.","للكوبالامين.","مضاد أكسدة."]),
 ("A deficiency of which vitamin causes pellagra?",["Vitamin B3","B2","B5","B12","C"],0,"نقص الفيتامين المسبب للبلاجرا:","B3 (النياسين).",["","يسبب التهاب لسان.","يسبب تقلصات.","يسبب أنيميا.","يسبب إسقربوط."]),
 ("Which vitamin is essential for proper functioning of the nervous system?",["Vitamin B12","A","K","D","B5"],0,"الفيتامين الضروري لعمل الجهاز العصبي:","B12، ونقصه يسبب اعتلالا عصبيا.",["","للإبصار.","للتجلط.","للعظام.","ليس دوره."]),
 ("Which vitamin is involved in heme synthesis?",["Vitamin B6","B2","B3","B9","C"],0,"الفيتامين المشارك في تخليق الهيم:","B6، لأن ALA synthase يعتمد على PLP.",["","ليس دورا أساسيا.","ليس دورا أساسيا.","ليس دورا أساسيا.","يساعد امتصاص الحديد فقط."]),
 ("The function of biotin (B7) is in:",["Carboxylation reactions","Transamination","Deamination","Decarboxylation","Hydroxylation"],0,"وظيفة البيوتين:","تفاعلات الكربكسلة.",["","B6.","B6.","B1.","C."]),
 ("Which vitamin is crucial for red cell formation and DNA synthesis?",["Vitamin B9","B1","B2","B12 only","C"],0,"الفيتامين الضروري لتكوين الكريات وتخليق DNA:","B9 (الفولات)، وB12 مكمل له.",["","للطاقة.","للأكسدة.","مهم لكن ليس وحده.","مضاد أكسدة."]),
 ("A deficiency of which vitamin can cause megaloblastic anemia?",["Vitamin B12","C","B6","B1","A"],0,"نقص الفيتامين المسبب للأنيميا الضخمة الأرومات:","B12 (وكذلك الفولات).",["","يسبب إسقربوط.","يسبب تشنجات.","يسبب بري بري.","يسبب عشى ليلي."]),
 ("Which vitamin is important for wound healing and immune function?",["Vitamin C","A","B2","D","B1"],0,"الفيتامين المهم لالتئام الجروح والمناعة:","فيتامين C لتخليق الكولاجين.",["","للإبصار.","ليس دوره.","للعظام.","للطاقة."]),
 ("Both folic acid and B12 act as coenzymes in:",["Methionine synthesis from homocysteine","Purine synthesis only","Pyrimidine synthesis only","Serine synthesis only","Heme synthesis"],0,"التفاعل الذي يعمل فيه الفولات وB12 معا:","تخليق الميثيونين من الهوموسيستين.",["","الفولات فقط.","الفولات فقط.","الفولات فقط.","B6."]),
 ("Which vitamin deficiency causes rickets?",["Vitamin D","Vitamin C","Vitamin B3","Vitamin B12","Vitamin B1"],0,"نقص الفيتامين المسبب للكساح:","فيتامين D.",["","إسقربوط.","بلاجرا.","أنيميا.","بري بري."]),
 ("Which vitamin deficiency causes night blindness?",["Vitamin A","Vitamin C","Vitamin K","Vitamin B6","Vitamin B12"],0,"نقص الفيتامين المسبب للعشى الليلي:","فيتامين A.",["","إسقربوط.","نزف.","تشنجات.","أنيميا."]),
 ("Which vitamin is needed for clotting factor synthesis?",["Vitamin K","Vitamin C","Vitamin A","Vitamin B1","Vitamin B5"],0,"الفيتامين اللازم لتخليق عوامل التجلط:","فيتامين K.",["","ليس للتجلط.","ليس للتجلط.","ليس للتجلط.","ليس للتجلط."]),
 ("Which of the following is a water-soluble vitamin?",["Vitamin C","Vitamin A","Vitamin D","Vitamin E","Vitamin K"],0,"الفيتامين الذائب في الماء:","فيتامين C.",["","ذائب في الدهون.","ذائب في الدهون.","ذائب في الدهون.","ذائب في الدهون."]),
 ("Which vitamin is part of coenzyme A?",["Pantothenic acid (B5)","Biotin","B1","B2","B12"],0,"الفيتامين الذي يدخل في تركيب CoA:","حمض البانتوثينيك.",["","للكربكسلة.","لـ TPP.","لـ FAD.","للكوبالامين."]),
 ("Niacin (B3) is a precursor of:",["NAD and NADP","FAD and FMN","TPP","PLP","THF"],0,"النياسين مقدمة لـ:","NAD وNADP.",["","هذه من B2.","هذه من B1.","هذه من B6.","هذه من الفولات."]),
]
def _mk(t):
    q,opts,a,qa,ea,rs=t
    w=list(rs); w[a]=''
    return {'q':q,'opts':opts,'a':a,'q_ar':qa,'exp_ar':ea,'wrong_ar':w,'exp_en':ea}

CHAPTER = {
 'id':'c23','title_ar':'بنك الأسئلة: الفيتامينات','title_en':'Question bank: vitamins',
 'pages':[309,324],
 'figcaps':{},
 'sections':[
  {'h_ar':'أسئلة الفيتامينات من بنك أسئلة الكتاب','h_en':'Vitamin questions from the bank','pages':[309,324],
   'lead_ar':'نقص كل فيتامين والتفاعل الذي يخدمه.',
   'ar':['فصل مراجعة من بنك أسئلة الكتاب عن الفيتامينات، والإجابات مشروحة في الامتحان.',
    'النقاط الأساسية: C للإسقربوط والمناعة والتئام الجروح، B3 للبلاجرا، B1 لبري بري، B6 لتحويل التريبتوفان لنياسين ولتخليق الهيم، B9 وB12 للأنيميا الضخمة الأرومات، والاثنان معا في تخليق الميثيونين من الهوموسيستين، وB12 ضروري لـ methylmalonyl CoA isomerase.',
    'A للعشى الليلي، D للكساح، K للتجلط، B5 جزء من CoA، B7 للكربكسلة، وB2 للأكسدة والاختزال.'],
   'tip_ar':'فولات + B12 = ميثيونين.'},
 ],
 'quiz':[_mk(t) for t in _Q],
}
