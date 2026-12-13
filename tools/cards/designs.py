import random, math, json
W,H=500,700
def snow(seed,n,col='#ffffff',op=.8,rmax=3.2,area=(0,0,W,H)):
    r=random.Random(seed); x0,y0,x1,y1=area
    return ''.join(f'<circle cx="{r.uniform(x0,x1):.1f}" cy="{r.uniform(y0,y1):.1f}" r="{r.uniform(.8,rmax):.1f}" fill="{col}" opacity="{r.uniform(.35,op):.2f}"/>' for _ in range(n))
def flake(x,y,s,col='#fff',op=.9):
    arms=''.join(f'<g transform="rotate({a} {x} {y})"><line x1="{x}" y1="{y}" x2="{x}" y2="{y-s}"/><line x1="{x}" y1="{y-s*.6}" x2="{x-s*.25}" y2="{y-s*.85}"/><line x1="{x}" y1="{y-s*.6}" x2="{x+s*.25}" y2="{y-s*.85}"/></g>' for a in range(0,360,60))
    return f'<g stroke="{col}" stroke-width="{max(1.2,s/9):.1f}" stroke-linecap="round" opacity="{op}">{arms}</g>'
def star(x,y,r,col,rot=0):
    pts=' '.join(f'{x+(r if k%2==0 else r*.42)*math.cos(math.radians(-90+rot+k*36)):.1f},{y+(r if k%2==0 else r*.42)*math.sin(math.radians(-90+rot+k*36)):.1f}' for k in range(10))
    return f'<polygon points="{pts}" fill="{col}"/>'
def leaf(x,y,ang,l,col):
    return f'<ellipse cx="{x}" cy="{y}" rx="{l}" ry="{l*.38:.1f}" fill="{col}" transform="rotate({ang:.0f} {x:.1f} {y:.1f})"/>'
def holly(x,y,s,rot=0):
    return f'<g transform="rotate({rot} {x} {y})">'+leaf(x-s*.7,y,-20,s,'#1f6b3a')+leaf(x+s*.7,y,20,s,'#2e8b4a')+f'<circle cx="{x-s*.15}" cy="{y-s*.1}" r="{s*.28}" fill="#d62839"/><circle cx="{x+s*.2}" cy="{y+s*.05}" r="{s*.28}" fill="#b3202a"/><circle cx="{x}" cy="{y-s*.4}" r="{s*.26}" fill="#e63946"/></g>'

def tree():
    b=f'<rect width="{W}" height="{H}" fill="#17462f"/>'+snow(1,140,op=.7)
    b+=''.join(flake(x,y,s,op=.35) for x,y,s in [(60,80,22),(430,120,18),(90,330,14),(440,380,20),(400,40,12)])
    b+=f'<path d="M0 600 Q125 570 250 595 T500 585 V700 H0Z" fill="#f4f7fb"/><path d="M0 625 Q150 605 300 625 T500 615 V700 H0Z" fill="#e3ebf4"/>'
    layers=[(250,90,70,190),(250,150,110,260),(250,215,150,345),(250,290,190,440)]
    cols=['#2f8f5b','#2a8051','#247247','#1f653e']
    for (cx,top,hw,bot),c in zip(layers,cols): b+=f'<path d="M{cx} {top} L{cx-hw} {bot} Q{cx} {bot+18} {cx+hw} {bot}Z" fill="{c}"/>'
    b+='<rect x="232" y="440" width="36" height="55" rx="4" fill="#6b3f22"/>'
    b+='<path d="M150 300 Q250 340 355 290" stroke="#f2c14e" stroke-width="4" fill="none"/><path d="M110 385 Q250 430 395 375" stroke="#f2c14e" stroke-width="4" fill="none"/><path d="M185 215 Q250 240 315 205" stroke="#f2c14e" stroke-width="4" fill="none"/>'
    r=random.Random(5)
    for x,y in [(200,250),(290,235),(170,330),(250,322),(330,315),(140,410),(215,408),(290,410),(360,400),(245,170),(235,275),(310,360),(190,370)]:
        c=r.choice(['#e63946','#f2c14e','#4cc9f0','#f1faee','#ff8fab']); b+=f'<circle cx="{x}" cy="{y}" r="11" fill="{c}"/><circle cx="{x-3.5}" cy="{y-3.5}" r="3" fill="#fff" opacity=".6"/>'
    b+=star(250,88,30,'#f9c74f')+'<circle cx="250" cy="88" r="44" fill="#f9c74f" opacity=".18"/>'
    for x,w,c in [(150,60,'#e63946'),(300,70,'#4cc9f0'),(205,40,'#f2c14e')]:
        b+=f'<rect x="{x}" y="{500-w*.7:.0f}" width="{w}" height="{w*.7:.0f}" rx="4" fill="{c}"/><rect x="{x+w/2-4}" y="{500-w*.7:.0f}" width="8" height="{w*.7:.0f}" fill="#fff" opacity=".8"/>'
    return b,dict(area=[30,598,470,696],col='#1d3b2c',greet='Merry Christmas')
def wreath():
    b=f'<rect width="{W}" height="{H}" fill="#fbf4e6"/>'+snow(2,60,'#c9b48a',.35,2.4)
    r=random.Random(3); cx,cy,R=250,300,165
    for i in range(150):
        a=r.uniform(0,2*math.pi); rr=R+r.uniform(-28,28); x=cx+rr*math.cos(a); y=cy+rr*math.sin(a)
        b+=leaf(round(x,1),round(y,1),math.degrees(a)+r.uniform(60,120),r.uniform(16,26),r.choice(['#1f6b3a','#2e8b4a','#3a9d5d','#175c33']))
    for i in range(34):
        a=r.uniform(0,2*math.pi); rr=R+r.uniform(-20,20); b+=f'<circle cx="{cx+rr*math.cos(a):.1f}" cy="{cy+rr*math.sin(a):.1f}" r="{r.uniform(5,8):.1f}" fill="{r.choice(["#d62839","#e63946","#b3202a"])}"/>'
    b+='<path d="M250 470 L190 440 Q175 470 190 500Z" fill="#c1121f"/><path d="M250 470 L310 440 Q325 470 310 500Z" fill="#c1121f"/><path d="M243 472 L215 560 L235 552 L245 575Z" fill="#a4161a"/><path d="M257 472 L285 560 L265 552 L255 575Z" fill="#a4161a"/><circle cx="250" cy="470" r="14" fill="#e5383b"/>'
    b+=holly(80,70,22,-20)+holly(420,640,22,160)
    return b,dict(area=[120,210,380,390],col='#7a1520',greet='Merry Christmas')
def snowman():
    b=f'<rect width="{W}" height="{H}" fill="#14274e"/><circle cx="400" cy="90" r="42" fill="#f6f1d1"/><circle cx="385" cy="80" r="42" fill="#14274e"/>'+snow(7,180,op=.9)
    b+=''.join(star(x,y,4,'#f6f1d1') for x,y in [(80,60),(150,120),(300,50),(460,200),(40,200)])
    b+='<path d="M0 520 Q140 470 260 515 T500 500 V700 H0Z" fill="#eaf2fb"/>'
    b+='<circle cx="250" cy="545" r="85" fill="#fff"/><circle cx="250" cy="430" r="62" fill="#fff"/><circle cx="250" cy="340" r="46" fill="#fff"/>'
    b+='<rect x="210" y="285" width="80" height="10" rx="3" fill="#222"/><rect x="222" y="235" width="56" height="55" rx="4" fill="#222"/><rect x="222" y="270" width="56" height="10" fill="#d62839"/>'
    b+='<circle cx="235" cy="332" r="5" fill="#222"/><circle cx="265" cy="332" r="5" fill="#222"/><path d="M250 344 L290 352 L250 352Z" fill="#f77f00"/>'
    b+='<path d="M206 372 Q250 392 294 372 L294 388 Q250 406 206 388Z" fill="#d62839"/><path d="M270 388 L284 440 L262 440 L258 392Z" fill="#c1121f"/>'
    b+=''.join(f'<circle cx="250" cy="{y}" r="6" fill="#222"/>' for y in (410,435,460))
    b+='<path d="M195 420 L130 375 M150 388 L135 362 M150 388 L125 392" stroke="#6b3f22" stroke-width="6" stroke-linecap="round"/><path d="M305 420 L370 375 M350 388 L365 362 M350 388 L375 392" stroke="#6b3f22" stroke-width="6" stroke-linecap="round"/>'
    return b,dict(area=[40,40,330,210],col='#ffffff',greet='Merry Christmas')
def ornaments():
    b=f'<rect width="{W}" height="{H}" fill="#b5172b"/>'+''.join(flake(x,y,s,'#fff',.18) for x,y,s in [(60,500,30),(440,560,26),(120,640,20),(380,660,16),(460,420,14),(40,380,12)])
    for x,l,r,c,pat in [(120,150,58,'#f2c14e','zig'),(250,250,72,'#1f6b3a','dots'),(380,170,54,'#f1faee','stripe')]:
        b+=f'<line x1="{x}" y1="0" x2="{x}" y2="{l}" stroke="#f2c14e" stroke-width="2"/><rect x="{x-13}" y="{l}" width="26" height="18" rx="3" fill="#c9a227"/><circle cx="{x}" cy="{l+18+r}" r="{r}" fill="{c}"/>'
        cy=l+18+r
        if pat=='zig': b+=f'<path d="M{x-r} {cy} '+' '.join(f'L{x-r+i*r/4:.0f} {cy+(-10 if i%2 else 10)}' for i in range(1,9))+'" stroke="#b5172b" stroke-width="5" fill="none"/>'
        if pat=='dots': b+=''.join(f'<circle cx="{x+dx}" cy="{cy+dy}" r="6" fill="#f2c14e"/>' for dx,dy in [(-35,-20),(0,-38),(35,-20),(-40,15),(0,0),(40,15),(-18,42),(18,42)])
        if pat=='stripe': b+=f'<rect x="{x-r}" y="{cy-10}" width="{2*r}" height="20" fill="#b5172b"/><rect x="{x-r+6}" y="{cy-28}" width="{2*r-12}" height="6" fill="#f2c14e"/><rect x="{x-r+6}" y="{cy+22}" width="{2*r-12}" height="6" fill="#f2c14e"/>'
        b+=f'<ellipse cx="{x-r*.35:.0f}" cy="{cy-r*.4:.0f}" rx="{r*.18:.0f}" ry="{r*.28:.0f}" fill="#fff" opacity=".35" transform="rotate(30 {x-r*.35:.0f} {cy-r*.4:.0f})"/>'
    return b,dict(area=[40,560,460,690],col='#fff4d6',greet='Merry Christmas')
def candycane():
    s=f'<rect width="{W}" height="{H}" fill="#ffffff"/><defs><pattern id="st" width="28" height="28" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="14" height="28" fill="#d62839"/></pattern></defs>'
    s+=f'<rect x="0" y="0" width="{W}" height="{H}" fill="url(#st)"/><rect x="26" y="26" width="{W-52}" height="{H-52}" rx="14" fill="#fffaf0"/>'
    s+=holly(70,75,26,-30)+holly(430,75,26,30)+holly(70,625,26,-150)+holly(430,625,26,150)
    s+='<g fill="none" stroke-width="18" stroke-linecap="round"><path d="M200 560 V430 Q200 380 240 380 Q280 380 280 420" stroke="#fff"/><path d="M200 560 V430 Q200 380 240 380 Q280 380 280 420" stroke="#d62839" stroke-dasharray="14 14"/></g>'
    s+='<g fill="none" stroke-width="18" stroke-linecap="round"><path d="M300 560 V430 Q300 380 260 380" stroke="#fff"/></g>'
    s+='<g fill="none" stroke-width="18" stroke-linecap="round"><path d="M300 560 V440 Q300 400 330 400 Q360 400 360 430" stroke="#fff"/><path d="M300 560 V440 Q300 400 330 400 Q360 400 360 430" stroke="#2e8b4a" stroke-dasharray="14 14"/></g>'
    s+='<path d="M180 560 Q250 600 380 560" stroke="#c1121f" stroke-width="10" fill="none"/>'
    s+=snow(9,40,'#d62839',.25,2.5,(40,40,460,660))
    return s,dict(area=[60,120,440,350],col='#b3202a',greet='Merry Christmas')
def village():
    b=f'<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b1640"/><stop offset="1" stop-color="#4a3f8c"/></linearGradient></defs><rect width="{W}" height="{H}" fill="url(#sky)"/>'
    r=random.Random(11); b+=''.join(f'<circle cx="{r.uniform(0,W):.0f}" cy="{r.uniform(0,420):.0f}" r="{r.uniform(.6,2):.1f}" fill="#fff" opacity="{r.uniform(.4,1):.2f}"/>' for _ in range(120))
    b+=star(250,250,26,'#ffe28a')+'<circle cx="250" cy="250" r="60" fill="#ffe28a" opacity=".12"/><path d="M250 210 V170 M250 290 V330 M210 250 H170 M290 250 H330" stroke="#ffe28a" stroke-width="2" opacity=".5"/>'
    b+='<path d="M0 520 Q120 480 250 510 T500 490 V700 H0Z" fill="#dfe7f5"/>'
    houses=[(30,470,90,90,'#c1121f'),(130,450,100,110,'#2e8b4a'),(240,480,80,80,'#f2a516'),(330,455,110,105,'#5b6cff'),(440,485,70,75,'#c1121f')]
    for x,y,w,h,c in houses:
        b+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/><path d="M{x-8} {y} L{x+w/2} {y-w*.45:.0f} L{x+w+8} {y}Z" fill="#f4f7fb"/>'
        for wx in (x+w*.2,x+w*.6): b+=f'<rect x="{wx:.0f}" y="{y+h*.25:.0f}" width="{w*.2:.0f}" height="{h*.22:.0f}" fill="#ffe28a"/>'
        b+=f'<rect x="{x+w*.4:.0f}" y="{y+h*.6:.0f}" width="{w*.2:.0f}" height="{h*.4:.0f}" fill="#3b2314"/>'
    b+='<path d="M0 560 Q150 540 300 565 T500 555 V700 H0Z" fill="#f4f7fb"/>'+snow(12,90,op=.8,rmax=2.6)
    return b,dict(area=[40,40,460,190],col='#ffffff',greet='Merry Christmas')

def heart_path(x,y,s,c,op=1,rot=0): return f'<path d="M{x} {y+s*.35} C{x-s*.9} {y-s*.3} {x-s*.4} {y-s} {x} {y-s*.45} C{x+s*.4} {y-s} {x+s*.9} {y-s*.3} {x} {y+s*.35}Z" fill="{c}" opacity="{op}" transform="rotate({rot} {x} {y})"/>'
def anniversary():
    b=f'<rect width="{W}" height="{H}" fill="#2b2d42"/>'+snow(81,70,'#ffd6a5',.7,2)
    b+='<circle cx="205" cy="290" r="95" fill="none" stroke="#f4c95d" stroke-width="18"/><circle cx="295" cy="290" r="95" fill="none" stroke="#e9e9f0" stroke-width="18"/>'
    b+='<path d="M205 195 A95 95 0 0 1 300 290" fill="none" stroke="#f4c95d" stroke-width="18"/>'+star(250,160,14,'#ffffff')+star(330,175,8,'#f4c95d')
    b+=heart_path(250,470,40,'#ef476f')
    return b,dict(area=[40,520,460,690],col='#f4c95d',greet='Happy Anniversary')
def getwell():
    b=f'<rect width="{W}" height="{H}" fill="#cdeffd"/>'
    b+='<circle cx="250" cy="250" r="95" fill="#ffd23f"/>'+''.join(f'<line x1="{250+115*math.cos(math.radians(a)):.0f}" y1="{250+115*math.sin(math.radians(a)):.0f}" x2="{250+150*math.cos(math.radians(a)):.0f}" y2="{250+150*math.sin(math.radians(a)):.0f}" stroke="#ffb703" stroke-width="12" stroke-linecap="round"/>' for a in range(0,360,30))
    b+='<circle cx="220" cy="235" r="9" fill="#3d2c00"/><circle cx="280" cy="235" r="9" fill="#3d2c00"/><path d="M210 275 Q250 310 290 275" stroke="#3d2c00" stroke-width="8" fill="none" stroke-linecap="round"/><circle cx="200" cy="265" r="12" fill="#ff8fab" opacity=".6"/><circle cx="300" cy="265" r="12" fill="#ff8fab" opacity=".6"/>'
    for x,y,s in [(80,470,1),(380,440,1.2),(230,500,.9)]:
        b+=f'<g transform="translate({x} {y}) scale({s})"><circle cx="0" cy="0" r="28" fill="#fff"/><circle cx="30" cy="-10" r="34" fill="#fff"/><circle cx="62" cy="2" r="26" fill="#fff"/><rect x="0" y="0" width="62" height="26" fill="#fff"/></g>'
    return b,dict(area=[40,560,460,690],col='#0b4f6c',greet='Get Well Soon')
def newbaby():
    b=f'<rect width="{W}" height="{H}" fill="#fde2e4"/>'+confetti(91,70,['#bde0fe','#ffc8dd','#cdb4db','#ffffff'])
    b+='<path d="M130 330 Q250 470 370 330Z" fill="#a2d2ff"/><path d="M150 330 Q250 200 350 330Z" fill="#bde0fe"/><path d="M130 330 H370" stroke="#6d9dc5" stroke-width="8" stroke-linecap="round"/>'
    b+='<circle cx="175" cy="440" r="28" fill="none" stroke="#6d9dc5" stroke-width="7"/><circle cx="325" cy="440" r="28" fill="none" stroke="#6d9dc5" stroke-width="7"/><path d="M350 330 L400 250" stroke="#6d9dc5" stroke-width="8" stroke-linecap="round"/>'
    b+=star(110,120,16,'#ffd166')+star(390,140,12,'#ffd166')+'<circle cx="250" cy="120" r="34" fill="#fff6cc"/><circle cx="262" cy="110" r="34" fill="#fde2e4"/>'
    return b,dict(area=[40,520,460,690],col='#5a4e8c',greet='Welcome, Little One')
def graduation():
    b=f'<rect width="{W}" height="{H}" fill="#14213d"/>'+confetti(101,120,['#fca311','#ffffff','#e5e5e5','#4cc9f0'])
    b+='<path d="M250 170 L420 240 L250 310 L80 240Z" fill="#000"/><path d="M160 275 V350 Q250 400 340 350 V275 L250 310Z" fill="#222"/><path d="M250 240 L380 270 V340" stroke="#fca311" stroke-width="5" fill="none"/><circle cx="380" cy="350" r="12" fill="#fca311"/><circle cx="250" cy="240" r="8" fill="#fca311"/>'
    b+='<rect x="140" y="430" width="220" height="44" rx="22" fill="#fefae0" transform="rotate(-8 250 452)"/><rect x="236" y="420" width="28" height="64" fill="#e63946" transform="rotate(-8 250 452)"/>'
    return b,dict(area=[40,520,460,690],col='#fca311',greet='Congrats, Graduate!')
def eid():
    b=f'<defs><linearGradient id="eg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#003049"/><stop offset="1" stop-color="#0a6e5c"/></linearGradient></defs><rect width="{W}" height="{H}" fill="url(#eg)"/>'+snow(111,90,'#ffd166',.9,1.8)
    b+='<circle cx="250" cy="200" r="90" fill="#ffd166"/><circle cx="290" cy="180" r="85" fill="#023047"/>'+star(330,150,16,'#ffd166')
    for x,l,c in [(110,120,'#ffd166'),(390,90,'#f77f00')]:
        b+=f'<line x1="{x}" y1="0" x2="{x}" y2="{l}" stroke="#ffd166" stroke-width="2"/><path d="M{x-22} {l+10} L{x+22} {l+10} L{x+30} {l+70} L{x} {l+92} L{x-30} {l+70}Z" fill="{c}"/><rect x="{x-14}" y="{l+30}" width="28" height="36" rx="4" fill="#fff3b0" opacity=".9"/><path d="M{x-12} {l} H{x+12} L{x+22} {l+10} H{x-22}Z" fill="#c9a227"/>'
    b+='<path d="M120 520 V450 Q160 400 200 450 V520Z M300 520 V450 Q340 400 380 450 V520Z" fill="#ffd166" opacity=".9"/><path d="M190 520 V410 Q250 330 310 410 V520Z" fill="#ffd166"/><rect x="100" y="515" width="300" height="12" fill="#c9a227"/>'
    return b,dict(area=[40,545,460,690],col='#ffd166',greet='Eid Mubarak')
def holi():
    b=f'<rect width="{W}" height="{H}" fill="#ffffff"/>'
    r=random.Random(121)
    for x,y,rr,c in [(120,160,120,'#ff006e'),(380,140,110,'#ffbe0b'),(250,330,140,'#3a86ff'),(100,430,100,'#06d6a0'),(400,420,110,'#8338ec'),(250,120,70,'#fb5607')]:
        pts=' '.join(f'{x+rr*(0.75+0.35*r.random())*math.cos(math.radians(a)):.0f},{y+rr*(0.75+0.35*r.random())*math.sin(math.radians(a)):.0f}' for a in range(0,360,15))
        b+=f'<polygon points="{pts}" fill="{c}" opacity=".82"/>'
        b+=''.join(f'<circle cx="{x+r.uniform(-1.4,1.4)*rr:.0f}" cy="{y+r.uniform(-1.4,1.4)*rr:.0f}" r="{r.uniform(3,10):.0f}" fill="{c}" opacity=".7"/>' for _ in range(14))
    b+='<rect x="0" y="540" width="500" height="160" fill="#ffffff" opacity=".85"/>'
    return b,dict(area=[40,555,460,690],col='#8338ec',greet='Happy Holi')
def rakhi():
    b=f'<rect width="{W}" height="{H}" fill="#ffe8d6"/>'+confetti(131,60,['#ff9f1c','#e71d36','#2ec4b6','#ffbf69'])
    b+='<path d="M0 300 Q120 280 180 300" stroke="#e71d36" stroke-width="10" fill="none"/><path d="M320 300 Q380 320 500 300" stroke="#e71d36" stroke-width="10" fill="none"/>'
    cx,cy=250,300
    b+=''.join(f'<ellipse cx="{cx}" cy="{cy-55}" rx="18" ry="36" fill="{"#ff9f1c" if k%2 else "#e71d36"}" transform="rotate({k*30} {cx} {cy})"/>' for k in range(12))
    b+=f'<circle cx="{cx}" cy="{cy}" r="44" fill="#ffbf69"/><circle cx="{cx}" cy="{cy}" r="30" fill="#2ec4b6"/><circle cx="{cx}" cy="{cy}" r="14" fill="#fff"/>'
    b+=''.join(f'<circle cx="{cx+62*math.cos(math.radians(a)):.0f}" cy="{cy+62*math.sin(math.radians(a)):.0f}" r="5" fill="#fff"/>' for a in range(0,360,30))
    return b,dict(area=[40,450,460,680],col='#9d0208',greet='Happy Raksha Bandhan')
def mothers():
    b=f'<rect width="{W}" height="{H}" fill="#ffd6e0"/>'
    for x,y,s,c in [(150,230,70,'#ef476f'),(290,190,85,'#ff8fab'),(360,320,60,'#f72585'),(200,350,55,'#ffb3c6')]:
        b+=''.join(f'<ellipse cx="{x}" cy="{y-s*.42:.0f}" rx="{s*.32:.0f}" ry="{s*.48:.0f}" fill="{c}" transform="rotate({a} {x} {y})"/>' for a in range(0,360,60))
        b+=f'<circle cx="{x}" cy="{y}" r="{s*.26:.0f}" fill="#ffe066"/>'
    b+=leaf(120,330,-30,34,'#52b788')+leaf(400,240,30,30,'#40916c')+leaf(260,420,10,36,'#52b788')+heart_path(410,470,30,'#ef476f')+heart_path(90,450,22,'#f72585',.8)
    return b,dict(area=[40,520,460,690],col='#9d0208',greet="Happy Mother's Day")
def fathers():
    b=f'<rect width="{W}" height="{H}" fill="#264653"/><defs><pattern id="fp" width="40" height="40" patternUnits="userSpaceOnUse"><circle cx="20" cy="20" r="2" fill="#2a9d8f"/></pattern></defs><rect width="{W}" height="{H}" fill="url(#fp)"/>'
    b+='<path d="M170 120 H330 L360 170 L310 200 V400 H190 V200 L140 170Z" fill="#e9c46a"/><path d="M220 120 L250 175 L280 120" fill="#264653"/>'
    b+='<path d="M235 175 L265 175 L275 200 L250 360 L225 200Z" fill="#e76f51"/><path d="M240 175 H260 L262 195 H238Z" fill="#c1502f"/>'
    b+='<g fill="#f4a261"><rect x="80" y="430" width="90" height="60" rx="8"/><rect x="330" y="430" width="90" height="60" rx="8"/></g><path d="M170 460 H330" stroke="#f4a261" stroke-width="16"/>'
    return b,dict(area=[40,525,460,690],col='#e9c46a',greet="Happy Father's Day")
def easter():
    b=f'<rect width="{W}" height="{H}" fill="#e9f5db"/>'+confetti(141,50,['#ffc8dd','#bde0fe','#ffe066','#cdb4db'])
    for x,y,c,p in [(150,330,'#ffafcc','#ffffff'),(260,300,'#a2d2ff','#ffe066'),(370,340,'#cdb4db','#ffffff'),(205,420,'#ffe066','#ff8fab'),(320,430,'#bde0fe','#ffafcc')]:
        b+=f'<ellipse cx="{x}" cy="{y}" rx="52" ry="68" fill="{c}"/><path d="M{x-50} {y-10} q12.5 -14 25 0 t25 0 t25 0 t25 0" stroke="{p}" stroke-width="7" fill="none"/><path d="M{x-48} {y+22} q12 12 24 0 t24 0 t24 0 t24 0" stroke="{p}" stroke-width="6" fill="none"/>'
    b+='<path d="M60 520 Q250 470 440 520 V560 H60Z" fill="#95d5b2"/>'+''.join(f'<path d="M{x} 520 l6 -24 l6 24" fill="#52b788"/>' for x in range(70,430,22))
    return b,dict(area=[40,570,460,690],col='#386641',greet='Happy Easter')
def halloween():
    b=f'<rect width="{W}" height="{H}" fill="#240046"/><circle cx="380" cy="120" r="60" fill="#fff3b0"/>'+snow(151,40,'#fff',.6,1.5)
    b+='<path d="M60 90 q20 -20 40 0 q20 -20 40 0 q-20 10 -40 30 q-20 -20 -40 -30z" fill="#10002b"/>'
    b+='<ellipse cx="250" cy="370" rx="150" ry="120" fill="#ff7b00"/><ellipse cx="250" cy="370" rx="70" ry="120" fill="#ff8800"/><ellipse cx="190" cy="370" rx="30" ry="115" fill="#ff7b00" opacity=".6"/><ellipse cx="310" cy="370" rx="30" ry="115" fill="#ff7b00" opacity=".6"/>'
    b+='<rect x="238" y="230" width="24" height="40" rx="6" fill="#386641"/><path d="M190 330 L215 370 L165 370Z M310 330 L335 370 L285 370Z" fill="#240046"/><path d="M170 410 Q250 470 330 410 L310 420 L295 405 L275 425 L250 405 L225 425 L205 405 L190 420Z" fill="#240046"/>'
    return b,dict(area=[40,520,460,690],col='#ff9e00',greet='Happy Halloween')
def stars_bday():
    b=f'<rect width="{W}" height="{H}" fill="#ffbe0b"/>'
    r=random.Random(161)
    b+=''.join(star(r.uniform(20,480),r.uniform(20,480),r.uniform(10,30),r.choice(['#ff006e','#fb5607','#ffffff','#8338ec','#3a86ff']),r.uniform(0,40)) for _ in range(28))
    b+='<circle cx="250" cy="270" r="120" fill="#ff006e"/>'+star(250,270,90,'#ffffff')+'<text x="250" y="300" text-anchor="middle" font-family="Arial Black,Arial" font-weight="900" font-size="80" fill="#ff006e"></text>'
    return b,dict(area=[40,440,460,690],col='#3d0a5b',greet='Happy Birthday, Superstar!')
DESIGNS=[('tree','Christmas Tree',tree),('wreath','Holly Wreath',wreath),('snowman','Snowman Night',snowman),('ornaments','Red Ornaments',ornaments),('candycane','Candy Cane',candycane),('village','Snowy Village',village)]
def svg(fn): body,_=fn(); return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{body}</svg>'

def candycane():
    s=f'<rect width="{W}" height="{H}" fill="#ffffff"/><defs><pattern id="st" width="28" height="28" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="14" height="28" fill="#d62839"/></pattern></defs>'
    s+=f'<rect width="{W}" height="{H}" fill="url(#st)"/><rect x="26" y="26" width="{W-52}" height="{H-52}" rx="14" fill="#fffaf0"/>'
    s+=holly(70,75,26,-30)+holly(430,75,26,30)+holly(70,625,26,-150)+holly(430,625,26,150)
    def cane(x,flip,col):
        d=f'M{x} 640 V440 A45 45 0 0 {0 if flip else 1} {x+(-90 if flip else 90)} 440 V470'
        return f'<path d="{d}" stroke="#fff" stroke-width="26" fill="none" stroke-linecap="round"/><path d="{d}" stroke="{col}" stroke-width="26" fill="none" stroke-dasharray="16 16" stroke-linecap="butt"/>'
    s+=cane(220,True,'#d62839')+cane(280,False,'#2e8b4a')
    s+='<path d="M215 560 Q250 530 285 560 Q250 590 215 560Z" fill="#c1121f"/><path d="M250 560 L230 610 M250 560 L270 610" stroke="#c1121f" stroke-width="10" stroke-linecap="round"/><circle cx="250" cy="560" r="10" fill="#e5383b"/>'
    s+=snow(9,40,'#d62839',.25,2.5,(40,40,460,660))
    return s,dict(area=[60,110,440,330],col='#b3202a',greet='Merry Christmas')
def confetti(seed,n,cols,area=(0,0,W,H)):
    r=random.Random(seed); x0,y0,x1,y1=area; o=''
    for _ in range(n):
        x,y,c=r.uniform(x0,x1),r.uniform(y0,y1),r.choice(cols); k=r.random()
        if k<.4: o+=f'<rect x="{x:.0f}" y="{y:.0f}" width="{r.uniform(6,12):.0f}" height="{r.uniform(3,6):.0f}" fill="{c}" transform="rotate({r.uniform(0,180):.0f} {x:.0f} {y:.0f})"/>'
        elif k<.75: o+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(2.5,5):.1f}" fill="{c}"/>'
        else: o+=f'<path d="M{x:.0f} {y:.0f} q6 -8 12 0 t12 0" stroke="{c}" stroke-width="3" fill="none" stroke-linecap="round"/>'
    return o
VIB=['#ff006e','#fb5607','#ffbe0b','#3a86ff','#8338ec','#06d6a0']
def balloons():
    b=f'<rect width="{W}" height="{H}" fill="#fff4fb"/>'+confetti(21,120,VIB)
    for x,y,c in [(130,190,'#ff006e'),(250,140,'#3a86ff'),(370,200,'#ffbe0b'),(190,280,'#8338ec'),(320,290,'#06d6a0')]:
        b+=f'<path d="M{x} {y+62} Q{x-20} {y+180} {250} 470" stroke="#888" stroke-width="1.5" fill="none"/><ellipse cx="{x}" cy="{y}" rx="52" ry="62" fill="{c}"/><path d="M{x-7} {y+60} L{x+7} {y+60} L{x} {y+70}Z" fill="{c}"/><ellipse cx="{x-18}" cy="{y-22}" rx="10" ry="18" fill="#fff" opacity=".35" transform="rotate(25 {x-18} {y-22})"/>'
    return b,dict(area=[40,500,460,690],col='#3d0a5b',greet='Happy Birthday!')
def cake():
    b=f'<rect width="{W}" height="{H}" fill="#3a86ff"/>'+confetti(22,110,['#ffbe0b','#ff006e','#ffffff','#06d6a0'])
    b+='<ellipse cx="250" cy="560" rx="170" ry="22" fill="#2a64c4"/>'
    b+='<rect x="110" y="430" width="280" height="120" rx="14" fill="#ff8fab"/><rect x="140" y="340" width="220" height="100" rx="12" fill="#fff0f6"/>'
    b+='<path d="M110 450 '+' '.join(f'q17.5 30 35 0' for _ in range(8))+'" fill="#fff" stroke="#fff" stroke-width="6"/>'
    b+='<path d="M140 360 '+' '.join(f'q13.75 24 27.5 0' for _ in range(8))+'" fill="#ff006e" stroke="#ff006e" stroke-width="6"/>'
    b+=''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="{c}"/>' for x,y,c in [(160,500,'#ffbe0b'),(210,515,'#06d6a0'),(260,500,'#8338ec'),(310,515,'#ffbe0b'),(350,500,'#06d6a0'),(190,400,'#3a86ff'),(250,410,'#ffbe0b'),(310,400,'#06d6a0')])
    for x in (190,230,270,310):
        b+=f'<rect x="{x-6}" y="280" width="12" height="60" rx="3" fill="#ffbe0b"/><path d="M{x} 248 Q{x+12} 266 {x} 278 Q{x-12} 266 {x} 248Z" fill="#fb5607"/><circle cx="{x}" cy="268" r="4" fill="#fff3b0"/>'
    return b,dict(area=[40,40,460,220],col='#ffffff',greet='Happy Birthday!')
def flowers():
    b=f'<rect width="{W}" height="{H}" fill="#fff8e7"/>'
    r=random.Random(31)
    for x,y,s,c in [(150,250,60,'#ff006e'),(270,200,70,'#fb5607'),(370,280,55,'#8338ec'),(210,340,50,'#ffbe0b'),(320,370,52,'#ff8fab'),(110,370,42,'#3a86ff')]:
        b+=f'<path d="M{x} {y} Q{250+(x-250)*.2:.0f} {y+150} 250 560" stroke="#2e8b4a" stroke-width="5" fill="none"/>'
    for x,y,s,c in [(150,250,60,'#ff006e'),(270,200,70,'#fb5607'),(370,280,55,'#8338ec'),(210,340,50,'#ffbe0b'),(320,370,52,'#ff8fab'),(110,370,42,'#3a86ff')]:
        b+=''.join(f'<ellipse cx="{x}" cy="{y-s*.45:.0f}" rx="{s*.28:.0f}" ry="{s*.5:.0f}" fill="{c}" transform="rotate({a} {x} {y})"/>' for a in range(0,360,45))
        b+=f'<circle cx="{x}" cy="{y}" r="{s*.24:.0f}" fill="#ffd23f"/>'
    b+=leaf(195,470,-40,28,'#3a9d5d')+leaf(305,470,40,28,'#2e8b4a')+'<path d="M200 520 L300 520 L280 600 L220 600Z" fill="#ffbe0b"/><path d="M200 535 Q250 555 300 535" stroke="#fb5607" stroke-width="8" fill="none"/>'
    return b,dict(area=[40,610,460,690],col='#8a1c4a',greet='Thank You!')
def fireworks():
    b=f'<rect width="{W}" height="{H}" fill="#10002b"/>'+snow(41,90,'#fff',.8,1.6)
    for x,y,R,c in [(140,170,90,'#ffbe0b'),(350,130,75,'#ff006e'),(300,300,95,'#3a86ff'),(110,360,60,'#06d6a0'),(410,380,55,'#fb5607')]:
        for k in range(18):
            a=k*20; b+=f'<line x1="{x}" y1="{y}" x2="{x+R*math.cos(math.radians(a)):.0f}" y2="{y+R*math.sin(math.radians(a)):.0f}" stroke="{c}" stroke-width="3" stroke-linecap="round" stroke-dasharray="2 9"/><circle cx="{x+R*math.cos(math.radians(a)):.0f}" cy="{y+R*math.sin(math.radians(a)):.0f}" r="3.5" fill="{c}"/>'
        b+=f'<circle cx="{x}" cy="{y}" r="6" fill="#fff"/>'
    return b,dict(area=[40,500,460,690],col='#ffd23f',greet='Happy New Year 2027')
def diwali():
    b=f'<rect width="{W}" height="{H}" fill="#3c096c"/>'
    cx,cy=250,250
    for rr,n,c in [(150,24,'#ff9e00'),(120,16,'#ff006e'),(90,12,'#ffd60a'),(60,8,'#06d6a0')]:
        b+=''.join(f'<ellipse cx="{cx}" cy="{cy-rr+18}" rx="{rr*.16:.0f}" ry="{rr*.22:.0f}" fill="{c}" transform="rotate({k*360/n:.1f} {cx} {cy})"/>' for k in range(n))
    b+=f'<circle cx="{cx}" cy="{cy}" r="34" fill="#ffd60a"/><circle cx="{cx}" cy="{cy}" r="16" fill="#ff006e"/>'
    for x in (110,250,390):
        y=500; b+=f'<path d="M{x-48} {y} Q{x} {y+55} {x+48} {y}Z" fill="#e85d04"/><path d="M{x-48} {y} Q{x} {y+20} {x+48} {y}" stroke="#ffba08" stroke-width="5" fill="none"/>'
        b+=f'<ellipse cx="{x}" cy="{y-30}" rx="30" ry="40" fill="#ffd60a" opacity=".15"/><path d="M{x} {y-50} Q{x+16} {y-22} {x} {y-6} Q{x-16} {y-22} {x} {y-50}Z" fill="#ff9e00"/><path d="M{x} {y-36} Q{x+8} {y-20} {x} {y-10} Q{x-8} {y-20} {x} {y-36}Z" fill="#ffea00"/>'
    b+=snow(51,60,'#ffd60a',.7,2.2,(0,0,W,440))
    return b,dict(area=[40,570,460,690],col='#ffd60a',greet='Happy Diwali')
def congrats():
    b=f'<rect width="{W}" height="{H}" fill="#06d6a0"/>'+confetti(61,160,['#ffbe0b','#ff006e','#ffffff','#3a86ff','#8338ec'])
    b+='<path d="M180 180 H320 V250 Q320 330 250 345 Q180 330 180 250Z" fill="#ffbe0b"/><path d="M180 200 Q130 200 135 245 Q140 285 190 290" stroke="#ffbe0b" stroke-width="14" fill="none"/><path d="M320 200 Q370 200 365 245 Q360 285 310 290" stroke="#ffbe0b" stroke-width="14" fill="none"/>'
    b+='<rect x="235" y="340" width="30" height="50" fill="#e0a100"/><rect x="190" y="390" width="120" height="30" rx="5" fill="#8338ec"/>'+star(250,250,34,'#fff')
    return b,dict(area=[40,450,460,690],col='#10302a',greet='Congratulations!')
def hearts():
    b=f'<rect width="{W}" height="{H}" fill="#ff4d6d"/>'
    r=random.Random(71)
    def heart(x,y,s,c,op=1,rot=0): return f'<path d="M{x} {y+s*.35} C{x-s*.9} {y-s*.3} {x-s*.4} {y-s} {x} {y-s*.45} C{x+s*.4} {y-s} {x+s*.9} {y-s*.3} {x} {y+s*.35}Z" fill="{c}" opacity="{op}" transform="rotate({rot} {x} {y})"/>'
    b+=''.join(heart(r.uniform(0,W),r.uniform(0,H),r.uniform(14,40),r.choice(['#fff','#ffccd5','#c9184a']),r.uniform(.25,.6),r.uniform(-30,30)) for _ in range(40))
    b+=heart(250,300,190,'#ffffff')+heart(250,300,150,'#c9184a')
    return b,dict(area=[40,480,460,690],col='#ffffff',greet='Happy Valentine\'s Day')
DESIGNS=[('tree','Christmas Tree','christmas',tree),('wreath','Holly Wreath','christmas',wreath),('snowman','Snowman Night','christmas',snowman),('ornaments','Red Ornaments','christmas',ornaments),('candycane','Candy Cane','christmas',candycane),('village','Snowy Village','christmas',village),
 ('balloons','Birthday Balloons','birthday',balloons),('cake','Birthday Cake','birthday',cake),('flowers','Thank You Flowers','thank-you',flowers),('fireworks','New Year Fireworks','new-year',fireworks),('diwali','Diwali Diyas','diwali',diwali),('congrats','Congrats Trophy','congratulations',congrats),('hearts','Valentine Hearts','valentine',hearts),('stars','Birthday Stars','birthday',stars_bday),('anniversary','Anniversary Rings','anniversary',anniversary),('getwell','Get Well Sunshine','get-well',getwell),('newbaby','New Baby Pram','new-baby',newbaby),('graduation','Graduation Cap','graduation',graduation),('eid','Eid Lanterns','eid',eid),('holi','Holi Colors','holi',holi),('rakhi','Rakhi','rakhi',rakhi),('mothers','Mother\'s Day Flowers','mothers-day',mothers),('fathers','Father\'s Day Shirt and Tie','fathers-day',fathers),('easter','Easter Eggs','easter',easter),('halloween','Halloween Pumpkin','halloween',halloween)]
if __name__=='__main__':
    import os,sys; out=sys.argv[1]; os.makedirs(out,exist_ok=True); meta={}
    for k,n,occ,fn in DESIGNS:
        body,m=fn(); open(f'{out}/{k}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{body}</svg>'); meta[k]=dict(name=n,occ=occ,**m)
    json.dump(meta,open(f'{out}/designs.json','w'))
