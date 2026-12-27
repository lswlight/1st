import re,json,subprocess,os,sys
STYLE="Korean webtoon-style digital illustration, clean confident line art, soft cel shading, warm natural colors, 16:9 landscape frame, present-day South Korea, modern and tidy, nothing old or shabby. No readable text anywhere, no letters, no numbers, no logos, no brand marks, no watermarks."
HANDS="Every person has exactly two arms and two hands with five fingers each. NO beauty mark or mole anywhere on any face."
PLAIN="Plain undecorated fabrics (no jewelry, no sequins, no embroidery, no gold trim). All boxes, bags, products, price cards and clothes are plain, with no store name, no logo and no store or delivery-company colors. No ribbons and no gift wrapping. No objects, patterns or props that are not described here."
NAME={'S':'C1','B':'C2','J':'C3','G':'C4','K':'C9','Y':'C10'}
LOOK={'S':'SEO-YEON: exactly the woman in reference sheet C1 — a 36-year-old Korean woman, dark brown chin-length bob hair tucked behind both ears, no bangs, no glasses, a soft oval face with gentle eyes, slim build.',
'B':'HA-YUL: exactly the toddler boy in reference sheet C2 — a Korean toddler boy about two years old, very short soft black hair, round cheeks, small chubby toddler body with short legs; standing, the top of his head reaches only the middle of an adult\'s thigh.',
'J':'JUN-HO: exactly the man in reference sheet C3 — a 38-year-old Korean man, short neat black hair parted at the side, black rectangular thin-framed glasses, clean-shaven, a long gentle face, average build.',
'G':'MOTHER: exactly the woman in reference sheet C4 — Seo-yeon\'s mother, a 64-year-old Korean woman, short softly permed gray hair, no glasses, a round warm face, small sturdy build.',
'K':'COURIER: exactly the man in reference sheet C9 — a Korean parcel courier in his 40s, short black hair under a plain dark gray cap, no glasses, a square cheerful face, strong build.',
'Y':'OTHER MOTHER: exactly the woman in reference sheet C10 — a 33-year-old Korean woman, long wavy light-brown hair down to her chest, no glasses, a slim face; she does not resemble Seo-yeon.'}
BACKL={'S':'SEO-YEON is seen from behind or over the shoulder: a slim Korean woman with dark brown chin-length bob hair tucked behind her ears.','J':'JUN-HO is seen from behind: a Korean man of average build with short neat black hair; only the thin arms of his black rectangular-framed glasses show over his ears.','B':'HA-YUL is seen from behind: a small toddler boy with very short soft black hair.','Y':'THE OTHER MOTHER is seen over the shoulder: a slim Korean woman with long wavy light-brown hair.'}
WEAR={'S':{'h':'Seo-yeon wears a plain sage-green knit cardigan over a white T-shirt and long gray lounge pants.','hs':'Seo-yeon wears a plain sage-green short-sleeved T-shirt and long loose gray cotton pants.',
'wc':'Seo-yeon wears a plain cream short padded jacket over a sage-green sweater, dark blue jeans and white sneakers.','sp':'Seo-yeon wears a plain light-khaki spring jacket over a white T-shirt, dark blue jeans and white sneakers.',
'so':'Seo-yeon wears a plain white short-sleeved cotton shirt, dark blue jeans and white sneakers.','au':'Seo-yeon wears a plain sage-green long-sleeved cotton shirt with the sleeves rolled to the elbows, and dark blue jeans.',
'be':'Seo-yeon wears a plain white short-sleeved cotton shirt and long loose sage-green cotton pants.','of':'Seo-yeon wears a plain gray wool coat over a white blouse and black trousers.','of3':'Seo-yeon wears a plain white blouse and black trousers.','of2':'Seo-yeon wears a plain dark gray wool coat over a white blouse, black trousers and black low shoes.'},
'B':{'w':'Ha-yul wears a plain soft-orange long-sleeved sweatshirt and gray leggings.','o':'Ha-yul wears a plain soft-orange zip-up jacket, gray leggings and tiny white sneakers.','k':'Ha-yul wears a plain soft-orange zip-up jacket, gray leggings, tiny white sneakers and a tiny plain orange backpack on both shoulders.','p':'Ha-yul wears plain pale-orange pajamas.','s':'Ha-yul wears a plain soft-orange short-sleeved T-shirt and gray shorts.','be':'Ha-yul wears a plain soft-orange short-sleeved T-shirt, gray shorts and a plain white sun hat.'},
'J':{'h':'Jun-ho wears a plain navy sweatshirt and gray lounge pants.','h2':'Jun-ho wears a plain navy short-sleeved T-shirt and gray lounge pants.','w':'Jun-ho wears a plain light-blue button shirt and charcoal trousers.','o':'Jun-ho wears a plain navy padded jacket, beige trousers and white sneakers.','be':'Jun-ho wears a plain navy short-sleeved T-shirt and beige shorts.'},
'G':{'s':'The mother wears a plain lavender short-sleeved blouse and gray trousers.','a':'The mother wears a plain lavender knit cardigan over a white blouse and gray trousers.'},
'K':{'s':'The courier wears a plain dark gray work vest over a long-sleeved light-gray shirt and black trousers.','a':'The courier wears a plain dark gray work vest over a long-sleeved light-gray shirt and black trousers.'},
'Y':{'w':'The other mother wears a plain camel wool coat over a white sweater and black trousers.'}}
SLV={'h':'the sleeves of a plain sage-green knit cardigan','hs':'bare forearms without sleeves','wc':'the sleeves of a plain cream padded jacket','sp':'the sleeves of a plain light-khaki spring jacket','so':'bare forearms without sleeves','au':'plain sage-green sleeves rolled to the elbows'}
SEA={'jan24':('January','January 2024. Outside: bare leafless trees, cold midwinter air, no snow on the ground'),
'jan26':('January','January 2026. Outside: bare leafless trees, cold midwinter air, no snow on the ground'),'feb26':('February','February 2026. Outside: bare leafless trees, cold late-winter air, no snow on the ground'),
'mar26':('March','March 2026. Outside: bare branches with the first tiny buds, chilly early-spring air'),'apr26':('April','April 2026. Outside: trees with small fresh pale-green leaves, mild spring air'),
'may26':('May','May 2026. Outside: trees full of fresh light-green leaves, mild late-spring air'),'jun26':('June','June 2026. Outside: full green leaves, warm early-summer air'),
'jul26':('July','July 2026. Outside: thick deep-green leaves, hot humid midsummer air'),'aug26':('August','August 2026. Outside: thick deep-green leaves, hot midsummer air'),
'sep26':('September','September 2026. Outside: green leaves just starting to turn, mild early-autumn air'),'oct26':('October','October 2026. Outside: trees with yellow and red autumn leaves, cool air'),
'nov26':('November','November 2026. Outside: trees mostly bare with a few brown leaves left, chilly late-autumn air'),'dec26':('December','December 2026. Outside: bare leafless trees, cold winter air, no snow on the ground'),
'jan27':('January','January 2027. Outside: bare leafless trees, cold midwinter air, no snow on the ground')}
TIME={'night':('night','at night, the sky black, lamps on'),'eve':('evening','evening, the sky already dark blue, lamps on'),'dawn':('night','before dawn, about five in the morning, still dark, one lamp on'),'am':('morning','morning daylight (daytime, no sunset)'),'day':('day','daytime light (daytime, no sunset)'),'late':('afternoon','late afternoon, low warm sunlight'),
'rain':('night','at night, the sky black, heavy monsoon rain falling, lamps on'),'rainday':('day','a rainy daytime (daytime, no sunset), soft gray light, steady monsoon rain falling')}
LAY="ROOM LAYOUT (always the same, never mirror): one living-dining room of a modest modern Korean apartment; one large balcony window with plain white curtains is on the RIGHT wall and a plain beige fabric sofa stands in front of it; the LEFT wall is plain white; the white kitchen with one plain white two-door fridge is at the BACK, one light-wood rectangular dining table with four matching chairs and one white high chair stands in front of the kitchen and it is the only table in the home; a pale gray play mat lies in the middle of the light wood floor; the closed white door of the baby's room is at the back LEFT corner."
HP="HOME PROPS: no picture frames, no plants, no clocks, no television and no decorations."
HIN="Place: Camera is INSIDE Seo-yeon's apartment home, "
TB="The light-wood rectangular dining table in reference sheet C5 is the only table in the home."
STORE="STORE LAYOUT (always the same, never mirror): the inside of a large clean warehouse-style membership store: a high white ceiling with plain steel beams and bright white lights, a smooth gray concrete floor, one very wide aisle running away from the camera, tall plain steel racks on BOTH sides with goods on wooden pallets, small blank yellow price cards on metal stands; no signs, no banners, no company colors."
SOUT="STORE LAYOUT, outside (always the same): a wide open flat parking lot in front of a large plain light-gray warehouse-style store building with one wide entrance and a blank wall above it; no sign, no company colors."
CAR="CAR (always the same): Seo-yeon's car is a plain light-gray Korean compact SUV with five doors and a blank license plate; left-hand drive; one plain dark gray child seat is fixed in the back seat."
CITY='The city is an ordinary mid-size city near Seoul with apartment blocks; no famous landmark is visible, no N Seoul Tower.'
FR="YEAR CALENDAR (always the same): one landscape white sheet with an empty flat grid of exactly 3 rows x 4 columns, one box for each month, held by two plain round gray magnets on the LEFT fridge door. MONTH CALENDAR (always the same): one white sheet with an empty flat grid of exactly 5 rows x 7 columns, held by two plain round gray magnets on the RIGHT fridge door."
CORR="a clean modern Korean apartment corridor with pale gray walls and a light stone-tile floor"
P={'home':('C5',HIN+'the living-dining room. '+LAY+' '+HP),'homedark':('C5',HIN+'the living-dining room with the main lights off. '+LAY+' '+HP),
'homefloor':(0,HIN+'close to the light wood floor of the living room; only a small part of the floor and one plain white wall is visible. The play mat, the window and the furniture are outside the frame. '+HP),
'homenear':('C5',HIN+'close to her in the living room; only a plain white wall and one corner of the plain beige sofa are visible, softly out of focus. The window, the table and the fridge are outside the frame. '+HP),
'hometable':('C5',HIN+'close to the dining table. '+TB+' The kitchen side or a plain white wall is softly out of focus behind it; the balcony window is outside the frame. '+HP),
'kitfloor':('C5',HIN+'on the light wood floor of the kitchen, in front of a row of plain white lower cabinets. '+HP),'kitchen':('C5',HIN+'at the plain white kitchen counter. '+HP),
'fridge':('C5',HIN+'in front of the plain white two-door fridge in the kitchen; nothing else is on the fridge. '+FR+' '+HP),
'baby':(0,"Place: Camera is INSIDE Ha-yul's small bedroom: one low white toddler bed with plain cream bedding against a plain white wall, thick closed cream curtains, a light wood floor; nothing on the walls, no toys."),
'babydoor':('C5',HIN+"at the plain white door of the baby's room at the back LEFT corner of the living room; plain white wall on both sides, light wood floor. "+HP),
'bed':(0,"Place: Camera is INSIDE Seo-yeon and Jun-ho's small bedroom: one low double bed with plain light-gray bedding, one small white bedside drawer, plain white walls, closed thick gray curtains; nothing on the walls."),
'homehall':(0,"Place: Camera is INSIDE the front-door hallway of Seo-yeon's apartment home: plain white walls, a light stone-tile floor, one low plain white shoe cabinet and one dark gray steel front door."),
'frontdoor':(0,"Place: set at an open dark gray steel apartment front door; outside it is "+CORR+"; blank door plate."),
'store':('C6','Place: Camera is INSIDE the warehouse store. '+STORE),'storedesk':(0,'Place: Camera is INSIDE the entrance area of the warehouse store, at one plain light-gray membership counter with a blank wall behind it. STORE CLERK: a Korean woman in her 40s with black hair in a low bun, a plain gray polo shirt, no name tag.'),
'storedesk2':(0,'Place: Camera is INSIDE the front area of the warehouse store, near one long plain light-gray customer service counter with a blank white wall behind it, a smooth gray concrete floor and bright white lights.'),
'storelot':('C6','Place: set in the parking lot of the warehouse store. '+SOUT),
'studio':(0,'Place: Camera is INSIDE a small home filming studio: one plain pale-blue wall, one small white table and two soft white lights.'),
'street':(0,'Place: set on a neat neighborhood sidewalk with low modern buildings and blank shop signs.'),'alley':(0,'Place: set in a quiet neighborhood pocket park with one wooden bench under a large leafy tree.'),
'path':(0,'Place: set on a tree-lined walking path inside an apartment complex.'),'busstop':(0,'Place: set at a plain modern glass bus stop on a city road; blank panels.'),
'daycare':(0,'Place: set in front of a small modern one-story daycare center with a cream-colored wall, a low white gate and a blank sign; one plain wooden bench stands beside the gate.'),
'classroom':(0,'Place: Camera is INSIDE a small modern training room with white walls, white desks and a blank white board.'),'classroom2':(0,'Place: Camera is INSIDE a modern lecture room with white walls, rows of gray chairs and a blank white board.'),
'clinic':(0,'Place: Camera is INSIDE the waiting room of a small modern Korean pediatric clinic with white walls and a pale-green bench; blank signs.'),
'office':(0,'Place: Camera is INSIDE a modern office with white walls and gray desks.'),
'carin':('C7',"Place: Camera is INSIDE Seo-yeon's car. "+CAR+' Plain dark gray dashboard and seats; the steering wheel is on the LEFT side of the car.'),
'courier':(0,'Place: Camera is INSIDE a small tidy local parcel agency: one plain gray counter, white walls, plain metal shelves. AGENCY CHIEF: a Korean man in his late 50s with thin short gray hair, no glasses, a round tanned face, a plain dark green work jacket.'),
'bigware':(0,'Place: Camera is INSIDE a very large bright modern warehouse with a smooth gray concrete floor and a high white ceiling; blank signs.'),
'darktable':(0,'Place: set on one wide plain dark gray tabletop in a dim studio space; nothing else.'),
'plainshelf':(0,'Place: set in a plain light-gray studio space with one long white counter; nothing else.'),
'sellers':(0,'Place: set in three separate small modern rooms shown side by side, divided by plain white walls, each with one small desk and one lamp.'),
'crowdphones':(0,'Place: set in a wide modern Korean subway station concourse with blank signs and a light stone floor.'),
'otherroom':(0,"Place: Camera is INSIDE a customer's ordinary modern apartment room, close to one plain white table."),'otherbaby':(0,"Place: Camera is INSIDE another family's ordinary modern living room with white walls, a gray sofa and one low white table."),
'otherdoor':(0,"Place: set in front of a customer's closed dark gray steel front door in "+CORR+'; blank door plate.'),
'beach':(0,'Place: set on a wide clean sandy beach on the east coast of Korea with calm blue sea; no signs, no buildings close by.')}
INDOOR=set(P)-{'storelot','street','alley','path','busstop','daycare','beach'}
PROP={'SHIPPING BOX':'SHIPPING BOX: a plain brown corrugated cardboard box, sealed only with clear tape when it is ready to ship, plain and blank on every side; a shipping label, only when one is described, is one small completely blank white sticker.','SNACK BOX':'SNACK BOX (always the same as in reference sheet C8): one plain pale-yellow carton about the size of a shoebox standing upright, with a blank front.',
'GIFT SET':'GIFT SET (always the same as in reference sheet C8): one flat wide plain burgundy box about the size of a briefcase with a plain burgundy handle on top and a blank lid.','SAUCE BOTTLE':'SAUCE BOTTLE (always the same as in reference sheet C8): one clear glass bottle of red sauce with a plain white lid and no label.',
'NOTEBOOK':'NOTEBOOK (always the same as in reference sheet C8): one thick notebook with a plain dark green cover.','VIDEO PRESENTER':'VIDEO PRESENTER: exactly the man in reference sheet C11 — a Korean man in his mid 30s with wavy black hair combed back, no glasses, a tanned slim face with a wide smile, a plain bright-white shirt; he is an invented person and does not resemble any real person.'}
BANK='Korean banknotes are plain yellow 50,000-won notes stacked together, seen from a little distance, never one single note filling the frame.'
END1='Never hold the phone by fingertips at its bottom edge; the phone never floats in front of the body; only ONE phone in the image.'
BACK='PHONE SHOT: front view of HIS/HER face; the phone is held upright in ONE hand at chest height, the screen faces the person looking at it, the viewer sees only the plain dark back of the phone, four fingers wrapped around the back and the thumb on the side edge. '+END1
OVER='PHONE SHOT: over-the-shoulder view from behind and slightly above her; the phone is held upright in ONE hand at chest height about 30 cm from her face, the screen facing HER eyes and tilted toward her, four fingers wrapped around the back and the thumb on the side edge, so the viewer sees the screen over her shoulder. '+END1
FP='PHONE SHOT: first-person top-down view; her hands hold the phone naturally from the sides, the screen faces the viewer, and no finger covers the center of the screen. '+END1
TAP='PHONE SHOT: first-person top-down view; her LEFT hand holds the phone from its left side with the thumb resting on the side edge, her right index finger is the only finger near the screen, and the screen faces the viewer. '+END1
TWO='PHONE SHOT: first-person top-down view; both hands hold the phone from its two sides, only the two thumbs are above the glass, and the screen faces the viewer. '+END1
STATE={'001':'The LEFT wall and everything along it are outside the frame; there is no slide in the room.','075':'There is no slide inside the living room; the one small plain white-and-gray indoor slide stands outside on the balcony, seen through the window glass.',
'115':'Plain cartons are piled high along the LEFT wall. There is no slide in the room.','176':'The LEFT wall and everything along it are outside the frame; there is no slide in the room.','210':'There are no cartons in the room. The slide is the one small plain white-and-gray indoor slide.','222':'There are no cartons in the room. A small plain white-and-gray indoor slide stands on the play mat next to the LEFT wall.',
'234':'The one small plain white-and-gray indoor slide stands in its usual place on the play mat, in front of the imagined wall of boxes.'}
def head(c):return LOOK[c].split(' — ')[0].split(':')[0]+': '+LOOK[c].split(' — ')[1]
CS='Character sheet on a plain white background: ONE Korean {} shown full body from the front, from the side, and one large face close-up. '
sheets=[('C1','서연 시트',CS.format('woman')+head('S')+' '+WEAR['S']['h']+' She wears exactly the same clothes in every view. Kind, slightly tired but bright expression.'),
('C2','하율 시트',CS.format('toddler boy')+head('B')+' '+WEAR['B']['w']+' Curious, happy expression.'),('C3','준호 시트',CS.format('man')+head('J')+' '+WEAR['J']['h']+' He wears exactly the same clothes in every view. Calm, thoughtful expression.'),
('C4','친정어머니 시트',CS.format('woman')+head('G')+' '+WEAR['G']['a']+' Warm, proud expression.'),
('C5','집 시트','Place sheet, two views side by side with clear space between them, in daylight: a wide view of the whole living-dining room, and the front of the fridge seen straight on. Each view simply ends at its own edge, with no black outline and no drawn border around it. '+LAY+' A small plain white-and-gray indoor slide stands on the play mat next to the LEFT wall. '+FR+' Neither calendar has a header row; the month grid has exactly 5 rows from top to bottom, 35 equal boxes in all. '+HP+' No people.'),
('C6','매장 시트','Place sheet, two wide views side by side with clear space between them: the inside of the store and the parking lot outside. '+STORE+' '+SOUT+' There are no trees, no bushes and no plants anywhere, only the building, the plain gray pavement and a few plain parked cars. Every shopping cart is plain gray metal with a plain gray handle. Price cards are plain yellow with no red strip. There is nothing red in either view. No people.'),
('C7','차 시트','Object sheet on a plain light background, three views side by side with clear space between them: the car from the front corner, the car from the rear corner with the trunk open and empty, and the inside seen from the passenger side. '+CAR+' No people.'),
('C8','물건 시트','Object sheet on a plain light background, five separate objects in one row with clear space between them. '+' '.join(PROP[k].replace(' (always the same as in reference sheet C8)','') for k in('SNACK BOX','GIFT SET','SAUCE BOTTLE','NOTEBOOK','SHIPPING BOX'))+' No people.'),
('C9','택배 기사 시트',CS.format('man')+head('K')+' '+WEAR['K']['a']+' Cheerful expression.'),('C10','어린이집 엄마 시트',CS.format('woman')+head('Y').replace('; she does not resemble Seo-yeon','')+' '+WEAR['Y']['w']+' Friendly, slightly shy expression.'),
('C11','영상 속 남자 시트',CS.format('man')+PROP['VIDEO PRESENTER'].replace('exactly the man in reference sheet C11 — ','')+' Black trousers. Overly confident expression.')]
SG=' Season-neutral reference sheet: no snow, no leaves, no seasonal decorations.'
src=[];ch=None
for l in open('../v5/doc.md'):
    m=re.match(r'### (.*)',l)
    if m:ch=m[1].strip()
    m=re.match(r'(\d+)\\\. \[(그림|그래픽)\] (.*)',l)
    if m:src.append([int(m[1]),ch,'P' if m[2]=='그림' else 'G',m[3].strip(),'']);continue
    m=re.match(r'\((화면|별도|패널)(.*)\)\s*$',l)
    if m and src and src[-1][0]<290 and ch.startswith(('오프닝','1장','2장','3장','4장','5장','6장','7장','8장')) and '1장 표기' not in l:src[-1][4]=l.strip()[1:-1]
for s in src:
    if s[0]==254:s[2]='G'
DUR={int(k):v for k,v in json.load(open('dur.json')).items()}
J=[{'id':a,'refs':[],'prompt':STYLE+' '+c+' '+(PLAIN+' '+HANDS if 'Character' in c else PLAIN)+(SG if 'Character' not in c else '')} for a,_,c in sheets];cards=[]
L=sorted((l.rstrip('\n') for f in '123' for l in open(f'cuts{f}.txt')),key=lambda x:x.split('|')[0])
for l in L:
    a=l.split('|');cid,cast,sea,tm,pl,shot,act=a[:7];fl=a[7] if len(a)>7 else '';n=int(cid[:3])
    cast=[] if cast=='-' else [x.split(':') for x in cast.split(',')];raw=act;V='V' in fl;H='H' in fl;NP='No people' in act;crowd='crowd is the subject' in act
    pb=[]
    if '[PH:back]' in act:act=act.replace('[PH:back]','').strip();pb.append(BACK.replace('HIS/HER','his' if cast[0][0]=='J' else 'her'))
    act=act.replace('[PH:over]',OVER).replace('[PH:fp]',FP).replace('[PH:tap]',TAP).replace('[PH:two]',TWO)
    refs=[] if H else [NAME[c] for c,_ in cast]
    if 'VIDEO PRESENTER' in act:refs.append('C11')
    if P[pl][0]:refs.append(P[pl][0])
    if ' car' in act and pl=='storelot':refs.append('C7')
    tk=[k for k in PROP if re.search(k+('(S|ES)?')+r'\b',act)]
    if any(k in tk for k in('SNACK BOX','GIFT SET','SAUCE BOTTLE','NOTEBOOK')):refs.append('C8')
    t=[STYLE.replace('present-day South Korea',f'South Korea in the year 20{sea[3:]}'),f'Camera: {shot}.',act]+pb+[PROP[k] for k in tk]
    if 'banknote' in act:t.append(BANK)
    for c,w in cast:
        if H:t.append(f"Only Seo-yeon's hands and {SLV[w]} are visible; her face is outside the frame.");continue
        t+=[(BACKL if V else LOOK)[c].replace('36-year-old','34-year-old' if sea=='jan24' else '36-year-old').replace('about two years old','about eighteen months old' if sea in('jan26','feb26','mar26','apr26') else 'about two years old'),WEAR[c][w]]
    if pl in('hometable','home') and [c for c,_ in cast][:2] in(['S','J'],['J','S']) and (int(cid[:3])>=153 or n==12) and n not in(162,199):t.append('Seo-yeon is on the LEFT side of the frame and Jun-ho is on the RIGHT side.')
    if not NP and not crowd and 'B' not in fl:t.append('Only the people or hands described here appear; nobody else.')
    pt=P[pl][1]
    if pl in('home','homedark'):
        d=TIME[tm][0] in('night','evening')
        pt=pt.replace('one living-dining room of','one living-dining room, '+('almost dark, ' if pl=='homedark' else 'softly lit by one warm lamp, ' if d else 'lit by soft gray rainy daylight, ' if tm=='rainday' else 'bright with daylight, ')+'of')
        full='LEFT wall' in raw
        lw={'jan26':0,'feb26':0,'mar26':0,'apr26':0,'may26':2,'jun26':1,'jul26':1,'aug26':1,'sep26':3,'oct26':1,'nov26':0,'dec26':0,'jan27':0}[sea]
        if n in(208,209):lw=1
        slide='A small plain white-and-gray indoor slide stands on the play mat next to the LEFT wall.' if lw==0 else 'There is no slide in the room.'
        st={0:'The LEFT wall is bare and white.',1:'A low pile of plain cartons stands along the LEFT wall.',2:'Plain cartons are piled high along the LEFT wall.',3:'GIFT SETS and plain cartons are piled along the LEFT wall.'}[lw]
        if raw.count('slide'):slide=slide
        pt+=' ROOM STATE: '+(STATE.get(cid) or ('' if full else st+' ')+slide)
        if lw==3 and not full and cid not in STATE:
            if 'C8' not in refs:refs.append('C8')
            if 'GIFT SET' not in tk:pt+=' '+PROP['GIFT SET']
    if pl=='fridge' :
        yr,mo=FR.split(' MONTH CALENDAR');mo='MONTH CALENDAR'+mo
        yes='YEAR CALENDAR' in shot+act;assert yes!=('MONTH CALENDAR' in shot+act),cid
        pt=pt.replace(FR,(yr if yes else mo)+f" Only the {'LEFT' if yes else 'RIGHT'} fridge door is in the frame.")
    if pl=='carin':pt+=' The car is parked with the engine off.' if 'P' in fl else ' The car is moving, Seo-yeon wears her seatbelt and no phone is visible.'
    if pl=='storelot' and 'C7' in refs:pt+=' '+CAR
    if NP or not cast:pt=pt.replace(' Shoppers use large plain metal carts.','')
    t.append(pt)
    if P[pl][0]=='C5' and TIME[tm][0] in('night','evening'):t.append('Do not copy the daylight of the reference sheet; this scene is after dark.')
    if pl not in INDOOR and pl!='beach':t.append(CITY)
    st=SEA[sea][1]
    if pl in INDOOR:st=st.replace('Outside:','Outside the car windows:' if pl=='carin' else 'Outside, visible only through the open dock doors:' if n==184 else 'Outside, not visible in this indoor shot:' if pl not in('home','homedark') else 'Outside the window:')
    t.append(f'SEASON: {st}; {TIME[tm][1]}.')
    if 'T' in fl:t.append('Keep the top 15% of the frame calm and simple (plain sky) for small graphics added later; no head, face or main object enters the top 15%.')
    t.append('Keep the bottom 15% of the frame plain for subtitles.')
    if 'O' in fl:t.append('Text will be added later by hand: the paper or screen surface is flat, evenly lit and has no letters or numbers, only the empty shapes described here, and no finger covers its center.')
    ob=[r for r in refs if r in('C5','C6','C7')];cr=[r for r in refs if r in('C1','C2','C3','C4','C9','C10','C11')]
    if ob:t.append(f"Use reference sheet {' and '.join(ob)} only for the look and layout of the place or car; this is a new composition with its own camera angle and framing as described above; do not copy the reference composition.")
    if 'C8' in refs:t.append('Use reference sheet C8 only for the look of the products named here; do not copy its row of objects.')
    if V and 'C11' in cr:t.append('Use reference sheet C11 only for the face and hair of the man on the phone screen; his face looks straight ahead.');cr.remove('C11')
    if cr:t.append(f"Use reference sheet {', '.join(cr)} only for "+('hair and body shape in this back or over-the-shoulder view; do not turn the face toward the camera; ' if V else 'faces, hair and body shape; ')+'the pose, clothes and framing are new as described here.')
    if not any(c=='S' for c,_ in cast) and not NP and 'Seo-yeon is not' not in raw and 'not Seo-yeon' not in raw and 'is Seo-yeon' not in raw:t.append('Seo-yeon is not in this image.')
    if re.search(r'(?<!hand )\bcart\b',raw):t.append('The shopping cart is plain gray metal with a plain gray handle.')
    t.append('The picture fills the whole 16:9 frame from edge to edge, with no border, no outline around the picture and no white margin.')
    t.append(PLAIN+('' if NP else ' '+HANDS))
    pr=re.sub(r'\.\.','.',' '.join(t));refs=list(dict.fromkeys(refs))
    J.append({'id':cid,'refs':refs,'prompt':pr,'month':SEA[sea][0],'time':TIME[tm][0],**({'overlay':True} if 'O' in fl else {}),**({'crowd':True} if crowd else {})})
    cards.append((cid,sea,tm,pl,cast,fl,shot,refs,raw))
assert sorted({int(c[0][:3]) for c in cards})==[s[0] for s in src if s[2]=='P'],set(s[0] for s in src if s[2]=='P')^{int(c[0][:3]) for c in cards}
json.dump(J,open('cuts.json','w'),ensure_ascii=False,indent=1)
need=[]
for x in ['C3=black rectangular','C5=HOME PROPS','C6=STORE LAYOUT','C7=light-gray Korean compact SUV','C8=always the same','C11=does not resemble any real person']:need+=['--need',x]
r=subprocess.run([sys.executable,'/home/user/4th/skills/youtube-studio/scripts/promptcheck.py','cuts.json','--report','check.md']+need,capture_output=True,text=True)
print('\n'.join(x for x in r.stdout.splitlines() if '×' in x or '→' in x or re.search(r'\| ○ \|  \| \S',x)),r.stderr)
bad=[]
for x,c in zip(J[len(sheets):],cards):
    p=x['prompt']
    b_=None
    def b(q,m):
        if q:bad.append(x['id']+' '+m)
    b('No people' in p and 'exactly two arms' in p,'사람 없는데 팔');b('H' in c[5] and 'soft oval face' in p,'손만인데 얼굴');b('V' in c[5] and 'gentle eyes' in p,'뒷모습인데 얼굴')
    b(p.count('PHONE SHOT')>1,'휴대폰 구도 둘');b('phone' in c[8].lower() and 'screen' in c[8] and 'PH:' not in c[8] and 'O' not in c[5],'화면 확인')
    b('Ha-yul' in c[8] and not any(k=='B' for k,_ in c[4]),'하율 카드 없음');b('Jun-ho' in c[8] and not any(k=='J' for k,_ in c[4]),'준호 카드 없음');b(len(x['refs'])>5,'참고 많음')
    b(any(k=='S' for k,_ in c[4]) and 'Seo-yeon' not in c[8] and 'Her two' not in c[8] and 'PH:' not in c[8] and 'family' not in c[8],'서연 언급 없음')
    b(c[4]==[] and 'Seo-yeon' in c[8].replace('Seo-yeon is not','').replace('is Seo-yeon','').replace('not Seo-yeon','').replace("Seo-yeon's MOTHER-IN-LAW",''),'카드에 서연 없음')
    b(re.search(r'\b(barcode|brand|Coupang|Costco|label with|text\b.*sign)',c[8]),'금지어')
print('추가 점검:',*(bad or ['0건']),sep='\n ')
import collections,pickle
print(len(J),'그림',len(cards),'그래픽 문장',sum(s[2]=='G' for s in src),collections.Counter(c[3] for c in cards).most_common(12))
pickle.dump((src,cards,J,sheets,DUR),open('d.pkl','wb'))
if r.returncode:os.remove('cuts.json');sys.exit('오류')
