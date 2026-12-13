import sys, os, random, math, json
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, black, white
OUT=sys.argv[1]; os.makedirs(f'{OUT}/kids',exist_ok=True)
W,H=letter; M=45
GRAY=HexColor('#9aa0a6'); BLUE=HexColor('#4a7bd0'); RED=HexColor('#e06666'); YEL=HexColor('#f4b400'); GRN=HexColor('#34a853'); PUR=HexColor('#8e63ce'); ORA=HexColor('#fb8c00'); PINK=HexColor('#ec407a'); LIGHT=HexColor('#eef3fb')
COLS=[BLUE,RED,YEL,GRN,PUR,ORA,PINK]
MAN=[]
def add(slug,title,short,long,tags,pages=1):
    MAN.append(dict(slug=slug,cat='kids',title=title,short=short,long=long,files=[dict(label=f'Download PDF ({pages} pages)' if pages>1 else 'Download PDF',path=f'kids/{slug}.pdf')],tags=tags))
def new(slug):
    c=canvas.Canvas(f'{OUT}/kids/{slug}.pdf',pagesize=letter); c.setTitle(slug.replace('-',' ').title()); return c
def header(c,title,sub,name=True):
    c.setFillColor(black); c.setStrokeColor(black)
    if name: c.setFont('Helvetica',11); c.drawString(M,H-38,'Name: ______________________'); c.drawRightString(W-M,H-38,'Date: ____________')
    c.setFont('Helvetica-Bold',26); c.drawCentredString(W/2,H-80,title)
    c.setFont('Helvetica',13); c.setFillColor(HexColor('#444')); c.drawCentredString(W/2,H-100,sub)
def footer(c):
    c.setFont('Helvetica',8); c.setFillColor(GRAY); c.drawCentredString(W/2,22,'Free printable for home and classroom use')
def guide(c,y,h):
    c.setStrokeColor(BLUE); c.setLineWidth(1); c.setDash(); c.line(M,y+h,W-M,y+h); c.setStrokeColor(RED); c.line(M,y,W-M,y)
    c.setStrokeColor(BLUE); c.setDash(4,4); c.line(M,y+h/2,W-M,y+h/2); c.setDash()
def trace(c,x,y,txt,size,font='Helvetica'):
    t=c.beginText(x,y); t.setFont(font,size); c.setStrokeColor(GRAY); c.setLineWidth(1.6); c.setDash(3,3); t.setTextRenderMode(1); t.textOut(txt); t.setTextRenderMode(0); c.drawText(t); c.setDash()
WORDS={'A':'Apple','B':'Ball','C':'Cat','D':'Dog','E':'Egg','F':'Fish','G':'Goat','H':'Hat','I':'Igloo','J':'Jam','K':'Kite','L':'Lion','M':'Moon','N':'Nest','O':'Owl','P':'Pig','Q':'Queen','R':'Rain','S':'Sun','T':'Tree','U':'Umbrella','V':'Van','W':'Whale','X':'Xylophone','Y':'Yo-yo','Z':'Zebra'}
# 1. A-Z single letter pages
for L in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
    slug=f'letter-{L.lower()}-tracing-worksheet'; c=new(slug)
    header(c,f'Letter {L}{L.lower()} is for {WORDS[L]}','Trace the dotted letters and words, then write your own.')
    c.setFont('Helvetica-Bold',120); c.setFillColor(COLS[ord(L)%7]); c.drawString(M+10,H-245,L+L.lower())
    c.setFont('Helvetica-Bold',30); c.setFillColor(black); c.drawString(M+290,H-180,WORDS[L])
    c.setFont('Helvetica',13); c.setFillColor(HexColor('#555')); c.drawString(M+290,H-205,'Say it out loud and circle')
    c.drawString(M+290,H-222,f'every {L} and {L.lower()} you can find:')
    random.seed(L); pool=[random.choice('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz') for _ in range(14)]
    for i in random.sample(range(14),5): pool[i]=random.choice([L,L.lower()])
    c.setFont('Helvetica-Bold',18)
    for i,ch in enumerate(pool): c.drawString(M+290+(i%7)*30,H-252-(i//7)*26,ch)
    h=56; y=H-335
    for r in [[L]*6,[L.lower()]*6,[WORDS[L]],None,None]:
        guide(c,y,h)
        if r:
            for i,ch in enumerate(r):
                size=(h/0.718) if ch.isupper() and len(ch)==1 else ((h/2)/0.523 if len(ch)==1 else h/0.718*0.9)
                trace(c,M+10+i*84,y+1,ch,size)
        y-=h+32
    footer(c); c.save()
    add(slug,f'Letter {L} Tracing Worksheet',f'Trace big and small {L}{L.lower()}, the word "{WORDS[L]}", and find the letter.',f'A one-page worksheet for the letter {L}: a big model {L}{L.lower()}, rows of dotted uppercase and lowercase {L} to trace, the word {WORDS[L]} to trace, a letter hunt, and blank lines to write alone. Ages 3 to 6.',['alphabet','preschool'])
# 2. mazes
def maze_grid(n,m,seed):
    r=random.Random(seed); vis=[[0]*m for _ in range(n)]; walls={(i,j):{'N','S','E','W'} for i in range(n) for j in range(m)}
    st=[(0,0)]; vis[0][0]=1; D={'N':(-1,0,'S'),'S':(1,0,'N'),'E':(0,1,'W'),'W':(0,-1,'E')}
    while st:
        i,j=st[-1]; nb=[(d,i+di,j+dj,o) for d,(di,dj,o) in D.items() if 0<=i+di<n and 0<=j+dj<m and not vis[i+di][j+dj]]
        if not nb: st.pop(); continue
        d,a,b,o=r.choice(nb); walls[(i,j)].discard(d); walls[(a,b)].discard(o); vis[a][b]=1; st.append((a,b))
    return walls
for lvl,(n,name,ages,col) in {'easy':(8,'Easy','4 to 6',GRN),'medium':(14,'Medium','6 to 8',BLUE),'hard':(22,'Hard','8 and up',PUR)}.items():
    slug=f'printable-mazes-{lvl}'; c=new(slug)
    for pg in range(3):
        header(c,f'{name} Maze {pg+1}','Start at the green dot and find your way to the star.')
        walls=maze_grid(n,n,f'{lvl}{pg}'); size=(W-2*M-40); cs=size/n; x0=(W-size)/2; y0=H-130
        c.setStrokeColor(col); c.setLineWidth(3 if n<10 else 2.2); c.setLineCap(1)
        for (i,j),ws in walls.items():
            x=x0+j*cs; y=y0-i*cs
            if 'N' in ws and not (i==0 and j==0): c.line(x,y,x+cs,y)
            if 'W' in ws: c.line(x,y,x,y-cs)
            if 'S' in ws and not (i==n-1 and j==n-1): c.line(x,y-cs,x+cs,y-cs)
            if 'E' in ws: c.line(x+cs,y,x+cs,y-cs)
        c.setFillColor(GRN); c.circle(x0+cs/2,y0+14,8,fill=1,stroke=0)
        c.setFillColor(YEL); p=c.beginPath(); sx,sy=x0+size-cs/2,y0-size-16
        for k in range(10):
            rr=11 if k%2==0 else 4.6; a=math.pi/2+k*math.pi/5; (p.moveTo if k==0 else p.lineTo)(sx+rr*math.cos(a),sy+rr*math.sin(a))
        p.close(); c.drawPath(p,fill=1,stroke=0); footer(c); c.showPage()
    c.save(); add(slug,f'{name} Printable Mazes',f'Three {name.lower()} mazes on {n}×{n} grids for ages {ages}.',f'Three different {name.lower()} mazes, one per page, each with a clear start and finish. Great for quiet time, travel and building problem-solving skills. Ages {ages}.',['puzzles','screen-free'],3)
# 3. mandalas
def mandala(c,cx,cy,R,seed,rings):
    r=random.Random(seed); c.setStrokeColor(black); c.setLineWidth(1.4); c.setFillColor(white)
    radii=sorted([R*(k+1)/rings for k in range(rings)],reverse=True)
    for i,rr in enumerate(radii):
        n=r.choice([8,10,12,16]) if i<rings-1 else 8; kind=r.choice(['petal','circle','tri','arc'])
        inner=radii[i+1] if i+1<len(radii) else 0
        for k in range(n):
            a=2*math.pi*k/n; mid=(rr+inner)/2; w=(rr-inner)
            if kind=='petal':
                p=c.beginPath(); a1=a-math.pi/n; a2=a+math.pi/n
                p.moveTo(cx+inner*math.cos(a1),cy+inner*math.sin(a1)); p.curveTo(cx+rr*math.cos(a1),cy+rr*math.sin(a1),cx+rr*1.0*math.cos(a),cy+rr*math.sin(a),cx+rr*math.cos(a),cy+rr*math.sin(a))
                p.curveTo(cx+rr*math.cos(a),cy+rr*math.sin(a),cx+rr*math.cos(a2),cy+rr*math.sin(a2),cx+inner*math.cos(a2),cy+inner*math.sin(a2)); c.drawPath(p,stroke=1,fill=0)
            elif kind=='circle': c.circle(cx+mid*math.cos(a),cy+mid*math.sin(a),min(w*.45,mid*math.pi/n*.9))
            elif kind=='tri':
                p=c.beginPath(); a1=a-math.pi/n; a2=a+math.pi/n; p.moveTo(cx+inner*math.cos(a1),cy+inner*math.sin(a1)); p.lineTo(cx+rr*math.cos(a),cy+rr*math.sin(a)); p.lineTo(cx+inner*math.cos(a2),cy+inner*math.sin(a2)); c.drawPath(p,stroke=1,fill=0)
            else:
                c.arc(cx+mid*math.cos(a)-w*.4,cy+mid*math.sin(a)-w*.4,cx+mid*math.cos(a)+w*.4,cy+mid*math.sin(a)+w*.4,0,360)
        c.circle(cx,cy,rr)
for nm,rings,ages,cnt in [('simple',4,'kids ages 4 and up',4),('detailed',8,'older kids and adults',4)]:
    slug=f'mandala-coloring-pages-{nm}'; c=new(slug)
    for pg in range(cnt):
        header(c,f'Mandala Coloring Page {pg+1}','Color the pattern any way you like. There is no wrong answer!',name=False)
        mandala(c,W/2,H/2-40,250,f'{nm}{pg}',rings); footer(c); c.showPage()
    c.save(); add(slug,f'{nm.title()} Mandala Coloring Pages',f'{cnt} {nm} mandalas to color, for {ages}.',f'{cnt} symmetrical mandala designs, one per page, with {"bold, simple shapes" if nm=="simple" else "fine, detailed rings"}. Coloring mandalas is calming, screen-free and great for focus. For {ages}.',['coloring','screen-free','trending'],cnt)
# 4. math drills
def drill(slug,title,sub,gen,ages,desc,seed):
    c=new(slug); r=random.Random(seed)
    for pg in range(2):
        header(c,f'{title} {pg+1}',sub); y=H-150
        for row in range(10):
            for col in range(3):
                a,op,b=gen(r); x=M+30+col*175; c.setFont('Helvetica-Bold',20); c.setFillColor(black)
                c.drawString(x,y,f'{a} {op} {b} ='); c.setStrokeColor(GRAY); c.line(x+95,y-3,x+140,y-3)
            y-=58
        footer(c); c.showPage()
    c.save(); add(slug,title,desc,f'Two pages with 30 problems each. {desc} Ages {ages}.',['math'],2)
drill('addition-within-10','Addition Within 10','Solve each sum. Use your fingers if you need to!',lambda r:(lambda a:(a,'+',r.randint(0,10-a)))(r.randint(0,10)),'4 to 6','Simple sums up to 10 for early learners.',1)
drill('subtraction-within-10','Subtraction Within 10','Take away and write the answer.',lambda r:(lambda a:(a,'−',r.randint(0,a)))(r.randint(1,10)),'5 to 7','Take-away facts within 10.',2)
drill('addition-within-20','Addition Within 20','Solve each sum.',lambda r:(lambda a:(a,'+',r.randint(1,20-a)))(r.randint(1,19)),'6 to 7','Sums up to 20 to build number fluency.',3)
drill('multiplication-practice','Multiplication Practice','Times tables from 2 to 10.',lambda r:(r.randint(2,10),'×',r.randint(2,10)),'7 to 9','Mixed times-table facts from 2 to 10.',4)
# times table chart
slug='multiplication-chart-1-12'; c=new(slug); header(c,'Multiplication Chart 1 to 12','Find where the row and column meet!',name=False)
cs=(W-2*M)/13; y0=H-130
for i in range(13):
    for j in range(13):
        x=M+j*cs; y=y0-(i+1)*cs; v=i*j
        fill=COLS[(i+j)%7] if (i==0 or j==0) else (LIGHT if (i==j) else white)
        c.setFillColor(fill); c.setStrokeColor(HexColor('#cccccc')); c.rect(x,y,cs,cs,fill=1)
        txt='×' if i==0 and j==0 else str(j if i==0 else i if j==0 else v)
        c.setFillColor(white if (i==0 or j==0) else black); c.setFont('Helvetica-Bold',13); c.drawCentredString(x+cs/2,y+cs/2-5,txt)
footer(c); c.save(); add(slug,'Multiplication Chart 1 to 12','A colorful 12×12 times table chart.','A bright, easy-to-read multiplication chart from 1 to 12, with the square numbers highlighted. Stick it by the study desk. Ages 7 and up.',['math'])
# 5. word searches by theme
def wordsearch(c,title,words,seed):
    random.seed(seed); N=12; g=[['']*N for _ in range(N)]; dirs=[(0,1),(1,0),(1,1)]
    for w in words:
        for _ in range(800):
            dr,dc=random.choice(dirs); r=random.randrange(N-dr*(len(w)-1)); cc=random.randrange(N-dc*(len(w)-1))
            if all(g[r+dr*i][cc+dc*i] in ('',w[i]) for i in range(len(w))):
                for i in range(len(w)): g[r+dr*i][cc+dc*i]=w[i]
                break
    header(c,title,'Find and circle each word. Words go across, down or diagonally.')
    cs=36; x0=(W-N*cs)/2; y0=H-140; c.setFont('Helvetica-Bold',18); c.setFillColor(black)
    for r in range(N):
        for k in range(N): c.drawCentredString(x0+k*cs+cs/2,y0-r*cs-cs/2-6,g[r][k] or random.choice('ABCDEFGHIJKLMNOPRSTUVWY'))
    c.setStrokeColor(COLS[seed%7]); c.setLineWidth(2); c.roundRect(x0-8,y0-N*cs-8,N*cs+16,N*cs+16,10)
    c.setFont('Helvetica',15); y=y0-N*cs-45
    for i,w in enumerate(words): c.drawString(M+60+(i%4)*125,y-(i//4)*26,'[  ] '+w.lower())
    footer(c); c.showPage()
for i,(theme,words) in enumerate({'animals':['LION','TIGER','ZEBRA','MONKEY','HORSE','RABBIT','PANDA','EAGLE','SNAKE','CAMEL','KOALA','BEAR'],
 'space':['PLANET','ROCKET','MOON','STAR','COMET','ORBIT','SATURN','MARS','GALAXY','ALIEN','SUN','EARTH'],
 'ocean':['WHALE','SHARK','CORAL','WAVE','CRAB','SEAL','SQUID','SHELL','FISH','OCTOPUS','REEF','TIDE'],
 'food':['PIZZA','APPLE','BREAD','MANGO','RICE','CHEESE','SALAD','HONEY','PASTA','GRAPE','SOUP','CAKE'],
 'weather':['SUNNY','RAIN','CLOUD','STORM','WIND','SNOW','THUNDER','RAINBOW','FOG','HAIL','SHOWER','BREEZE'],
 'sports':['SOCCER','TENNIS','CRICKET','HOCKEY','GOLF','RUGBY','BOXING','SKIING','KARATE','RUNNING','SWIM','CHESS']}.items()):
    slug=f'{theme}-word-search'; c=new(slug); wordsearch(c,f'{theme.title()} Word Search',words,30+i); c.save()
    add(slug,f'{theme.title()} Word Search for Kids',f'Find 12 {theme} words hidden in the grid.',f'A 12×12 word search with 12 {theme} words going across, down and diagonally, plus a checklist. Ages 6 and up.',['puzzles','word search'])
# 6. sudoku 4x4 and 6x6
def sudoku(n,seed):
    r=random.Random(seed); br,bc=(2,2) if n==4 else (2,3)
    base=[[ (bc*(i%br)+i//br+j)%n for j in range(n)] for i in range(n)]
    sym=list(range(1,n+1)); r.shuffle(sym); sol=[[sym[v] for v in row] for row in base]
    puz=[row[:] for row in sol]; cells=[(i,j) for i in range(n) for j in range(n)]; r.shuffle(cells)
    for i,j in cells[:int(n*n*(0.45 if n==4 else 0.5))]: puz[i][j]=0
    return puz,(br,bc)
for n,ages in [(4,'5 to 7'),(6,'7 to 10')]:
    slug=f'sudoku-for-kids-{n}x{n}'; c=new(slug); header(c,f'{n}×{n} Sudoku for Kids',f'Fill each row, column and box with the numbers 1 to {n}.')
    size=230; per=[(M+20,H-150),(W-M-20-size,H-150),(M+20,H-430),(W-M-20-size,H-430)]
    for k,(x0,y0) in enumerate(per):
        puz,(br,bc)=sudoku(n,f'{n}-{k}'); cs=size/n
        for i in range(n):
            for j in range(n):
                c.setStrokeColor(HexColor('#999')); c.setLineWidth(.8); c.rect(x0+j*cs,y0-(i+1)*cs,cs,cs)
                if puz[i][j]: c.setFillColor(black); c.setFont('Helvetica-Bold',22 if n==4 else 18); c.drawCentredString(x0+j*cs+cs/2,y0-(i+1)*cs+cs/2-7,str(puz[i][j]))
        c.setStrokeColor(COLS[k]); c.setLineWidth(2.6)
        for i in range(0,n+1,br): c.line(x0,y0-i*cs,x0+size,y0-i*cs)
        for j in range(0,n+1,bc): c.line(x0+j*cs,y0,x0+j*cs,y0-size)
    footer(c); c.save(); add(slug,f'{n}×{n} Sudoku for Kids',f'Four beginner {n}×{n} sudoku puzzles on one page.',f'Four small sudoku puzzles using the numbers 1 to {n}. A fun way to build logic skills. Ages {ages}.',['puzzles','logic'])
# 7. games: tic tac toe + dots and boxes
slug='tic-tac-toe-and-dots-and-boxes'; c=new(slug)
header(c,'Tic-Tac-Toe','Nine boards. Take turns with X and O. Three in a row wins!',name=False)
for k in range(9):
    x=M+40+(k%3)*170; y=H-150-(k//3)*190; s=130; c.setStrokeColor(COLS[k%7]); c.setLineWidth(4); c.setLineCap(1)
    for t in (1,2): c.line(x+s*t/3,y,x+s*t/3,y-s); c.line(x,y-s*t/3,x+s,y-s*t/3)
footer(c); c.showPage()
header(c,'Dots and Boxes','Take turns joining two dots. Close a box and write your initial in it!',name=False)
for i in range(12):
    for j in range(10): c.setFillColor(black); c.circle(M+50+j*52,H-150-i*48,3.2,fill=1,stroke=0)
footer(c); c.save(); add(slug,'Tic-Tac-Toe and Dots and Boxes','Two classic pencil games: 9 tic-tac-toe boards and a dots grid.','Page one has nine colorful tic-tac-toe boards. Page two is a big dots-and-boxes grid. Perfect for restaurants, travel and rainy days. Ages 4 and up.',['games','screen-free'],2)
# 8. sight word flash cards
SW=['the','and','a','to','is','you','it','in','said','for','up','look','we','like','can','see','go','my','me','he','she','was','are','they','have','come','here','play','said','what','where','yes','no','one','two','three']
slug='sight-word-flash-cards'; c=new(slug)
words=list(dict.fromkeys(SW))
for p in range(0,len(words),12):
    header(c,'Sight Word Flash Cards','Cut out the cards. Read one, flip, and read the next!',name=False)
    cw=(W-2*M)/3; ch=(H-150)/4
    for i,w in enumerate(words[p:p+12]):
        r,q=divmod(i,3); x=M+q*cw; y=H-125-(r+1)*ch; col=COLS[(i+p)%7]
        c.setStrokeColor(GRAY); c.setDash(5,4); c.rect(x,y,cw,ch); c.setDash()
        c.setStrokeColor(col); c.setLineWidth(4); c.roundRect(x+10,y+10,cw-20,ch-20,12)
        c.setFillColor(col); c.setFont('Helvetica-Bold',44); c.drawCentredString(x+cw/2,y+ch/2-14,w)
    footer(c); c.showPage()
c.save(); add(slug,'Sight Word Flash Cards',f'{len(words)} common sight words for Pre-K and Kindergarten.',f'{len(words)} high-frequency words on colorful cut-out cards, 12 per page. Use them for flash-card drills, memory games or a word wall. Ages 4 to 6.',['reading','preschool'],math.ceil(len(words)/12))
# 9. numbers 11-20 tracing
slug='number-tracing-11-to-20'; c=new(slug); header(c,'Number Tracing 11 to 20','Trace each number, then write it on your own.')
y=H-170
for n in range(11,21):
    c.setFont('Helvetica-Bold',30); c.setFillColor(COLS[n%7]); c.drawString(M,y,str(n))
    for i in range(4): trace(c,M+70+i*85,y-4,str(n),44)
    c.setStrokeColor(GRAY); c.line(M+420,y-4,W-M,y-4); y-=56
footer(c); c.save(); add(slug,'Number Tracing 11 to 20','Trace the teen numbers and 20, then write them alone.','Each row shows a colorful model number, four dotted copies to trace and a line to write it alone. Ages 4 to 6.',['math','preschool'])
json.dump(MAN,open(f'{OUT}/kids4.json','w'))
print(len(MAN))
