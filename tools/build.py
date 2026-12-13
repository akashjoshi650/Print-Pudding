import sys, os, shutil, subprocess, html, json, datetime
sys.path.insert(0, os.path.dirname(__file__)); from products import P, CATS, FEATURED
SRC='/mnt/project-files/printables'; OUT=sys.argv[1]; MODE=sys.argv[2]  # preview | prod
SITE_NAME='PrintPudding'; SITE_URL='https://www.printpudding.com'; EMAIL='hello@printpudding.com'
PREVIEW = MODE=='preview'
e=html.escape
shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT)
CAT={c[0]:c for c in CATS}
def url(path, depth):  # path like 'c/kids/' or '' ; returns relative link
    pre='../'*depth
    if PREVIEW: return pre+path+'index.html'
    return pre+path if path else (pre or './')
# thumbnails
os.makedirs(f'{OUT}/img',exist_ok=True)
for p in P:
    pdf=f'{SRC}/{p[5][0][1]}'
    subprocess.run(['pdftoppm','-jpeg','-jpegopt','quality=82','-scale-to','560','-f','1','-l','1','-singlefile',pdf,f'{OUT}/img/{p[0]}'],check=True)
    if not PREVIEW:
        for _,rel in p[5]:
            os.makedirs(os.path.dirname(f'{OUT}/files/{rel}'),exist_ok=True); shutil.copy(f'{SRC}/{rel}',f'{OUT}/files/{rel}')
def ad(depth, kind='wide'):
    return f'<div class="ad {kind}" aria-label="Advertisement"><!-- AD SLOT: paste your AdSense ad unit code here --><span>Advertisement</span></div>'
CSS=open(os.path.join(os.path.dirname(__file__),'style.css')).read()
def page(title, desc, body, depth, path, og_img=None):
    canon=SITE_URL+'/'+path
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="claude:search" content="A free printables website preview called {SITE_NAME}: colorful pages for kids worksheets, planners, budget sheets, study planners, 2027 calendars, greeting cards and activity cards, each with a preview image and download button. Similar to free printable blogs.">
<meta name="description" content="{e(desc)}"><link rel="canonical" href="{canon}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">{f'<meta property="og:image" content="{SITE_URL}/img/{og_img}.jpg">' if og_img else ''}
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&family=Nunito:wght@400;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style>
<!-- ADSENSE: paste the AdSense auto-ads <script> tag here after approval -->
</head><body>
<header class="top"><div class="wrap"><a class="logo" href="{url('',depth)}"><span class="dot"></span>{SITE_NAME}</a>
<nav class="scroll">{''.join(f'<a href="{url("c/"+c[0]+"/",depth)}">{e(c[1])}</a>' for c in CATS)}</nav></div></header>
<main>{body}</main>
<footer><div class="wrap"><div><a class="logo" href="{url('',depth)}"><span class="dot"></span>{SITE_NAME}</a><p>Free printables for busy families, students and planners. Print at home, as many times as you like.</p></div>
<div class="flinks"><a href="{url('about/',depth)}">About</a><a href="{url('contact/',depth)}">Contact</a><a href="{url('privacy-policy/',depth)}">Privacy policy</a><a href="{url('terms/',depth)}">Terms of use</a></div></div>
<div class="wrap small">© {datetime.date.today().year} {SITE_NAME}. Free for personal and classroom use.</div></footer>
</body></html>'''
def card(p, depth):
    c=CAT[p[1]]
    return f'''<a class="card" href="{url('p/'+p[0]+'/',depth)}" style="--c:{c[3]}"><div class="thumb"><img src="{'../'*depth}img/{p[0]}.jpg" alt="{e(p[2])} preview" loading="lazy"></div>
<div class="cbody"><span class="tag">{e(c[1])}</span><h3>{e(p[2])}</h3><p>{e(p[3])}</p></div></a>'''
def write(path, content):
    os.makedirs(f'{OUT}/{path}',exist_ok=True); open(f'{OUT}/{path}index.html','w').write(content)
BYS={p[0]:p for p in P}
# HOME
hero_imgs=['2027-wall-calendar','morning-routine-chart','happy-birthday-card','daily-planner','memory-matching-game']
home=f'''<section class="hero"><div class="wrap hgrid"><div class="htext"><h1>Free printables that make every day a little easier</h1>
<p>Planners, budget sheets, kids' worksheets, 2027 calendars, cards and activity ideas. Download, print and go. No sign-up, no fuss.</p>
<div class="btns"><a class="btn" href="{url('c/kids/',0)}">Kids activities</a><a class="btn alt" href="{url('c/planners/',0)}">Planners</a></div>
<p class="count"><b>{sum(len(p[5]) for p in P)}</b> free downloads across <b>{len(CATS)}</b> collections</p></div>
<div class="collage">{''.join(f'<img src="img/{s}.jpg" alt="" class="s{i}">' for i,s in enumerate(hero_imgs))}</div></div></section>
<section class="wrap">{ad(0)}<h2>Browse the collections</h2><div class="cats">{''.join(f'<a class="cat" href="{url("c/"+c[0]+"/",0)}" style="--c:{c[3]}"><img src="img/{next(p[0] for p in P if p[1]==c[0])}.jpg" alt=""><div><h3>{e(c[1])}</h3><p>{e(c[2])}</p><span>{sum(1 for p in P if p[1]==c[0])} printables</span></div></a>' for c in CATS)}</div></section>
<section class="band"><div class="wrap"><h2>Trending right now</h2><p class="lead">Routine charts, screen-free activities and 2027 calendars are what families are searching for this season.</p>
<div class="grid">{''.join(card(BYS[s],0) for s in FEATURED)}</div></div></section>
<section class="wrap how"><h2>How it works</h2><ol class="steps"><li><b>Pick a printable</b><span>Browse by collection and open any page to see a full preview.</span></li><li><b>Download the PDF</b><span>One click, free, no email needed.</span></li><li><b>Print at home</b><span>Letter size, prints well on A4 too. Use "Fit to page".</span></li></ol>{ad(0)}</section>'''
write('', page(f'{SITE_NAME}: Free Printables for Kids, Planners, Calendars and Cards','Free printable planners, budget sheets, kids worksheets, 2027 calendars, greeting cards and activity cards. Download and print at home.',home,0,''))
# CATEGORY
for c in CATS:
    items=[p for p in P if p[1]==c[0]]; cards=''
    for i,p in enumerate(items):
        cards+=card(p,2)
        if i==5 and len(items)>8: cards+=f'<div class="span">{ad(2)}</div>'
    body=f'''<section class="chead" style="--c:{c[3]}"><div class="wrap"><a class="crumb" href="{url('',2)}">Home</a><h1>Free printable {e(c[1].lower())}</h1><p>{e(c[2])} All {len(items)} are free to download and print.</p></div></section>
<section class="wrap"><div class="grid">{cards}</div>{ad(2)}</section>'''
    write(f'c/{c[0]}/', page(f'Free Printable {c[1]} | {SITE_NAME}', f'Free printable {c[1].lower()}: {c[2]}', body, 2, f'c/{c[0]}/'))
# PRODUCT
for p in P:
    c=CAT[p[1]]; rel=[q for q in P if q[1]==p[1] and q[0]!=p[0]][:4]
    dls=''.join(f'<a class="btn dl" href="{"#" if PREVIEW else "../../files/"+r}" {"aria-disabled=true" if PREVIEW else "download"}>{e(l if len(p[5])>1 else "Download free PDF")}</a>' for l,r in p[5])
    pin=f'https://www.pinterest.com/pin/create/button/?url={SITE_URL}/p/{p[0]}/&media={SITE_URL}/img/{p[0]}.jpg&description={e(p[2])}'
    body=f'''<section class="wrap prod" style="--c:{c[3]}"><div class="crumbs"><a href="{url('',2)}">Home</a> / <a href="{url('c/'+c[0]+'/',2)}">{e(c[1])}</a></div>
<div class="pgrid"><div class="pimg"><img src="../../img/{p[0]}.jpg" alt="{e(p[2])} printable preview"></div>
<div class="pinfo"><span class="tag">{e(c[1])}</span><h1>{e(p[2])}</h1><p class="lead">{e(p[3])}</p><p>{e(p[4])}</p>
<div class="dls">{('<p class="pick">Choose a color:</p>' if len(p[5])>1 else '')}{dls}</div>
{'<p class="note">Downloads are switched off in this preview. They work on the live site.</p>' if PREVIEW else ''}
<a class="pin" href="{pin}" target="_blank" rel="noopener">Save to Pinterest</a>
<div class="tips"><h2>Printing tips</h2><ul><li>Print on Letter or A4 paper and choose "Fit to page".</li><li>Use card stock for cards, tags and games so they last longer.</li><li>Free for personal and classroom use. Please share a link instead of the file.</li></ul></div></div></div>
{ad(2)}<h2>More {e(c[1].lower())}</h2><div class="grid">{''.join(card(q,2) for q in rel)}</div></section>'''
    write(f'p/{p[0]}/', page(f'{p[2]} (Free Printable PDF) | {SITE_NAME}', p[3]+' Free PDF download.', body, 2, f'p/{p[0]}/', p[0]))
# STATIC PAGES
def simple(path,title,html_body):
    write(path, page(f'{title} | {SITE_NAME}', f'{title} for {SITE_NAME}.', f'<section class="wrap text"><h1>{title}</h1>{html_body}</section>',1,path))
simple('about/','About',f'<p>{SITE_NAME} makes simple, good-looking printables that help families, students and busy people get organised and have fun away from screens.</p><p>Every design is made by us. All printables are free for personal and classroom use. The site is supported by ads, which keeps every download free.</p>')
simple('contact/','Contact',f'<p>Questions, requests for a new printable, or found a mistake? Email us at <b>{EMAIL}</b>. We usually reply within two working days.</p>')
simple('privacy-policy/','Privacy policy',f'''<p>Last updated: {datetime.date.today():%d %B %Y}</p><h2>What we collect</h2><p>{SITE_NAME} does not ask you to create an account or give us your email to download anything. Like most websites, our hosting provider keeps standard server logs (such as IP address, browser type and pages visited) for security and performance.</p>
<h2>Advertising and cookies</h2><p>We use Google AdSense to show ads. Third-party vendors, including Google, use cookies to serve ads based on your prior visits to this website or other websites. Google's use of advertising cookies enables it and its partners to serve ads to you based on your visit to this site and/or other sites on the Internet. You may opt out of personalised advertising by visiting <a href="https://www.google.com/settings/ads">Google Ads Settings</a>. You can also visit <a href="https://www.aboutads.info">www.aboutads.info</a> to opt out of some third-party vendors' cookies. Visitors in the EEA, UK and Switzerland are shown a consent message before personalised ads are used.</p>
<h2>Analytics</h2><p>We may use privacy-friendly analytics to understand which printables are popular. This data is aggregated and not used to identify you.</p><h2>Children</h2><p>Our kids' printables are made for parents and teachers to print. The site is not directed at children, and we do not knowingly collect personal information from children.</p>
<h2>Contact</h2><p>Questions about this policy: {EMAIL}.</p>''')
simple('terms/','Terms of use','<p>All printables on this site are free for personal, home and classroom use. You may not sell them, redistribute the files, or upload them to other websites. You are welcome to share a link to any page.</p><p>The printables are provided as they are, without warranty.</p>')
# SEO files
urls=['']+[f'c/{c[0]}/' for c in CATS]+[f'p/{p[0]}/' for p in P]+['about/','contact/','privacy-policy/','terms/']
open(f'{OUT}/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{SITE_URL}/{u}</loc></url>\n' for u in urls)+'</urlset>\n')
open(f'{OUT}/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n')
open(f'{OUT}/ads.txt','w').write('# After AdSense approval, replace this line with:\n# google.com, pub-XXXXXXXXXXXXXXXX, DIRECT, f08c47fec0942fa0\n')
print('pages',len(urls))
