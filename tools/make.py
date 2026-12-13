import sys, random
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, black
W,H=letter; OUT=sys.argv[1]; M=50
GRAY=HexColor('#9aa0a6'); BLUE=HexColor('#4a7bd0'); RED=HexColor('#e06666')

def header(c,title,sub):
    c.setFont('Helvetica',11); c.setFillColor(black); c.setStrokeColor(black)
    c.drawString(M,H-40,'Name: ______________________'); c.drawRightString(W-M,H-40,'Date: ____________')
    c.setFillColor(black); c.setFont('Helvetica-Bold',26); c.drawCentredString(W/2,H-85,title)
    c.setFont('Helvetica',13); c.setFillColor(HexColor('#555')); c.drawCentredString(W/2,H-106,sub)
def footer(c):
    c.setFont('Helvetica',8); c.setFillColor(GRAY); c.drawCentredString(W/2,25,'Free printable for home and classroom use')
def guide(c,y,h):  # handwriting guide lines: top, dashed mid, base
    c.setStrokeColor(BLUE); c.setLineWidth(1); c.setDash()
    c.line(M,y+h,W-M,y+h); c.setStrokeColor(RED); c.line(M,y,W-M,y)
    c.setStrokeColor(BLUE); c.setDash(4,4); c.line(M,y+h/2,W-M,y+h/2); c.setDash()
def trace(c,x,y,txt,size,solid=False):
    t=c.beginText(x,y); t.setFont('Helvetica',size)
    if solid: c.setFillColor(black); t.setTextRenderMode(0)
    else: c.setStrokeColor(GRAY); c.setLineWidth(1.6); c.setDash(3,3); t.setTextRenderMode(1)
    t.textOut(txt); t.setTextRenderMode(0); c.drawText(t); c.setDash()

def letter_page(c,L):
    header(c,f'Trace the Letter {L}{L.lower()}','Trace the dotted letters, then write your own.')
    c.setFont('Helvetica-Bold',120); c.setFillColor(BLUE); c.drawString(M+10,H-250,L+L.lower())
    h=56; y=H-330
    rows=[L]*6, [L.lower()]*6, [L]*3+[L.lower()]*3, None, None
    for r in rows:
        guide(c,y,h)
        if r:
            cap=h/0.718
            for i,ch in enumerate(r):
                trace(c,M+10+i*84,y+1,ch,cap if ch.isupper() else (h/2)/0.523)
        y-=h+34
    footer(c); c.showPage()

def number_page(c):
    header(c,'Number Tracing 1 to 10','Trace each number, then count and color the dots.')
    y=H-175
    for n in range(1,11):
        c.setFont('Helvetica-Bold',30); c.setFillColor(BLUE); c.drawString(M,y,str(n))
        for i in range(3): trace(c,M+55+i*70,y-4,str(n),46)
        for d in range(n):
            c.setStrokeColor(black); c.setLineWidth(1); c.circle(M+275+(d%10)*25,y+12,10)
        y-=57
    footer(c); c.showPage()

def lines_page(c):
    header(c,'Pre-Writing Practice','Trace each line from the star to the circle.')
    y=H-170
    import math
    pats=['straight','zigzag','wave','loops','bumps','steps']
    for p in pats:
        x0,x1=M+30,W-M-30
        c.setFillColor(HexColor('#f4b400')); c.circle(x0-15,y,7,fill=1,stroke=0)
        c.setStrokeColor(GRAY); c.setLineWidth(3); c.setDash(6,5)
        path=c.beginPath(); path.moveTo(x0,y); N=200
        for i in range(1,N+1):
            x=x0+(x1-x0)*i/N; t=i/N*8
            yy={'straight':0,'zigzag':(abs((t%2)-1)-0.5)*50,'wave':math.sin(t*math.pi)*25,
                'bumps':abs(math.sin(t*math.pi/1))*35,'steps':(int(t)%2)*35,'loops':math.sin(t*math.pi)*25}[p]
            if p=='loops': x-=math.sin(t*math.pi*2)*30; yy=-math.cos(t*math.pi*2)*22+22
            path.lineTo(x,y+yy)
        c.drawPath(path); c.setDash()
        c.setStrokeColor(black); c.setLineWidth(1.5); c.circle(x1+15,y,7)
        y-=100
    footer(c); c.showPage()

def counting_page(c):
    header(c,'Count and Circle','Count the shapes in each box and circle the right number.')
    random.seed(4); bw=(W-2*M-20)/2; bh=140; y=H-140
    for row in range(4):
        for col in range(2):
            x=M+col*(bw+20); c.setStrokeColor(black); c.setLineWidth(1.2); c.roundRect(x,y-bh,bw,bh,10)
            n=random.randint(2,9); shape=random.choice(['circle','square','star'])
            for i in range(n):
                cx=x+25+(i%5)*44; cy=y-35-(i//5)*40
                c.setFillColor(random.choice([BLUE,RED,HexColor('#f4b400'),HexColor('#34a853')]))
                if shape=='circle': c.circle(cx,cy,14,fill=1,stroke=0)
                elif shape=='square': c.rect(cx-13,cy-13,26,26,fill=1,stroke=0)
                else:
                    import math; p=c.beginPath()
                    for k in range(10):
                        r=15 if k%2==0 else 6; a=math.pi/2+k*math.pi/5
                        (p.moveTo if k==0 else p.lineTo)(cx+r*math.cos(a),cy+r*math.sin(a))
                    p.close(); c.drawPath(p,fill=1,stroke=0)
            k=random.randint(0,2); opts=[n-k+j for j in range(3)] if n-k>=1 else [1,2,3]
            c.setFillColor(black); c.setFont('Helvetica-Bold',20)
            for j,o in enumerate(opts): c.drawCentredString(x+bw/2-50+j*50,y-bh+18,str(o))
        y-=bh+15
    footer(c); c.showPage()

for name,fn in [('alphabet-tracing-letter-a',lambda c:letter_page(c,'A')),
                ('alphabet-tracing-a-to-z',lambda c:[letter_page(c,chr(65+i)) for i in range(26)]),
                ('number-tracing-1-to-10',number_page),('pre-writing-lines',lines_page),('count-and-circle',counting_page)]:
    c=canvas.Canvas(f'{OUT}/{name}.pdf',pagesize=letter); c.setTitle(name.replace('-',' ').title()); fn(c); c.save()
