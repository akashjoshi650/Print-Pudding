import sys, os, shutil, subprocess, html, json, datetime
sys.path.insert(0, os.path.dirname(__file__)); from products import P, CATS, FEATURED
SRC='/mnt/project-files/printables'; OUT=sys.argv[1]; MODE=sys.argv[2]  # preview | prod
SITE_NAME='PrintPudding'; SITE_URL='https://printpudding.vercel.app'; EMAIL='akashjoshirm.aj@gmail.com'  # change SITE_URL to https://www.printpudding.com once the domain is connected
PREVIEW = MODE=='preview'
e=html.escape
shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT)
CAT={c[0]:c for c in CATS}
def url(path, depth):  # path like 'c/kids/' or '' ; returns relative link
    pre='../'*depth
    if PREVIEW: return pre+path+'index.html'
    return pre+path if path else (pre or './')
# thumbnails
os.makedirs(f'{OUT}/img',exist_ok=True); DIM={}
for p in P:
    pdf=f'{SRC}/{p[5][0][1]}'
    pg='2' if p[0]=='2027-wall-calendar' else '1'
    subprocess.run(['pdftoppm','-png','-scale-to','1100','-f',pg,'-l',pg,'-singlefile',pdf,f'/tmp/th_{p[0]}'],check=True)
    from PIL import Image
    im=Image.open(f'/tmp/th_{p[0]}.png').convert('RGB')
    if p[1]=='cards' and im.width>im.height: im=im.crop((im.width//2,0,im.width,im.height))  # folded card: show the front
    im.thumbnail((640,640),Image.LANCZOS); DIM[p[0]]=im.size
    im.save(f'{OUT}/img/{p[0]}.webp','WEBP',quality=78,method=6); im.save(f'{OUT}/img/{p[0]}.jpg','JPEG',quality=80,optimize=True,progressive=True)
    if not PREVIEW:
        for _,rel in p[5]:
            os.makedirs(os.path.dirname(f'{OUT}/files/{rel}'),exist_ok=True); shutil.copy(f'{SRC}/{rel}',f'{OUT}/files/{rel}')
def ad(depth, kind='wide'):
    return f'<div class="ad {kind}" aria-label="Advertisement"><!-- AD SLOT: paste your AdSense ad unit code here --><span>Advertisement</span></div>'
CSS=open(os.path.join(os.path.dirname(__file__),'style.css')).read()
def page(title, desc, body, depth, path, og_img=None, ld=None, otype='website'):
    canon=SITE_URL+'/'+path; og_img=og_img or '2027-wall-calendar'
    ld=(ld or [])+[{'@context':'https://schema.org','@type':'Organization','name':SITE_NAME,'url':SITE_URL+'/','logo':SITE_URL+'/apple-touch-icon.png'}]
    ldtxt=''.join('<script type="application/ld+json">'+json.dumps(x).replace('</','<\\/')+'</script>' for x in ld)
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
{"" if not PREVIEW else '''<meta name="claude:search" content="A free printables website preview called {SITE_NAME}: colorful pages for kids worksheets, planners, budget sheets, study planners, 2027 calendars, greeting cards and activity cards, each with a preview image and download button. Similar to free printable blogs.">'''}
<meta name="description" content="{e(desc)}"><link rel="canonical" href="{canon}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta property="og:type" content="{otype}"><meta property="og:site_name" content="{SITE_NAME}"><meta property="og:url" content="{canon}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{SITE_URL}/img/{og_img}.jpg"><meta property="og:image:alt" content="{e(title)}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{SITE_URL}/img/{og_img}.jpg">
{ldtxt}
<link rel="icon" href="{'../'*depth}favicon.svg" type="image/svg+xml"><link rel="icon" href="{'../'*depth}favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="{'../'*depth}apple-touch-icon.png"><meta name="theme-color" content="#ffd84d"><link rel="manifest" href="{'../'*depth}site.webmanifest">
<link rel="preload" href="{'../'*depth}fonts/nunito.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="{'../'*depth}fonts/fredoka.woff2" as="font" type="font/woff2" crossorigin>
<style>@font-face{{font-family:Fredoka;src:url({'../'*depth}fonts/fredoka.woff2) format("woff2");font-weight:300 700;font-display:swap}}@font-face{{font-family:Nunito;src:url({'../'*depth}fonts/nunito.woff2) format("woff2");font-weight:200 1000;font-display:swap}}</style>
<script type="speculationrules">{{"prerender":[{{"where":{{"href_matches":"/*"}},"eagerness":"moderate"}}],"prefetch":[{{"where":{{"href_matches":"/*"}},"eagerness":"moderate"}}]}}</script>
<style>{CSS}</style>
<!-- ADSENSE: paste the AdSense auto-ads <script> tag here after approval -->
</head><body>
<header class="top"><div class="wrap"><a class="logo" href="{url('',depth)}"><img class="mark" src="{'../'*depth}favicon.svg" alt="" width="30" height="30">{SITE_NAME}</a>
<nav class="scroll">{''.join(f'<a href="{url("c/"+c[0]+"/",depth)}">{e(c[1])}</a>' for c in CATS)}</nav></div></header>
<main>{body}</main>
<footer><div class="wrap"><div><a class="logo" href="{url('',depth)}"><img class="mark" src="{'../'*depth}favicon.svg" alt="" width="30" height="30">{SITE_NAME}</a><p>Free printables for busy families, students and planners. Print at home, as many times as you like.</p></div>
<div class="flinks"><a href="{url('about/',depth)}">About</a><a href="{url('contact/',depth)}">Request a template</a><a href="{url('privacy-policy/',depth)}">Privacy policy</a><a href="{url('terms/',depth)}">Terms of use</a></div></div>
<div class="wrap small">© {datetime.date.today().year} {SITE_NAME}. Free for personal and classroom use.</div></footer>
</body></html>'''
def card(p, depth):
    c=CAT[p[1]]
    return f'''<a class="card" href="{url('p/'+p[0]+'/',depth)}" style="--c:{c[3]}"><div class="thumb"><img class="{'land' if DIM[p[0]][0]>DIM[p[0]][1] else 'port'}" src="{'../'*depth}img/{p[0]}.webp" alt="{e(p[2])} preview" width="{DIM[p[0]][0]}" height="{DIM[p[0]][1]}" loading="lazy" decoding="async"></div>
<div class="cbody"><span class="tag">{e(c[1])}</span><h3>{e(p[2])}</h3><p>{e(p[3])}</p></div></a>'''
def write(path, content):
    os.makedirs(f'{OUT}/{path}',exist_ok=True); open(f'{OUT}/{path}index.html','w').write(content)
BYS={p[0]:p for p in P}
# HOME
BYS={p[0]:p for p in P}
hero_imgs=['2027-wall-calendar','morning-routine-chart','happy-birthday-card','daily-planner','memory-matching-game']
home=f'''<section class="hero"><div class="wrap hgrid"><div class="htext"><h1>Free printables that make every day a little easier</h1>
<p>Planners, budget sheets, kids' worksheets, 2027 calendars, cards and activity ideas. Download, print and go. No sign-up, no fuss.</p>
<div class="btns"><a class="btn" href="{url('c/kids/',0)}">Kids activities</a><a class="btn alt" href="{url('c/planners/',0)}">Planners</a></div>
<p class="count"><b>{sum(len(p[5]) for p in P)}</b> free downloads across <b>{len(CATS)}</b> collections</p></div>
<div class="collage">{''.join(f'<img src="img/{s}.webp" alt="{e(BYS[s][2])} printable" class="s{i}" width="{DIM[s][0]}" height="{DIM[s][1]}" {'fetchpriority="high"' if i==0 else 'decoding="async"'}>' for i,s in enumerate(hero_imgs))}</div></div></section>
<section class="wrap">{ad(0)}<h2>Browse the collections</h2><div class="cats">{''.join(f'<a class="cat" href="{url("c/"+c[0]+"/",0)}" style="--c:{c[3]}"><img src="img/{next(p[0] for p in P if p[1]==c[0])}.webp" alt="" width="86" height="110" loading="lazy" decoding="async"><div><h3>{e(c[1])}</h3><p>{e(c[2])}</p><span>{sum(1 for p in P if p[1]==c[0])} printables</span></div></a>' for c in CATS)}</div></section>
<section class="band"><div class="wrap"><h2>Trending right now</h2><p class="lead">Routine charts, screen-free activities and 2027 calendars are what families are searching for this season.</p>
<div class="grid">{''.join(card(BYS[s],0) for s in FEATURED)}</div></div></section>
<section class="wrap how"><h2>How it works</h2><ol class="steps"><li><b>Pick a printable</b><span>Browse by collection and open any page to see a full preview.</span></li><li><b>Download the PDF</b><span>One click, free, no email needed.</span></li><li><b>Print at home</b><span>Letter size, prints well on A4 too. Use "Fit to page".</span></li></ol>{ad(0)}</section>'''
write('', page(f'{SITE_NAME}: Free Printables for Kids, Planners, Calendars and Cards','Free printable planners, budget sheets, kids worksheets, 2027 calendars, greeting cards and activity cards. Download and print at home.',home,0,'',ld=[{'@context':'https://schema.org','@type':'WebSite','name':SITE_NAME,'url':SITE_URL+'/','description':'Free printables for kids, planners, budgets, study, calendars and cards.'}]))
# CATEGORY
for c in CATS:
    items=[p for p in P if p[1]==c[0]]; cards=''
    for i,p in enumerate(items):
        cards+=card(p,2)
        if i==5 and len(items)>8: cards+=f'<div class="span">{ad(2)}</div>'
    body=f'''<section class="chead" style="--c:{c[3]}"><div class="wrap"><a class="crumb" href="{url('',2)}">Home</a><h1>Free printable {e(c[1].lower())}</h1><p>{e(c[2])} All {len(items)} are free to download and print.</p></div></section>
<section class="wrap"><div class="grid">{cards}</div>{ad(2)}</section>'''
    bc=lambda items:{'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i+1,'name':n,'item':SITE_URL+'/'+u} for i,(n,u) in enumerate(items)]}
    write(f'c/{c[0]}/', page(f'Free Printable {c[1]} | {SITE_NAME}', f'Free printable {c[1].lower()}: {c[2]} Download free PDFs and print at home.', body, 2, f'c/{c[0]}/', items[0][0],
      ld=[bc([('Home',''),(c[1],f'c/{c[0]}/')]),{'@context':'https://schema.org','@type':'CollectionPage','name':f'Free printable {c[1].lower()}','url':f'{SITE_URL}/c/{c[0]}/','hasPart':[{'@type':'CreativeWork','name':p[2],'url':f'{SITE_URL}/p/{p[0]}/'} for p in items]}]))
# PRODUCT
for p in P:
    c=CAT[p[1]]; rel=[q for q in P if q[1]==p[1] and q[0]!=p[0]][:4]
    dls=''.join(f'<a class="btn dl" href="{"#" if PREVIEW else "../../files/"+r}" {"aria-disabled=true" if PREVIEW else "download"}>{e(l if len(p[5])>1 else "Download free PDF")}</a>' for l,r in p[5])
    pin=f'https://www.pinterest.com/pin/create/button/?url={SITE_URL}/p/{p[0]}/&media={SITE_URL}/img/{p[0]}.jpg&description={e(p[2])}'
    body=f'''<section class="wrap prod" style="--c:{c[3]}"><div class="crumbs"><a href="{url('',2)}">Home</a> / <a href="{url('c/'+c[0]+'/',2)}">{e(c[1])}</a></div>
<div class="pgrid"><div class="pimg"><img src="../../img/{p[0]}.webp" alt="{e(p[2])} printable preview" width="{DIM[p[0]][0]}" height="{DIM[p[0]][1]}" fetchpriority="high"></div>
<div class="pinfo"><span class="tag">{e(c[1])}</span><h1>{e(p[2])}</h1><p class="lead">{e(p[3])}</p><p>{e(p[4])}</p>
<div class="dls">{('<p class="pick">Choose a color:</p>' if len(p[5])>1 else '')}{dls}</div>
{'<p class="note">Downloads are switched off in this preview. They work on the live site.</p>' if PREVIEW else ''}
<a class="pin" href="{pin}" target="_blank" rel="noopener">Save to Pinterest</a>
<div class="tips"><h2>Printing tips</h2><ul><li>Print on Letter or A4 paper and choose "Fit to page".</li><li>Use card stock for cards, tags and games so they last longer.</li><li>Free for personal and classroom use. Please share a link instead of the file.</li></ul></div></div></div>
{ad(2)}<h2>More {e(c[1].lower())}</h2><div class="grid">{''.join(card(q,2) for q in rel)}</div></section>'''
    write(f'p/{p[0]}/', page(f'{p[2]} (Free Printable PDF) | {SITE_NAME}', p[3]+' Free PDF download, print at home.', body, 2, f'p/{p[0]}/', p[0], otype='article',
      ld=[bc([('Home',''),(c[1],f'c/{c[0]}/'),(p[2],f'p/{p[0]}/')]),{'@context':'https://schema.org','@type':'CreativeWork','name':p[2],'description':p[4],'url':f'{SITE_URL}/p/{p[0]}/','image':f'{SITE_URL}/img/{p[0]}.jpg','isAccessibleForFree':True,'inLanguage':'en','keywords':', '.join(p[6]+['free printable','pdf']),'encoding':[{'@type':'MediaObject','name':l,'encodingFormat':'application/pdf','contentUrl':f'{SITE_URL}/files/{r}'} for l,r in p[5]],'publisher':{'@type':'Organization','name':SITE_NAME}}]))
# STATIC PAGES
def simple(path,title,html_body):
    write(path, page(f'{title} | {SITE_NAME}', f'{title} for {SITE_NAME}.', f'<section class="wrap text"><h1>{title}</h1>{html_body}</section>',1,path))
simple('about/','About',f'<p>{SITE_NAME} makes simple, good-looking printables that help families, students and busy people get organised and have fun away from screens.</p><p>Every design is made by us. All printables are free for personal and classroom use. The site is supported by ads, which keeps every download free.</p>')
simple('privacy-policy/','Privacy policy',f'''<p>Last updated: {datetime.date.today():%d %B %Y}</p><h2>What we collect</h2><p>{SITE_NAME} does not ask you to create an account or give us your email to download anything. If you email us, we use your email address only to reply to you. Like most websites, our hosting provider keeps standard server logs (such as IP address, browser type and pages visited) for security and performance.</p>
<h2>Advertising and cookies</h2><p>We use Google AdSense to show ads. Third-party vendors, including Google, use cookies to serve ads based on your prior visits to this website or other websites. Google's use of advertising cookies enables it and its partners to serve ads to you based on your visit to this site and/or other sites on the Internet. You may opt out of personalised advertising by visiting <a href="https://www.google.com/settings/ads">Google Ads Settings</a>. You can also visit <a href="https://www.aboutads.info">www.aboutads.info</a> to opt out of some third-party vendors' cookies. Visitors in the EEA, UK and Switzerland are shown a consent message before personalised ads are used.</p>
<h2>Analytics</h2><p>We may use privacy-friendly analytics to understand which printables are popular. This data is aggregated and not used to identify you.</p><h2>Children</h2><p>Our kids' printables are made for parents and teachers to print. The site is not directed at children, and we do not knowingly collect personal information from children.</p>
''')
simple('contact/','Request a template',f'''<p>Want a printable we don't have yet, or a <b>custom template</b> made just for you? Planners with your own sections, a chore chart with your kids' names, a budget sheet for your categories, a calendar with your family's birthdays, or worksheets for your class.</p>
<p>Email us at <a href="mailto:{EMAIL}?subject=Template%20request"><b>{EMAIL}</b></a> and tell us:</p><ul><li>What you'd like (for example, a weekly planner or a chore chart)</li><li>What should be on it</li><li>Any colors or style you like</li></ul><p>We read every message and add the most-requested ideas to the site for free.</p>''')
simple('terms/','Terms of use','<p>All printables on this site are free for personal, home and classroom use. You may not sell them, redistribute the files, or upload them to other websites. You are welcome to share a link to any page.</p><p>The printables are provided as they are, without warranty.</p>')
# assets
shutil.copytree(os.path.join(os.path.dirname(__file__),'assets'),OUT,dirs_exist_ok=True)
# SEO files
urls=['']+[f'c/{c[0]}/' for c in CATS]+[f'p/{p[0]}/' for p in P]+['about/','contact/','privacy-policy/','terms/']
open(f'{OUT}/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{SITE_URL}/{u}</loc></url>\n' for u in urls)+'</urlset>\n')
open(f'{OUT}/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n')
open(f'{OUT}/ads.txt','w').write('# After AdSense approval, replace this line with:\n# google.com, pub-XXXXXXXXXXXXXXXX, DIRECT, f08c47fec0942fa0\n')
print('pages',len(urls))
