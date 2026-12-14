import random, math, json, sys
sys.path.insert(0, '/root/xmas')
from designs import W, H, snow, flake, star, leaf, holly, confetti, DESIGNS as BASE

def heart(x, y, s, c, op=1, rot=0):
    return f'<path d="M{x} {y+s*.35:.1f} C{x-s*.9:.1f} {y-s*.3:.1f} {x-s*.4:.1f} {y-s:.1f} {x} {y-s*.45:.1f} C{x+s*.4:.1f} {y-s:.1f} {x+s*.9:.1f} {y-s*.3:.1f} {x} {y+s*.35:.1f}Z" fill="{c}" opacity="{op}" transform="rotate({rot} {x} {y})"/>'
def bg(c): return f'<rect width="{W}" height="{H}" fill="{c}"/>'
def dots(seed, n, cols, rmax=5, area=(0, 0, W, H), op=1):
    r = random.Random(seed); x0, y0, x1, y1 = area
    return ''.join(f'<circle cx="{r.uniform(x0,x1):.0f}" cy="{r.uniform(y0,y1):.0f}" r="{r.uniform(2,rmax):.1f}" fill="{r.choice(cols)}" opacity="{op}"/>' for _ in range(n))
def stripes(c1, c2, w=50):
    return bg(c1) + ''.join(f'<rect x="{x}" y="0" width="{w/2}" height="{H}" fill="{c2}"/>' for x in range(0, W, w))
def balloon(x, y, r, c, string=120):
    return f'<path d="M{x} {y+r*1.2:.0f} q-10 {string/3:.0f} 6 {string/1.6:.0f} t-6 {string/2.5:.0f}" stroke="#555" stroke-width="1.5" fill="none"/><ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*1.2:.0f}" fill="{c}"/><path d="M{x-5} {y+r*1.2+6:.0f} L{x} {y+r*1.2-2:.0f} L{x+5} {y+r*1.2+6:.0f}Z" fill="{c}"/><ellipse cx="{x-r*.35:.0f}" cy="{y-r*.45:.0f}" rx="{r*.16:.0f}" ry="{r*.3:.0f}" fill="#fff" opacity=".5"/>'

PARTY = ['#ff006e', '#ffbe0b', '#3a86ff', '#8338ec', '#06d6a0', '#fb5607']

# ---------- kids birthday themes ----------
def dino():
    b = bg('#b8f2e6') + dots(101, 40, ['#ffffff'], 4, op=.7)
    b += '<path d="M0 520 Q120 490 250 515 T500 505 V700 H0Z" fill="#5fd068"/>'
    b += '<path d="M60 520 q10-60 30 0 M420 515 q12-70 30 0" fill="#2e9e48"/>'
    # body
    b += '<path d="M120 470 Q110 360 210 330 Q260 315 300 300 Q330 230 380 230 Q430 232 432 280 Q434 320 395 330 L360 335 Q360 420 330 470Z" fill="#7b2cbf"/>'
    b += '<path d="M120 470 Q60 470 30 420 Q90 440 130 430Z" fill="#7b2cbf"/>'
    b += ''.join(f'<path d="M{x} {y} l14 -26 l14 26Z" fill="#ffbe0b"/>' for x, y in [(150, 352), (185, 335), (222, 322), (262, 308), (298, 290), (330, 250)])
    b += '<rect x="160" y="455" width="40" height="55" rx="14" fill="#5a189a"/><rect x="280" y="455" width="40" height="55" rx="14" fill="#5a189a"/>'
    b += '<path d="M200 470 Q240 420 300 440 Q290 480 240 480Z" fill="#c77dff"/><circle cx="398" cy="268" r="9" fill="#fff"/><circle cx="401" cy="268" r="5" fill="#222"/><path d="M405 302 Q418 306 428 298" stroke="#222" stroke-width="3" fill="none" stroke-linecap="round"/>'
    b += '<path d="M372 232 L392 160 L412 232Z" fill="#ff006e"/><circle cx="392" cy="160" r="8" fill="#ffbe0b"/>' + dots(102, 8, ['#ffbe0b', '#3a86ff', '#fff'], 4, (370, 175, 412, 228))
    b += balloon(90, 140, 34, '#ff006e', 110) + balloon(150, 110, 30, '#ffbe0b', 120)
    return b, dict(area=[40, 545, 460, 690], col='#14532d', greet='Have a Roar-some Birthday!')

def unicorn():
    b = bg('#ffe5f1') + confetti(111, 80, ['#ff8fab', '#a0c4ff', '#ffd6a5', '#caffbf', '#bdb2ff'])
    for i, c in enumerate(['#ff595e', '#ffca3a', '#8ac926', '#1982c4', '#6a4c93']):
        r = 230 - i * 22; b += f'<path d="M{250-r} 470 A{r} {r} 0 0 1 {250+r} 470" stroke="{c}" stroke-width="22" fill="none" opacity=".85"/>'
    b += '<ellipse cx="250" cy="390" rx="95" ry="88" fill="#fff"/><path d="M232 430 q18 14 36 0" stroke="#3d2c5e" stroke-width="4" fill="none" stroke-linecap="round"/>'
    b += '<path d="M210 370 q18 14 36 0" stroke="#3d2c5e" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M256 370 q18 14 36 0" stroke="#3d2c5e" stroke-width="5" fill="none" stroke-linecap="round"/>'
    b += '<circle cx="195" cy="405" r="13" fill="#ffadc6" opacity=".7"/><circle cx="305" cy="405" r="13" fill="#ffadc6" opacity=".7"/>'
    b += '<path d="M170 330 L160 270 L205 310Z" fill="#fff"/><path d="M330 330 L340 270 L295 310Z" fill="#fff"/>'
    b += '<path d="M235 312 L250 200 L265 312Z" fill="#ffd166"/>' + ''.join(f'<line x1="{241+i*2}" y1="{300-i*24}" x2="{259-i*2}" y2="{290-i*24}" stroke="#f4a261" stroke-width="3"/>' for i in range(4))
    for x, y, c in [(165, 345, '#bdb2ff'), (150, 390, '#a0c4ff'), (165, 435, '#ff8fab'), (335, 345, '#caffbf'), (350, 390, '#ffd6a5')]:
        b += f'<circle cx="{x}" cy="{y}" r="26" fill="{c}"/>'
    b += ''.join(star(x, y, s, '#ffca3a') for x, y, s in [(80, 90, 14), (420, 120, 18), (120, 200, 9), (400, 230, 10)])
    return b, dict(area=[40, 520, 460, 690], col='#6a1b9a', greet='Happy Birthday, Sparkle!')

def rocket():
    b = bg('#0b1d51') + snow(121, 150, '#fff', .9, 2)
    b += '<circle cx="410" cy="110" r="46" fill="#ff9f1c"/><ellipse cx="410" cy="110" rx="80" ry="16" fill="none" stroke="#ffbf69" stroke-width="7" transform="rotate(-20 410 110)"/>'
    b += '<circle cx="80" cy="420" r="30" fill="#2ec4b6"/><circle cx="72" cy="410" r="7" fill="#1a9e92"/><circle cx="92" cy="430" r="5" fill="#1a9e92"/>'
    b += '<g transform="rotate(25 250 300)"><path d="M250 120 Q300 180 300 300 L300 400 L200 400 L200 300 Q200 180 250 120Z" fill="#f1faee"/>'
    b += '<path d="M250 120 Q285 160 294 210 L206 210 Q215 160 250 120Z" fill="#e63946"/><circle cx="250" cy="275" r="30" fill="#457b9d" stroke="#a8dadc" stroke-width="8"/>'
    b += '<path d="M200 330 L150 420 L200 400Z M300 330 L350 420 L300 400Z" fill="#e63946"/><rect x="215" y="400" width="70" height="18" rx="4" fill="#a8dadc"/>'
    b += '<path d="M220 420 Q250 520 280 420Z" fill="#ffbe0b"/><path d="M235 420 Q250 480 265 420Z" fill="#fb5607"/></g>'
    b += ''.join(star(x, y, s, '#ffd60a') for x, y, s in [(60, 80, 10), (150, 40, 7), (300, 60, 8), (460, 300, 9)])
    return b, dict(area=[40, 540, 460, 690], col='#ffd60a', greet='Blast Off, Birthday Star!')

def kitty():
    b = bg('#ffd6a5') + ''.join(heart(x, y, 16, '#ff8fab', .5) for x, y in [(60, 70), (440, 90), (90, 470), (420, 440), (250, 50), (40, 260), (460, 260)])
    b += '<ellipse cx="250" cy="420" rx="120" ry="95" fill="#f4a261"/><path d="M135 230 L160 130 L215 200Z M365 230 L340 130 L285 200Z" fill="#f4a261"/><path d="M152 210 L165 155 L196 196Z M348 210 L335 155 L304 196Z" fill="#ffadc6"/>'
    b += '<ellipse cx="250" cy="275" rx="120" ry="100" fill="#f4a261"/>'
    b += ''.join(f'<path d="M{x} {y} q12 -6 24 0" stroke="#e76f51" stroke-width="6" fill="none" stroke-linecap="round"/>' for x, y in [(238, 195), (238, 210)])
    b += '<ellipse cx="205" cy="270" rx="16" ry="20" fill="#2b2d42"/><ellipse cx="295" cy="270" rx="16" ry="20" fill="#2b2d42"/><circle cx="210" cy="263" r="6" fill="#fff"/><circle cx="300" cy="263" r="6" fill="#fff"/>'
    b += '<path d="M240 300 L260 300 L250 312Z" fill="#ff6b8b"/><path d="M250 312 q-12 16 -26 6 M250 312 q12 16 26 6" stroke="#2b2d42" stroke-width="3" fill="none" stroke-linecap="round"/>'
    b += ''.join(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#2b2d42" stroke-width="2.5" stroke-linecap="round"/>' for x1, y1, x2, y2 in [(185, 305, 120, 295), (185, 315, 122, 322), (315, 305, 380, 295), (315, 315, 378, 322)])
    b += '<path d="M200 170 L220 120 L250 160 L280 120 L300 170Z" fill="#ffbe0b"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="{c}"/>' for x, y, c in [(220, 120, '#ff006e'), (250, 158, '#3a86ff'), (280, 120, '#06d6a0')])
    b += '<rect x="185" y="365" width="130" height="16" rx="8" fill="#ff006e"/><circle cx="250" cy="390" r="12" fill="#ffd60a"/>'
    return b, dict(area=[40, 530, 460, 690], col='#7a2e1f', greet='Have a Purr-fect Birthday!')

def puppy():
    b = bg('#a0e7e5') + ''.join(f'<g transform="translate({x} {y}) scale(.5)" fill="#fff" opacity=".55"><ellipse cx="0" cy="12" rx="16" ry="13"/><circle cx="-16" cy="-8" r="7"/><circle cx="-5" cy="-16" r="7"/><circle cx="7" cy="-16" r="7"/><circle cx="17" cy="-7" r="7"/></g>' for x, y in [(60, 80), (430, 70), (80, 470), (440, 460), (250, 60), (30, 280), (470, 280)])
    b += '<ellipse cx="250" cy="300" rx="115" ry="105" fill="#f6e7cb"/><ellipse cx="140" cy="300" rx="42" ry="85" fill="#9c6644" transform="rotate(18 140 300)"/><ellipse cx="360" cy="300" rx="42" ry="85" fill="#9c6644" transform="rotate(-18 360 300)"/>'
    b += '<ellipse cx="300" cy="260" rx="40" ry="38" fill="#ddb892"/><circle cx="210" cy="275" r="13" fill="#2b2d42"/><circle cx="300" cy="275" r="13" fill="#2b2d42"/><circle cx="214" cy="270" r="4.5" fill="#fff"/><circle cx="304" cy="270" r="4.5" fill="#fff"/>'
    b += '<ellipse cx="255" cy="325" rx="26" ry="19" fill="#2b2d42"/><path d="M255 343 v18 M255 361 q-20 14 -36 0 M255 361 q20 14 36 0" stroke="#2b2d42" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M243 368 q12 30 24 0Z" fill="#ff6b8b"/>'
    b += '<path d="M190 405 Q250 440 310 405 L310 425 Q250 460 190 425Z" fill="#e63946"/><circle cx="250" cy="447" r="14" fill="#ffd60a"/>'
    b += balloon(85, 150, 30, '#ff006e', 100) + balloon(420, 160, 32, '#8338ec', 100) + confetti(131, 40, PARTY, (0, 0, W, 200))
    return b, dict(area=[40, 520, 460, 690], col='#0b4f6c', greet='Happy Birthday, Pup!')

def panda():
    b = bg('#c7f9cc') + ''.join(leaf(x, y, a, 26, c) for x, y, a, c in [(50, 60, 30, '#57cc99'), (90, 40, -20, '#38a3a5'), (450, 80, 150, '#57cc99'), (420, 50, 200, '#38a3a5'), (40, 460, 60, '#57cc99'), (470, 470, 120, '#38a3a5')])
    b += ''.join(f'<rect x="{x}" y="0" width="14" height="{H}" fill="#80ed99" opacity=".5"/><rect x="{x}" y="{y}" width="14" height="4" fill="#38a3a5" opacity=".6"/>' for x, y in [(20, 200), (466, 330)])
    b += '<circle cx="165" cy="200" r="42" fill="#22223b"/><circle cx="335" cy="200" r="42" fill="#22223b"/><ellipse cx="250" cy="300" rx="130" ry="115" fill="#fff"/>'
    b += '<ellipse cx="200" cy="290" rx="32" ry="40" fill="#22223b" transform="rotate(-25 200 290)"/><ellipse cx="300" cy="290" rx="32" ry="40" fill="#22223b" transform="rotate(25 300 290)"/><circle cx="205" cy="285" r="10" fill="#fff"/><circle cx="295" cy="285" r="10" fill="#fff"/>'
    b += '<ellipse cx="250" cy="340" rx="18" ry="12" fill="#22223b"/><path d="M250 352 q-14 16 -28 4 M250 352 q14 16 28 4" stroke="#22223b" stroke-width="4" fill="none" stroke-linecap="round"/><circle cx="165" cy="340" r="15" fill="#ffadc6" opacity=".8"/><circle cx="335" cy="340" r="15" fill="#ffadc6" opacity=".8"/>'
    b += '<path d="M200 190 L250 105 L300 190Z" fill="#ff006e"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="#ffd60a"/>' for x, y in [(235, 160), (262, 135), (270, 175)]) + '<circle cx="250" cy="103" r="12" fill="#ffd60a"/>'
    b += '<path d="M160 470 Q160 410 250 410 Q340 410 340 470Z" fill="#fff"/><ellipse cx="170" cy="455" rx="30" ry="22" fill="#22223b"/><ellipse cx="330" cy="455" rx="30" ry="22" fill="#22223b"/>' + confetti(141, 30, PARTY, (0, 80, W, 230))
    return b, dict(area=[40, 525, 460, 690], col='#22577a', greet='Happy Birthday!')

def donut():
    b = stripes('#ffe066', '#ffd43b', 60)
    b += '<circle cx="250" cy="300" r="150" fill="#e9a35b"/><path d="M110 290 Q120 170 250 155 Q380 160 392 290 Q380 330 350 310 Q330 360 300 330 Q270 370 240 335 Q210 370 185 330 Q150 355 130 320 Q105 320 110 290Z" fill="#ff70a6"/>'
    b += '<circle cx="250" cy="300" r="48" fill="#ffd43b"/><circle cx="250" cy="300" r="48" fill="none" stroke="#e9a35b" stroke-width="12"/>'
    r = random.Random(151)
    for _ in range(46):
        a = r.uniform(0, 2 * math.pi); rr = r.uniform(65, 130); x = 250 + rr * math.cos(a); y = 290 + rr * math.sin(a) * .85
        if y > 320: continue
        b += f'<rect x="{x:.0f}" y="{y:.0f}" width="14" height="5" rx="2.5" fill="{r.choice(["#fff", "#3a86ff", "#06d6a0", "#ffbe0b", "#8338ec"])}" transform="rotate({r.uniform(0,180):.0f} {x:.0f} {y:.0f})"/>'
    b += '<rect x="244" y="100" width="12" height="70" rx="3" fill="#3a86ff"/><path d="M250 66 Q264 88 250 100 Q236 88 250 66Z" fill="#fb5607"/>'
    return b, dict(area=[40, 480, 460, 690], col='#7b2cbf', greet='Hope Your Birthday Is Sweet!')

def icecream():
    b = bg('#ff8fab') + dots(161, 70, ['#ffffff'], 5, op=.45)
    b += '<path d="M180 330 L250 560 L320 330Z" fill="#f4a261"/>' + ''.join(f'<line x1="{180+i*18}" y1="330" x2="{250+i*7-14}" y2="520" stroke="#e76f51" stroke-width="3"/>' for i in range(1, 8))
    b += '<circle cx="250" cy="300" r="70" fill="#fff1e6"/><circle cx="200" cy="230" r="62" fill="#a0c4ff"/><circle cx="300" cy="230" r="62" fill="#caffbf"/><circle cx="250" cy="160" r="62" fill="#ffd6a5"/>'
    b += '<path d="M190 300 Q210 340 230 305 Q250 345 270 305 Q290 340 310 300" stroke="#fff1e6" stroke-width="22" fill="none" stroke-linecap="round"/>'
    b += '<circle cx="250" cy="95" r="20" fill="#e63946"/><path d="M252 76 Q262 50 285 45" stroke="#2d6a4f" stroke-width="4" fill="none"/>'
    b += confetti(162, 60, ['#ff006e', '#3a86ff', '#ffbe0b', '#06d6a0', '#8338ec'], (150, 110, 350, 280))
    return b, dict(area=[40, 570, 460, 690], col='#ffffff', greet='Have a Cool Birthday!')

def sea():
    b = f'<defs><linearGradient id="sg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#48cae4"/><stop offset="1" stop-color="#023e8a"/></linearGradient></defs><rect width="{W}" height="{H}" fill="url(#sg)"/>'
    b += ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#caf0f8" stroke-width="2" opacity=".7"/>' for x, y, r in [(90, 120, 10), (100, 90, 6), (420, 200, 12), (410, 165, 7), (300, 70, 8), (60, 330, 9)])
    b += '<path d="M0 560 Q100 530 200 555 T400 545 T500 550 V700 H0Z" fill="#ffd6a5"/>'
    for x, c in [(60, '#ff006e'), (440, '#06d6a0'), (110, '#8338ec')]:
        b += f'<path d="M{x} 560 q-20 -50 0 -100 q20 -40 0 -80" stroke="{c}" stroke-width="12" fill="none" stroke-linecap="round"/>'
    def fish(x, y, s, c, flip=1):
        return f'<g transform="translate({x} {y}) scale({s*flip} {s})"><ellipse cx="0" cy="0" rx="50" ry="32" fill="{c}"/><path d="M45 0 L80 -28 L80 28Z" fill="{c}"/><circle cx="-25" cy="-8" r="8" fill="#fff"/><circle cx="-27" cy="-8" r="4" fill="#222"/><path d="M-5 -30 q15 -18 30 0" fill="{c}"/><path d="M-10 -25 v50 M10 -28 v56" stroke="#fff" stroke-width="5" opacity=".6"/></g>'
    b += fish(170, 250, 1.6, '#ff9f1c') + fish(350, 380, 1.1, '#ffd60a', -1) + fish(330, 150, .8, '#ff006e', -1)
    b += star(250, 590, 28, '#fb5607') + '<path d="M380 600 q20 -40 50 -10 q-10 -40 30 -30" stroke="#fff" stroke-width="5" fill="none"/>'
    b += balloon(110, 420, 26, '#ffbe0b', 80)
    return b, dict(area=[40, 40, 460, 130], col='#ffffff', greet='Happy Birthday, Little Fish!')

def rainbow():
    b = bg('#fffaf0') + confetti(181, 70, PARTY)
    for i, c in enumerate(['#ff595e', '#ff924c', '#ffca3a', '#8ac926', '#1982c4', '#6a4c93']):
        r = 200 - i * 26; b += f'<path d="M{250-r} 400 A{r} {r} 0 0 1 {250+r} 400" stroke="{c}" stroke-width="26" fill="none"/>'
    for cx in (75, 425):
        b += f'<g fill="#fff" stroke="#e5e5e5" stroke-width="3"><circle cx="{cx-30}" cy="405" r="32"/><circle cx="{cx+30}" cy="405" r="32"/><circle cx="{cx}" cy="385" r="40"/></g><circle cx="{cx-12}" cy="395" r="4" fill="#333"/><circle cx="{cx+12}" cy="395" r="4" fill="#333"/><path d="M{cx-8} 408 q8 7 16 0" stroke="#333" stroke-width="3" fill="none"/>'
    b += ''.join(star(x, y, s, '#ffca3a') for x, y, s in [(250, 120, 20), (110, 150, 12), (390, 150, 12)])
    return b, dict(area=[40, 470, 460, 690], col='#6a4c93', greet='Happy Birthday!')

# ---------- more Christmas ----------
def gingerbread():
    b = bg('#c1121f') + ''.join(flake(x, y, s, '#fff', .22) for x, y, s in [(60, 80, 26), (440, 90, 22), (70, 560, 22), (430, 600, 28), (250, 40, 14)])
    b += '<g fill="#c68b59"><circle cx="250" cy="170" r="62"/><rect x="190" y="215" width="120" height="170" rx="40"/><rect x="110" y="235" width="110" height="46" rx="23" transform="rotate(-20 165 258)"/><rect x="280" y="235" width="110" height="46" rx="23" transform="rotate(20 335 258)"/><rect x="180" y="340" width="56" height="140" rx="28" transform="rotate(12 208 410)"/><rect x="264" y="340" width="56" height="140" rx="28" transform="rotate(-12 292 410)"/></g>'
    b += '<g fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"><path d="M200 140 q-10 -30 20 -50"/><path d="M128 238 q-6 12 0 26 M372 238 q6 12 0 26 M190 455 q12 10 28 6 M282 461 q16 4 28 -6"/><path d="M228 192 q22 18 44 0"/></g>'
    b += '<circle cx="228" cy="160" r="8" fill="#2b2d42"/><circle cx="272" cy="160" r="8" fill="#2b2d42"/><circle cx="215" cy="185" r="8" fill="#ff8fab"/><circle cx="285" cy="185" r="8" fill="#ff8fab"/>'
    b += ''.join(f'<circle cx="250" cy="{y}" r="10" fill="{c}"/>' for y, c in [(260, '#06d6a0'), (295, '#ffd60a'), (330, '#ff006e')])
    b += '<path d="M222 222 L250 236 L278 222 L278 250 L250 236 L222 250Z" fill="#06d6a0"/>' + holly(60, 640, 22, 10) + holly(440, 60, 22, 190)
    return b, dict(area=[40, 505, 460, 690], col='#ffffff', greet='Merry Christmas')

def reindeer():
    b = bg('#0f3d3e') + snow(191, 120, op=.8)
    b += '<path d="M0 480 Q130 450 250 475 T500 465 V700 H0Z" fill="#f1faee"/>'
    b += '<g stroke="#7f5539" stroke-width="12" stroke-linecap="round" fill="none"><path d="M195 190 Q170 120 120 100 M165 140 Q130 140 110 160 M180 150 Q190 110 175 80"/><path d="M305 190 Q330 120 380 100 M335 140 Q370 140 390 160 M320 150 Q310 110 325 80"/></g>'
    b += '<ellipse cx="170" cy="215" rx="30" ry="16" fill="#b08968" transform="rotate(-30 170 215)"/><ellipse cx="330" cy="215" rx="30" ry="16" fill="#b08968" transform="rotate(30 330 215)"/>'
    b += '<path d="M190 200 Q250 170 310 200 Q330 300 290 380 Q250 410 210 380 Q170 300 190 200Z" fill="#b08968"/><ellipse cx="250" cy="350" rx="52" ry="45" fill="#ddb892"/>'
    b += '<circle cx="222" cy="260" r="11" fill="#2b2d42"/><circle cx="278" cy="260" r="11" fill="#2b2d42"/><circle cx="226" cy="256" r="4" fill="#fff"/><circle cx="282" cy="256" r="4" fill="#fff"/>'
    b += '<circle cx="250" cy="330" r="30" fill="#e63946"/><circle cx="240" cy="320" r="9" fill="#fff" opacity=".6"/><circle cx="250" cy="330" r="48" fill="#e63946" opacity=".15"/>'
    b += '<path d="M228 372 q22 18 44 0" stroke="#2b2d42" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M190 410 Q250 440 310 410 L310 432 Q250 462 190 432Z" fill="#2a9d8f"/>' + ''.join(f'<circle cx="{x}" cy="438" r="7" fill="#ffd60a"/>' for x in (215, 250, 285))
    return b, dict(area=[40, 490, 460, 690], col='#0f3d3e', greet='Season\'s Greetings')

def santahat():
    b = stripes('#2a9d8f', '#27917f', 44)
    b += '<path d="M120 420 Q140 220 300 160 Q380 150 400 240 Q410 290 380 300 Q360 230 320 240 Q300 340 380 420Z" fill="#e63946"/><path d="M300 160 Q340 170 345 215" stroke="#c1121f" stroke-width="10" fill="none"/>'
    b += '<rect x="90" y="400" width="320" height="70" rx="35" fill="#fff"/><circle cx="385" cy="310" r="38" fill="#fff"/>'
    b += ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#edf2f4"/>' for x, y, r in [(130, 435, 14), (190, 445, 12), (260, 430, 15), (330, 445, 12), (370, 300, 10)])
    b += snow(201, 80, op=.9) + holly(140, 395, 24, -10)
    return b, dict(area=[40, 500, 460, 690], col='#ffffff', greet='Ho Ho Ho!')

# ---------- festivals and occasions ----------
def thanksgiving():
    b = bg('#fff1d6')
    r = random.Random(211)
    for _ in range(34):
        x, y = r.uniform(0, W), r.uniform(0, H); c = r.choice(['#e76f51', '#f4a261', '#e9c46a', '#bc4749', '#d4a373'])
        b += leaf(round(x), round(y), r.uniform(0, 180), r.uniform(14, 26), c)
    b += '<ellipse cx="250" cy="340" rx="150" ry="125" fill="#e76f51"/>' + ''.join(f'<ellipse cx="{250+o}" cy="340" rx="38" ry="125" fill="{c}" opacity=".9"/>' for o, c in [(-95, '#f4a261'), (-45, '#e76f51'), (0, '#f4a261'), (45, '#e76f51'), (95, '#f4a261')])
    b += '<path d="M245 215 q-10 -40 25 -55" stroke="#6a994e" stroke-width="12" fill="none" stroke-linecap="round"/>' + leaf(285, 180, -30, 30, '#6a994e')
    b += '<path d="M60 470 Q250 520 440 470" stroke="#bc4749" stroke-width="6" fill="none" stroke-dasharray="1 14" stroke-linecap="round"/>'
    return b, dict(area=[40, 500, 460, 690], col='#9c2c13', greet='Happy Thanksgiving')

def hanukkah():
    b = bg('#1d3557') + snow(221, 80, '#a8dadc', .7, 2)
    b += '<rect x="100" y="430" width="300" height="20" rx="8" fill="#e9c46a"/><rect x="235" y="450" width="30" height="60" fill="#e9c46a"/><rect x="180" y="505" width="140" height="18" rx="8" fill="#e9c46a"/>'
    xs = [110, 145, 180, 215, 285, 320, 355, 390]
    b += '<path d="M' + ' '.join(f'{x} 430 Q{x} 360 250 340' for x in []) + '"/>'
    for x in xs:
        b += f'<path d="M{x} 430 Q{x} 340 250 330" stroke="#e9c46a" stroke-width="6" fill="none"/>'
    for x in xs + [250]:
        top = 230 if x == 250 else 260
        b += f'<rect x="{x-8}" y="{top}" width="16" height="70" rx="3" fill="#a8dadc"/><path d="M{x} {top-36} Q{x+12} {top-16} {x} {top-4} Q{x-12} {top-16} {x} {top-36}Z" fill="#ffbe0b"/><circle cx="{x}" cy="{top-18}" r="20" fill="#ffd60a" opacity=".18"/>'
    b += '<rect x="242" y="300" width="16" height="130" fill="#e9c46a"/>'
    b += '<g transform="translate(250 110)"><polygon points="0,-40 35,20 -35,20" fill="none" stroke="#a8dadc" stroke-width="6"/><polygon points="0,40 35,-20 -35,-20" fill="none" stroke="#a8dadc" stroke-width="6"/></g>'
    return b, dict(area=[40, 545, 460, 690], col='#ffd60a', greet='Happy Hanukkah')

def lunarnewyear():
    b = bg('#c1121f') + ''.join(f'<circle cx="{x}" cy="{y}" r="60" fill="none" stroke="#e5383b" stroke-width="6"/>' for x in range(0, W + 60, 120) for y in range(40, H, 160))
    for x, top, s in [(120, 0, 1), (380, 0, .85), (250, 0, 1.15)]:
        L = 130 if x != 250 else 70
        b += f'<line x1="{x}" y1="{top}" x2="{x}" y2="{L}" stroke="#ffd60a" stroke-width="3"/><g transform="translate({x} {L+60*s}) scale({s})"><rect x="-30" y="-68" width="60" height="14" rx="4" fill="#ffd60a"/><ellipse cx="0" cy="0" rx="62" ry="56" fill="#ff4d4d"/><ellipse cx="0" cy="0" rx="30" ry="56" fill="none" stroke="#ffd60a" stroke-width="4"/><line x1="-62" y1="0" x2="62" y2="0" stroke="#ffd60a" stroke-width="3"/><rect x="-30" y="54" width="60" height="14" rx="4" fill="#ffd60a"/><path d="M-8 68 v40 M0 68 v48 M8 68 v40" stroke="#ffd60a" stroke-width="3"/></g>'
    b += ''.join(f'<path d="M{x} {y} q12 -16 24 0 q12 -16 24 0" stroke="#ffd60a" stroke-width="4" fill="none"/>' for x, y in [(50, 420), (380, 450), (200, 470)])
    return b, dict(area=[40, 500, 460, 690], col='#ffd60a', greet='Happy Lunar New Year')

def stpatricks():
    b = bg('#2d6a4f')
    def clover(x, y, s, c, op=1, rot=0):
        stem = f'<path d="M{x} {y} q{s*.15:.0f} {s*.5:.0f} {s*.45:.0f} {s*.85:.0f}" stroke="{c}" stroke-width="{max(3,s/7):.0f}" fill="none" stroke-linecap="round"/>'
        lobes = ''.join(f'<g transform="rotate({a} {x} {y})">{heart(x, round(y-s*.24,1), s*.66, c)}</g>' for a in (0, 120, 240))
        return f'<g transform="rotate({rot} {x} {y})" opacity="{op}">{stem}{lobes}</g>'
    r = random.Random(231)
    b += ''.join(clover(round(r.uniform(0, W)), round(r.uniform(0, H)), r.uniform(20, 40), '#40916c', .7, r.uniform(0, 360)) for _ in range(22))
    b += clover(250, 280, 150, '#95d5b2')
    b += ''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="#ffd60a" stroke="#e9a100" stroke-width="2"/>' for x, y in [(90, 120), (410, 140), (80, 480), (420, 470), (140, 60)])
    return b, dict(area=[40, 500, 460, 690], col='#ffffff', greet='Happy St. Patrick\'s Day')

def marigold(x, y, s, c='#ff9f1c', c2='#ffbf00'):
    o = ''.join(f'<circle cx="{x+s*.55*math.cos(math.radians(a)):.1f}" cy="{y+s*.55*math.sin(math.radians(a)):.1f}" r="{s*.42:.1f}" fill="{c}"/>' for a in range(0, 360, 40))
    return o + f'<circle cx="{x}" cy="{y}" r="{s*.6:.1f}" fill="{c2}"/><circle cx="{x}" cy="{y}" r="{s*.25:.1f}" fill="{c}"/>'

def ganesh():
    b = bg('#ffe8cc')
    # toran of marigolds and mango leaves
    b += ''.join(marigold(x, 24 + 10 * math.sin(x / 40), 16, '#ff7b00' if i % 2 else '#ffb703') for i, x in enumerate(range(15, W, 36)))
    b += ''.join(leaf(x, 66, 90, 22, '#2d6a4f') for x in range(33, W, 72))
    for i, x in enumerate(range(70, 460, 60)):
        L = 60 + (i % 2) * 40
        b += f'<line x1="{x}" y1="30" x2="{x}" y2="{30+L}" stroke="#ff7b00" stroke-width="2"/>' + marigold(x, 30 + L, 11, '#ff7b00', '#ffd166')
    # plate of modaks
    b += '<ellipse cx="250" cy="420" rx="170" ry="42" fill="#d4a017"/><ellipse cx="250" cy="410" rx="160" ry="36" fill="#f6c453"/>'
    for x, y in [(180, 360), (250, 345), (320, 360), (215, 320), (285, 320), (250, 285)]:
        b += f'<path d="M{x} {y-56} Q{x+10} {y-30} {x+40} {y} Q{x} {y+16} {x-40} {y} Q{x-10} {y-30} {x} {y-56}Z" fill="#fff8e7" stroke="#f3d9a4" stroke-width="2"/>' + ''.join(f'<path d="M{x} {y-50} Q{x+o*.4} {y-20} {x+o} {y+4}" stroke="#f0d5a0" stroke-width="2" fill="none"/>' for o in (-24, 0, 24))
    b += '<path d="M248 220 l2 -14 l2 14Z" fill="#ff7b00"/>'
    return b, dict(area=[40, 480, 460, 690], col='#9d0208', greet='Happy Ganesh Chaturthi')

def navratri():
    b = bg('#7b2cbf')
    r = random.Random(241)
    cx, cy = 250, 260
    for rr, n, c in [(170, 32, '#ff006e'), (140, 24, '#ffbe0b'), (110, 18, '#06d6a0'), (80, 12, '#ff9e00')]:
        b += ''.join(f'<path d="M{cx} {cy-rr} q12 22 0 40 q-12 -18 0 -40Z" fill="{c}" transform="rotate({k*360/n:.1f} {cx} {cy})"/>' for k in range(n))
    b += f'<circle cx="{cx}" cy="{cy}" r="56" fill="#ffd60a"/><circle cx="{cx}" cy="{cy}" r="36" fill="#ff006e"/>'
    for ang, col in [(-30, '#ffbe0b'), (30, '#06d6a0')]:
        b += f'<g transform="rotate({ang} 250 470)"><rect x="243" y="390" width="14" height="170" rx="7" fill="{col}"/>' + ''.join(f'<rect x="241" y="{y}" width="18" height="8" rx="3" fill="#ff006e"/>' for y in (410, 440, 470, 500, 530)) + '</g>'
    b += dots(242, 60, ['#ffd60a', '#ffffff', '#ff8fab'], 3.5)
    return b, dict(area=[40, 570, 460, 690], col='#ffd60a', greet='Happy Navratri')

def sankranti():
    b = f'<defs><linearGradient id="kg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4cc9f0"/><stop offset="1" stop-color="#bde0fe"/></linearGradient></defs><rect width="{W}" height="{H}" fill="url(#kg)"/>'
    b += '<circle cx="410" cy="90" r="48" fill="#ffd60a"/><circle cx="410" cy="90" r="70" fill="#ffd60a" opacity=".2"/>'
    b += ''.join(f'<g fill="#fff" opacity=".9"><ellipse cx="{x}" cy="{y}" rx="50" ry="18"/><ellipse cx="{x+25}" cy="{y-12}" rx="30" ry="18"/></g>' for x, y in [(90, 120), (300, 200), (120, 420)])
    def kite(x, y, s, c1, c2, rot):
        return f'<g transform="rotate({rot} {x} {y})"><path d="M{x} {y-s} L{x+s*.8:.0f} {y} L{x} {y+s} L{x-s*.8:.0f} {y}Z" fill="{c1}"/><path d="M{x} {y-s} L{x+s*.8:.0f} {y} L{x} {y}Z" fill="{c2}"/><path d="M{x} {y+s} L{x-s*.8:.0f} {y} L{x} {y}Z" fill="{c2}"/><path d="M{x} {y+s} l-10 18 h20Z" fill="{c2}"/><path d="M{x} {y+s+18} q30 60 -10 120 q-30 50 10 100" stroke="#555" stroke-width="1.5" fill="none"/></g>'
    b += kite(170, 180, 70, '#ff006e', '#ffbe0b', -12) + kite(340, 300, 55, '#8338ec', '#06d6a0', 15) + kite(120, 330, 40, '#fb5607', '#3a86ff', 8) + kite(400, 190, 32, '#ffbe0b', '#e63946', -20)
    return b, dict(area=[40, 520, 460, 690], col='#03045e', greet='Happy Makar Sankranti')

def ramadan():
    b = bg('#240046') + snow(251, 120, '#fff', .8, 1.8)
    b += '<circle cx="250" cy="220" r="120" fill="#ffd166"/><circle cx="300" cy="190" r="110" fill="#240046"/>' + star(330, 250, 22, '#ffd166')
    b += '<path d="M0 520 L60 520 L60 470 Q90 430 120 470 L120 520 L170 520 L170 440 Q250 340 330 440 L330 520 L380 520 L380 470 Q410 430 440 470 L440 520 L500 520 V700 H0Z" fill="#3c096c"/>'
    b += '<rect x="245" y="320" width="10" height="40" fill="#3c096c"/><circle cx="250" cy="316" r="8" fill="#ffd166"/>'
    for x, L in [(70, 90), (430, 120)]:
        b += f'<line x1="{x}" y1="0" x2="{x}" y2="{L}" stroke="#ffd166" stroke-width="2"/><path d="M{x-14} {L} h28 l10 20 v50 l-10 20 h-28 l-10 -20 v-50Z" fill="#7b2cbf" stroke="#ffd166" stroke-width="3"/><ellipse cx="{x}" cy="{L+45}" rx="10" ry="18" fill="#ffd166"/><circle cx="{x}" cy="{L+45}" r="34" fill="#ffd166" opacity=".15"/>'
    return b, dict(area=[40, 545, 460, 690], col='#ffd166', greet='Ramadan Kareem')

def wedding():
    b = bg('#fdf0f4') + ''.join(heart(x, y, s, '#f4acb7', .5) for x, y, s in [(70, 90, 20), (430, 80, 26), (60, 400, 16), (440, 380, 18), (250, 50, 14)])
    b += '<rect x="170" y="330" width="160" height="110" rx="10" fill="#fff" stroke="#f4acb7" stroke-width="4"/><rect x="195" y="250" width="110" height="85" rx="10" fill="#fff" stroke="#f4acb7" stroke-width="4"/><rect x="220" y="190" width="60" height="62" rx="10" fill="#fff" stroke="#f4acb7" stroke-width="4"/>'
    b += ''.join(f'<path d="M{x0} {y} ' + ' '.join(f'q{w/8:.1f} 12 {w/4:.1f} 0' for _ in range(4)) + f'" stroke="#e5989b" stroke-width="4" fill="none"/>' for x0, y, w in [(170, 345, 160), (195, 265, 110), (220, 205, 60)])
    b += ''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="#ffb4a2"/>' for x, y in [(185, 400), (230, 410), (270, 410), (315, 400), (215, 310), (285, 310)])
    b += heart(250, 160, 30, '#e5989b') + leaf(140, 440, -30, 26, '#84a98c') + leaf(360, 440, 30, 26, '#84a98c') + leaf(120, 420, -60, 20, '#52796f') + leaf(380, 420, 60, 20, '#52796f')
    b += '<rect x="140" y="440" width="220" height="12" rx="6" fill="#e5989b"/>'
    return b, dict(area=[40, 480, 460, 690], col='#9d4b5f', greet='Happily Ever After')

def friendship():
    b = bg('#ffbe0b') + confetti(261, 60, ['#ff006e', '#3a86ff', '#ffffff', '#8338ec'])
    for x, c, d in [(175, '#ff006e', 1), (325, '#3a86ff', -1)]:
        b += f'<circle cx="{x}" cy="300" r="95" fill="{c}"/><circle cx="{x-30}" cy="285" r="11" fill="#fff"/><circle cx="{x+30}" cy="285" r="11" fill="#fff"/><circle cx="{x-30}" cy="287" r="5" fill="#222"/><circle cx="{x+30}" cy="287" r="5" fill="#222"/><path d="M{x-32} 320 q32 30 64 0" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/><circle cx="{x-55}" cy="315" r="10" fill="#fff" opacity=".35"/><circle cx="{x+55}" cy="315" r="10" fill="#fff" opacity=".35"/>'
    b += '<path d="M245 340 Q250 300 255 340" stroke="#fff" stroke-width="16" fill="none" stroke-linecap="round"/>' + heart(250, 165, 40, '#fff')
    return b, dict(area=[40, 440, 460, 690], col='#3d1a78', greet='Best Friends Forever')

def goodluck():
    b = bg('#3a0ca3') + snow(271, 140, '#fff', .9, 1.8)
    b += '<path d="M60 520 Q200 300 400 140" stroke="#ffd60a" stroke-width="10" fill="none" stroke-linecap="round" opacity=".3"/><path d="M120 470 Q230 300 400 140" stroke="#ff8fab" stroke-width="6" fill="none" stroke-linecap="round" opacity=".5"/>'
    b += star(400, 140, 60, '#ffd60a') + '<circle cx="400" cy="140" r="90" fill="#ffd60a" opacity=".15"/>'
    b += ''.join(star(x, y, s, '#ffffff', r) for x, y, s, r in [(80, 90, 12, 10), (180, 160, 8, 0), (300, 330, 10, 20), (440, 330, 9, 0), (120, 300, 7, 0)])
    return b, dict(area=[40, 480, 460, 690], col='#ffd60a', greet='Good Luck!')

NEW = [('dino', 'Dinosaur Birthday', 'birthday', dino), ('unicorn', 'Unicorn Birthday', 'birthday', unicorn), ('rocket', 'Space Rocket Birthday', 'birthday', rocket), ('kitty', 'Kitty Birthday', 'birthday', kitty), ('puppy', 'Puppy Birthday', 'birthday', puppy), ('panda', 'Panda Party Birthday', 'birthday', panda), ('donut', 'Sprinkle Donut Birthday', 'birthday', donut), ('icecream', 'Ice Cream Birthday', 'birthday', icecream), ('sea', 'Under the Sea Birthday', 'birthday', sea), ('rainbow', 'Rainbow Birthday', 'birthday', rainbow),
       ('gingerbread', 'Gingerbread Christmas', 'christmas', gingerbread), ('reindeer', 'Red-Nosed Reindeer', 'christmas', reindeer), ('santahat', 'Santa Hat', 'christmas', santahat),
       ('thanksgiving', 'Thanksgiving Pumpkin', 'thanksgiving', thanksgiving), ('hanukkah', 'Hanukkah Menorah', 'hanukkah', hanukkah), ('lunarnewyear', 'Lunar New Year Lanterns', 'lunar-new-year', lunarnewyear), ('stpatricks', 'St. Patrick\'s Shamrock', 'st-patricks', stpatricks),
       ('ganesh', 'Ganesh Chaturthi Modak', 'ganesh-chaturthi', ganesh), ('navratri', 'Navratri Dandiya', 'navratri', navratri), ('sankranti', 'Makar Sankranti Kites', 'sankranti', sankranti), ('ramadan', 'Ramadan Kareem', 'ramadan', ramadan),
       ('wedding', 'Wedding Cake', 'wedding', wedding), ('friendship', 'Best Friends', 'friendship', friendship), ('goodluck', 'Good Luck Shooting Star', 'good-luck', goodluck)]
DESIGNS = BASE + NEW

if __name__ == '__main__':
    import os
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); meta = {}
    for k, n, occ, fn in DESIGNS:
        body, m = fn()
        open(f'{out}/{k}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{body}</svg>')
        meta[k] = dict(name=n, occ=occ, **m)
    json.dump(meta, open(f'{out}/designs.json', 'w'))
    print(len(meta))
