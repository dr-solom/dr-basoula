# -*- coding: utf-8 -*-
_Q = [
 ("Which tissue has the highest glycogen content by percentage of weight?",["Liver","Skeletal muscle","Heart","Kidney","Brain"],0,"أعلى تركيز جلايكوجين كنسبة من الوزن:","الكبد (حتى 10%)، بينما العضلة 1-2% لكن كتلتها أكبر.",["","تركيزه أقل.","تركيزه أقل.","تركيزه أقل.","تركيزه أقل."]),
 ("Which activated glucose form is used for glycogen synthesis?",["UDP-glucose","Glucose-6-phosphate","Glucose-1-phosphate","Fructose-6-phosphate","GTP-glucose"],0,"الصورة المنشطة للجلوكوز في التصنيع:","UDP-glucose.",["","وسيط لا يضاف مباشرة.","يتحول أولا لـ UDP-glucose.","وسيط آخر.","غير صحيحة."]),
 ("Which enzyme converts glucose-1-phosphate to UDP-glucose?",["UDP-glucose pyrophosphorylase","Glycogen synthase","Hexokinase","Phosphoglucomutase","Debranching enzyme"],0,"تحويل G1P إلى UDP-glucose:","UDP-glucose pyrophosphorylase مع UTP.",["","يضيف الجلوكوز للسلسلة.","يفسفر الجلوكوز.","يحول G1P لـ G6P.","يزيل التفرعات."]),
 ("Which enzyme initiates glycogen synthesis by forming a primer?",["Glycogenin","Glycogen synthase","Branching enzyme","Phosphoglucomutase","Phosphorylase"],0,"البادئ في تصنيع الجلايكوجين:","glycogenin.",["","يطيل فقط.","يصنع التفرعات.","يحول الفوسفات.","يهدم."]),
 ("Which enzyme introduces alpha-1,6 branches?",["Branching enzyme","Glycogen synthase","Debranching enzyme","Phosphorylase","Glycogenin"],0,"إنزيم التفرع (ألفا-1,6):","branching enzyme (4:6 transferase).",["","يصنع 1,4.","يزيل التفرعات.","يهدم 1,4.","بادئ."]),
 ("The immediate product of glycogen phosphorylase is:",["Glucose-1-phosphate","Glucose-6-phosphate","Free glucose","UDP-glucose","Fructose-6-phosphate"],0,"ناتج glycogen phosphorylase المباشر:","glucose-1-phosphate.",["","ينتج بعد phosphoglucomutase.","يحرره إنزيم إزالة التفرع.","للتصنيع.","وسيط آخر."]),
 ("Which enzyme converts glucose-1-phosphate to glucose-6-phosphate?",["Phosphoglucomutase","Phosphorylase","Hexokinase","Glucose-6-phosphatase","Debranching enzyme"],0,"تحويل G1P إلى G6P:","phosphoglucomutase.",["","يعطي G1P.","يفسفر الجلوكوز.","يزيل الفوسفات.","يزيل التفرع."]),
 ("Which enzyme releases free glucose from glycogen branches?",["Debranching enzyme","Phosphorylase","Branching enzyme","Glycogen synthase","Phosphoglucomutase"],0,"مصدر الجلوكوز الحر من التفرعات:","نشاط 1,6-glucosidase في إنزيم إزالة التفرع.",["","يعطي G1P.","يصنع التفرع.","للتصنيع.","يحول الفوسفات."]),
 ("Which enzyme is absent in muscle, preventing glucose release into blood?",["Glucose-6-phosphatase","Glucokinase","Glycogen synthase","Phosphorylase","Phosphoglucomutase"],0,"الإنزيم الغائب في العضلة:","glucose-6-phosphatase.",["","موجود في الكبد.","موجود.","موجود.","موجود."]),
 ("Which enzyme activates glycogen phosphorylase?",["Phosphorylase kinase","Glycogen synthase","Hexokinase","Branching enzyme","Glucose-6-phosphatase"],0,"الإنزيم الذي ينشط phosphorylase:","phosphorylase kinase بالفسفرة.",["","للتصنيع.","للفسفرة الأولى.","للتفرع.","يزيل الفوسفات."]),
 ("The active (phosphorylated) form of glycogen phosphorylase is:",["Phosphorylase a","Phosphorylase b","A zymogen","Glycogenin","Debranching enzyme"],0,"الشكل النشط المفسفر:","phosphorylase a، والشكل b غير نشط.",["","غير نشط.","ليس زيموجينا.","بادئ.","إنزيم آخر."]),
 ("Which hormone stimulates glycogenolysis in the liver?",["Glucagon","Insulin","Thyroxine","Estrogen","Calcitonin"],0,"هرمون ينشط تحلل الجلايكوجين في الكبد:","الجلوكاجون.",["","يثبط التحلل وينشط التخزين.","ليس دوره الأساسي.","ليس دوره.","ينظم الكالسيوم."]),
 ("Which hormone stimulates glycogen breakdown in muscle?",["Epinephrine","Glucagon","Insulin","Cortisol","Thyroxine"],0,"هرمون ينشط تحلل الجلايكوجين في العضلة:","الإبينفرين، لأن العضلة لا تملك مستقبلات جلوكاجون فعالة.",["","يعمل أساسا على الكبد.","يثبط التحلل.","تأثيره طويل المدى.","ليس دوره."]),
 ("The second messenger mediating glycogenolysis is:",["cAMP","cGMP","IP3 only","DAG only","ATP"],0,"الرسول الثاني في تحلل الجلايكوجين:","cAMP.",["","لأغراض أخرى.","رسول آخر.","رسول آخر.","ليس رسولا."]),
 ("Which enzyme is inactivated by phosphorylation?",["Glycogen synthase","Glycogen phosphorylase","Phosphorylase kinase","Debranching enzyme","Glucose-6-phosphatase"],0,"الإنزيم الذي يتثبط بالفسفرة:","glycogen synthase (التخزين يتوقف عند الحاجة للطاقة).",["","ينشط بالفسفرة.","ينشط بالفسفرة.","ليس تنظيميا بهذه الطريقة.","ليس كذلك."]),
 ("Which enzyme is activated by phosphorylation?",["Glycogen phosphorylase","Glycogen synthase","Branching enzyme","Glucokinase","Phosphoglucomutase"],0,"الإنزيم الذي ينشط بالفسفرة:","glycogen phosphorylase.",["","يتثبط بالفسفرة.","ليس تنظيميا.","ليس كذلك.","ليس كذلك."]),
 ("Deficiency in McArdle disease (GSD V) is:",["Muscle glycogen phosphorylase","Glucose-6-phosphatase","Glycogen synthase","Branching enzyme","Lysosomal glucosidase"],0,"McArdle (GSD V):","نقص phosphorylase العضلة.",["","GSD I.","ليس مرضا تخزينيا معروفا.","GSD IV.","GSD II."]),
 ("Deficiency in Von Gierke disease (GSD I) is:",["Glucose-6-phosphatase","Glycogen phosphorylase","Glycogen synthase","Debranching enzyme","Branching enzyme"],0,"Von Gierke (GSD I):","نقص glucose-6-phosphatase.",["","GSD V/VI.","ليس كذلك.","GSD III.","GSD IV."]),
 ("Deficiency in Pompe disease (GSD II) is:",["Lysosomal alpha-1,4-glucosidase","Glycogen synthase","Branching enzyme","Muscle phosphorylase","Debranching enzyme"],0,"Pompe (GSD II):","نقص lysosomal alpha-1,4-glucosidase.",["","ليس كذلك.","GSD IV.","GSD V.","GSD III."]),
 ("Deficiency in Cori disease (GSD III) is:",["Debranching enzyme","Glycogen phosphorylase","Branching enzyme","Glycogen synthase","Glucose-6-phosphatase"],0,"Cori (GSD III):","نقص debranching enzyme (limit dextrinosis).",["","GSD V/VI.","GSD IV.","ليس كذلك.","GSD I."]),
 ("Deficiency in Andersen disease (GSD IV) is:",["Branching enzyme","Debranching enzyme","Glycogen synthase","Phosphorylase","Lysosomal glucosidase"],0,"Andersen (GSD IV):","نقص branching enzyme، فيتكون جلايكوجين غير طبيعي وتليف كبد.",["","GSD III.","ليس كذلك.","GSD V/VI.","GSD II."]),
 ("Deficiency in Hers disease (GSD VI) is:",["Liver glycogen phosphorylase","Muscle phosphorylase","Branching enzyme","Debranching enzyme","Glucose-6-phosphatase"],0,"Hers (GSD VI):","نقص phosphorylase الكبد.",["","GSD V.","GSD IV.","GSD III.","GSD I."]),
 ("Which GSD is associated with severe hypoglycemia and lactic acidosis?",["Von Gierke disease","Pompe disease","Cori disease","McArdle disease","Hers disease"],0,"المرض المصحوب بنقص سكر شديد وحموضة لاكتيكية:","Von Gierke.",["","قلبي عضلي.","أخف من النوع الأول.","عضلي بلا نقص سكر.","أخف من النوع الأول."]),
 ("Which GSD presents with cardiomegaly and early death in infancy?",["Pompe disease","Cori disease","Von Gierke disease","Hers disease","Andersen disease"],0,"تضخم القلب والوفاة المبكرة:","Pompe (GSD II).",["","كبدي.","كبدي.","كبدي.","كبدي مع تليف."]),
 ("Which GSD presents with muscle cramps and myoglobinuria after exercise?",["McArdle disease","Pompe disease","Von Gierke disease","Cori disease","Hers disease"],0,"تشنج عضلي وميوجلوبين في البول بعد المجهود:","McArdle (GSD V).",["","قلبي.","كبدي.","كبدي.","كبدي."]),
]
def _mk(t):
    q,opts,a,qa,ea,rs=t
    w=list(rs); w[a]=''
    return {'q':q,'opts':opts,'a':a,'q_ar':qa,'exp_ar':ea,'wrong_ar':w,'exp_en':ea}

CHAPTER = {
 'id':'c22','title_ar':'بنك الأسئلة: أيض الجلايكوجين وأمراض التخزين','title_en':'Question bank: glycogen metabolism and storage diseases',
 'pages':[290,307],
 'figcaps':{},
 'sections':[
  {'h_ar':'أسئلة الجلايكوجين من بنك أسئلة الكتاب','h_en':'Glycogen questions from the bank','pages':[290,307],
   'lead_ar':'إنزيمات التصنيع والتحلل والتنظيم والأمراض.',
   'ar':['فصل مراجعة من بنك أسئلة الكتاب عن أيض الجلايكوجين وأمراض التخزين، والإجابات مشروحة في الامتحان.',
    'النقاط الأساسية: UDP-glucose وglycogenin وsynthase (1,4) وbranching (1,6) للتصنيع، وphosphorylase (G1P) وdebranching (جلوكوز حر) للتحلل. phosphorylase a المفسفر نشط وsynthase يتثبط بالفسفرة، وcAMP رسول ثانوي.',
    'الأمراض: I نقص G6Pase، II نقص اللايسوسومي، III نقص debranching (limit dextrinosis)، IV نقص branching، V نقص phosphorylase العضلة، VI نقص phosphorylase الكبد.'],
   'tip_ar':'الترقيم: I وIII وVI وVIII كبد، V وVII عضل، II وIV قاتلة.'},
 ],
 'quiz':[_mk(t) for t in _Q],
}
