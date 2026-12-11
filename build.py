# مولّد موقع «سلّتي» — قالب «باور جل» بهوية سلّتي
import os, json, html
BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "docs")
DOMAIN = os.environ.get("SALTI_DOMAIN", "https://amar88791-droid.github.io/salti-store")
PREFIX = os.environ.get("SALTI_PREFIX", "/salti-store")
STORE = "https://2439298.sa.dukan.shop"
AR = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")
ar = lambda n: str(n).translate(AR)
esc = html.escape

CATS = {
  "kitchen": ("المطبخ", "🔪"), "clean": ("التنظيف", "🧽"), "bakhoor": ("البخور", "🪔"),
  "perfume": ("العطور", "🌸"), "beauty": ("العناية والجمال", "💇‍♀️"), "car": ("السيارة", "🚗"),
}

# id, slug, dukan hash, name, short, cats, imgs, badge, tiers[(qty,total,label)], specs, why
P = [
 ("582467","bakhoor-burner","1648124eeea34e95bb029194ef9ce626","المبخرة الكهربائية المحمولة","بخّر ثيابك وبيتك بثواني… بلا فحم ولا جمر ولا دخان أسود.",["bakhoor","car"],3,"الأكثر طلباً",
  [(1,179,"قطعة وحدة"),(2,270,"وحدة للبيت ووحدة للسيارة"),(3,348,"الأنسب للهدايا")],
  ["بخور بلا فحم ولا جمر","راس يدوّر ٣٦٠ درجة","تنشحن بكيبل وتمشي معك","قفل أمان وتطفي لحالها"],
  "مبخرة صغيرة بحجم الكف تنشحن بالكيبل. تحط قطعة البخور، تضغط الزر، والريحة تطلع خلال ثواني. الراس يدوّر عشان توجّه البخور على الشماغ والعباية والثوب، وفيها قفل أمان ما تشتغل بالغلط بالشنطة."),
 ("582497","electric-vegetable-cutter","c1ed25090f0a4fe2913f852f50ca2afe","قطّاعة الخضار الكهربائية — ضمان سنتين","سلطة كاملة بضغطة زر… شرائح متساوية ومرتّبة.",["kitchen"],3,"ضمان سنتين",
  [(1,159,"قطعة وحدة"),(2,280,"وحدة لك ووحدة لأمك")],
  ["٣ شفرات ستانلس ستيل دائرية","تنشحن بأقل من ساعة وتشتغل ٣ ساعات","زر مزدوج للأمان ووعاء يحمي يدك","آمنة على غسالة الصحون"],
  "قطّاعة كهربائية تشتغل بالشحن، تقطّع الخضار شرائح متساوية وناعمة وتخينة. حجمها مناسب للشقة والرحلات والكشتات، وتنفك وتنغسل بسهولة."),
 ("582503","cordless-cutter","0f2170d262b44e6c8ec348027d84a935","قطّاعة ومبشرة لاسلكية بالشحن","قطّع فوق القدر مباشرة… بدون سلك.",["kitchen"],1,"لاسلكية",
  [(1,159,"قطعة وحدة")],
  ["لاسلكية بالشحن مع مؤشر ضوئي","تشغيل بضغطة وحدة","خفيفة ومريحة باليد","تنفك وتنظف بسهولة"],
  "قطّاعة لاسلكية تشغّلها بضغطة وتقطّع الخضار بسرعة ودقة فوق القدر أو لوح التقطيع مباشرة."),
 ("582496","drum-grater","716292d0f1ee4c86897143e182c6e52c","مبشرة الطبل الذكية ٣ في ١","بشر وقطّع بثواني… وأصابعك بعيد عن الشفرة.",["kitchen"],3,"عرض قطعتين",
  [(1,99,"قطعة وحدة"),(2,170,"وحدة لك ووحدة هدية")],
  ["٣ شفرات ستانلس ستيل تتبدّل","قاعدة شفط ثابتة","أداة دفع تحمي أصابعك","تنفك وتنغسل بسهولة"],
  "مبشرة دوّارة تخلّص لك السلطة والجبن والمكسرات بلفّة يد، بدون جروح ولا تعب."),
 ("582498","charcoal-lighter","8dd15c4d4de44d3a8996feb8eafeb3e9","شعلة الفحم الكهربائية","ولّع الفحم بثواني… بلا ولاعة ولا كبريت ولا ريحة.",["bakhoor"],3,"بلا كبريت",
  [(1,149,"قطعة وحدة")],
  ["هواء ساخن ٢٠٠٠ واط","مقبض عازل للحرارة","زر يطفي لحاله إذا تركته","للمبخرة والمنقلة والمدفأة"],
  "شعلة هواء ساخن تولّع فحم المبخرة والشواء والمدفأة بسرعة، بدون مواد كيميائية."),
 ("582499","bakhoor-stand","4cdbf09a70f243829b8ff11e08e442e3","ستاند التبخير والتعليق ٢ في ١","علّق ثوبك وبخّره… بنفس المكان.",["bakhoor"],3,"جديد",
  [(1,199,"قطعة وحدة")],
  ["طوله ١٧٥ سم للثوب والعباية","علّاقة على شكل الأكتاف","صحن بخور ينفك وينظف","معدن قوي ضد الصدأ"],
  "ستاند أنيق يجمع بين علّاقة الثياب والمبخرة، عشان ثيابك تطلع جاهزة وريحتها عود."),
 ("582500","dish-brush","a27e96f8d6654ded9006834a7f2f8584","فرشاة الجلي الذكية مع موزّع الصابون","صابون وفرشاة… بيد وحدة.",["clean","kitchen"],3,"عرض قطعتين",
  [(1,89,"قطعة وحدة"),(2,140,"وفّر ٣٨ ريال")],
  ["خزان صابون مدمج","شعيرات ناعمة ما تخدش","تقلّل ملامسة يدك للصابون","قاعدة تمنع التسريب"],
  "فرشاة جلي فيها خزان صابون، تضغط الزر وينزل الصابون على الشعيرات مباشرة."),
 ("582501","dish-cloths","56bda95f0cfd42ccbb009006ab2fa34b","قماش الجلي السحري — ٢٠ قطعة","وداعاً للسلك اللي يخدش أوانيك.",["clean"],3,"عرض قطعتين",
  [(1,89,"قطعة وحدة"),(2,140,"وفّر ٣٨ ريال")],
  ["يشيل الدهون بسهولة","ما يخدش الأسطح","يجف بسرعة","ينغسل بالغسالة"],
  "قماش جلي شبكي يشيل الدهون وبقايا الأكل من القدور والأحواض والفرن، ويشتغل مع الصابون أو بدونه."),
 ("582504","hair-straightening-brush","ec5aea2c25be4fc8a4422caacfde193c","فرشاة فرد الشعر الحرارية","شعر ناعم ولامع… بدون صالون.",["beauty"],3,"الأكثر طلباً",
  [(1,179,"قطعة وحدة"),(2,300,"وحدة لك ووحدة لأختك")],
  ["٥ درجات حرارة","شاشة رقمية","تطفي لحالها بعد ٢٠ دقيقة","جهد مزدوج للسفر"],
  "فرشاة حرارية تفرد شعرك وتنعّمه بسرعة، مع تحكم كامل بالحرارة وأزرار بالمقبض."),
 ("582506","curl-brush","a582d1a6130948d5944379388770c5bc","فرشاة الفرد والتجعيد الحرارية","فرد أو تجعيد… بفرشاة وحدة.",["beauty"],3,"٢ في ١",
  [(1,149,"قطعة وحدة"),(2,260,"وفّري ٣٨ ريال")],
  ["تسخن بسرعة","تناسب كل أنواع الشعر","تحمي فروة الراس","سلك يدور بالكامل"],
  "فرشاة حرارية تعطيك شعر ناعم أو مموّج بدون تشابك، مع شاشة رقمية ودرجات حرارة متعددة."),
 ("582509","smart-car-light","5054d60cce54412e9b26fc958461f3fd","إضاءة السيارة الذكية بالحركة","نوّر سيارتك… بدون ما تلمس شي.",["car"],3,"جديد",
  [(1,119,"قطعة وحدة"),(2,200,"لسيارتك ولسيارة البيت")],
  ["تشتغل لحالها بالحركة","تطفي بعد ٥ دقايق","إضاءة هادية للعين","بطارية تنشحن وتدوم"],
  "إضاءة صغيرة تتعلّق على مراية السيارة، تشتغل لحالها أول ما تتحرك يدك وتطفي لحالها توفيراً للبطارية."),
 ("604957","vali-perfume","61fcd4ee5372416d820e739af4ad05ba","عطر فالي — للرجال والنساء ٢٠٠ مل","ريحة فخمة… تدوم معك طول اليوم.",["perfume"],1,"جديد",
  [(1,159,"قطعة وحدة"),(2,260,"وحدة لك ووحدة هدية"),(3,360,"للهدايا")],
  ["ثبات قوي لساعات","عنبري خشبي دافي","للدوام والمناسبات","حجم كبير ٢٠٠ مل"],
  "عطر فالي من قصة يناسب الرجال والنساء، بافتتاحية منعشة وقلب دافي من العنبر الأبيض."),
 ("604958","dirham-perfume","5e6fdc18d9e74f4584940353657e109e","عطر درهم + بخاخ جسم هدية","ريحة عربية شرقية… ومعها هدية.",["perfume"],1,"مع هدية",
  [(1,169,"قطعة وحدة"),(2,280,"وحدة لك ووحدة هدية"),(3,375,"للهدايا")],
  ["ريحة شرقية أصيلة","أو دو بارفيوم ١٠٠ مل","بخاخ جسم ٥٠ مل هدية","زجاجة أنيقة للإهداء"],
  "عطر درهم من أرض الزعفران، تركيز قوي يدوم، ومعه بخاخ جسم صغير يدخل الجيب والسيارة."),
 ("604959","car-air-freshener","6be62f315fa14adead6f765792d8bdd4","بخاخ معطر جو السيارة","سيارتك ريحتها جديدة… برشّة.",["car","perfume"],1,"جديد",
  [(1,99,"قطعة وحدة"),(2,160,"قطعتين"),(3,210,"لكل سيارات البيت")],
  ["يشيل روايح الدخان والأكل","للسجاد والمفارش","يوصل عبر التكييف","ما يخلّي بقع"],
  "بخاخ يشيل الروائح الكريهة من السيارة ويخليها منعشة فترة طويلة، وآمن على كل الأسطح."),
 ("604960","scented-shower-filters","786042e321f644049cac85868169e05c","فلاتر شاور معطّرة — ٤ روائح","شاور بريحة اللافندر… ومياه أنظف.",["beauty"],1,"جديد",
  [(1,169,"قطعة وحدة"),(2,280,"لحمامين")],
  ["لافندر وساكورا وليلي وياسمين","تنقّي مياه الشاور","ألطف على البشرة والشعر","تركيب بدون أدوات"],
  "فلاتر تركّبها بالشاور بثواني، تنقّي المياه وتعطي ريحة حلوة بكل حمام."),
]
P = [dict(zip(["id","slug","h","n","short","c","imgs","badge","tiers","specs","why"], p)) for p in P]
BY = {p["id"]: p for p in P}
UPSELL = {"582467":"582498","582498":"582467","582499":"582498","582497":"582501","582496":"582501","582500":"582501","582501":"582500",
          "582503":"582496","582504":"582506","582506":"582504","582509":"582467","604957":"604958","604958":"604957","604959":"582509","604960":"604957"}

CITIES = [
 ("riyadh","الرياض","العليا، الملز، النسيم، الروضة، الشفا، السويدي، الياسمين، النرجس","٢–٤ أيام"),
 ("jeddah","جدة","الحمراء، الروضة، الصفا، السلامة، النعيم، الشاطئ، أبحر","٢–٤ أيام"),
 ("makkah","مكة المكرمة","العزيزية، الشوقية، النسيم، الزاهر، العوالي","٣–٥ أيام"),
 ("madinah","المدينة المنورة","قباء، العزيزية، الخالدية، العنابس، سلطانة","٣–٥ أيام"),
 ("dammam","الدمام","الفيصلية، الشاطئ، النور، الريان، الفيحاء","٢–٤ أيام"),
 ("khobar","الخبر","العقربية، الثقبة، الحزام الذهبي، الراكة","٢–٤ أيام"),
 ("taif","الطائف","الحوية، الشهار، القيم، السلامة","٣–٥ أيام"),
 ("abha","أبها وخميس مشيط","المنسك، الخالدية، الموظفين، خميس مشيط","٣–٥ أيام"),
 ("tabuk","تبوك","المروج، الفيصلية، السليمانية، الروضة","٣–٥ أيام"),
 ("buraydah","بريدة والقصيم","الريان، الصفراء، الإسكان، عنيزة","٣–٥ أيام"),
 ("hail","حائل","السمراء، النقرة، المنتزه، الزبارة","٣–٥ أيام"),
 ("jazan","جازان","الشاطئ، الصفا، الروضة، صبيا","٣–٥ أيام"),
]

def url(p): return f"{STORE}/products/{p['h']}"
def img(p, i=1): return f"/img/{p['id']}_{i}.jpg"

HEAD = """<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{canon}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="{DOMAIN}{ogimg}"><meta property="og:type" content="website">
<link rel="icon" href="/img/logo.jpg"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800;900&display=swap"><link rel="stylesheet" href="/style.css">{ld}</head><body>
<header class="top"><div class="wrap"><a class="logo" href="/"><img src="/img/logo.jpg" alt="سلّتي"><span>سلّ<span class="brand-gold">تي</span></span></a>
<nav class="main"><a href="/#products">كل المنتجات</a><a href="/#cats">الأقسام</a><a href="/how-to-order/">كيف تطلب</a><a href="/delivery/">التوصيل</a><a href="/blog/">نصائح</a><a href="{STORE}/cart" rel="nofollow">🛒 السلة</a></nav></div></header>"""

SEALS = """<div class="seal-grid">
<div class="seal-card"><div class="seal-icon">🚚</div><div><div class="seal-title">توصيل مجاني لكل المملكة</div><p class="seal-desc">من الرياض لجدة والدمام وأبها وتبوك، يوصلك لباب بيتك.</p></div></div>
<div class="seal-card"><div class="seal-icon">💵</div><div><div class="seal-title">الدفع عند الاستلام</div><p class="seal-desc">لا بطاقة ولا تحويل، تدفع كاش للمندوب لما يوصلك الطلب.</p></div></div>
<div class="seal-card"><div class="seal-icon">⏱️</div><div><div class="seal-title">من ٢ إلى ٥ أيام</div><p class="seal-desc">من مستودعنا داخل السعودية، بدون جمارك ولا انتظار.</p></div></div>
<div class="seal-card"><div class="seal-icon">↩️</div><div><div class="seal-title">إرجاع خلال ٧ أيام</div><p class="seal-desc">إذا وصلك المنتج فيه مشكلة، نبدّله أو نرجعه بسهولة.</p></div></div></div>"""

def foot():
    cats = "".join(f'<a href="/#cat-{k}">{v[0]}</a>' for k, v in CATS.items())
    cities = "".join(f'<a href="/delivery/{c[0]}/">التوصيل إلى {c[1]}</a>' for c in CITIES[:6])
    return f"""<footer><div class="wrap"><div><h4>سلّتي</h4><p>متجر سعودي لكل احتياجات بيتك: المطبخ، التنظيف، العناية، البخور والعطور. توصيل مجاني لكل المملكة والدفع عند الاستلام.</p></div>
<div><h4>الأقسام</h4>{cats}</div><div><h4>التوصيل</h4>{cities}<a href="/delivery/">كل المدن</a></div>
<div><h4>معلومات</h4><a href="/how-to-order/">كيف تطلب</a><a href="/delivery/">التوصيل والإرجاع</a><a href="/blog/">نصائح وأفكار</a><a href="{STORE}/cart" rel="nofollow">سلة المشتريات</a></div></div></footer>
<script>
(function(){{const t=document.querySelectorAll('[data-timer]');if(!t.length)return;const A=n=>String(n).padStart(2,'0').replace(/\\d/g,d=>'٠١٢٣٤٥٦٧٨٩'[d]);
function tick(){{const now=new Date(),r=new Date(now.getTime()+(now.getTimezoneOffset()+180)*60000),e=new Date(r);e.setHours(23,59,59,0);e.setDate(e.getDate()+((5-e.getDay()+7)%7));
let s=Math.max(0,Math.floor((e-r)/1000));const d=Math.floor(s/86400);s%=86400;const h=Math.floor(s/3600);s%=3600;const m=Math.floor(s/60);s%=60;
t.forEach(x=>x.innerHTML='⏳ ينتهي العرض بعد: '+[[d,'يوم'],[h,'ساعة'],[m,'دقيقة'],[s,'ثانية']].map(([v,l])=>'<b>'+A(v)+'<small>'+l+'</small></b>').join(''));}}
tick();setInterval(tick,1000);}})();
document.querySelectorAll('.pack-tab').forEach(t=>t.addEventListener('click',()=>{{t.parentElement.querySelectorAll('.pack-tab').forEach(x=>x.classList.remove('active'));t.classList.add('active');}}));
const ri=document.querySelector('.radar-input');if(ri)ri.addEventListener('input',()=>{{const q=ri.value.trim();document.querySelectorAll('.radar-item').forEach(a=>a.style.display=!q||a.dataset.name.includes(q)?'':'none');}});
</script></body></html>"""

def page(path, title, desc, body, ogimg="/img/582467_1.jpg", ld=""):
    d = os.path.join(OUT, path); os.makedirs(d, exist_ok=True)
    canon = f"{DOMAIN}/{path}" if path else f"{DOMAIN}/"
    h = HEAD.format(title=esc(title), desc=esc(desc), canon=canon, DOMAIN=DOMAIN, ogimg=ogimg, ld=ld, STORE=STORE)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(h + body + foot())
    return canon

def pcard(p):
    t1 = p["tiers"][0][1]; off = f'<span class="offer-chip">{esc(p["tiers"][1][2])}: {ar(p["tiers"][1][1])} ر.س</span>' if len(p["tiers"]) > 1 else ""
    return f"""<a class="pcard" href="/p/{p['slug']}/"><span class="ptile"><img loading="lazy" src="{img(p)}" alt="{esc(p['n'])}"><span class="pbadge">{esc(p['badge'])}</span></span>
<span class="pbody"><span class="pname">{esc(p['n'])}</span><span class="ptag">{esc(p['short'])}</span>{off}<span class="price-line">{ar(t1)} <small>ر.س — توصيل مجاني</small></span></span></a>"""

def packs(p, heading):
    tabs = ""
    base = p["tiers"][0][1]
    for i, (q, total, label) in enumerate(p["tiers"]):
        save = base * q - total
        rib = '<div class="ribbon">🔥 الأكثر طلباً</div>' if i == 1 else ""
        sv = f'<div class="p-save">وفّر {ar(save)} ر.س</div>' if save > 0 else '<div style="font-size:12px;color:var(--text-dim)">تجربة أولى</div>'
        tabs += f'<div class="pack-tab{" active" if i == (1 if len(p["tiers"])>1 else 0) else ""}">{rib}<div class="p-title">{"قطعة وحدة" if q==1 else ("قطعتين" if q==2 else ar(q)+" قطع")}</div><div class="p-price">{ar(total)} ر.س</div>{sv}<div style="font-size:12px;color:var(--text-muted)">{esc(label)}</div></div>'
    return f"""<div class="pack-selector-card"><h3>{heading}</h3><div class="pack-tabs" style="grid-template-columns:repeat({len(p['tiers'])},1fr)">{tabs}</div>
<p style="margin:0 0 10px;font-size:13.5px">العرض المختار يظهر لك تلقائياً بصفحة الطلب. 🚚 التوصيل مجاني والدفع عند الاستلام.</p>
<a class="btn btn-gold" style="width:100%" href="{url(p)}" rel="nofollow">اطلب الآن — الدفع عند الاستلام</a></div>"""

def radar():
    items = "".join(f'<a class="radar-item" data-name="{c[1]} {c[2]}" href="/delivery/{c[0]}/"><span>📍 {c[1]}</span><span class="eta-badge">{c[3]}</span></a>' for c in CITIES)
    return f'<div class="radar-box"><h3>ابحث عن مدينتك لمعرفة مدة التوصيل:</h3><input class="radar-input" placeholder="اكتب اسم مدينتك… (الرياض، جدة، الدمام)"><div class="radar-results">{items}</div></div>'

FAQ = """<div class="faq">
<details open><summary>كيف أطلب؟</summary><p>اختر المنتج والعرض، اضغط «اطلب الآن»، واكتب اسمك وعنوانك ورقم جوالك. بنتصل فيك نأكد الطلب ونشحنه.</p></details>
<details><summary>متى أدفع؟</summary><p>تدفع كاش للمندوب لما يوصلك الطلب. ما تدفع ولا ريال قبل الاستلام.</p></details>
<details><summary>كم ياخذ التوصيل؟</summary><p>من ٢ إلى ٥ أيام حسب مدينتك، والتوصيل مجاني لكل مناطق المملكة.</p></details>
<details><summary>إذا ما عجبني المنتج؟</summary><p>تقدر ترجعه خلال ٧ أيام من الاستلام.</p></details></div>"""

urls = []
# ===== الرئيسية
deal = BY["582467"]
cats_html = "".join(f'<a class="cat-card" href="#cat-{k}"><div class="e">{v[1]}</div><b>{v[0]}</b><small>{ar(sum(1 for p in P if k in p["c"]))} منتجات</small></a>' for k, v in CATS.items())
cat_sections = ""
for k, v in CATS.items():
    items = [p for p in P if k in p["c"]]
    cat_sections += f'<h2 id="cat-{k}">{v[1]} {v[0]}</h2><div class="grid g4">{"".join(pcard(p) for p in items)}</div>'
home = f"""<section class="hero"><div class="wrap"><div class="phero-split"><div>
<div class="hero-tag">🔥 توصيل مجاني لكل مناطق المملكة</div>
<h1>سلّتي — <span class="gold-text">كل اللي يحتاجه بيتك في مكان واحد</span></h1>
<p class="lead">أدوات مطبخ ذكية، تنظيف أسهل، عناية بالشعر، عطور ومباخر عصرية بلا فحم. منتجات من مستودعنا داخل السعودية، توصلك من ٢ إلى ٥ أيام، وتدفع لما يوصلك الطلب.</p>
<div class="cta-row"><a class="btn btn-gold" href="#products">تسوّق الحين ↓</a><a class="btn btn-line" href="#deal">⚡ عرض الأسبوع</a></div>{SEALS}</div>
<div class="hero-packshot" id="deal"><span class="packshot-badge">⚡ عرض الأسبوع</span><img src="{img(deal)}" alt="{esc(deal['n'])}" style="width:100%;border-radius:16px;background:#fff">
<h3 style="margin-top:14px">{esc(deal['n'])}</h3><div class="price-line" style="justify-content:center">قطعتين بـ {ar(270)} ر.س <small>بدل {ar(358)}</small></div>
<div class="timer" data-timer style="justify-content:center"></div><a class="btn btn-gold" style="width:100%" href="/p/{deal['slug']}/">شوف العرض</a></div></div></div></section>
<section class="soft" id="cats"><div class="wrap"><h2>تسوّق حسب القسم</h2><div class="cat-grid">{cats_html}</div></div></section>
<section id="products"><div class="wrap"><h2>كل المنتجات</h2><div class="grid g4">{"".join(pcard(p) for p in P)}</div>{cat_sections}</div></section>
<section class="soft"><div class="wrap">{packs(deal, "🌙 صندوق هدايا رمضان يبدأ من المبخرة — اختر عرضك:")}</div></section>
<section><div class="wrap"><h2>التوصيل لكل مدن المملكة</h2>{radar()}</div></section>
<section class="soft"><div class="wrap"><h2>أسئلة تهمّك</h2>{FAQ}</div></section>"""
ld = '<script type="application/ld+json">' + json.dumps({"@context":"https://schema.org","@type":"Store","name":"سلّتي","url":DOMAIN,"image":DOMAIN+"/img/logo.jpg","priceRange":"٨٩–١٩٩ ر.س","areaServed":"SA","paymentAccepted":"Cash on delivery"}, ensure_ascii=False) + '</script>'
urls.append(page("", "سلّتي — كل اللي يحتاجه بيتك في مكان واحد | توصيل مجاني والدفع عند الاستلام",
                 "أدوات المطبخ والتنظيف والعناية والعطور والمباخر. توصيل مجاني لكل مدن السعودية خلال ٢–٥ أيام والدفع عند الاستلام.", home, ld=ld))

# ===== صفحات المنتجات
for p in P:
    up = BY[UPSELL[p["id"]]]
    specs = "".join(f'<div class="spec-item"><span class="i">✓</span>{esc(s)}</div>' for s in p["specs"])
    thumbs = "".join(f'<img src="{img(p,i)}" alt="" style="width:70px;height:70px;object-fit:contain;background:#fff;border-radius:10px;border:1px solid var(--border-card)">' for i in range(2, p["imgs"] + 1))
    related = [x for x in P if x["id"] != p["id"] and set(x["c"]) & set(p["c"])][:4] or P[:4]
    body = f"""<div class="wrap"><nav class="crumbs"><a href="/">الرئيسية</a> › <a href="/#cat-{p['c'][0]}">{CATS[p['c'][0]][0]}</a> › {esc(p['n'])}</nav></div>
<section class="hero"><div class="wrap"><div class="phero"><div><div class="pvisual"><img src="{img(p)}" alt="{esc(p['n'])}"><span class="sz">{esc(p['badge'])}</span></div><div style="display:flex;gap:8px;margin-top:10px">{thumbs}</div></div>
<div><div class="hero-tag">🚚 توصيل مجاني والدفع عند الاستلام</div><h1>{esc(p['n'])}</h1><p class="lead">{esc(p['short'])}</p>
<div class="price-line" style="font-size:26px">{ar(p['tiers'][0][1])} <small>ر.س — شامل التوصيل</small></div><div class="spec-box">{specs}</div>
{packs(p, "اختر العرض المناسب لك:")}</div></div>{SEALS}</div></section>
<section class="soft"><div class="wrap"><h2>ليش {esc(p['n'])}؟</h2><p>{esc(p['why'])}</p>
<div class="card" style="display:flex;gap:16px;align-items:center;margin-top:18px"><img src="{img(up)}" alt="" style="width:84px;height:84px;object-fit:contain;background:#fff;border-radius:12px">
<div><h3>🎁 يكمّله: {esc(up['n'])}</h3><p style="margin:0">أضفه لنفس الطلب ويطلع لك بسعر خاص بالسلة.</p></div><a class="btn btn-line" href="/p/{up['slug']}/">شوفه</a></div></div></section>
<section><div class="wrap"><h2>كيف تطلب؟</h2><ol class="steps"><li>اختر العرض واضغط «اطلب الآن».</li><li>اكتب اسمك وعنوانك ورقم جوالك.</li><li>بنتصل فيك نأكد الطلب ونشحنه خلال ٢–٥ أيام.</li><li>تستلم وتدفع كاش للمندوب.</li></ol>
<h2>منتجات قد تعجبك</h2><div class="grid g4">{"".join(pcard(x) for x in related)}</div>{radar()}</div></section>
<div class="sticky-buy"><b>{ar(p['tiers'][0][1])} ر.س</b><a class="btn btn-gold" href="{url(p)}" rel="nofollow">اطلب الآن</a></div>"""
    pld = '<script type="application/ld+json">' + json.dumps({"@context":"https://schema.org","@type":"Product","name":p["n"],"image":DOMAIN+img(p),"description":p["why"],
        "offers":{"@type":"Offer","price":p["tiers"][0][1],"priceCurrency":"SAR","availability":"https://schema.org/InStock","url":f"{DOMAIN}/p/{p['slug']}/"}}, ensure_ascii=False) + '</script>'
    urls.append(page(f"p/{p['slug']}/", f"{p['n']} — {ar(p['tiers'][0][1])} ر.س | سلّتي", f"{p['short']} توصيل مجاني لكل السعودية والدفع عند الاستلام.", body, ogimg=img(p), ld=pld))

# ===== المدن
for slug, name, areas, eta in CITIES:
    body = f"""<div class="wrap"><nav class="crumbs"><a href="/">الرئيسية</a> › <a href="/delivery/">التوصيل</a> › {name}</nav></div>
<section class="hero"><div class="wrap"><div class="hero-tag">🚚 توصيل مجاني والدفع كاش للمندوب</div><h1>توصيل منتجات البيت والعناية إلى {name} — <span class="gold-text">الدفع عند الاستلام</span></h1>
<p class="lead">نوصل طلبك لباب بيتك في {name} خلال {eta}، مجاناً، وتدفع لما تستلم. أدوات مطبخ، تنظيف، عناية، عطور ومباخر.</p>{SEALS}</div></section>
<section class="soft"><div class="wrap"><h2>تغطيتنا داخل {name}</h2><div class="card"><h3>📍 أحياء يوصلها المندوب:</h3><p style="margin:0">{areas}، وكل أحياء {name} الثانية.</p></div>
<div class="card" style="margin-top:12px"><h3>⏱️ مدة التوصيل:</h3><p style="margin:0">{eta} من تأكيد الطلب.</p></div></div></section>
<section><div class="wrap"><h2>الأكثر طلباً في {name}</h2><div class="grid g4">{"".join(pcard(BY[i]) for i in ["582467","582504","582497","604958"])}</div>{radar()}</div></section>"""
    urls.append(page(f"delivery/{slug}/", f"توصيل إلى {name} — الدفع عند الاستلام | سلّتي", f"منتجات البيت والعناية والعطور توصيل مجاني إلى {name} خلال {eta} والدفع عند الاستلام.", body))

# ===== التوصيل + كيف تطلب
body = f"""<div class="wrap"><nav class="crumbs"><a href="/">الرئيسية</a> › التوصيل</nav></div><section class="hero"><div class="wrap"><h1>التوصيل والإرجاع</h1><p class="lead">توصيل مجاني لكل مناطق المملكة من مستودع داخل السعودية، والدفع عند الاستلام.</p>{SEALS}
<div class="tablebox"><table><thead><tr><th>المدينة</th><th>مدة التوصيل</th><th>الرسوم</th></tr></thead><tbody>{"".join(f'<tr><td><a href="/delivery/{c[0]}/">{c[1]}</a></td><td class="num">{c[3]}</td><td>مجاني</td></tr>' for c in CITIES)}</tbody></table></div>
<h2>الإرجاع</h2><p>إذا وصلك المنتج فيه عيب أو غلط، تقدر ترجعه أو تبدّله خلال ٧ أيام من الاستلام.</p>{radar()}</div></section>"""
urls.append(page("delivery/", "التوصيل والإرجاع | سلّتي", "توصيل مجاني لكل مدن السعودية خلال ٢–٥ أيام، الدفع عند الاستلام، وإرجاع خلال ٧ أيام.", body))
body = f"""<div class="wrap"><nav class="crumbs"><a href="/">الرئيسية</a> › كيف تطلب</nav></div><section class="hero"><div class="wrap"><h1>كيف تطلب من سلّتي؟</h1><p class="lead">٤ خطوات بسيطة، وما تدفع شي قبل ما يوصلك طلبك.</p>
<ol class="steps"><li>اختر المنتج والعرض اللي يناسبك (قطعة، قطعتين أو أكثر).</li><li>اضغط «اطلب الآن» واكتب اسمك وعنوانك ورقم جوالك.</li><li>بنتصل فيك نأكد الطلب، وبعدها نشحنه من مستودعنا داخل السعودية.</li><li>يوصلك خلال ٢–٥ أيام، تفحصه وتدفع كاش للمندوب.</li></ol>{SEALS}<h2>أسئلة تهمّك</h2>{FAQ}</div></section>"""
urls.append(page("how-to-order/", "كيف تطلب | سلّتي", "طريقة الطلب من سلّتي بالدفع عند الاستلام خطوة بخطوة.", body))

# ===== المدونة
import sys as _sys
_sys.path.insert(0, BASE)
from articles import ARTICLES
cards = ""
for a in ARTICLES:
    ap = BY[a["img"]]
    rel = "".join(pcard(BY[i]) for i in a["related"])
    body = f"""<div class="wrap"><nav class="crumbs"><a href="/">الرئيسية</a> › <a href="/blog/">نصائح</a> › {esc(a['title'])}</nav></div>
<section class="hero"><div class="wrap" style="max-width:820px"><div class="hero-tag">💡 نصائح سلّتي</div><h1>{esc(a['title'])}</h1><p class="lead">{esc(a['desc'])}</p>
<img src="{img(ap)}" alt="{esc(a['title'])}" style="width:100%;max-height:420px;object-fit:contain;background:#fff;border-radius:18px;margin:10px 0 20px">
<article class="post">{a['body']}</article></div></section>
<section class="soft"><div class="wrap"><h2>منتجات من المقال</h2><div class="grid g4">{rel}</div></div></section>"""
    ald = '<script type="application/ld+json">' + json.dumps({"@context":"https://schema.org","@type":"Article","headline":a["title"],"description":a["desc"],"image":DOMAIN+img(ap),"inLanguage":"ar","publisher":{"@type":"Organization","name":"سلّتي","logo":{"@type":"ImageObject","url":DOMAIN+"/img/logo.jpg"}},"datePublished":"2026-12-11"}, ensure_ascii=False) + '</script>'
    urls.append(page(f"blog/{a['slug']}/", f"{a['title']} | سلّتي", a["desc"], body, ogimg=img(ap), ld=ald))
    cards += f'<a class="pcard" href="/blog/{a["slug"]}/"><span class="ptile"><img loading="lazy" src="{img(ap)}" alt=""></span><span class="pbody"><span class="pname">{esc(a["title"])}</span><span class="ptag">{esc(a["desc"])}</span><span class="price-line">اقرأ المقال ←</span></span></a>'
urls.append(page("blog/", "نصائح وأفكار للبيت والعناية | سلّتي", "مقالات ونصائح عملية عن البخور والعطور والمطبخ والهدايا من سلّتي.",
  f'<div class="wrap"><nav class="crumbs"><a href="/">الرئيسية</a> › نصائح</nav></div><section class="hero"><div class="wrap"><h1>نصائح وأفكار <span class="gold-text">لبيتك</span></h1><p class="lead">حيل عملية للبخور والعطور والمطبخ والهدايا.</p><div class="grid g3">{cards}</div></div></section>'))
BLOG_CARDS = cards

# ===== 404 + sitemap + robots
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, "404.html"), "w", encoding="utf-8").write(HEAD.format(title="الصفحة غير موجودة | سلّتي", desc="", canon=DOMAIN, DOMAIN=DOMAIN, ogimg="/img/logo.jpg", ld="", STORE=STORE)
    + '<section class="hero"><div class="wrap"><h1>الصفحة غير موجودة</h1><p class="lead">يمكن الرابط تغيّر. تفضل تصفح كل المنتجات.</p><a class="btn btn-gold" href="/#products">كل المنتجات</a></div></section>' + foot())
open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{u}</loc></url>" for u in urls) + "</urlset>")
open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8").write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
import shutil
shutil.copy(os.path.join(BASE, "style.css"), os.path.join(OUT, "style.css"))
if os.path.exists(os.path.join(OUT, "img")): shutil.rmtree(os.path.join(OUT, "img"))
shutil.copytree(os.path.join(BASE, "img"), os.path.join(OUT, "img"))
# مسار الموقع على «جيت هب»
import re as _re
for root, _, files in os.walk(OUT):
    for f in files:
        if f.endswith(".html"):
            fp = os.path.join(root, f); s = open(fp, encoding="utf-8").read()
            s = _re.sub(r'(href|src)="/(?!/)', lambda m: f'{m.group(1)}="{PREFIX}/', s)
            open(fp, "w", encoding="utf-8").write(s)
open(os.path.join(OUT, ".nojekyll"), "w").write("")
hp = os.path.join(OUT, "index.html"); hs = open(hp, encoding="utf-8").read()
hs = hs.replace('<section class="soft"><div class="wrap"><h2>أسئلة تهمّك</h2>', f'<section><div class="wrap"><h2>💡 نصائح من سلّتي</h2><div class="grid g3">{BLOG_CARDS.replace(chr(34)+"/blog/", chr(34)+PREFIX+"/blog/").replace(chr(34)+"/img/", chr(34)+PREFIX+"/img/")}</div></div></section><section class="soft"><div class="wrap"><h2>أسئلة تهمّك</h2>', 1)
open(hp, "w", encoding="utf-8").write(hs)
print("pages:", len(urls))
