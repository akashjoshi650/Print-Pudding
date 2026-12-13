import sys, os, math, random, calendar, glob
from reportlab.lib.pagesizes import letter, landscape
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.pdfbase.ttfonts import TTFont; from reportlab.pdfbase import pdfmetrics
for f in glob.glob('/root/fonts/*.ttf'): pdfmetrics.registerFont(TTFont(os.path.basename(f)[:-4],f))
SER='DMSerifDisplay-Regular'; SANS='Poppins-Regular'; SB='Poppins-SemiBold'; LT='Poppins-Light'; SCR='GreatVibes-Regular'
ROOT=sys.argv[1]
THEMES={'sage':('#6b8f71','#dfe8dc','#f5f8f3','#2f3e34'),'blush':('#c97b84','#f3dadd','#fbf3f4','#4a2c31'),
        'sand':('#b08d57','#efe4d0','#faf6ee','#3f3424'),'slate':('#4f6d8a','#dbe4ee','#f3f6f9','#22303d')}
INK=HexColor('#3a3a3a'); LINE=HexColor('#c9c9c9'); W,H=letter; M=42
def T(n): a,b,c,d=THEMES[n]; return HexColor(a),HexColor(b),HexColor(c),HexColor(d)
def new(cat,name,land=False):
    os.makedirs(f'{ROOT}/{cat}',exist_ok=True); ps=landscape(letter) if land else letter
    c=canvas.Canvas(f'{ROOT}/{cat}/{name}.pdf',pagesize=ps); c.setTitle(name.replace('-',' ').title()); return c,ps[0],ps[1]
def foot(c,w):
    c.setFont(LT,7.5); c.setFillColor(HexColor('#aaaaaa')); c.drawCentredString(w/2,18,'Free printable for personal use')
def title(c,w,h,txt,th,sub=None):
    acc,soft,bg,dark=T(th)
    c.setFillColor(dark); c.setFont(SER,30); c.drawString(M,h-62,txt)
    c.setStrokeColor(acc); c.setLineWidth(2); c.line(M,h-74,M+60,h-74)
    if sub: c.setFont(LT,10); c.setFillColor(INK); c.drawRightString(w-M,h-62,sub)
def label(c,x,y,txt,th,size=9.5):
    acc,soft,bg,dark=T(th); c.setFont(SB,size); c.setFillColor(acc); c.drawString(x,y,txt.upper())
def panel(c,x,y,w,h,th,head=None,fill=True):
    acc,soft,bg,dark=T(th)
    if fill: c.setFillColor(bg); c.roundRect(x,y,w,h,8,fill=1,stroke=0)
    c.setStrokeColor(soft); c.setLineWidth(1.2); c.roundRect(x,y,w,h,8)
    if head: label(c,x+12,y+h-20,head,th)
def lines(c,x,y,w,h,gap=22,top=40,box=False,th='sage'):
    c.setStrokeColor(LINE); c.setLineWidth(.6); yy=y+h-top
    while yy>y+8:
        if box: c.setStrokeColor(T(th)[0]); c.setLineWidth(.9); c.roundRect(x+12,yy+2,9,9,2); c.setStrokeColor(LINE); c.setLineWidth(.6); c.line(x+28,yy,x+w-12,yy)
        else: c.line(x+12,yy,x+w-12,yy)
        yy-=gap
def table(c,x,y,w,h,cols,widths,th,rows=None,rh=24):
    acc,soft,bg,dark=T(th); c.setFillColor(acc); c.roundRect(x,y+h-26,w,26,6,fill=1,stroke=0)
    c.setFillColor(white); c.setFont(SB,9); xx=x
    for col,wd in zip(cols,widths): c.drawString(xx+8,y+h-17,col.upper()); xx+=wd*w
    yy=y+h-26; i=0
    while yy-rh>=y-1:
        if i%2==0: c.setFillColor(bg); c.rect(x,yy-rh,w,rh,fill=1,stroke=0)
        if rows and i<len(rows): c.setFillColor(INK); c.setFont(SANS,9.5); c.drawString(x+8,yy-rh+8,rows[i])
        c.setStrokeColor(soft); c.setLineWidth(.6); xx=x
        for wd in widths[:-1]: xx+=wd*w; c.line(xx,yy,xx,yy-rh)
        yy-=rh; i+=1
    c.setStrokeColor(soft); c.roundRect(x,yy,w,y+h-yy,6)

# ---------- PLANNERS ----------
def daily(th):
    c,w,h=new('planners',f'daily-planner-{th}'); title(c,w,h,'Daily Planner',th,'Date: ______________   M  T  W  T  F  S  S')
    top=h-95; cw=(w-2*M-14)/2
    panel(c,M,top-330,cw,330,th,'Schedule'); acc=T(th)[0]
    for i,hr in enumerate(['6 am','7','8','9','10','11','12 pm','1','2','3','4','5','6','7','8']):
        y=top-42-i*19.5; c.setFont(SANS,8.5); c.setFillColor(acc); c.drawRightString(M+42,y+2,hr); c.setStrokeColor(LINE); c.setLineWidth(.6); c.line(M+48,y,M+cw-12,y)
    x2=M+cw+14; panel(c,x2,top-100,cw,100,th,'Top 3 priorities'); lines(c,x2,top-100,cw,100,box=True,th=th)
    panel(c,x2,top-330,cw,220,th,'To do'); lines(c,x2,top-330,cw,220,box=True,th=th)
    y2=top-345; bh=150
    panel(c,M,y2-bh,cw,bh,th,'Notes'); lines(c,M,y2-bh,cw,bh)
    panel(c,x2,y2-bh,cw*.55,bh,th,'Meals')
    for i,m in enumerate(['Breakfast','Lunch','Dinner','Snacks']): c.setFont(SANS,9); c.setFillColor(INK); c.drawString(x2+12,y2-45-i*27,m); c.setStrokeColor(LINE); c.line(x2+70,y2-47-i*27,x2+cw*.55-10,y2-47-i*27)
    x3=x2+cw*.55+8; ww=cw*.45-8; panel(c,x3,y2-bh,ww,bh,th,'Water')
    for i in range(8): c.setStrokeColor(acc); c.circle(x3+22+(i%4)*(ww-30)/4+5,y2-50-(i//4)*28,9)
    label(c,x3+12,y2-118,'Mood',th)
    for i in range(5): c.setStrokeColor(acc); c.circle(x3+22+i*((ww-30)/5)+3,y2-136,7)
    foot(c,w); c.save()
def weekly(th):
    c,w,h=new('planners',f'weekly-planner-{th}',True); title(c,w,h,'Weekly Planner',th,'Week of: ______________')
    days=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']; top=h-90; gw=(w-2*M-24)/4; gh=(top-40)/2
    for i,d in enumerate(days):
        r,q=divmod(i,4); x=M+q*(gw+8); y=top-(r+1)*gh-r*6
        panel(c,x,y,gw,gh,th,d); lines(c,x,y,gw,gh,gap=20,box=True,th=th)
    x=M+3*(gw+8); y=top-2*gh-6; panel(c,x,y,gw,gh,th,'Goals & notes',fill=False); lines(c,x,y,gw,gh,gap=20)
    foot(c,w); c.save()
def habit(th):
    c,w,h=new('planners',f'habit-tracker-{th}',True); title(c,w,h,'Monthly Habit Tracker',th,'Month: ______________')
    acc=T(th)[0]; top=h-95; x0=M+150; cs=(w-M-x0)/31; rh=26
    c.setFont(SANS,7.5); c.setFillColor(INK)
    for d in range(31): c.drawCentredString(x0+cs*d+cs/2,top-12,str(d+1))
    for r in range(15):
        y=top-24-(r+1)*rh; c.setStrokeColor(LINE); c.setLineWidth(.6); c.line(M,y+4,x0-8,y+4)
        for d in range(31): c.setStrokeColor(T(th)[1]); c.circle(x0+cs*d+cs/2,y+rh/2,min(cs,rh)/2-2.5)
    label(c,M,top-14,'Habit',th); foot(c,w); c.save()
def todo(th):
    c,w,h=new('planners',f'to-do-list-{th}'); title(c,w,h,'To-Do List',th,'Date: ______________')
    cw=(w-2*M-14)/2; top=h-95
    lh=top-314-45
    for i,n in enumerate(['Must do','Should do','Could do','Follow up']):
        x=M+(i%2)*(cw+14); hh=300 if i<2 else lh; y=top-300 if i<2 else top-314-lh
        panel(c,x,y,cw,hh,th,n); lines(c,x,y,cw,hh,box=True,th=th)
    foot(c,w); c.save()
for th in ['sage','blush','slate']: daily(th); weekly(th); habit(th); todo(th)

# ---------- FINANCE ----------
FT='sand'
c,w,h=new('finance','monthly-budget-planner'); title(c,w,h,'Monthly Budget',FT,'Month: ______________')
top=h-95; cw=(w-2*M-14)/2
table(c,M,top-190,cw,190,['Income','Amount'],[.65,.35],FT,['Salary','Side income','Other'])
panel(c,M+cw+14,top-190,cw,190,FT,'Summary')
for i,s in enumerate(['Total income','Total expenses','Savings','Left to spend']):
    y=top-55-i*32; c.setFont(SANS,10); c.setFillColor(INK); c.drawString(M+cw+28,y,s); c.setStrokeColor(LINE); c.line(M+cw+130,y-3,w-M-14,y-3)
table(c,M,40,w-2*M,top-210-40,['Expense','Budget','Actual','Difference'],[.4,.2,.2,.2],FT,['Rent / EMI','Groceries','Electricity & water','Phone & internet','Transport / fuel','Insurance','Eating out','Shopping','Health','Education','Entertainment','Subscriptions','Gifts','Savings / SIP','Other'])
foot(c,w); c.save()
c,w,h=new('finance','expense-tracker'); title(c,w,h,'Expense Tracker',FT,'Month: ______________')
table(c,M,40,w-2*M,h-95-40,['Date','Description','Category','Method','Amount'],[.13,.37,.2,.13,.17],FT); foot(c,w); c.save()
c,w,h=new('finance','bill-payment-tracker',True); title(c,w,h,'Bill Payment Tracker',FT,'Year: ______')
mon=[m[:3] for m in calendar.month_name[1:]]
table(c,M,40,w-2*M,h-95-40,['Bill','Due']+mon,[.16,.06]+[.065]*12,FT); foot(c,w); c.save()
c,w,h=new('finance','savings-challenge-tracker'); title(c,w,h,'Savings Challenge',FT,'Goal: ______________')
acc,soft,bg,dark=T(FT); c.setFont(SANS,10); c.setFillColor(INK); c.drawString(M,h-100,'Color a circle each time you save. 100 circles = goal reached!')
cs=(w-2*M)/10
for i in range(100):
    r,q=divmod(i,10); x=M+q*cs+cs/2; y=h-140-r*cs*0.98
    c.setStrokeColor(acc); c.setLineWidth(1.2); c.circle(x,y,cs/2-5); c.setFillColor(dark); c.setFont(SANS,9); c.drawCentredString(x,y-3,str(i+1))
foot(c,w); c.save()
c,w,h=new('finance','debt-payoff-tracker'); title(c,w,h,'Debt Payoff Tracker',FT)
top=h-95; panel(c,M,top-90,w-2*M,90,FT,'Debt details')
for i,s in enumerate(['Lender','Total owed','Interest rate','Min. payment','Target date']):
    x=M+12+i*((w-2*M-24)/5); c.setFont(SANS,8.5); c.setFillColor(INK); c.drawString(x,top-48,s); c.setStrokeColor(LINE); c.line(x,top-72,x+(w-2*M-24)/5-12,top-72)
table(c,M,40,w-2*M,top-105-40,['Date','Payment','Balance left','Note'],[.18,.2,.22,.4],FT)
foot(c,w); c.save()

# ---------- STUDY ----------
ST='slate'
c,w,h=new('study','weekly-study-planner',True); title(c,w,h,'Weekly Study Planner',ST,'Week of: ______________')
days=['Mon','Tue','Wed','Thu','Fri','Sat','Sun']; top=h-90
table(c,M,150,w-2*M,top-150,['Time']+days,[.09]+[.13]*7,ST,['6-7 am','7-8','8-9','4-5 pm','5-6','6-7','7-8','8-9','9-10'],rh=32)
cw=(w-2*M-14)/2; panel(c,M,40,cw,98,ST,'This week\'s goals'); lines(c,M,40,cw,98,gap=18,box=True,th=ST)
panel(c,M+cw+14,40,cw,98,ST,'Tests & deadlines'); lines(c,M+cw+14,40,cw,98,gap=18)
foot(c,w); c.save()
c,w,h=new('study','exam-revision-timetable',True); title(c,w,h,'Exam Revision Timetable',ST,'Exam date: ______________')
table(c,M,40,w-2*M,h-90-40,['Day / date','Subject','Topics to revise','Time','Done'],[.15,.17,.43,.13,.12],ST,rh=30); foot(c,w); c.save()
c,w,h=new('study','assignment-tracker'); title(c,w,h,'Assignment Tracker',ST)
table(c,M,40,w-2*M,h-95-40,['Subject','Assignment','Due','Status','Grade'],[.17,.38,.15,.17,.13],ST,rh=28); foot(c,w); c.save()
c,w,h=new('study','pomodoro-study-tracker'); title(c,w,h,'Focus Session Tracker',ST,'Date: ______________')
acc,soft,bg,dark=T(ST); c.setFont(SANS,10); c.setFillColor(INK); c.drawString(M,h-100,'Study 25 minutes, rest 5. Fill a tomato circle for every session you finish.')
top=h-125
for r in range(10):
    y=top-r*58; panel(c,M,y-50,w-2*M,50,ST); c.setFont(SANS,9); c.setFillColor(acc); c.drawString(M+12,y-20,'Task'); c.setStrokeColor(LINE); c.line(M+12,y-40,M+230,y-40)
    for k in range(8): c.setStrokeColor(acc); c.setLineWidth(1.2); c.circle(M+270+k*34,y-25,12)
foot(c,w); c.save()

# ---------- DESIGNER CALENDARS ----------
def designer_cal(th):
    c,w,h=new('calendars',f'2027-calendar-{th}',True); acc,soft,bg,dark=T(th); calendar.setfirstweekday(6)
    # cover
    c.setFillColor(bg); c.rect(0,0,w,h,fill=1,stroke=0)
    c.setFillColor(soft); c.circle(w*.78,h*.62,170,fill=1,stroke=0); c.circle(w*.18,h*.2,90,fill=1,stroke=0)
    c.setFillColor(dark); c.setFont(SER,110); c.drawCentredString(w/2,h/2-10,'2027'); c.setFont(LT,16); c.setFillColor(acc); c.drawCentredString(w/2,h/2-50,'A Y E A R   O F   G O O D   T H I N G S')
    c.showPage()
    for m in range(1,13):
        lw=230; c.setFillColor(bg); c.rect(0,0,lw,h,fill=1,stroke=0)
        c.setFillColor(acc); c.setFont(SER,40); c.drawString(M,h-90,calendar.month_name[m]); c.setFont(LT,16); c.setFillColor(dark); c.drawString(M,h-115,'2027')
        c.setFillColor(soft); c.circle(lw-40,80,60,fill=1,stroke=0)
        label(c,M,h-170,'Notes',th); c.setStrokeColor(LINE); c.setLineWidth(.6)
        for i in range(12): c.line(M,h-195-i*26,lw-25,h-195-i*26)
        x0=lw+25; gw=w-x0-M; cw=gw/7; weeks=calendar.monthcalendar(2027,m); top=h-60
        c.setFont(SB,9); c.setFillColor(acc)
        for i,d in enumerate(['SUN','MON','TUE','WED','THU','FRI','SAT']): c.drawCentredString(x0+cw*i+cw/2,top,d)
        rh=(top-20-45)/len(weeks); c.setStrokeColor(soft); c.setLineWidth(.8)
        for wi,wk in enumerate(weeks):
            for i,d in enumerate(wk):
                x=x0+cw*i; y=top-14-rh*(wi+1); c.rect(x,y,cw,rh)
                if d: c.setFont(SER,14); c.setFillColor(dark if i else acc); c.drawRightString(x+cw-7,y+rh-18,str(d))
        foot(c,w); c.showPage()
    c.save()
for th in ['sage','blush','sand']: designer_cal(th)
def year_glance(th):
    c,w,h=new('calendars',f'2027-year-at-a-glance-{th}'); acc,soft,bg,dark=T(th); calendar.setfirstweekday(6)
    c.setFillColor(dark); c.setFont(SER,46); c.drawCentredString(w/2,h-80,'2027')
    bw=(w-2*M-30)/3; bh=(h-140)/4
    for m in range(1,13):
        r,q=divmod(m-1,3); x=M+q*(bw+15); y=h-115-(r+1)*bh
        c.setFillColor(acc); c.setFont(SER,15); c.drawString(x+4,y+bh-18,calendar.month_name[m])
        cw=bw/7; c.setFont(SB,7); c.setFillColor(HexColor('#999999'))
        for i,d in enumerate('SMTWTFS'): c.drawCentredString(x+cw*i+cw/2,y+bh-34,d)
        c.setFont(SANS,8.5)
        for wi,wk in enumerate(calendar.monthcalendar(2027,m)):
            for i,d in enumerate(wk):
                if d: c.setFillColor(INK); c.drawCentredString(x+cw*i+cw/2,y+bh-50-wi*15,str(d))
    foot(c,w); c.save()
for th in ['sage','blush','sand','slate']: year_glance(th)

# ---------- GREETING CARDS & TAGS ----------
def cards():
    # half-fold cards: landscape letter, front on right half, back on left; 5.5x8.5 folded
    specs=[('thank-you-card','Thank you','sage','with gratitude'),('happy-birthday-card','Happy Birthday','blush','wishing you the best day'),
           ('merry-christmas-card','Merry Christmas','sage','& a happy new year'),('happy-new-year-2027-card','Happy New Year','sand','cheers to 2027'),
           ('congratulations-card','Congratulations','slate','so proud of you'),('happy-diwali-card','Happy Diwali','sand','may your home be filled with light')]
    for name,txt,th,sub in specs:
        c,w,h=new('cards',name,True); acc,soft,bg,dark=T(th); fx=w/2
        c.setFillColor(bg); c.rect(fx,0,w/2,h,fill=1,stroke=0)
        random.seed(name)
        for i in range(14): c.setFillColor(soft); r=random.uniform(6,34); c.circle(fx+random.uniform(20,w/2-20),random.choice([random.uniform(30,170),random.uniform(h-170,h-30)]),r,fill=1,stroke=0)
        c.setFillColor(dark); fs=64 if len(txt)<13 else 52
        c.setFont(SCR,fs); c.drawCentredString(fx+w/4,h/2+5,txt); c.setFont(LT,12); c.setFillColor(acc); c.drawCentredString(fx+w/4,h/2-35,sub.upper().replace('',' ').strip())
        c.setFont(LT,7); c.setFillColor(HexColor('#bbbbbb')); c.drawCentredString(w/4,30,'designed with love · free printable')
        c.setStrokeColor(HexColor('#dddddd')); c.setDash(3,4); c.line(fx,10,fx,20); c.line(fx,h-20,fx,h-10); c.setDash(); c.showPage()
        # inside page
        c.setFillColor(acc); c.setFont(SCR,30); c.drawCentredString(fx+w/4,h-120,'Dear ____________,')
        c.setStrokeColor(LINE)
        for i in range(8): c.line(fx+50,h-170-i*32,w-50,h-170-i*32)
        c.save()
    # gift tags
    c,w,h=new('cards','gift-tags'); tw=(w-2*M)/3; tht=(h-2*M)/4; words=['For you','With love','Merry Christmas','Happy Birthday','Thank you','Just because']
    for i in range(12):
        r,q=divmod(i,3); x=M+q*tw; y=h-M-(r+1)*tht; th=['sage','blush','sand','slate'][i%4]; acc,soft,bg,dark=T(th)
        c.setStrokeColor(HexColor('#dddddd')); c.setDash(3,3); c.rect(x,y,tw,tht); c.setDash()
        c.setFillColor(bg); c.roundRect(x+10,y+10,tw-20,tht-20,10,fill=1,stroke=0); c.setStrokeColor(acc); c.circle(x+tw/2,y+tht-25,5)
        c.setFillColor(dark); c.setFont(SCR,26); c.drawCentredString(x+tw/2,y+tht/2,words[i%6])
        c.setFont(LT,9); c.setFillColor(acc); c.drawString(x+22,y+32,'To: ___________'); c.drawString(x+22,y+18,'From: _________')
    c.save()
cards()

# ---------- ACTIVITY CARDS ----------
def card_deck(name,ttl,items,th,sub):
    c,w,h=new('activity-cards',name); acc,soft,bg,dark=T(th); cw=(w-2*M)/3; ch=(h-120)/4
    for p in range(0,len(items),12):
        c.setFillColor(dark); c.setFont(SER,24); c.drawCentredString(w/2,h-55,ttl); c.setFont(LT,10); c.setFillColor(INK); c.drawCentredString(w/2,h-72,sub)
        for i,t in enumerate(items[p:p+12]):
            r,q=divmod(i,3); x=M+q*cw; y=h-90-(r+1)*ch
            c.setStrokeColor(HexColor('#dddddd')); c.setDash(3,3); c.rect(x,y,cw,ch); c.setDash()
            c.setFillColor(bg); c.roundRect(x+8,y+8,cw-16,ch-16,10,fill=1,stroke=0); c.setStrokeColor(soft); c.setLineWidth(1.5); c.roundRect(x+14,y+14,cw-28,ch-28,8)
            c.setFillColor(acc); c.setFont(SB,8); c.drawCentredString(x+cw/2,y+ch-34,f'NO. {p+i+1}')
            c.setFillColor(dark); c.setFont(SANS,11.5); ws=t.split(); ls=[]; cur=''
            for wd in ws:
                if c.stringWidth((cur+' '+wd).strip(),SANS,11.5)>cw-50: ls.append(cur); cur=wd
                else: cur=(cur+' '+wd).strip()
            ls.append(cur)
            for j,l in enumerate(ls): c.drawCentredString(x+cw/2,y+ch/2+(len(ls)/2-j-0.8)*15,l)
        foot(c,w); c.showPage()
    c.save()
card_deck('kindness-challenge-cards','Kindness Challenge Cards',['Write a thank-you note to someone','Help cook dinner tonight','Give a sincere compliment','Share a toy or snack','Call a grandparent','Pick up litter outside','Make a card for a neighbor','Let someone go first','Help a friend with homework','Say good morning to everyone','Donate a book you have read','Draw a picture for a teacher','Hold the door for someone','Water a plant at home','Smile at five people today','Tell someone why they matter','Tidy a shared space','Leave a kind sticky note','Feed the birds','Teach someone something new','Thank a helper in your town','Make someone laugh','Write a happy note to yourself','Ask someone about their day'],'sage','Cut out the cards and pick one kind thing to do each day.')
card_deck('family-conversation-cards','Family Conversation Cards',['What made you smile today?','If you could have any superpower, what would it be?','What is your favorite family memory?','Where would you travel tomorrow if you could?','What is something you are proud of?','What is the best meal you have ever eaten?','If you were an animal, which one would you be?','What is a new thing you want to learn?','Who is your hero and why?','What would you do with a free day?','What is the funniest thing that happened this week?','What are you grateful for today?','If you could invent something, what would it be?','What is your favorite book or movie?','What would you name a pet dragon?','What makes a good friend?','What is a rule you would add at home?','What song makes you happy?','If you were the teacher, what would you teach?','What is your dream job?','What would your perfect weekend look like?','What is something kind someone did for you?','Which place feels most like home?','What is one goal for this month?'],'blush','Cut out the cards and use them at dinner, in the car, or at bedtime.')
card_deck('winter-screen-free-activity-cards','Winter Activity Cards',['Make paper snowflakes','Build an indoor snowman from pillows','Have a hot cocoa tasting','Read winter stories under a blanket','Make a pinecone bird feeder','Do a winter scavenger hunt','Bake and decorate cookies','Write letters to family','Make a gratitude jar','Have a family game night','Build a cardboard castle','Do a 15-minute dance party','Make homemade play dough','Have a movie night with popcorn','Draw your dream winter holiday','Do a jigsaw puzzle together','Make a cozy reading nest','Try a new recipe together','Make a New Year wish list','Play charades','Start a winter nature journal','Build a marble run','Make a family photo album','Learn a magic trick'],'slate','Cut out, mix up and pick a card whenever someone says I am bored!')
