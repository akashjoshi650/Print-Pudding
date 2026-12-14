import sys, json, os
sys.path.insert(0,'/root/site-gen'); from products import P, CATS, FEATURED
from PIL import Image
OLD={'thank-you-card','happy-birthday-card','merry-christmas-card','happy-new-year-2027-card','congratulations-card','happy-diwali-card'}
D=json.load(open('/root/pp/data/designs.json'))
NAMES={'tree':('christmas-tree-card','Christmas Tree Card','A glowing tree with colorful baubles, gifts and falling snow.'),
'wreath':('holly-wreath-christmas-card','Holly Wreath Christmas Card','A lush green wreath with red berries and a big bow.'),
'snowman':('snowman-christmas-card','Snowman Christmas Card','A cheerful snowman under a starry, snowy night sky.'),
'ornaments':('red-ornaments-christmas-card','Red Ornaments Christmas Card','Three bright baubles hanging on a festive red background.'),
'candycane':('candy-cane-christmas-card','Candy Cane Christmas Card','Striped candy canes, holly corners and a candy-stripe border.'),
'village':('snowy-village-christmas-card','Snowy Village Christmas Card','Little lit-up houses in the snow under a shining star.'),
'balloons':('birthday-balloons-card','Birthday Balloons Card','A bunch of bright balloons and confetti for any age.'),
'cake':('birthday-cake-card','Birthday Cake Card','A two-tier pink cake with candles on a bold blue confetti background.'),
'flowers':('thank-you-flowers-card','Thank You Flowers Card','A colorful bouquet that says thanks in the happiest way.'),
'fireworks':('new-year-2027-fireworks-card','New Year 2027 Fireworks Card','Fireworks bursting across the night sky to welcome 2027.'),
'diwali':('diwali-diyas-card','Diwali Diyas Card','A bright rangoli flower and three glowing diyas.'),
'congrats':('congratulations-trophy-card','Congratulations Trophy Card','A golden trophy and confetti for graduations, new jobs and big wins.'),
'hearts':('valentine-hearts-card','Valentine Hearts Card','A big heart surrounded by floating hearts on bold pink.')}
OCC={'christmas':'Christmas','birthday':'birthday','thank-you':'thank-you','new-year':'New Year','diwali':'Diwali','congratulations':'congratulations','valentine':"Valentine's Day"}

NAMES.update({'stars':('birthday-superstar-card','Birthday Superstar Card','A big star and a burst of confetti stars for a birthday superstar.'),
'anniversary':('anniversary-rings-card','Anniversary Rings Card','Two golden rings and a little heart on an elegant night-blue background.'),
'getwell':('get-well-soon-sunshine-card','Get Well Soon Sunshine Card','A smiling sun and fluffy clouds to brighten a recovery.'),
'newbaby':('new-baby-welcome-card','New Baby Welcome Card','A sweet pram, moon and stars to welcome a little one.'),
'graduation':('graduation-cap-card','Graduation Cap Card','A cap, diploma and confetti for the class of 2027.'),
'eid':('eid-mubarak-card','Eid Mubarak Card','A crescent moon, glowing lanterns and a golden mosque.'),
'holi':('happy-holi-colors-card','Happy Holi Colors Card','Bursts of pink, blue, yellow and green gulal for the festival of colors.'),
'rakhi':('raksha-bandhan-rakhi-card','Raksha Bandhan Rakhi Card','A bright flower rakhi on a red thread for brothers and sisters.'),
'mothers':('mothers-day-flowers-card','Mother\'s Day Flowers Card','Pink blooms and tiny hearts to say thank you, Mum.'),
'fathers':('fathers-day-card','Father\'s Day Card','A smart shirt and tie on a cool teal background for Dad.'),
'easter':('easter-eggs-card','Easter Eggs Card','Pastel painted eggs in the spring grass.'),
'halloween':('halloween-pumpkin-card','Halloween Pumpkin Card','A grinning jack-o\'-lantern under a full moon.')})

NAMES.update({'dino':('dinosaur-birthday-card','Dinosaur Birthday Card','A party-hat dino and balloons for a roar-some birthday.'),
'unicorn':('unicorn-birthday-card','Unicorn Birthday Card','A sleepy unicorn with a golden horn under a big rainbow.'),
'rocket':('space-rocket-birthday-card','Space Rocket Birthday Card','A rocket blasting past planets and stars for a little astronaut.'),
'kitty':('kitty-birthday-card','Kitty Birthday Card','A crowned ginger cat and floating hearts for a purr-fect birthday.'),
'puppy':('puppy-birthday-card','Puppy Birthday Card','A floppy-eared puppy with balloons and paw prints.'),
'panda':('panda-birthday-card','Panda Birthday Card','A party panda with confetti and bamboo leaves.'),
'donut':('sprinkle-donut-birthday-card','Sprinkle Donut Birthday Card','A giant pink donut with sprinkles and a birthday candle.'),
'icecream':('ice-cream-birthday-card','Ice Cream Birthday Card','A triple-scoop cone with a cherry on top.'),
'sea':('under-the-sea-birthday-card','Under the Sea Birthday Card','Bright fish, seaweed and a starfish in a deep blue ocean.'),
'rainbow':('rainbow-birthday-card','Rainbow Birthday Card','A six-color rainbow with smiling clouds and confetti.'),
'gingerbread':('gingerbread-man-christmas-card','Gingerbread Man Christmas Card','A cheerful gingerbread man with icing and gumdrop buttons.'),
'reindeer':('reindeer-christmas-card','Red-Nosed Reindeer Christmas Card','A reindeer with a glowing red nose on a snowy night.'),
'santahat':('santa-hat-christmas-card','Santa Hat Christmas Card','A big fluffy Santa hat with holly on festive green stripes.'),
'thanksgiving':('thanksgiving-pumpkin-card','Thanksgiving Pumpkin Card','A plump pumpkin among falling autumn leaves.'),
'hanukkah':('hanukkah-menorah-card','Hanukkah Menorah Card','A glowing golden menorah and Star of David on deep blue.'),
'lunarnewyear':('lunar-new-year-lanterns-card','Lunar New Year Lanterns Card','Red and gold lanterns for a lucky new year.'),
'stpatricks':('st-patricks-day-shamrock-card','St. Patrick\'s Day Shamrock Card','A big shamrock and gold coins for a lucky day.'),
'ganesh':('ganesh-chaturthi-modak-card','Ganesh Chaturthi Modak Card','Marigold torans and a plate of modaks for Ganpati.'),
'navratri':('navratri-dandiya-card','Navratri Dandiya Card','Dandiya sticks and a bright mandala for nine nights of garba.'),
'sankranti':('makar-sankranti-kites-card','Makar Sankranti Kites Card','Colorful kites flying high in a sunny sky.'),
'ramadan':('ramadan-kareem-card','Ramadan Kareem Card','A golden crescent, lanterns and a mosque skyline.'),
'wedding':('wedding-cake-card','Wedding Cake Card','A three-tier wedding cake with hearts and greenery.'),
'friendship':('best-friends-card','Best Friends Card','Two happy buddies and a heart for your favorite person.'),
'goodluck':('good-luck-shooting-star-card','Good Luck Shooting Star Card','A golden shooting star for exams, interviews and big days.')})
OCC.update({'anniversary':'anniversary','get-well':'get-well-soon','new-baby':'new baby','graduation':'graduation','eid':'Eid','holi':'Holi','rakhi':'Raksha Bandhan','mothers-day':"Mother's Day",'fathers-day':"Father's Day",'easter':'Easter','halloween':'Halloween'})
prods=[]
for p in P:
    if p[0] in OLD: continue
    prods.append(dict(slug=p[0],cat=p[1],title=p[2],short=p[3],long=p[4],files=[dict(label=l,path=r) for l,r in p[5]],tags=p[6]))
cards=[]
for k,(slug,title,short) in NAMES.items():
    d=D[k]
    cards.append(dict(slug=slug,cat='cards',title=title,short=short,design=k,
      long=f"{short} Print it as a fold-in-half card (5.5 × 8.5 inches when folded) with lined space inside to write your message, or personalise it online first: add your own greeting, message and name, then download or print.",
      files=[dict(label='Download printable PDF',path=f'cards/{slug}.pdf')],tags=[d['occ'],'greeting card','personalised']))
# put cards first in the cards category, gift tags last
gt=[p for p in prods if p['slug']=='gift-tags']; prods=[p for p in prods if p['slug']!='gift-tags']
prods=prods+cards+gt
seen={p['slug'] for p in prods}
for fn in ['/root/gen4/out/kids4.json','/root/gen4/out/plan4.json']:
    for q in json.load(open(fn)):
        assert q['slug'] not in seen,q['slug']; seen.add(q['slug']); prods.append(q)
for p in prods:
    im=Image.open(f"/root/pp/public/img/{p['slug']}.webp"); p['w'],p['h']=im.size
cats=[dict(slug=c[0],name=c[1],desc=c[2],color=c[3]) for c in CATS]
cats[[c['slug'] for c in cats].index('cards')].update(name='Cards & gift tags',desc='Vibrant cards for birthdays, Christmas, Diwali, Eid, Holi, Rakhi, weddings and more. Personalise them online or print and write.')
feat=['christmas-tree-card','morning-routine-chart','2027-wall-calendar','birthday-balloons-card','winter-new-year-activity-pack','monthly-budget-planner','new-year-2027-fireworks-card','daily-planner']
json.dump(dict(products=prods,cats=cats,featured=feat),open('/root/pp/data/catalog.json','w'),indent=0)
print(len(prods))
