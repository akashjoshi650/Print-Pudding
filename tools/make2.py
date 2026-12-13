import sys, random, math, calendar
from reportlab.lib.pagesizes import letter, landscape
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, black, white
OUT=sys.argv[1]; M=45
GRAY=HexColor('#9aa0a6'); BLUE=HexColor('#4a7bd0'); RED=HexColor('#e06666'); YEL=HexColor('#f4b400'); GRN=HexColor('#34a853'); PUR=HexColor('#8e63ce'); LIGHT=HexColor('#eef3fb')
COLS=[BLUE,RED,YEL,GRN,PUR]; CNAMES=['blue','red','yellow','green','purple']

def header(c,W,H,title,sub,name=True):
    c.setFillColor(black); c.setStrokeColor(black)
    if name:
        c.setFont('Helvetica',11); c.drawString(M,H-38,'Name: ______________________'); c.drawRightString(W-M,H-38,'Date: ____________')
    c.setFont('Helvetica-Bold',26); c.drawCentredString(W/2,H-80,title)
    c.setFont('Helvetica',13); c.setFillColor(HexColor('#444')); c.drawCentredString(W/2,H-100,sub)
def footer(c,W):
    c.setFont('Helvetica',8); c.setFillColor(GRAY); c.drawCentredString(W/2,22,'Free printable for home and classroom use')
def star(c,cx,cy,r,col):
    c.setFillColor(col); p=c.beginPath()
    for k in range(10):
        rr=r if k%2==0 else r*0.42; a=math.pi/2+k*math.pi/5
        (p.moveTo if k==0 else p.lineTo)(cx+rr*math.cos(a),cy+rr*math.sin(a))
    p.close(); c.drawPath(p,fill=1,stroke=0)
def shape(c,kind,cx,cy,r,col):
    c.setFillColor(col)
    if kind=='circle': c.circle(cx,cy,r,fill=1,stroke=0)
    elif kind=='square': c.rect(cx-r*.85,cy-r*.85,r*1.7,r*1.7,fill=1,stroke=0)
    elif kind=='star': star(c,cx,cy,r*1.1,col)
    elif kind=='triangle':
        p=c.beginPath(); p.moveTo(cx,cy+r); p.lineTo(cx-r,cy-r*.8); p.lineTo(cx+r,cy-r*.8); p.close(); c.drawPath(p,fill=1,stroke=0)
    elif kind=='heart':
        c.circle(cx-r*.45,cy+r*.2,r*.5,fill=1,stroke=0); c.circle(cx+r*.45,cy+r*.2,r*.5,fill=1,stroke=0)
        p=c.beginPath(); p.moveTo(cx-r*.93,cy+r*.05); p.lineTo(cx+r*.93,cy+r*.05); p.lineTo(cx,cy-r*.95); p.close(); c.drawPath(p,fill=1,stroke=0)
    elif kind=='diamond':
        p=c.beginPath(); p.moveTo(cx,cy+r); p.lineTo(cx+r*.75,cy); p.lineTo(cx,cy-r); p.lineTo(cx-r*.75,cy); p.close(); c.drawPath(p,fill=1,stroke=0)
SHAPES=['circle','square','star','triangle','heart','diamond']
def newpdf(name,land=False):
    ps=landscape(letter) if land else letter
    c=canvas.Canvas(f'{OUT}/{name}.pdf',pagesize=ps); c.setTitle(name.replace('-',' ').title()); return c,ps[0],ps[1]

# 1-2 routine charts
def routine(name,title,tasks):
    c,W,H=newpdf(name,True); header(c,W,H,title,'Check off each step every day. You did it!',name=False)
    days=['Mon','Tue','Wed','Thu','Fri','Sat','Sun']; x0=M; tw=250; cw=(W-2*M-tw)/7; top=H-125; rh=(top-50)/(len(tasks)+1)
    c.setFillColor(BLUE); c.roundRect(x0,top-rh,W-2*M,rh,6,fill=1,stroke=0)
    c.setFillColor(white); c.setFont('Helvetica-Bold',15); c.drawString(x0+12,top-rh/2-5,'My steps')
    for i,d in enumerate(days): c.drawCentredString(x0+tw+cw*i+cw/2,top-rh/2-5,d)
    for r,t in enumerate(tasks):
        y=top-rh*(r+2)
        if r%2==0: c.setFillColor(LIGHT); c.rect(x0,y,W-2*M,rh,fill=1,stroke=0)
        c.setFillColor(COLS[r%5]); c.circle(x0+20,y+rh/2,9,fill=1,stroke=0)
        c.setFillColor(white); c.setFont('Helvetica-Bold',10); c.drawCentredString(x0+20,y+rh/2-3.5,str(r+1))
        c.setFillColor(black); c.setFont('Helvetica',15); c.drawString(x0+38,y+rh/2-5,t)
        c.setStrokeColor(GRAY); c.setLineWidth(1.3)
        for i in range(7): c.roundRect(x0+tw+cw*i+cw/2-11,y+rh/2-11,22,22,4)
    footer(c,W); c.save()
routine('morning-routine-chart','My Morning Routine',['Wake up and make my bed','Use the toilet and wash hands','Brush my teeth','Get dressed','Eat breakfast','Brush my hair','Pack my school bag','Shoes on, ready to go!'])
routine('bedtime-routine-chart','My Bedtime Routine',['Tidy up my toys','Take a bath','Put on pajamas','Brush my teeth','Use the toilet','Read a story','Hugs and goodnight','Lights out, sleep tight!'])
routine('chore-chart-for-kids','My Chore Chart',['Feed the pet','Put clothes in the laundry','Set the table','Clear my plate','Water the plants','Tidy my room','Help put groceries away','Match the socks'])

# calendars
def calendar_pdf(name,year,kids):
    c,W,H=newpdf(name,True); calendar.setfirstweekday(6)
    for m in range(1,13):
        col=COLS[(m-1)%5]
        c.setFillColor(col); c.rect(0,H-80,W,80,fill=1,stroke=0)
        c.setFillColor(white); c.setFont('Helvetica-Bold',34); c.drawString(M,H-55,calendar.month_name[m]); c.drawRightString(W-M,H-55,str(year))
        days=['Sun','Mon','Tue','Wed','Thu','Fri','Sat']; cw=(W-2*M)/7; weeks=calendar.monthcalendar(year,m)
        top=H-100; c.setFont('Helvetica-Bold',13); c.setFillColor(black)
        for i,d in enumerate(days): c.drawCentredString(M+cw*i+cw/2,top-14,d)
        gh=top-24-(110 if kids else 40); rh=gh/len(weeks); c.setStrokeColor(GRAY); c.setLineWidth(1)
        for w,wk in enumerate(weeks):
            for i,d in enumerate(wk):
                x=M+cw*i; y=top-24-rh*(w+1); c.rect(x,y,cw,rh)
                if d: c.setFillColor(black); c.setFont('Helvetica-Bold' if kids else 'Helvetica',16 if kids else 12); c.drawString(x+6,y+rh-18,str(d))
        if kids:
            y=top-24-gh-25; c.setFont('Helvetica-Bold',13); c.setFillColor(black)
            c.drawString(M,y,'This month I want to learn:'); c.drawString(W/2+10,y,'Special days:')
            c.setStrokeColor(GRAY)
            for k in range(2): c.line(M,y-25-k*25,W/2-20,y-25-k*25); c.line(W/2+10,y-25-k*25,W-M,y-25-k*25)
        footer(c,W); c.showPage()
    c.save()
calendar_pdf('2027-calendar-for-kids',2027,True)
calendar_pdf('2027-monthly-calendar',2027,False)

# winter & new year pack
def wordsearch(c,W,H,title,words,seed):
    random.seed(seed); N=12; g=[['']*N for _ in range(N)]
    dirs=[(0,1),(1,0),(1,1)]
    for w in words:
        for _ in range(500):
            dr,dc=random.choice(dirs); r=random.randrange(N-dr*(len(w)-1)); cc=random.randrange(N-dc*(len(w)-1))
            if all(g[r+dr*i][cc+dc*i] in ('',w[i]) for i in range(len(w))):
                for i in range(len(w)): g[r+dr*i][cc+dc*i]=w[i]
                break
    header(c,W,H,title,'Find and circle each word. Words go across, down or diagonally.')
    cs=36; x0=(W-N*cs)/2; y0=H-140
    c.setFont('Helvetica-Bold',18); c.setFillColor(black)
    for r in range(N):
        for k in range(N):
            ch=g[r][k] or random.choice('ABCDEFGHIJKLMNOPRSTUVWY'); c.drawCentredString(x0+k*cs+cs/2,y0-r*cs-cs/2-6,ch)
    c.setStrokeColor(BLUE); c.setLineWidth(2); c.roundRect(x0-8,y0-N*cs-8,N*cs+16,N*cs+16,10)
    c.setFont('Helvetica',15); y=y0-N*cs-45
    for i,w in enumerate(words): c.drawString(M+60+(i%4)*125,y-(i//4)*26,'[  ] '+w.lower())
    footer(c,W); c.showPage()
c,W,H=newpdf('winter-new-year-2027-activity-pack')
wordsearch(c,W,H,'Winter Word Search',['SNOW','MITTENS','SCARF','SLED','COCOA','ICE','BOOTS','FROST','SKATE','CHILLY','JACKET','IGLOO'],1)
wordsearch(c,W,H,'New Year Word Search',['PARTY','GOALS','CLOCK','CHEER','HAPPY','MIDNIGHT','FIREWORKS','HATS','WISH','NEW','YEAR','COUNT'],2)
# count snowflakes
header(c,W,H,'Count the Snowflakes','Count the snowflakes in each box and write the number.')
random.seed(5); bw=(W-2*M-20)/2; bh=130; y=H-130
def flake(cx,cy,r):
    c.setStrokeColor(BLUE); c.setLineWidth(2)
    for k in range(6):
        a=k*math.pi/3; ex,ey=cx+r*math.cos(a),cy+r*math.sin(a); c.line(cx,cy,ex,ey)
        mx,my=cx+r*.6*math.cos(a),cy+r*.6*math.sin(a)
        for s in (-1,1): b=a+s*math.pi/4; c.line(mx,my,mx+r*.3*math.cos(b),my+r*.3*math.sin(b))
for row in range(4):
    for col in range(2):
        x=M+col*(bw+20); c.setStrokeColor(black); c.setLineWidth(1.2); c.roundRect(x,y-bh,bw,bh,10)
        n=random.randint(3,10)
        for i in range(n): flake(x+25+(i%5)*40,y-30-(i//5)*42,14)
        c.roundRect(x+bw-60,y-bh+10,45,35,6)
    y-=bh+15
footer(c,W); c.showPage()
# goals sheet
header(c,W,H,'My 2027 Goals','Draw or write your big wishes for the new year!')
boxes=['Something new I want to learn','A place I want to visit','A kind thing I will do','A book I want to read','A new food I will try','My big wish for 2027']
bw=(W-2*M-20)/2; bh=170; y=H-125
for i,b in enumerate(boxes):
    x=M+(i%2)*(bw+20); yy=y-(i//2)*(bh+15)
    c.setStrokeColor(COLS[i%5]); c.setLineWidth(3); c.roundRect(x,yy-bh,bw,bh,12)
    c.setFillColor(COLS[i%5]); c.setFont('Helvetica-Bold',14); c.drawString(x+12,yy-24,b)
footer(c,W); c.showPage(); c.save()

# road trip bingo (4 cards)
items=['Red car','Cow','Bridge','Stop sign','Truck','Bus','Dog','Gas station','Horse','Motorcycle','Police car','Train','Airplane','Tunnel','River','Bicycle','Speed limit sign','Yellow car','Tractor','Flag','Mountain','Bird','Traffic light','Ambulance','Church','Water tower','Boat','Sheep','Windmill','Billboard']
c,W,H=newpdf('road-trip-bingo')
for card in range(4):
    random.seed(10+card); pick=random.sample(items,24); pick.insert(12,'FREE')
    header(c,W,H,f'Road Trip Bingo · Card {card+1}','Spot it out the window and mark the square. Five in a row wins!',name=False)
    cs=(W-2*M)/5; y0=H-130; c.setFillColor(BLUE); c.setFont('Helvetica-Bold',30)
    for i,L in enumerate('BINGO'): c.drawCentredString(M+cs*i+cs/2,y0-30,L)
    for i,t in enumerate(pick):
        r,k=divmod(i,5); x=M+k*cs; y=y0-45-(r+1)*cs
        c.setFillColor(YEL if t=='FREE' else (LIGHT if (r+k)%2==0 else white)); c.setStrokeColor(black); c.setLineWidth(1.5); c.rect(x,y,cs,cs,fill=1)
        c.setFillColor(black); words=t.split(); c.setFont('Helvetica-Bold',15 if t=='FREE' else 13)
        lines=[' '.join(words[:2]),' '.join(words[2:])] if len(words)>2 else [t]
        for j,l in enumerate(lines): c.drawCentredString(x+cs/2,y+cs/2-4-(j-(len(lines)-1)/2)*16,l)
    footer(c,W); c.showPage()
c.save()

# odd one out + patterns
c,W,H=newpdf('odd-one-out-and-patterns')
header(c,W,H,'Find the Odd One Out','Circle the one that is different in each row.')
random.seed(7); y=H-150
for r in range(7):
    base=random.choice(SHAPES); col=random.choice(COLS); odd=random.randrange(5); mode=r%2
    for i in range(5):
        k,cc=base,col
        if i==odd:
            if mode==0: k=random.choice([s for s in SHAPES if s!=base])
            else: cc=random.choice([x for x in COLS if x!=col])
        shape(c,k,M+60+i*105,y,24,cc)
    c.setFillColor(black); c.setFont('Helvetica-Bold',14); c.drawString(M,y-5,f'{r+1}.')
    y-=82
footer(c,W); c.showPage()
header(c,W,H,'What Comes Next?','Look at the pattern. Draw the shape that comes next in the empty box.')
y=H-155; random.seed(8)
pats=[[0,1],[0,1],[0,0,1],[0,1,2],[0,1,1],[0,1,2],[0,0,1,1]]
for r,p in enumerate(pats):
    ks=random.sample(SHAPES,3); cs=random.sample(COLS,3)
    seq=[p[i%len(p)] for i in range(7)]
    for i,v in enumerate(seq[:6]): shape(c,ks[v],M+50+i*75,y,22,cs[v])
    c.setStrokeColor(black); c.setLineWidth(1.5); c.setDash(4,3); c.roundRect(M+50+6*75-28,y-28,56,56,8); c.setDash()
    c.setFillColor(black); c.setFont('Helvetica-Bold',14); c.drawString(M,y-5,f'{r+1}.')
    y-=82
footer(c,W); c.showPage(); c.save()

# memory matching cards
c,W,H=newpdf('memory-matching-game')
header(c,W,H,'Memory Matching Game','Cut out the cards, mix them up, place face down and find the pairs!',name=False)
pairs=[(s,COLS[i%5]) for i,s in enumerate(SHAPES)]+[('star',GRN),('heart',RED),('circle',YEL),('square',PUR),('triangle',BLUE),('diamond',GRN)]
cards=pairs+pairs; cw=(W-2*M)/4; ch=(H-140)/6
for i,(k,col) in enumerate(cards):
    r,q=divmod(i,4); x=M+q*cw; y=H-120-(r+1)*ch
    c.setStrokeColor(GRAY); c.setDash(5,4); c.setLineWidth(1); c.rect(x,y,cw,ch); c.setDash()
    shape(c,k,x+cw/2,y+ch/2,ch*0.3,col)
footer(c,W); c.showPage(); c.save()

# math maze
c,W,H=newpdf('math-maze-even-numbers')
header(c,W,H,'Math Maze: Even Numbers','Start at the star. Color only even numbers to find the path to the finish.')
N=8; random.seed(11); path=[(0,0)]; r=k=0
while (r,k)!=(N-1,N-1):
    if r==N-1: k+=1
    elif k==N-1: r+=1
    else:
        if random.random()<.5: r+=1
        else: k+=1
    path.append((r,k))
cs=(W-2*M-40)/N; x0=(W-N*cs)/2; y0=H-140
for r in range(N):
    for k in range(N):
        n=random.randrange(2,40,2) if (r,k) in path else random.randrange(1,40,2)
        x=x0+k*cs; y=y0-(r+1)*cs; c.setStrokeColor(black); c.setLineWidth(1.3); c.rect(x,y,cs,cs)
        c.setFillColor(black); c.setFont('Helvetica-Bold',20); c.drawCentredString(x+cs/2,y+cs/2-7,str(n))
star(c,x0-18,y0-cs/2,14,YEL); c.setFillColor(GRN); c.setFont('Helvetica-Bold',14); c.drawString(x0+N*cs-30,y0-N*cs-22,'FINISH')
footer(c,W); c.showPage(); c.save()

# screen-free activity cards
acts=['Build a blanket fort','Have a dance party','Do a puzzle','Draw your family','Bake cookies together','Go on a nature walk','Play hide and seek','Make paper airplanes','Read a book aloud','Plant a seed','Play a board game','Make a sock puppet','Do 10 jumping jacks','Build with blocks','Have an indoor picnic','Write a letter to grandma','Play I spy','Make a bird feeder']
c,W,H=newpdf('screen-free-activity-cards')
for page in range(2):
    header(c,W,H,'Screen-Free Activity Cards','Cut out the cards and pick one when you are bored!',name=False)
    cw=(W-2*M)/3; ch=(H-150)/3
    for i,a in enumerate(acts[page*9:page*9+9]):
        r,q=divmod(i,3); x=M+q*cw; y=H-125-(r+1)*ch; col=COLS[(i+page)%5]
        c.setStrokeColor(GRAY); c.setDash(5,4); c.rect(x,y,cw,ch); c.setDash()
        c.setFillColor(col); c.roundRect(x+10,y+10,cw-20,ch-20,12,fill=1,stroke=0)
        c.setFillColor(white); c.roundRect(x+20,y+20,cw-40,ch-60,8,fill=1,stroke=0)
        star(c,x+cw/2,y+ch-25,12,white)
        c.setFillColor(black); c.setFont('Helvetica-Bold',15); words=a.split(); lines=[]; cur=''
        for w in words:
            if c.stringWidth(cur+' '+w,'Helvetica-Bold',15)>cw-60: lines.append(cur); cur=w
            else: cur=(cur+' '+w).strip()
        lines.append(cur)
        for j,l in enumerate(lines): c.drawCentredString(x+cw/2,y+20+(ch-60)/2+(len(lines)/2-j-0.7)*20,l)
    footer(c,W); c.showPage()
c.save()

# montessori color sort
c,W,H=newpdf('color-sorting-cut-and-paste')
header(c,W,H,'Color Sorting','Cut out the shapes at the bottom and glue each one in the matching color jar.')
jw=(W-2*M)/4
for i in range(4):
    x=M+i*jw+8; col=COLS[i]; c.setStrokeColor(col); c.setLineWidth(4); c.roundRect(x,H-430,jw-16,290,20)
    c.setFillColor(col); c.rect(x+10,H-150,jw-36,22,fill=1,stroke=0)
    c.setFont('Helvetica-Bold',16); c.drawCentredString(x+(jw-16)/2,H-460,CNAMES[i].upper())
c.setStrokeColor(GRAY); c.setDash(6,4); c.setLineWidth(1); c.line(M,H-480,W-M,H-480); c.setDash()
c.setFillColor(GRAY); c.setFont('Helvetica',10); c.drawString(M,H-493,'cut along the line')
random.seed(12); items=[(random.choice(SHAPES),COLS[i%4]) for i in range(16)]; random.shuffle(items)
for i,(k,col) in enumerate(items):
    r,q=divmod(i,8); shape(c,k,M+30+q*((W-2*M-60)/7),H-540-r*80,24,col)
footer(c,W); c.showPage(); c.save()
