# Writes every page of the site, in four languages. Edit the English text here and the others in translations.txt,
# then run: python3 _source/build.py
# The look is in style.css and the behaviour in site.js; edit those directly.
import glob, html, json, os, re, sys, zlib
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def photo(f,w,h,alt): return f'<img class="pic" loading="lazy" src="assets/{f}.webp" width="{w}" height="{h}" alt="{alt}">'
PHONES='''<div class="phones">
                <img loading="lazy" src="assets/wardrobe-today.webp" width="600" height="1305" alt="Wardrobe app suggesting an outfit for a rainy day: black coat, olive sweater, dark jeans and brown boots">
                <img loading="lazy" src="assets/wardrobe-items.webp" width="600" height="1305" alt="Wardrobe app showing a grid of shirts with their wear counts">
            </div>'''
ERD='<img class="diagram" src="assets/airbnb-erd.svg" width="700" height="330" loading="lazy" alt="Diagram of five of the database tables: users, properties, bookings, payments and reviews">'
SIZE={"takeback.webp":(1600,943),"todo.webp":(1200,675),"portfolio.webp":(1600,1025)}
def shot(f,alt): return f'<img class="shot" src="assets/{f}" width="{SIZE[f][0]}" height="{SIZE[f][1]}" loading="lazy" alt="{alt}">'
TAKE=shot("takeback.webp","Takeback showing a chess position from one of my games and asking for a better move"); TODO=shot("todo.webp","ToDo app showing a task list"); PORT=shot("portfolio.webp","The home page of this website"); CALC='<img class="diagram" src="assets/shells.svg" width="580" height="300" loading="lazy" alt="Drawing of an aluminium atom with 2, 8 and 3 electrons in its shells">'

# slug, name, meta, card text, media
W=[("ori","My part in Ori","MATSUKO’s AI assistant in Orange stores","I helped take Ori from prototype to real stores, working across the app, the AI and day-to-day reliability.",'<img class="scene" loading="lazy" src="assets/ori-kiosk.webp" width="901" height="1281" alt="Ori smiling from her display in an Orange store, with a tablet in front of her">'),
("matsumi","My part in Matsumi","MATSUKO’s AI you can talk to face to face","I help develop Matsumi’s app and the AI behind it, and make talking to her feel more natural.",'<img class="scene" loading="lazy" src="assets/matsumi-display.webp" width="1600" height="900" alt="Someone standing in front of a display that shows Matsumi">')]
P=[("takeback","Takeback","2026, JavaScript and Stockfish","Chess training from your own games. It finds the mistakes you make most and turns them into exercises.",TAKE),
("wardrobe","Wardrobe app","2026, JavaScript and AI","Suggests a daily outfit from my own clothes and the weather, and tracks laundry and ironing.",PHONES),
("airbnb-database","Airbnb-style SQL database","2026, SQL and SQLite","A 21-table relational database for a booking platform, with sample data and analytical queries.",ERD),
("todo","ToDo app","2025, React and Express.js","A full-stack task manager with user accounts.",TODO),
("portfolio","Portfolio website","2024, HTML and CSS","This site, in plain HTML and CSS with no frameworks.",PORT),
("layer-calculator","Electronic layer calculator","2020, Python","Gives the electron configuration of the first 20 elements, to help chemistry students.",CALC)]
J=[("matsuko","MATSUKO","matsuko.jpg","Software R&amp;D Engineer, full&#8209;time","Sep 2025 to present","Košice, Slovakia, hybrid"),
("lenovo","Lenovo","lenovo_logo.jpg","Customer Care Executive, full&#8209;time","Nov 2023 to Jun 2024","Bratislava, Slovakia, hybrid"),
("dell","Dell Technologies","delltechnologies_logo.jpg","EMEA Premier Helpdesk, internship","May 2022 to Jun 2023","Bratislava, Slovakia, hybrid")]
S=[("iu","IU International University of Applied Sciences","IU.jpg","B.Sc. Computer Science, Information Technology","Sep 2024 to Jun 2027 (expected)",""),
("efib","École Française Internationale de Bratislava","efib.jpg","French Baccalaureate, highest honours","Sep 2017 to Jun 2023","Bratislava, Slovakia"),
("lfv","Lycée Français de Vienne","LFV.jpg","French middle school","Jan 2015 to Jul 2017","Vienna, Austria")]
def ul(*x): return "<ul>"+"".join(f"\n                        <li>{i}</li>" for i in x)+"\n                    </ul>"
def work(*x): return '<dl class="work">'+"".join(f"\n                        <dt>{a}</dt><dd>{b}</dd>" for a,b in x)+"\n                    </dl>"
def ext(u,t): return f'<a href="{u}" target="_blank">{t}</a>'
D={}
def detail(slug,facts,body,hero=""):
    f="".join(f"\n                                <div><dt>{k}</dt><dd>{v}</dd></div>" for k,v in facts)
    b="".join(f"\n                            <h4>{h}</h4>\n                            {c}" for h,c in body)
    D[slug]=f'''<div class="more">
                        <div class="prose">{b}
                        </div>
                        <div>{hero}
                            {f and f'<dl class="facts">{f}'+chr(10)+'                            </dl>'}
                        </div>
                    </div>'''
place=lambda slug:[("Where",e[5]) for e in J+S if e[0]==slug and e[5]]
detail("ori",
[("My role","Software R&amp;D engineer"),("Made by",'<a href="#matsuko">MATSUKO</a>, for Orange Slovensko'),("Live since","September 2026, six-month pilot")],
[("My contribution",'''<p>I helped bring Ori from prototype to public launch. I work across the whole product: the app customers see, the AI behind the conversation, and keeping it all reliable in a busy store.</p>
                    <p>Since the launch, I’ve kept improving her with the team, based on how people really use her.</p>'''),
("About Ori",'''<p>Ori is a team effort, and a MATSUKO product built on <a href="#matsumi">Matsumi</a>. She greets customers in three Orange stores, appears in 3D without glasses, and answers everyday questions.</p>
                    <p>MATSUKO reports that 6 in 10 conversations needed no sales assistant, and that customers rate her 4.1 out of 5 (December 2026).</p>'''),
("See her",ul(ext("https://www.youtube.com/watch?v=YFfo4srs7uI&amp;t=38s","Watch TouchIT.sk try Ori in the store")+", in Slovak",ext("https://www.matsuko.com/ori/","Read MATSUKO’s case study"),ext("https://www.orange.sk/orange-slovensko/novinky-tlacove-spravy/clanok/orange-na-vlne-inovacii-do-predajni-prichadza-ai-avatarka-ori","Read Orange’s announcement")+", in Slovak"))],
hero=photo("ori-store",1600,1067,"Ori on a display beside phones and a TV in an Orange store")+'<p class="caption muted">Ori in an Orange store. Photo: Orange Slovensko.</p>')
detail("matsumi",
[("My role","Software R&amp;D engineer"),("Made by",'<a href="#matsuko">MATSUKO</a>'),("Status","Free beta on iPhone, iPad and Mac")],
[("My contribution",'''<p>I help develop Matsumi across the app and the AI behind it. My focus is on making a conversation with her feel natural, and on making her useful in different places and on different devices.</p>
                    <p>It’s research and product work at once: trying ideas quickly, testing them, and turning the good ones into something people can use.</p>'''),
("About Matsumi",'''<p>Matsumi is a team effort, and a MATSUKO product announced in June 2026. She looks at you, listens and answers out loud, in real-time 3D. She can help you plan a day, practise a language or rehearse a difficult call, and she always says she’s an AI.</p>
                    <p>Companies can give her their own face, voice and knowledge. <a href="#ori">Ori</a>, the assistant in Orange stores, is built on her.</p>'''),
("Meet her",ul(ext("https://www.matsumi.ai/","Try the free beta at matsumi.ai"),ext("https://www.einpresswire.com/article/919785449","Read the launch announcement")))],
hero='''<div class="talk"><video class="pic" src="assets/matsumi-loop.mp4" poster="assets/matsumi-talk.webp" width="768" height="960" controls playsinline preload="none" aria-label="Matsumi, on a phone, says what to wear in today’s weather"></video><button class="btn" hidden>Hear her</button><button class="shut" aria-label="Pause" aria-pressed="true" hidden><i></i></button></div>
                            <p class="caption muted">A real conversation, shortened, with English captions. Video: MATSUKO.</p>''')
detail("takeback",
[("Year","2026"),("Type","Personal project"),("Built with","JavaScript, HTML and CSS"),("Status","Live and free, without an account"),("Try it",ext("https://aryabod.github.io/takeback/","Open Takeback")),("Code",ext("https://github.com/Aryabod/takeback","View on GitHub"))],
[("How it works",work(("Type a name","A Chess.com or Lichess name is enough. Takeback reads that player’s public games."),
("Let it check the games","Stockfish, a very strong chess engine, checks the newest 100 bullet, 100 blitz and 100 rapid games."),
("See what costs the most","It shows the three biggest problems, each with its own exercises."),
("Train","You replay your own mistakes, then practise similar positions, in openings, tactics, plans and trades, and endgames."))),
("Why it’s built this way",work(("No server","Everything runs in the browser, and games and progress stay there. Checking the games takes longer that way, but nobody has to sign up."),
("Reasons in words","It says why a move fails, for example because the piece was protecting another one. A number alone doesn’t teach much."),
("For beginners and strong players","Five levels change how hard the positions are and how much help there is."))),
("Credits",f'<p>Takeback uses {ext("https://github.com/nmrugg/stockfish.js","Stockfish.js")}, {ext("https://github.com/jhlywa/chess.js","chess.js")} and puzzles from {ext("https://database.lichess.org/#puzzles","Lichess")}. The chess pieces in these pictures are by Colin Burnett. The full list is on GitHub.</p>')],
hero=photo("takeback-problems",1600,847,"Three cards with a chess board each: endings with queens, missed chances to win material, endings with rooks and minor pieces")+'<p class="caption muted">What costs me the most in my own games.</p>')
detail("wardrobe",
[("Year","2026"),("Type","Personal project"),("Built with","JavaScript, with AI for tagging and suggestions"),("Status","For my own use, not a public product"),("Code",ext("https://github.com/Aryabod/wardrobe-app","View on GitHub"))],
[("How it works",work(("Add clothes with a photo","AI fills in the type, colour, warmth, formality and season. I can change any of it."),
("Get an outfit","It looks at the weather, the occasion and what’s clean. If I don’t like it, I ask for another."),
("Keep up with laundry","Every type of clothing has a wear limit. A T-shirt goes to the wash after one day, jeans after four."))),
("Why it’s built this way",work(("Rules first, then AI","Fixed rules leave out what doesn’t suit the weather, the occasion or the style. The AI then combines the rest. If it can’t be reached, the rules pick an outfit on their own."),
("Backgrounds removed on the device","A small model cuts the clothes out of my photos right in the browser, so no extra service is needed. The price is a 19 MB download the first time."),
("Tests that judge outfits","The tests look at whole outfits, not only at single functions: nothing may be wrong for the weather, too casual or out of style."))),
("Credits",f'<p>Item scoring, outfit rules, clothing data and parts of the AI prompts are adapted from the open-source {ext("https://github.com/Anyesh/wardrowbe","Wardrowbe")} project. The clothes in these screenshots are example photos.</p>')])
detail("airbnb-database",
[("Year","2026"),("Type",'University project at <a href="#iu">IU</a>'),("Course","Build a Data Mart with SQL"),("Built with","SQL and SQLite"),("Code",'<a href="assets/airbnb-database.sql" download="airbnb-database.sql">Download the SQL file</a>')],
[("What it models","<p>Everything a booking platform needs to keep track of: guests and hosts, homes and their amenities, bookings, payments, payouts to hosts, reviews and messages.</p>"),
("How it’s designed",ul("21 normalised tables, so each fact is stored once.","Junction tables for things that go many ways, such as homes and amenities.","A recursive link in the users table that records who referred whom.","Constraints that reject bad data. A review, for example, has to belong to a booking.","More than 450 rows of sample data that fit together, so the queries return real results.")),
("What it can answer","<p>The file ends with 10 queries. Some of the questions they answer:</p>\n                    "+ul("Which homes are rated highest?","How much has each host earned, and from how many bookings?","Did every host get paid 24 hours after check-in?","Who invited whom to the platform?"))])
detail("todo",
[("Year","2025"),("Type",'University project at <a href="#iu">IU</a>'),("Course","Java and Web Development"),("Built with","React, Tailwind CSS, Express.js and Node.js"),("Code",ext("https://github.com/Aryabod/ToDo---DLBCSPJWD01","View on GitHub"))],
[("What it does",ul("Sign up, log in and log out, with clear messages when something is wrong.","Add, edit and delete tasks.","Tick tasks off, and show or hide the finished ones.","A layout that adapts to phones, tablets and desktops.")),
("How it’s built","<p>The interface is a React app styled with Tailwind CSS. It talks to an Express.js server, which stores accounts and tasks in a JSON file. That is enough for a course project. The repository has setup steps and written test cases.</p>")])
detail("portfolio",
[("Started","2024"),("Type","Personal project"),("Built with","HTML, CSS, a little JavaScript and Python"),("Code",ext("https://github.com/Aryabod/aryabod.github.io","View on GitHub"))],
[("How it’s built",ul("Plain HTML and one stylesheet. A small Python script writes the pages, so shared parts like the top bar live in one place.","No trackers and no outside fonts or scripts, so pages load quickly.")),
("Where it runs","<p>GitHub Pages hosts it for free and updates it whenever I push a change.</p>")])
detail("layer-calculator",
[("Year","2020"),("Type",'Personal project, while at <a href="#efib">school</a>'),("Built with","Python")],
[("What it does","<p>You type an element’s name, symbol or atomic number, and it tells you how its electrons are arranged. It speaks French, because I was at a French school.</p>")])
detail("matsuko",
place("matsuko")+[("Website",ext("https://www.matsuko.com/","matsuko.com"))],
[("What I do",ul("Helped bring <a href='#ori'>Ori</a>, MATSUKO’s AI assistant in Orange stores, from prototype to public launch.","Help develop <a href='#matsumi'>Matsumi</a>, MATSUKO’s AI you can talk to face to face, across the app and the AI behind it.","Build immersive applications for Apple Vision Pro, Meta Quest, and other headsets.","Research and prototype ways to make holographic communication faster and easier to scale.","Turn early research ideas into working prototypes.","Improve internal tools and the main codebase.","Test and debug experimental builds, to find out what’s possible and keep the product stable.")),
("Out in the world","<p>I’ve represented the company at international tech events, including MWC Barcelona and Laval Virtual.</p>")])
detail("lenovo",
place("lenovo"),
[("What I did",ul("Resolved high-priority customer escalations by finding the root cause and fixing it.","Worked with technical support, product development and sales to solve complex problems.","Kept customers informed throughout, with honest expectations and clear, timely updates.")),
("Recognition","<p>Lenovo officially recognised me for resolving the highest number of customer escalations in a quarter.</p>")])
detail("dell",
place("dell"),
[("What I did",ul("Tested software, and documented and reported the bugs I found.","Helped develop internal web applications that made the team more efficient.","Organised and managed data so the team could find and use it.","Did simple data analysis to support team projects."))])
detail("iu",
place("iu"),
[("Results",ul("First-year weighted average: 1.95","Second-year weighted average: 2.1")+'\n                    <p class="muted">German grades run from 1.0, the best, to 4.0, a pass.</p>'),
("What I’m learning","<p>Programming, algorithms, databases and web development, mostly through hands-on course projects. Two of them are on this site: an <a href='#airbnb-database'>Airbnb-style SQL database</a> and a <a href='#todo'>ToDo app</a>.</p>")])
detail("efib",
place("efib"),
[("Results",ul("French Baccalaureate with a 17.17 average, highest honours.","Cambridge B2 First (FCE) with Grade A and a score of 181, which is CEFR level C1.")+'\n                    <p class="muted">French grades run up to 20. Highest honours start at 16.</p>'),
("What I took from it","<p>Studying in an international school made switching between languages and cultures normal for me.</p>")])
detail("lfv",
place("lfv"),
[("What I took from it","<p>It was my first multicultural school, and where I built the foundations of my German.</p>")])
w=dict((p[0],p) for p in W+P); ORDER=[p[0] for p in W+P]
ARROW='<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M4 10h12M11 5l5 5-5 5"/></svg>'

def links(html,home):
    # In-page links from the old one-page site now lead to the item's own page, or back to the home page.
    def to(m):
        s=m[1]
        return f'href="{s}.html"' if s in w else f'href="{"" if home else "./"}#{s}"'
    return re.sub(r'''href=["']#([\w-]+)["']''',to,html)

MAIL,LI='aryabod1383@gmail.com','https://www.linkedin.com/in/aryabod-nikpour/'
WAYS=f'''<div class="ways">
<a href="mailto:{MAIL}"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="3"/><path d="m4 7.500 8 6 8-6"/></svg><span><b>Email</b>{MAIL}</span></a>
<a href="{LI}" target="_blank"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="4"/><path d="M8 11v5.500M8 7.600v.1M12 16.500V11M12 13.500c0-3.300 4.500-3.300 4.500 0v3"/></svg><span><b>LinkedIn</b>aryabod-nikpour</span></a>
</div>'''
SHUT='<button class="shut" popovertarget="touch" popovertargetaction="hide" aria-label="Close"><svg viewBox="0 0 20 20" aria-hidden="true"><path d="m5 5 10 10M15 5 5 15"/></svg></button>'
LANGS={'en':'English','fr':'Français','de':'Deutsch','es':'Español'}
SITE,WORDS,used_words,problems='https://aryabod.github.io/',{},set(),set()
for block in open('_source/translations.txt').read().split('\n\n'):
    lines=[l for l in block.split('\n') if l and l[0]!='#']
    problems|={f'listed twice: {k}' for k in [l[2:] for l in lines if l[0]=='='] or lines[:1] if k in WORDS}
    for l in lines:
        if l[0]=='=': WORDS[l[2:]]=dict.fromkeys(LANGS,l[2:])
    if lines and lines[0][0]!='=':
        WORDS[lines[0]]={l[:2]:l[3:] for l in lines[1:] if l[3:].strip()}
        for l in lines[1:]: # the same links and numbers as in English
            if sorted(re.findall(r'</?\d>|\d+',l[3:]))!=sorted(re.findall(r'</?\d>|\d+',lines[0])): problems.add(f'numbers or links differ: {l}')
LINK=r'(<a\b[^>]*>)([^<]*)(</a>)'
def say(text,lang):
    if not re.search(r'[^\W\d_]{2}',re.sub('<[^>]*>','',text)): return text
    if ' | ' in text: return ' | '.join(say(t,lang) for t in text.split(' | '))
    if not re.search(r'\w',re.sub(LINK,'',text)) and '<a' in text: return re.sub(LINK,lambda m:m[1]+say(m[2],lang)+m[3],text)
    opened=[]
    def number(m): opened.append(m[1]); return f'<{len(opened)}>{m[2]}</{len(opened)}>'
    key=' '.join(html.unescape(re.sub(LINK,number,text)).replace('\u2011','-').split()); used_words.add(key)
    if lang not in WORDS.get(key,{}): problems.add(f'no {lang} translation: {key}'); return text
    t=WORDS[key][lang]
    if lang=='fr': t=re.sub(' ([:;?!])','\u00a0\\1',t)
    t=html.escape(html.unescape(t))
    for i,a in enumerate(opened,1): t=t.replace(f'&lt;{i}&gt;',a).replace(f'&lt;/{i}&gt;','</a>')
    return t
def translate(page,lang):
    def part(m):
        if m[1]: return say(m[1],lang)
        shown=r'(content=")([^"]*)' if re.search('name="description"|og:title|og:description',m[0]) else r'((?: alt| aria-label| title)=")([^"]+)'
        return re.sub(shown,lambda a:a[1]+say(a[2],lang),m[0])
    return re.sub(r'((?:[^<]|<a\b[^>]*>[^<]*</a>)+)|<[^>]*>',part,page)
# The resume in the window is the text of resume.html, a little larger than on paper. Its style stays inside it.
css,resume=re.search(r'<style>(.*)</style>.*<body>(.*)</body>',open('_source/resume.html').read(),re.S).groups()
RESUME='<template shadowrootmode="open"><style>'+css.replace('body {','.page {')+'''.page { max-width: 210mm; padding: 9mm 16mm; zoom: 1.08; letter-spacing: normal; }
@media (max-width: 47.5em) { .page { padding: 7mm 5mm; zoom: 1.2; } }</style><div class="page" lang="en">'''+resume+'</div></template>'
V=zlib.crc32(open('style.css','rb').read()+open('site.js','rb').read()) # changes with these files, so browsers never mix an old look with a new page
OUT={}
def write(name,english):
    file='' if name in('index','404') else name+'.html'
    at={l:('' if l=='en' else l+'/')+file for l in LANGS}
    others=''.join(f'<link rel="alternate" hreflang="{l}" href="{SITE+at[l]}">\n' for l in LANGS)+f'<link rel="alternate" hreflang="x-default" href="{SITE+at["en"]}">\n'
    for l in LANGS if name!='404' else ['en']:
        up='' if l=='en' else '../'
        t=english if l=='en' else translate(english,l).replace('<html lang="en">',f'<html lang="{l}">').replace(f'"{SITE+at["en"]}"',f'"{SITE+at[l]}"')
        t=re.sub(r'(src|href|poster)="(assets/|style\.css|site\.js)',rf'\1="{up}\2',t).replace('<meta property="og:title"',others+'<meta property="og:title"')
        t=t.replace('<!--language-->',f'<button class="btn" popovertarget="lang" aria-label="{l.upper()}, {WORDS["Language"].get(l,"Language")}: {LANGS[l]}">{l.upper()}</button>')
        t=t.replace('<!--languages-->',''.join(f'<a href="{up+at[k] or "./"}" lang="{k}" hreflang="{k}"{" aria-current=true" if k==l else ""}>{LANGS[k]}</a>' for k in LANGS))
        head,rest=t.split('</head>'); OUT[(l+'/' if up else '')+name+'.html']=head.replace('\u00ad','')+'</head>'+rest.replace('<!--resume-->',RESUME)
def page(name,title,desc,body,here=''):
    home=name=='index'; url=SITE+('' if home else name+'.html')
    nav=''.join(f'<a href="#{i}"{' aria-current="true"' if i==here else ""}>{t}</a>' for i,t in [('work','Work'),('experience','Experience'),('education','Education'),('projects','Projects'),('about','About')])
    write(name,links(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#000000">{chr(10)+'<meta name="google-site-verification" content="YUT7akRCpKq-g2eZRekepaxWyvhGePb5RpE6R5tBBKc">' if home else ''}
<link rel="canonical" href="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:site_name" content="Aryabod Nikpour">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}assets/share/{name}.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/logo.png" type="image/png">
<link rel="apple-touch-icon" href="assets/home-screen.png">
<link rel="stylesheet" href="style.css?{V}">
<script src="site.js?{V}" defer></script>
</head>
<body id="top">
<header class="bar glass">
<a class="who" href="{"#top" if home else "./"}"><img src="assets/profile-small.webp" width="44" height="44" alt=""><span><b>Aryabod Nikpour</b><small>Software and AI engineer</small></span></a>
<nav aria-label="Sections">{nav}</nav>
<div class="end"><!--language--><a class="btn main" href="assets/Resume.pdf" download="Resume.pdf" data-cv>Resume</a></div>
</header>
<main>
{body}
</main>
<footer><p>© Aryabod Nikpour</p><a href="assets/Resume.pdf" download="Resume.pdf" data-cv>Resume</a><a href="https://github.com/Aryabod" target="_blank">GitHub</a>{"" if home else '<button class="btn" popovertarget="touch">Get in touch</button>'}</footer>
<nav id="lang" class="glass pop" popover aria-label="Language"><!--languages--></nav>
<div id="cv" class="glass pop" popover role="dialog" aria-label="Resume"><div class="pop-top"><h2>Resume</h2>{SHUT.replace("touch","cv")}</div>
<div class="sheet" tabindex="0" role="region" aria-label="Resume" autofocus><!--resume--></div>
<div class="acts"><a class="btn main" href="assets/Resume.pdf" download="Resume.pdf">Download PDF</a></div></div>
<div id="touch" class="glass pop" popover tabindex="-1" autofocus role="dialog" aria-label="Get in touch"><div class="pop-top"><h2>Get in touch</h2>{SHUT}</div>
{WAYS}</div>
</body>
</html>
''',home))

def more(slug,head='h4'):
    d=D[slug].replace('<div class="more">','<div class="more"><div class="in glass">',1)+'</div>'
    return re.sub(r'<div>\s*</div>','',d).replace('<h4>',f'<{head}>').replace('</h4>',f'</{head}>')
def tile(slug,cls=''):
    _,name,meta,txt,_=w[slug]
    return f'''<a class="tile {cls} t-{slug}" id="{slug}" href="{slug}.html"><div class="pic">{w[slug][4]}</div><div class="words"><div><h3>{name}</h3><p>{meta}</p></div><span class="go">{ARROW}</span></div></a>'''
def job(e): return f'''<details class="row">
<summary id="{e[0]}"><img class="logo" src="assets/{e[2]}" width="64" height="64" alt="" loading="lazy"><div><h3>{e[1]}</h3><p>{e[3]}</p><p class="muted">{e[4]}</p></div><span class="sign"><i></i><span class="c">Close</span></span></summary>
{more(e[0])}
</details>'''
def window(h,id,x): return f'<section id="{id}" class="glass window"><h2>{h}</h2><div>'+"\n".join(map(job,x))+'</div></section>'

home=f'''<header class="open">
<img class="me" src="assets/profile.webp" width="1600" height="1600" alt="Aryabod Nikpour, smiling, at an outdoor café">
<h1><button class="name" title="In Persian" aria-pressed="false"><span>Aryabod Nikpour</span><img src="assets/name-persian.svg" width="508" height="200" alt=""></button></h1>
<p>I’m a software engineer focused on AI. I work on AI you can talk to face to face, build my own apps, and study computer science.</p>
<div class="acts"><a class="btn main" href="assets/Resume.pdf" download="Resume.pdf" data-cv>View resume</a><button class="btn" popovertarget="touch">Get in touch</button></div>
</header>
<section id="work" class="wide">
<div class="title"><h2>Work</h2><p>Two AI products by MATSUKO that you can talk to face to face. I’m one of the engineers behind them.</p></div>
<div class="pair">{tile('ori','over')}{tile('matsumi','over')}</div>
</section>
<div class="room"><div class="wall" aria-hidden="true"><img loading="lazy" src="assets/ori-store.webp" alt="" width="1600" height="1067"></div>
{window("Experience","experience",J)}
{window("Education","education",S)}
</div>
<section id="projects" class="wide">
<div class="title"><h2>Projects</h2><p>Things I built myself, for university or for fun. I use Python, JavaScript, SQL, HTML and CSS here, and C#, Unity and Swift at work.</p></div>
<div class="shelf">{"".join(tile(p[0]) for p in P)}</div>
</section>
<section id="about" class="wide about">
<div><h2>About</h2><p>I grew up in Iran, Austria and Slovakia, went to French schools, and speak six languages. I’m also a FIDE-rated chess player, in the top 1% on Chess.com.</p><p class="muted">I want to go deeper into software engineering and applied AI, and keep building technology that people actually use.</p></div>
<dl><div><dt>Native or bilingual</dt><dd>English</dd><dd>French</dd><dd>Persian</dd></div><div><dt>Professional</dt><dd>German</dd></div><div><dt>Limited working</dt><dd>Slovak</dd><dd>Spanish</dd></div></dl>
</section>
<section id="contact" class="wide contact"><h2>Get in touch</h2>{WAYS}</section>'''
page('index','Aryabod Nikpour | Software and AI engineer','Aryabod Nikpour is a software engineer focused on AI. He works on AI you can talk to face to face, builds his own apps, and studies computer science.',home)

for i,slug in enumerate(ORDER):
    _,name,meta,txt,_=w[slug]; work=slug in('ori','matsumi'); up=('work','Work') if work else ('projects','Projects')
    nxt=ORDER[(i+1)%len(ORDER)]
    kind=slug[:3] if work else 'ward' if slug=='wardrobe' else 'flat'
    m=w[slug][4].replace(' loading="lazy"',''); m=f'<div class="box">{m}</div>' if kind=='flat' else m
    page(slug,f'{name} | Aryabod Nikpour',txt,f'''<article class="{kind}">
<header class="chapter">{m}<div class="words"><a class="up" href="#{up[0]}">{ARROW}{up[1]}</a><h1>{name.replace('-','&#8209;')}</h1><p class="meta">{meta}</p><p>{txt}</p></div></header>
{more(slug,'h2')}
</article>
<a class="next" href="{nxt}.html"><span>Next</span><b>{w[nxt][1]}</b><span class="go">{ARROW}</span></a>''',up[0])

# GitHub Pages shows this for any address that does not exist, so its links start from the root.
page('404','Page not found | Aryabod Nikpour','This page does not exist.','<div class="lost"><h1>Page not found</h1><a class="btn main" href="./">Go to the home page</a></div>')
lost=re.sub(r'(src|href)="(?!https?:|mailto:|#|/)(?:[.]/)?',r'\1="/',OUT['404.html'])
lost=re.sub(r'<link rel="canonical".*?>\n|<meta property="og:.*?>\n','',lost).replace('<meta name="theme-color"','<meta name="robots" content="noindex">\n<meta name="theme-color"')
OUT['404.html']=lost

# Tells search engines who the site is about, what to call it, and which pages it has.
WHO={"@context":"https://schema.org","@type":"ProfilePage","mainEntity":{"@type":"Person","name":"Aryabod Nikpour","jobTitle":"Software R&D Engineer","worksFor":{"@type":"Organization","name":"MATSUKO","url":"https://www.matsuko.com/"},"url":SITE,"image":SITE+"assets/profile.webp","sameAs":[LI,"https://github.com/Aryabod"]}}
NAME={"@context":"https://schema.org","@type":"WebSite","name":"Aryabod Nikpour","alternateName":"aryabod.github.io","url":SITE}
for l in LANGS:
    f=('' if l=='en' else l+'/')+'index.html'
    OUT[f]=OUT[f].replace('</head>','<script type="application/ld+json">'+json.dumps([WHO,NAME])+'</script>\n</head>')
OUT["sitemap.xml"]='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{SITE}{f.replace("index.html","")}</loc></url>\n' for f in OUT if f!="404.html")+'</urlset>\n'
OUT["robots.txt"]=f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n"

# The old addresses keep working.
for old in ("projects","experience","education","about"):
    OUT[old+".html"]=f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Aryabod Nikpour | Software and AI engineer</title>
    <meta http-equiv="refresh" content="0; url=./#{old}">
    <link rel="canonical" href="{SITE}">
</head>
<body><p><a href="./#{old}">This page has moved</a></p></body>
</html>
'''

# Nothing is written while a translation is missing, so half-translated pages can't be published.
problems|={f"no longer used: {k}" for k in set(WORDS)-used_words}
if problems: sys.exit("Nothing changed. Fix these in _source/translations.txt:\n"+"\n".join(sorted(problems)))
for file,t in OUT.items():
    os.makedirs(os.path.dirname(file) or '.',exist_ok=True); open(file,'w').write(t)

# A missing file or section, or a capital letter that differs, would be a broken picture or link on GitHub.
text="".join(OUT.values())+open("style.css").read()
used=set(re.findall(r'assets/[\w./-]+\.\w+|(?<=href=")[\w-]+\.\w+',text))
sections=set(re.findall(r' id="([\w-]+)"',OUT["index.html"]))
missing=sorted(used-set(glob.glob("**/*",recursive=True)))+["#"+a for a in sorted(set(re.findall(r'href="[./]*#([\w-]+)"',text))-sections)]
left=sorted(set(glob.glob("*.html")+glob.glob("??/*.html")+glob.glob("assets/**/*.*",recursive=True))-set(OUT)-used)
if missing: sys.exit("These files or sections are used but do not exist: "+", ".join(missing))
if left: sys.exit("Delete these files, nothing uses them any more: "+", ".join(left))
