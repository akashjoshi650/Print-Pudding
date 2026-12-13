import sys, os, math, random, calendar, glob, json
from reportlab.lib.pagesizes import letter, landscape
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.pdfbase.ttfonts import TTFont; from reportlab.pdfbase import pdfmetrics
for f in glob.glob('/root/fonts/*.ttf'):
    if '%' not in f: pdfmetrics.registerFont(TTFont(os.path.basename(f)[:-4],f))
SER='DMSerifDisplay-Regular'; SANS='Poppins-Regular'; SB='Poppins-SemiBold'; LT='Poppins-Light'
ROOT=sys.argv[1]; MAN=[]
THEMES={'coral':('#f2643d','#ffd9cc','#fff4ef','#5a2316'),'sky':('#2f8fd8','#cfe6f8','#f1f8fe','#12324d'),'lilac':('#8d5ee0','#e3d6fb','#f7f2ff','#33205a'),
        'mint':('#1fa67a','#c9efe1','#effbf6','#123d2f'),'sun':('#e8a400','#ffeab0','#fff9e6','#4a3500'),'rose':('#e0457b','#fbd3e1','#fff1f6','#57182f')}
INK=HexColor('#3a3a3a'); LINE=HexColor('#c9c9c9'); M=42
def T(n): return [HexColor(x) for x in THEMES[n]]
def newc(cat,name,land=False):
    os.makedirs(f'{ROOT}/{cat}',exist_ok=True); ps=landscape(letter) if land else letter
    c=canvas.Canvas(f'{ROOT}/{cat}/{name}.pdf',pagesize=ps); c.setTitle(name.replace('-',' ').title()); return c,ps[0],ps[1]
def foot(c,w): c.setFont(LT,7.5); c.setFillColor(HexColor('#aaaaaa')); c.drawCentredString(w/2,18,'Free printable for personal use')
def title(c,w,h,txt,th,sub=None):
    acc,soft,bg,dark=T(th); c.setFillColor(acc); c.rect(0,h-14,w,14,fill=1,stroke=0)
    c.setFillColor(dark); c.setFont(SER,30); c.drawString(M,h-66,txt); c.setStrokeColor(acc); c.setLineWidth(3); c.line(M,h-78,M+70,h-78)
    if sub: c.setFont(LT,10); c.setFillColor(INK); c.drawRightString(w-M,h-66,sub)
def label(c,x,y,txt,th,size=9.5): c.setFont(SB,size); c.setFillColor(T(th)[0]); c.drawString(x,y,txt.upper())
def panel(c,x,y,w,h,th,head=None,fill=True):
    acc,soft,bg,dark=T(th)
    if fill: c.setFillColor(bg); c.roundRect(x,y,w,h,8,fill=1,stroke=0)
    c.setStrokeColor(soft); c.setLineWidth(1.2); c.roundRect(x,y,w,h,8)
    if head: label(c,x+12,y+h-20,head,th)
def lines(c,x,y,w,h,gap=22,top=40,box=False,th='sky'):
    yy=y+h-top
    while yy>y+8:
        if box: c.setStrokeColor(T(th)[0]); c.setLineWidth(.9); c.roundRect(x+12,yy+2,9,9,2); c.setStrokeColor(LINE); c.setLineWidth(.6); c.line(x+28,yy,x+w-12,yy)
        else: c.setStrokeColor(LINE); c.setLineWidth(.6); c.line(x+12,yy,x+w-12,yy)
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
def circles(c,x,y,n,r,gap,th):
    c.setStrokeColor(T(th)[0]); c.setLineWidth(1.1)
    for i in range(n): c.circle(x+i*gap,y,r)
DAYS=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
def product(cat,slug,ttl,short,long,tags,fn,themes=('coral','sky','lilac'),land=False):
    files=[]
    for th in themes:
        c,w,h=newc(cat,f'{slug}-{th}',land); fn(c,w,h,th); foot(c,w); c.save(); files.append(dict(label=th.title(),path=f'{cat}/{slug}-{th}.pdf'))
    MAN.append(dict(slug=slug,cat=cat,title=ttl,short=short,long=long,files=files,tags=tags))

def monthly(c,w,h,th):
    title(c,w,h,'Monthly Planner',th,'Month: ______________   Year: ______'); acc,soft,bg,dark=T(th)
    x0=M; gw=w-2*M-190; cw=gw/7; top=h-100
    for i,d in enumerate(['SUN','MON','TUE','WED','THU','FRI','SAT']): c.setFillColor(acc); c.setFont(SB,9); c.drawCentredString(x0+cw*i+cw/2,top,d)
    rh=(top-14-40)/6; c.setStrokeColor(soft)
    for r in range(6):
        for i in range(7): c.setFillColor(bg if (r+i)%2 else white); c.rect(x0+cw*i,top-14-rh*(r+1),cw,rh,fill=1)
    sx=x0+gw+14; sw=176; panel(c,sx,top-200,sw,214,th,'Goals'); lines(c,sx,top-200,sw,214,box=True,th=th)
    panel(c,sx,40,sw,top-250,th,'Notes'); lines(c,sx,40,sw,top-250)
product('planners','monthly-planner','Undated Monthly Planner','A month grid with goals and notes, in bright colors.','Write in any month and year. Big date boxes, a goals checklist and a notes column on one landscape page. Reuse it every month.',['planner','monthly'],monthly,land=True)
def meal(c,w,h,th):
    title(c,w,h,'Weekly Meal Planner',th,'Week of: ______________'); top=h-95
    table(c,M,top-470,w-2*M,470,['Day','Breakfast','Lunch','Dinner','Snacks'],[.16,.21,.21,.21,.21],th,DAYS,rh=63)
    cw=(w-2*M-14)/2; panel(c,M,40,cw,top-490-40,th,'Grocery list'); lines(c,M,40,cw,top-530,box=True,th=th)
    panel(c,M+cw+14,40,cw,top-490-40,th,'Prep notes'); lines(c,M+cw+14,40,cw,top-530)
product('planners','weekly-meal-planner','Weekly Meal Planner and Grocery List','Plan breakfast, lunch, dinner and snacks for 7 days.','Plan the week of meals, then write your shopping list on the same page. Saves money, time and the daily "what\'s for dinner?" question.',['meal planning','family'],meal)
def grocery(c,w,h,th):
    title(c,w,h,'Grocery List',th,'Store: ______________'); top=h-95; cw=(w-2*M-28)/3
    secs=['Fruit & veg','Dairy & eggs','Bakery','Meat & fish','Pantry','Frozen','Snacks','Drinks','Household']
    for i,s in enumerate(secs):
        x=M+(i%3)*(cw+14); hh=(top-40-28)/3; y=top-(i//3+1)*hh-(i//3)*14
        panel(c,x,y,cw,hh,th,s); lines(c,x,y,cw,hh,gap=20,box=True,th=th)
product('planners','grocery-list','Grocery Shopping List','A checklist sorted by store section.','Nine sections from fruit and veg to household supplies, with check boxes, so you get round the shop faster and forget nothing.',['shopping','family'],grocery)
def workout(c,w,h,th):
    title(c,w,h,'Workout Tracker',th,'Month: ______________'); top=h-95
    table(c,M,top-430,w-2*M,430,['Date','Workout','Sets × reps','Time','Energy'],[.14,.36,.2,.14,.16],th,rh=30)
    cw=(w-2*M-14)/2; panel(c,M,40,cw,top-450-40,th,'Goals this month'); lines(c,M,40,cw,top-490,box=True,th=th)
    panel(c,M+cw+14,40,cw,top-490,th,'Measurements'); 
    for i,s in enumerate(['Weight','Waist','Steps/day','Water/day']): c.setFont(SANS,9.5); c.setFillColor(INK); c.drawString(M+cw+28,top-480-25-i*22+0,s); c.setStrokeColor(LINE); c.line(M+cw+110,top-480-27-i*22,w-M-14,top-480-27-i*22)
product('planners','workout-tracker','Workout and Fitness Tracker','Log workouts, sets, time and energy for a month.','Track every session with sets, reps and time, set monthly fitness goals and note your measurements. Great for a New Year fitness reset.',['fitness','new year','trending'],workout)
def reading(c,w,h,th):
    title(c,w,h,'Reading Log',th,'Year: ______'); top=h-95
    table(c,M,40,w-2*M,top-40,['Title','Author','Started','Finished','Rating'],[.36,.24,.13,.13,.14],th,rh=30)
    acc=T(th)[0]
product('planners','reading-log','Reading Log','Track every book with dates and a rating.','A simple list to record each book you read: title, author, start and finish dates and your star rating. For kids, students and book clubs.',['reading','books'],reading)
def gratitude(c,w,h,th):
    title(c,w,h,'Gratitude Journal',th,'Date: ______________'); top=h-95; acc,soft,bg,dark=T(th)
    blocks=[('Today I am grateful for',130),('Something that made me smile',100),('A kind thing I did',90),('How I want to feel tomorrow',90),('Little wins',120)]
    y=top
    for t,hh in blocks: panel(c,M,y-hh,w-2*M,hh,th,t); lines(c,M,y-hh,w-2*M,hh); y-=hh+12
    label(c,M,y-14,'Mood today',th); circles(c,M+110,y-10,5,9,30,th)
product('planners','gratitude-journal','Daily Gratitude Journal Page','Five prompts for a calmer, happier day.','Gratitude, smiles, kind acts, tomorrow\'s intention and little wins, plus a mood check. Print a stack and keep them by your bed.',['self-care','journal','trending'],gratitude)
def goals(c,w,h,th):
    title(c,w,h,'Goal Planner',th); top=h-95; cw=(w-2*M-14)/2
    panel(c,M,top-90,w-2*M,90,th,'My goal'); lines(c,M,top-90,w-2*M,90,gap=24)
    panel(c,M,top-250,cw,150,th,'Why it matters'); lines(c,M,top-250,cw,150)
    panel(c,M+cw+14,top-250,cw,150,th,'Deadline & reward'); lines(c,M+cw+14,top-250,cw,150)
    panel(c,M,top-500,w-2*M,240,th,'Action steps'); lines(c,M,top-500,w-2*M,240,box=True,th=th)
    panel(c,M,40,w-2*M,top-520-40,th,'Progress')
    acc=T(th)[0]; c.setStrokeColor(acc)
    for i in range(10): c.roundRect(M+20+i*((w-2*M-40)/10),62,(w-2*M-40)/10-6,26,5); c.setFont(SANS,8); c.setFillColor(INK); c.drawCentredString(M+20+i*((w-2*M-40)/10)+((w-2*M-40)/10-6)/2,92,f'{(i+1)*10}%')
product('planners','goal-planner','Goal Planner','Turn one big goal into clear action steps.','Write the goal, why it matters, a deadline and reward, the action steps, and color the progress bar as you go. Perfect for New Year resolutions.',['goals','new year','trending'],goals)
def cleaning(c,w,h,th):
    title(c,w,h,'Cleaning Schedule',th,'Week of: ______________'); top=h-95
    rows=['Make beds','Dishes','Wipe kitchen','Laundry','Vacuum','Mop floors','Bathrooms','Dust surfaces','Take out trash','Change sheets','Water plants','Tidy entryway']
    table(c,M,40,w-2*M,top-40,['Task','Mon','Tue','Wed','Thu','Fri','Sat','Sun'],[.3]+[.1]*7,th,rows,rh=(top-66)/len(rows))
product('planners','cleaning-schedule','Weekly Cleaning Schedule','Twelve household tasks with a box for every day.','Tick off daily and weekly chores, share the load with the family and keep the house under control. Blank rows let you add your own tasks.',['home','cleaning'],cleaning)
def packing(c,w,h,th):
    title(c,w,h,'Travel Packing List',th,'Trip: ______________'); top=h-95; cw=(w-2*M-28)/3
    secs=[('Clothes',['Tops','Bottoms','Underwear','Socks','Pajamas','Jacket','Shoes']),('Toiletries',['Toothbrush','Toothpaste','Shampoo','Skincare','Deodorant','Medicines','Sunscreen']),('Documents',['Passport / ID','Tickets','Hotel booking','Cards & cash','Insurance','Copies of docs']),
          ('Tech',['Phone & charger','Power bank','Headphones','Adapter','Laptop']),('For kids',['Snacks','Toys','Books','Wipes','Spare clothes']),('Last minute',['Lock doors','Plants watered','Trash out','Lights off'])]
    for i,(s,items) in enumerate(secs):
        x=M+(i%3)*(cw+14); hh=(top-40-14)/2; y=top-(i//3+1)*hh-(i//3)*14; panel(c,x,y,cw,hh,th,s)
        for k,it in enumerate(items+['','','']):
            yy=y+hh-44-k*22
            if yy<y+10: break
            c.setStrokeColor(T(th)[0]); c.roundRect(x+12,yy,9,9,2); c.setFont(SANS,9.5); c.setFillColor(INK); c.drawString(x+28,yy+1,it); c.setStrokeColor(LINE); c.line(x+28,yy-3,x+cw-12,yy-3)
product('planners','travel-packing-list','Travel Packing List','Six sections so nothing gets left behind.','Clothes, toiletries, documents, tech, kids\' things and last-minute jobs, with spare lines for your own items. For holidays, business trips and road trips.',['travel','family'],packing)
def mood(c,w,h,th):
    title(c,w,h,'Year in Pixels: Mood Tracker',th,'Year: 2027'); top=h-100; acc,soft,bg,dark=T(th)
    cw=(w-2*M-40)/12; ch=(top-110)/31
    for m in range(12): c.setFont(SB,8.5); c.setFillColor(acc); c.drawCentredString(M+40+m*cw+cw/2,top,calendar.month_abbr[m+1].upper())
    for d in range(31):
        c.setFont(SANS,7.5); c.setFillColor(INK); c.drawRightString(M+32,top-14-(d+1)*ch+ch/2-3,str(d+1))
        for m in range(12):
            if d+1<=calendar.monthrange(2027,m+1)[1]: c.setStrokeColor(soft); c.setFillColor(white); c.rect(M+40+m*cw+2,top-14-(d+1)*ch+1,cw-4,ch-2,fill=1)
    keys=[('Amazing','#ffd23f'),('Happy','#06d6a0'),('Okay','#4cc9f0'),('Tired','#b8b8d1'),('Sad','#8d5ee0'),('Stressed','#ff6b6b')]
    for i,(k,col) in enumerate(keys):
        x=M+i*((w-2*M)/6); c.setFillColor(HexColor(col)); c.roundRect(x,48,18,14,3,fill=1,stroke=0); c.setFillColor(INK); c.setFont(SANS,9); c.drawString(x+24,51,k)
product('planners','mood-tracker-year-in-pixels','2027 Mood Tracker (Year in Pixels)','Color one square for every day of 2027.','Pick a color for your mood each day and watch the year fill up. A simple, beautiful way to notice patterns. Includes a six-color key.',['self-care','2027','trending'],mood)
def habit_water(c,w,h,th):
    title(c,w,h,'Water and Sleep Tracker',th,'Month: ______________'); top=h-100; acc,soft,bg,dark=T(th)
    label(c,M,top,'Glasses of water',th); label(c,M+330,top,'Hours of sleep',th)
    rh=(top-60)/31
    for d in range(31):
        y=top-18-(d+1)*rh+rh/2; c.setFont(SANS,8); c.setFillColor(INK); c.drawRightString(M+16,y-3,str(d+1))
        circles(c,M+30,y,8,min(rh/2-2,8),22,th)
        c.setStrokeColor(soft)
        for k in range(12): c.rect(M+330+k*16,y-min(rh/2-2,7),14,min(rh-4,14))
product('planners','water-and-sleep-tracker','Water and Sleep Tracker','Fill a glass for each drink and shade your sleep hours.','A month on one page: eight water circles and a 12-hour sleep bar for every day. Small habits, big difference.',['health','habits'],habit_water)
def selfcare(c,w,h,th):
    title(c,w,h,'Self-Care Checklist',th,'Week of: ______________'); top=h-95
    rows=['8 glasses of water','7+ hours of sleep','Move for 30 minutes','Eat a fruit or veg','Time outside','Read or learn','Talk to a friend','No screens before bed','Stretch or breathe','Something just for fun']
    table(c,M,top-420,w-2*M,420,['Habit','M','T','W','T','F','S','S'],[.37]+[.09]*7,th,rows,rh=39.4)
    panel(c,M,40,w-2*M,top-440-40,th,'This week I am proud of'); lines(c,M,40,w-2*M,top-480)
product('planners','self-care-checklist','Weekly Self-Care Checklist','Ten simple habits to look after yourself.','Water, sleep, movement, fresh air, friends and fun, with a box for each day and space to note what you\'re proud of.',['self-care','habits'],selfcare)
def project(c,w,h,th):
    title(c,w,h,'Project Planner',th,'Project: ______________'); top=h-95; cw=(w-2*M-14)/2
    for i,(t,hh) in enumerate([('Goal',90),('Deadline & budget',90)]): x=M+i*(cw+14); panel(c,x,top-hh,cw,hh,th,t); lines(c,x,top-hh,cw,hh)
    table(c,M,40,w-2*M,top-110-40,['Task','Owner','Due','Status'],[.5,.18,.14,.18],th,rh=27)
product('planners','project-planner','Project Planner','Goal, deadline, budget and a task list with owners.','Plan any project, from a home renovation to a school assignment or side business. Track each task with an owner, due date and status.',['work','productivity'],project)
def meeting(c,w,h,th):
    title(c,w,h,'Meeting Notes',th,'Date: ______________'); top=h-95; cw=(w-2*M-14)/2
    panel(c,M,top-70,cw,70,th,'Meeting'); lines(c,M,top-70,cw,70); panel(c,M+cw+14,top-70,cw,70,th,'Attendees'); lines(c,M+cw+14,top-70,cw,70)
    panel(c,M,top-400,w-2*M,318,th,'Notes'); lines(c,M,top-400,w-2*M,318)
    table(c,M,40,w-2*M,top-412-40,['Action item','Owner','Due'],[.6,.22,.18],th,rh=26)
product('planners','meeting-notes','Meeting Notes Template','Agenda, notes and action items with owners.','A clean page for any meeting: who was there, what was said and who does what by when.',['work','productivity'],meeting)
def birthdays(c,w,h,th):
    title(c,w,h,'Birthday Tracker',th,'Never miss one again'); top=h-95; acc,soft,bg,dark=T(th); cw=(w-2*M-28)/3; hh=(top-40-42)/4
    for m in range(12):
        x=M+(m%3)*(cw+14); y=top-(m//3+1)*hh-(m//3)*14; panel(c,x,y,cw,hh,th,calendar.month_name[m+1]); lines(c,x,y,cw,hh,gap=20)
product('planners','birthday-tracker','Birthday Tracker','All twelve months on one page for birthdays and anniversaries.','Write every family and friend birthday once, keep it on the fridge and never miss a card again. Pair it with our card maker.',['family','birthdays'],birthdays)
def baby(c,w,h,th):
    title(c,w,h,'Baby Feeding and Sleep Log',th,'Date: ______________'); top=h-95
    table(c,M,top-430,w-2*M,430,['Time','Feed (side / ml)','Nappy','Sleep','Notes'],[.13,.24,.15,.18,.3],th,rh=30)
    panel(c,M,40,w-2*M,top-450-40,th,'Questions for the doctor'); lines(c,M,40,w-2*M,top-490)
product('planners','baby-feeding-and-sleep-log','Baby Feeding and Sleep Log','Track feeds, nappies and naps for the day.','A simple daily log for new parents: feeding times and amounts, nappy changes, sleep and notes, plus space for questions for the doctor.',['baby','family'],baby)
def pet(c,w,h,th):
    title(c,w,h,'Pet Care Tracker',th,'Pet: ______________'); top=h-95
    table(c,M,top-330,w-2*M,330,['Task','Mon','Tue','Wed','Thu','Fri','Sat','Sun'],[.3]+[.1]*7,th,['Morning meal','Evening meal','Fresh water','Walk / play','Brush','Medicine','Litter / clean up','Treats'],rh=37.5)
    cw=(w-2*M-14)/2; panel(c,M,40,cw,top-350-40,th,'Vet & vaccines'); lines(c,M,40,cw,top-390); panel(c,M+cw+14,40,cw,top-390,th,'Notes'); lines(c,M+cw+14,40,cw,top-390)
product('planners','pet-care-tracker','Pet Care Tracker','Meals, walks, grooming and meds for the week.','Share pet duties with the whole family: a weekly chart for food, water, walks, brushing and medicine, plus vet notes.',['pets','family'],pet)
# study
def cornell(c,w,h,th):
    title(c,w,h,'Cornell Notes',th,'Subject: ____________  Date: ________'); top=h-95; acc,soft,bg,dark=T(th)
    panel(c,M,170,150,top-170,th,'Cues / questions'); lines(c,M,170,150,top-170)
    panel(c,M+160,170,w-2*M-160,top-170,th,'Notes'); lines(c,M+160,170,w-2*M-160,top-170)
    panel(c,M,40,w-2*M,118,th,'Summary'); lines(c,M,40,w-2*M,118)
product('study','cornell-notes','Cornell Notes Template','The proven note-taking layout: cues, notes and summary.','Take notes on the right, write key questions on the left, and summarise at the bottom. One of the most effective ways to study and revise.',['students','note taking'],cornell)
def grades(c,w,h,th):
    title(c,w,h,'Grade Tracker',th,'Term: ______________'); top=h-95
    table(c,M,40,w-2*M,top-40,['Subject','Assignment / test','Date','Score','Grade'],[.2,.38,.14,.14,.14],th,rh=28)
product('study','grade-tracker','Grade Tracker','Record every test and assignment score by subject.','See how you\'re doing in every subject, spot where to focus and celebrate improvement.',['students'],grades)
def vocab(c,w,h,th):
    title(c,w,h,'Vocabulary Log',th,'Subject: ______________'); top=h-95
    table(c,M,40,w-2*M,top-40,['New word','Meaning','Use it in a sentence'],[.22,.34,.44],th,rh=36)
product('study','vocabulary-log','Vocabulary Log','New word, meaning and a sentence to remember it.','Build your vocabulary for English, a new language or exams by writing each new word, its meaning and your own example sentence.',['students','language'],vocab)
def timetable(c,w,h,th):
    title(c,w,h,'Class Timetable',th,'Term: ______________'); top=h-95
    table(c,M,40,w-2*M,top-40,['Period','Mon','Tue','Wed','Thu','Fri','Sat'],[.13]+[.145]*6,th,['1','2','3','4','Break','5','6','7','8'],rh=(top-66)/9)
product('study','class-timetable','Class Timetable','A weekly school timetable for six days and eight periods.','Fill in subjects, rooms and teachers for each period. Works for school, college and coaching classes.',['students','school'],timetable,land=True)
def homework(c,w,h,th):
    title(c,w,h,'Homework Planner',th,'Week of: ______________'); top=h-95
    table(c,M,40,w-2*M,top-40,['Day','Subject','Homework','Due','Done'],[.14,.18,.44,.12,.12],th,[d for d in DAYS[:6] for _ in (0,1,2)],rh=(top-66)/18)
product('study','homework-planner','Weekly Homework Planner','Three homework slots per day, Monday to Saturday.','Write down every piece of homework with its due date and tick it off when it\'s done. Keeps school weeks calm and organised.',['students','school'],homework)
# finance
def nospend(c,w,h,th):
    title(c,w,h,'No-Spend Challenge',th,'Month: ______________'); top=h-95; acc,soft,bg,dark=T(th)
    c.setFont(SANS,10); c.setFillColor(INK); c.drawString(M,top,'Color a day when you spend nothing extra. How many can you get in a row?')
    cs=(w-2*M)/7
    for d in range(31):
        r,q=divmod(d,7); x=M+q*cs; y=top-30-(r+1)*cs*0.95
        c.setStrokeColor(acc); c.setLineWidth(1.4); c.circle(x+cs/2,y+cs*0.45,cs*0.38); c.setFont(SER,18); c.setFillColor(dark); c.drawCentredString(x+cs/2,y+cs*0.45-6,str(d+1))
    panel(c,M,40,w-2*M,110,th,'Money saved and what I will do with it'); lines(c,M,40,w-2*M,110)
product('finance','no-spend-challenge','No-Spend Challenge Tracker','Color each day you spend nothing extra.','A 31-day challenge to break spending habits. Color the circle on every no-spend day and note what you saved. A popular January reset.',['savings','new year','trending'],nospend)
def subs(c,w,h,th):
    title(c,w,h,'Subscription Tracker',th); top=h-95
    table(c,M,40,w-2*M,top-40,['Service','Cost','Billing date','Renews','Keep?'],[.34,.15,.17,.17,.17],th,['Streaming','Music','Phone plan','Internet','Cloud storage','Gym','Apps','News / magazines'],rh=30)
product('finance','subscription-tracker','Subscription Tracker','List every subscription, its cost and renewal date.','Streaming, apps, gym, cloud storage. Write them all down and decide which to keep. Most people find at least one to cancel.',['budget','savings'],subs)
def sinking(c,w,h,th):
    title(c,w,h,'Sinking Funds Tracker',th,'Year: ______'); top=h-95; acc,soft,bg,dark=T(th); cw=(w-2*M-14)/2; hh=(top-40-28)/3
    for i in range(6):
        x=M+(i%2)*(cw+14); y=top-(i//2+1)*hh-(i//2)*14; panel(c,x,y,cw,hh,th,'Fund: ______________')
        c.setFont(SANS,8.5); c.setFillColor(INK); c.drawString(x+12,y+hh-42,'Goal: ________   By: ________')
        for k in range(20): c.setStrokeColor(acc); c.circle(x+22+(k%10)*((cw-30)/10),y+hh-70-(k//10)*26,9)
product('finance','sinking-funds-tracker','Sinking Funds Tracker','Save for six goals at once, one circle at a time.','Set up funds for holidays, gifts, car repairs or festivals. Each fund has 20 circles to color as you save towards the goal.',['savings','budget'],sinking)
json.dump(MAN,open(f'{ROOT}/plan4.json','w')); print(len(MAN))
