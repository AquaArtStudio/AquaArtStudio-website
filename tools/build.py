import os, html

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = "https://static.wixstatic.com/media/63cc90_"
def img(id_, w=1200, h=1200):
    return f"{W}{id_}/v1/fit/w_{w},h_{h},q_80/photo.jpg"

LOGO = img("728723a64be048fb8127f052ec4ea1e6~mv2.png", 480, 200)
I = {
    "ink": img("84ac2f7c3ec14ef78c53a8bf83fa7bfa~mv2.jpg"),
    "class": img("7bc3532189284930980c79587a680875~mv2.jpg"),
    "teacher": img("dc3a1e0b049340a2bfbf1003382a025e~mv2.jpg"),
    "paper": img("09ea3eaa42b14e07ab73a43aa9b3869d~mv2.jpg"),
    "papercut": img("7df8f89aa6764530b57b207044619753~mv2.jpg"),
    "landscape": img("b8dc965a71fc41669734982a055f0daa~mv2.jpeg"),
    "embroidery": img("902481ac80c14a8fb82d1b8728a44897~mv2.jpg"),
    "brush": img("5a8ff2a6734a4457a88c6a309996b2d0~mv2.jpg"),
    "ceramics": img("e3cd409c7bfa4a09acf4ace0c7afcce8~mv2.jpg"),
    "forest": img("749a3fd7fab94995841371fc9b13bdf4~mv2.jpg"),
}
EMAIL = "hello@aquaartstudio.com"
AACA_URL = "https://australian-asian-cultural-association.github.io/AACA-Website/"
PAGES = ["index", "about", "programs", "partners", "aaca"]

T = {
"en": dict(
    lang="en", other="中文", menu="Menu",
    nav=["Home", "About Us", "Programs", "Partners", "AACA"],
    titles=["Aqua Art Studio", "About Us", "Programs", "Partners", "AACA"],
    tagline="Chinese art, craft and culture in Sydney",
    footer="Aqua Art Studio · Sydney, Australia",
    contact_h="Get in touch",
    contact_p="Questions about lessons, events or camps? Send us an email and we will get back to you.",
    loc_l="Location", loc_v="Sydney, NSW",
    email_l="Email", social_l="Follow us", social_v="WeChat and social links coming soon",
    enquire="Enquire", email_us="Email us",
),
"zh": dict(
    lang="zh-Hans", other="English", menu="菜单",
    nav=["首页", "关于我们", "课程活动", "合作伙伴", "AACA"],
    titles=["Aqua Art Studio", "关于我们", "课程活动", "合作伙伴", "AACA"],
    tagline="在悉尼，用艺术传承中华文化",
    footer="Aqua Art Studio · 澳大利亚悉尼",
    contact_h="联系我们",
    contact_p="想了解课程、活动或家庭营？请给我们发邮件，我们会尽快回复。",
    loc_l="地点", loc_v="悉尼，新南威尔士州",
    email_l="邮箱", social_l="关注我们", social_v="微信和社交媒体即将开通",
    enquire="咨询", email_us="发邮件给我们",
),
}

def contact(t):
    return f"""
<section id="contact" class="band">
  <div class="wrap">
    <div class="section-head">
      <h2>{t['contact_h']}</h2>
      <p>{t['contact_p']}</p>
    </div>
    <div class="contact">
      <div><span class="label">{t['loc_l']}</span><span class="value">{t['loc_v']}</span></div>
      <div><span class="label">{t['email_l']}</span><a class="value" href="mailto:{EMAIL}">{EMAIL}</a></div>
      <div><span class="label">{t['social_l']}</span><span class="value" style="font-size:1.05rem">{t['social_v']}</span></div>
    </div>
  </div>
</section>"""

def body_index(L, t):
    if L == "en":
        hero = ("Celebrating Chinese Culture Through Art",
                "Aqua Art Studio brings Sydney's Chinese cultural community together through art, craft, music, and shared experience.",
                "Join a Lesson", "Our Offerings")
        off_h = "Our Offerings"
        cards = [
            ("brush", "Weekly Art Lessons", "Explore the beauty of traditional Chinese brushwork and ink wash techniques through our structured weekly sessions for all ages.", "Enrol now"),
            ("papercut", "Craft Events", "Join us for hands-on workshops where we celebrate cultural heritage through activities like silk painting and paper cutting.", "View events"),
            ("forest", "Family Camps", "Deepen your connection to Chinese culture during our weekend camps, with shared art projects and cultural storytelling.", "Book a camp"),
        ]
        ticker = "GLOBAL COLLABORATIONS • ARTISTS • CULTURAL ASSOCIATIONS • "
        col_h = "Who we work with"
        cols = [("Traditional Ink Artists", "Partnerships with masters of brush and ink."),
                ("Cultural Associations", "Working with local heritage groups."),
                ("Contemporary Sculptors", "Exploring modern forms in traditional spaces."),
                ("Art Therapy Groups", "Supporting mental wellbeing through art."),
                ("Global Exhibitions", "Sharing our cultural stories with the world."),
                ("Community Workshops", "Empowering local artists and families.")]
        gal_h = "From the studio"
        gal_p = "A look at our weekly lessons, craft events and art therapy sessions."
        gal = [("ink", "Ink Painting", "Mastering the brushstroke."),
               ("class", "Calligraphy", "The beauty of the written word."),
               ("ceramics", "Ceramics", "The art of the handmade."),
               ("embroidery", "Embroidery", "Silk thread and fine detail."),
               ("landscape", "Landscape", "Mountains and water in ink."),
               ("papercut", "Paper Cutting", "Crafting light and memory.")]
    else:
        hero = ("用艺术传承中华文化",
                "Aqua Art Studio 通过绘画、手工、音乐和共同的体验，把悉尼的华人文化社区联系在一起。",
                "报名上课", "我们的课程")
        off_h = "我们的课程"
        cards = [
            ("brush", "每周美术课", "在每周固定的课堂上，学习中国传统笔墨和水墨技法，适合各个年龄。", "立即报名"),
            ("papercut", "手工活动", "参加动手工作坊，通过丝绸画、剪纸等活动，体验传统文化之美。", "查看活动"),
            ("forest", "家庭营", "在周末家庭营里，一起完成艺术作品、听文化故事，加深与中华文化的联系。", "预订家庭营"),
        ]
        ticker = "国际合作 • 艺术家 • 文化社团 • "
        col_h = "我们的合作伙伴类型"
        cols = [("传统水墨画家", "与笔墨名家合作。"),
                ("文化社团", "与本地传统文化团体合作。"),
                ("当代雕塑家", "在传统空间中探索现代形式。"),
                ("艺术疗愈团体", "用艺术支持身心健康。"),
                ("国际展览", "向世界讲述我们的文化故事。"),
                ("社区工作坊", "支持本地艺术家和家庭。")]
        gal_h = "工作室剪影"
        gal_p = "每周美术课、手工活动和艺术疗愈活动的精彩瞬间。"
        gal = [("ink", "水墨画", "笔墨之间的功夫。"),
               ("class", "书法", "文字之美。"),
               ("ceramics", "陶艺", "手作之美。"),
               ("embroidery", "刺绣", "丝线与细节。"),
               ("landscape", "山水", "水墨中的山与水。"),
               ("papercut", "剪纸", "剪出光影与记忆。")]
    cards_html = "\n".join(f"""      <article class="card">
        <img src="{I[k]}" alt="" loading="lazy">
        <h3>{h}</h3><p>{p}</p>
        <a class="btn ghost" href="programs.html">{b}</a>
      </article>""" for k, h, p, b in cards)
    cols_html = "\n".join(f'      <div><small>{i+1:02d}</small><h3>{h}</h3><p>{p}</p></div>' for i, (h, p) in enumerate(cols))
    gal_html = "\n".join(f'      <figure><img src="{I[k]}" alt="{h}" loading="lazy"><figcaption><strong>{h}</strong>{p}</figcaption></figure>' for k, h, p in gal)
    return f"""
<section class="hero">
  <div class="wrap">
    <div class="stack">
      <h1>{hero[0]}</h1>
      <p>{hero[1]}</p>
      <div class="btns"><a class="btn" href="programs.html">{hero[2]}</a><a class="btn ghost" href="#offerings">{hero[3]}</a></div>
    </div>
    <img src="{I['embroidery']}" alt="">
  </div>
</section>
<section id="offerings" class="band">
  <div class="wrap">
    <div class="section-head"><h2>{off_h}</h2></div>
    <div class="cards">
{cards_html}
    </div>
  </div>
</section>
<div class="ticker" aria-hidden="true"><span>{ticker * 8}</span></div>
<section>
  <div class="wrap">
    <div class="section-head"><h2>{col_h}</h2></div>
    <div class="list">
{cols_html}
    </div>
  </div>
</section>
<section class="band">
  <div class="wrap">
    <div class="section-head"><h2>{gal_h}</h2><p>{gal_p}</p></div>
    <div class="gallery">
{gal_html}
    </div>
  </div>
</section>""" + contact(t)

def body_about(L, t):
    if L == "en":
        s = dict(h="Our Story",
            p1="Aqua Art Studio brings Sydney's Chinese cultural community together through art, craft, music, and shared experience.",
            p2="We are a Chinese cultural community group based in Sydney, Australia. Through weekly art lessons, special craft events, family camps, and partnerships with artists across Australia and China, we create spaces where people of all ages can connect, create, and celebrate Chinese culture.",
            p3="Whether you're picking up a brush for the first time or discovering a lifelong passion, there is a place for you here.",
            th="Our Teacher", tn="[Teacher name]",
            tp="With over 25 years of experience in traditional Chinese ink painting and contemporary calligraphy, our teacher brings a unique perspective to the studio, bridging ancient heritage and modern expression through weekly workshops and art therapy sessions.",
            tags=["Ink Painting", "Calligraphy", "Art Therapy"])
    else:
        s = dict(h="我们的故事",
            p1="Aqua Art Studio 通过绘画、手工、音乐和共同的体验，把悉尼的华人文化社区联系在一起。",
            p2="我们是位于澳大利亚悉尼的华人文化社区团体。通过每周美术课、手工活动、家庭营，以及与澳大利亚和中国艺术家的合作，我们为各个年龄的人提供一个交流、创作、共同感受中华文化的地方。",
            p3="无论您是第一次拿起毛笔，还是想发展一生的爱好，这里都有您的位置。",
            th="我们的老师", tn="【老师姓名】",
            tp="老师在中国传统水墨画和当代书法方面有超过 25 年的经验，通过每周的工作坊和艺术疗愈活动，把古老的传统与现代的表达结合在一起。",
            tags=["水墨画", "书法", "艺术疗愈"])
    tags = "".join(f"<span>{x}</span>" for x in s["tags"])
    return f"""
<section class="page-hero">
  <div class="wrap">
    <div class="stack"><h1>{s['h']}</h1><p>{s['p1']}</p></div>
    <img src="{I['ink']}" alt="">
  </div>
</section>
<section class="band">
  <div class="wrap row">
    <img src="{I['class']}" alt="" loading="lazy">
    <div class="stack"><p>{s['p2']}</p><p>{s['p3']}</p></div>
  </div>
</section>
<section>
  <div class="wrap person">
    <img src="{I['teacher']}" alt="" loading="lazy">
    <div class="stack">
      <p class="eyebrow">{s['th']}</p>
      <h2>{s['tn']}</h2>
      <p>{s['tp']}</p>
      <div class="tags">{tags}</div>
    </div>
  </div>
</section>""" + contact(t)

def rows(items, t):
    out = []
    for i, (k, h, ps, note) in enumerate(items):
        paras = "".join(f"<p>{p}</p>" for p in ps)
        n = f'<p class="note">{note}</p>' if note else ""
        out.append(f"""    <div class="row{' flip' if i % 2 else ''}">
      <img src="{I[k]}" alt="" loading="lazy">
      <div class="stack"><h3>{h}</h3>{paras}{n}<a class="btn ghost" href="#contact" style="justify-self:start">{t['enquire']}</a></div>
    </div>""")
    return "\n".join(out)

def body_programs(L, t):
    if L == "en":
        h, p, sh = ("Discover the Art of Creative Mastery",
            "Explore our programs in Chinese ink brushwork and traditional crafts. From weekly art lessons to hands-on workshops, find the right way to express your cultural heritage.",
            "Traditional Chinese Art Programs")
        items = [
            ("brush", "Weekly Art Lessons", ["Our weekly art lessons run throughout the school term and are open to children and adults. Classes explore a range of styles and techniques, from traditional Chinese ink painting to contemporary mixed media, guided by experienced and passionate teachers.", "Whether you're a curious beginner or a developing artist, our lessons offer a warm and encouraging place to grow."], ""),
            ("papercut", "Community Craft Events", ["Several times a year, we hold hands-on craft events where participants make handmade cards, decorations and small artworks. These are sold in the Hornsby Hospital Gift Shop, bringing a touch of warmth and artistry to patients, visitors and staff."], ""),
            ("forest", "Family Art Therapy Camps", ["Our family camps offer a restful retreat where art becomes a way to connect and feel well. Held several times a year, the camps bring families together in a peaceful setting for guided art therapy activities that help everyone slow down, express themselves and build closer bonds."], ""),
        ]
    else:
        h, p, sh = ("发现艺术创作的乐趣",
            "了解我们的中国笔墨和传统手工课程。从每周美术课到动手工作坊，总有一种方式适合您表达自己的文化传承。",
            "中国传统艺术课程")
        items = [
            ("brush", "每周美术课", ["每周美术课在学期中进行，儿童和成人都可以参加。课程内容从中国传统水墨画到当代综合材料，由经验丰富、热爱教学的老师指导。", "无论您是好奇的初学者，还是已有基础的学习者，这里都是一个温暖、鼓励成长的地方。"], ""),
            ("papercut", "社区手工活动", ["我们每年举办几次手工活动，大家一起制作贺卡、装饰品和小型艺术品。这些作品在 Hornsby 医院礼品店出售，为病人、访客和医护人员带去温暖和艺术气息。"], ""),
            ("forest", "家庭艺术疗愈营", ["家庭营是一个放松身心的地方，让艺术成为连接彼此、关爱健康的方式。家庭营每年举办几次，在安静的环境里，由老师带领大家进行艺术疗愈活动，帮助每个人慢下来、自由表达，拉近家人之间的距离。"], ""),
        ]
    return f"""
<section class="page-hero">
  <div class="wrap">
    <div class="stack"><h1>{h}</h1><p>{p}</p>
      <div class="btns"><a class="btn" href="#contact">{t['email_us']}</a></div></div>
    <img src="{I['paper']}" alt="">
  </div>
</section>
<section class="band">
  <div class="wrap">
    <div class="section-head"><h2>{sh}</h2></div>
{rows(items, t)}
  </div>
</section>""" + contact(t)

def body_partners(L, t):
    if L == "en":
        h, p = "Our Partners", "We work with artists in China and Australia who share our love of traditional Chinese art and craft."
        items = [
            ("landscape", "Wuhu Painters: Traditional Chinese Painting", ["We are honoured to partner with a group of skilled painters in Wuhu, Anhui Province, China, a city with a deep cultural heritage and a living tradition of Chinese painting. They work in classical styles, using ink and mineral pigments to paint landscapes, flowers, birds and figures with great depth and delicacy.", "Their work connects our Sydney community directly to the roots of Chinese visual art, and their paintings feature in our programs and events throughout the year."], "Original works can be viewed at selected events."),
            ("embroidery", "Jervis Bay Embroidery Studio", ["We are delighted to partner with Candy, an award-winning embroidery master at Jervis Bay Embroidery Studio in Jervis Bay, NSW. Candy works in two remarkable crafts: traditional Chinese embroidery, a meticulous art of silk thread and intricate pattern, and wool painting, which brings scenes and portraits to life with layered fibre.", "Her pieces have earned national recognition, and her work with Aqua Art Studio brings a rare and beautiful craft directly to our community."], "Embroidery and wool painting commissions available."),
        ]
    else:
        h, p = "合作伙伴", "我们与中国和澳大利亚的艺术家合作，大家都热爱中国传统艺术和手工。"
        items = [
            ("landscape", "芜湖画家：中国传统绘画", ["我们很荣幸与安徽芜湖的一批优秀画家合作。芜湖文化底蕴深厚，中国画传统源远流长。这些画家以古典风格创作，用水墨和矿物颜料描绘山水、花鸟和人物，意境深远，笔触细腻。", "他们的作品把悉尼社区与中国绘画的根源直接联系起来，并在我们全年的课程和活动中展出。"], "部分活动现场可观赏原作。"),
            ("embroidery", "Jervis Bay 刺绣工作室", ["我们很高兴与 Candy 合作。她是新州 Jervis Bay 刺绣工作室的获奖刺绣大师，擅长两种独特的技艺：一是中国传统刺绣，用丝线绣出精细的图案；二是羊毛画，用层层叠加的羊毛表现风景和人物。", "她的作品获得过全国性的认可。通过与 Aqua Art Studio 的合作，这门珍贵而美丽的手艺走进了我们的社区。"], "可定制刺绣和羊毛画作品。"),
        ]
    return f"""
<section class="page-hero">
  <div class="wrap">
    <div class="stack"><h1>{h}</h1><p>{p}</p></div>
    <img src="{I['ink']}" alt="">
  </div>
</section>
<section class="band">
  <div class="wrap">
{rows(items, t)}
  </div>
</section>""" + contact(t)

def body_aaca(L, t):
    aaca = AACA_URL + ("zh/" if L == "zh" else "")
    if L == "en":
        h = "Australian Asian Cultural Association"
        p = "The Australian Asian Cultural Association (AACA) is a valued partner of Aqua Art Studio. Sharing our commitment to cultural enrichment and community connection, AACA runs programs that bring people together through the arts and friendly competition."
        visit, sh = "Visit the AACA website", "Art and Sport Programs"
        items = [
            ("class", "Piano Lessons", ["AACA offers piano lessons for students of all ages and levels. Lessons are guided by experienced teachers and cover both classical and contemporary pieces. Learning piano builds discipline, creativity and a lifelong love of music."], ""),
            ("forest", "Table Tennis", ["Table tennis has a special place in Chinese sporting culture, and AACA keeps that tradition alive in Sydney. Whether you are new to the game or an experienced player looking for regular matches, AACA's sessions are friendly, lively and a great way to meet other community members."], ""),
        ]
    else:
        h = "澳大利亚亚洲文化协会"
        p = "澳大利亚亚洲文化协会（AACA）是 Aqua Art Studio 的重要合作伙伴。我们都致力于丰富文化生活、加强社区联系。AACA 通过艺术和友好的体育活动，把大家聚在一起。"
        visit, sh = "访问 AACA 网站", "艺术和体育活动"
        items = [
            ("class", "钢琴课", ["AACA 为各个年龄和水平的学生提供钢琴课，由经验丰富的老师授课，内容包括古典和现代曲目。学钢琴能培养专注力和创造力，让人一生热爱音乐。"], ""),
            ("forest", "乒乓球", ["乒乓球在中国体育文化中有着特殊的地位，AACA 在悉尼延续着这个传统。无论您是新手，还是想找固定对手的老球友，AACA 的乒乓球活动都热情友好、充满活力，也是结识社区朋友的好机会。"], ""),
        ]
    body = rows(items, t).replace('href="#contact"', f'href="{aaca}" target="_blank" rel="noopener"').replace(f">{t['enquire']}<", f">{visit}<")
    return f"""
<section class="page-hero">
  <div class="wrap">
    <div class="stack"><h1>{h}</h1><p>{p}</p>
      <div class="btns"><a class="btn" href="{aaca}" target="_blank" rel="noopener">{visit}</a></div></div>
    <img src="{I['landscape']}" alt="">
  </div>
</section>
<section class="band">
  <div class="wrap">
    <div class="section-head"><h2>{sh}</h2></div>
{body}
  </div>
</section>""" + contact(t)

BODIES = dict(index=body_index, about=body_about, programs=body_programs, partners=body_partners, aaca=body_aaca)

def page(L, name):
    t = T[L]
    i = PAGES.index(name)
    root = "../" if L == "zh" else ""
    other_href = (f"../{name}.html" if L == "zh" else f"zh/{name}.html")
    title = t["titles"][0] if name == "index" else f"{t['titles'][i]} | Aqua Art Studio"
    nav = "\n".join(
        f'      <a href="{p}.html"{" aria-current=\"page\"" if p == name else ""}>{t["nav"][j]}</a>'
        for j, p in enumerate(PAGES))
    alt_en = f"https://aquaartstudio.com/{'' if name == 'index' else name + '.html'}"
    alt_zh = f"https://aquaartstudio.com/zh/{'' if name == 'index' else name + '.html'}"
    return f"""<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{html.escape(t['tagline'])}">
<meta name="robots" content="noindex">
<link rel="alternate" hreflang="en" href="{alt_en}">
<link rel="alternate" hreflang="zh-Hans" href="{alt_zh}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Wix+Madefor+Display:wght@400;500&family=Wix+Madefor+Text:wght@400;500&display=swap">
<link rel="stylesheet" href="{root}assets/css/site.css">
</head>
<body>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html">Aqua Art Studio</a>
    <a class="lang" href="{other_href}" hreflang="{'en' if L == 'zh' else 'zh-Hans'}">{t['other']}</a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">{t['menu']}</button>
    <nav class="nav" id="nav">
{nav}
    </nav>
  </div>
</header>
<main>
{BODIES[name](L, t)}
</main>
<footer class="site-footer">
  <div class="wrap">
    <img src="{LOGO}" alt="Aqua Art Studio">
    <p>{t['footer']} · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
  </div>
</footer>
<script>
  var b = document.querySelector('.menu-btn'), n = document.getElementById('nav');
  b.addEventListener('click', function () {{ var o = n.classList.toggle('open'); b.setAttribute('aria-expanded', o); }});
</script>
</body>
</html>
"""

for L in ("en", "zh"):
    d = OUT if L == "en" else os.path.join(OUT, "zh")
    os.makedirs(d, exist_ok=True)
    for name in PAGES:
        with open(os.path.join(d, name + ".html"), "w") as f:
            f.write(page(L, name))
print("ok")
