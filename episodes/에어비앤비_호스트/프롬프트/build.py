import re,json,subprocess,os,sys,pickle,collections
HERE=os.path.dirname(os.path.abspath(__file__));os.chdir(HERE)
CHK='/home/user/lswlight/4th/skills/youtube-studio/scripts/promptcheck.py'
STYLE="Korean webtoon-style digital illustration, clean confident line art, soft cel shading, warm natural colors, 16:9 landscape frame, present-day South Korea (2025-2026); the house is old but clean, sturdy and well cared for, never shabby. No readable text anywhere, no letters, no numbers, no logos, no brand marks, no watermarks."
STYLE97=STYLE.replace('present-day South Korea (2025-2026); the house is old but clean, sturdy and well cared for, never shabby','South Korea in the late 1990s; a clean, simple, nearly new family house')
HANDS="Every person has exactly two arms and two hands with five fingers each. NO beauty mark or mole anywhere on any face."
PLAIN="Plain undecorated fabrics (no jewelry, no embroidery, no gold trim). All bags, boxes, products, cards and clothes are plain, with no brand name, no logo and no booking-company colors. No objects, patterns or props that are not described here."
NAME=dict(S='C1',T='C2',M='C3',G='C4',N='C5')
KO=dict(S='Soyoung',T='Tae-o',M='Min-jae',G='The mother-in-law',N='The neighbor grandfather',X='The sister-in-law')
LOOK={'S':'SOYOUNG: exactly the woman in reference sheet C1 — a 41-year-old Korean woman, long black hair tied in one low ponytail at the nape, no bangs, round thin gold-rimmed glasses, a slightly long oval face with calm eyes, slim build.',
'T':'TAE-O: exactly the boy in reference sheet C2 — a six-year-old Korean boy, short straight black hair with even bangs, no glasses, round cheeks and big round eyes, a small slim child about as tall as an adult\'s waist.',
'M':'MIN-JAE: exactly the man in reference sheet C3 — a 43-year-old Korean man, very short cropped black hair, no glasses, clean-shaven, a square sun-tanned face, broad shoulders and a sturdy build.',
'G':'MOTHER-IN-LAW: exactly the woman in reference sheet C4 — a 72-year-old Korean woman, silver-gray hair in a small low bun, no glasses, a thin wrinkled face with smiling eyes, a small slightly bent build.',
'N':'NEIGHBOR GRANDFATHER: exactly the man in reference sheet C5 — a 78-year-old Korean man, bald on top with short white hair on both sides, thick white eyebrows, no glasses, a long stern face, a lean upright build.',
'X':'SISTER-IN-LAW: a 46-year-old Korean woman, short wavy dark-brown hair to her ears, no glasses, a round face, medium build; she does not resemble Soyoung.'}
NOGL="In this image Soyoung's glasses are off her face and lie folded beside her."
BACKL={'S':'SOYOUNG is seen from behind or over the shoulder: a slim Korean woman with long black hair tied in one low ponytail; only the thin gold arms of her round glasses show over her ears.',
'T':'TAE-O is seen from behind or above: a small slim six-year-old boy with short straight black hair.','G':'THE MOTHER-IN-LAW is seen from behind: a small slightly bent elderly woman with silver-gray hair in a small low bun.'}
WEAR={'S':dict(h='Soyoung wears a navy-and-white striped long-sleeved cotton shirt with the sleeves pushed up, a plain beige apron and dark gray cotton trousers.',n='Soyoung wears a navy-and-white striped long-sleeved cotton shirt and dark gray cotton trousers, no apron.',
hs='Soyoung wears a navy-and-white striped short-sleeved T-shirt, a plain beige apron and dark gray cotton trousers.',ns='Soyoung wears a navy-and-white striped short-sleeved T-shirt and dark gray cotton trousers, no apron.',
pj='Soyoung wears a plain light-gray long-sleeved lounge shirt and plain navy lounge pants.',pjs='Soyoung wears a plain light-gray short-sleeved lounge T-shirt and plain navy lounge pants.',so='Soyoung wears a navy-and-white striped short-sleeved T-shirt, dark gray cotton trousers and white sneakers, no apron.',wc='Soyoung wears a plain dark navy padded coat over a striped shirt, dark gray trousers and white sneakers.',
sp='Soyoung wears a plain light-beige cotton jacket over a navy-and-white striped shirt, dark gray trousers and white sneakers.',iv='Soyoung wears a plain black suit jacket, a white blouse and black trousers.'),
'T':dict(w='Tae-o wears a plain sky-blue long-sleeved sweatshirt and beige trousers.',s='Tae-o wears a plain sky-blue short-sleeved T-shirt and beige shorts.',p='Tae-o wears plain pale-blue long-sleeved pajamas.',ps='Tae-o wears plain pale-blue short-sleeved pajamas.',
k='Tae-o wears a plain sky-blue zip-up jacket, beige trousers, white sneakers and a small plain yellow kindergarten bag on both shoulders.',ks='Tae-o wears a plain sky-blue short-sleeved T-shirt, beige shorts, white sneakers and a small plain yellow kindergarten bag on both shoulders.',sw='Tae-o wears a plain sky-blue rash-guard swim shirt and navy swim shorts.',wc='Tae-o wears a plain sky-blue padded winter coat, beige trousers and white sneakers.',sc='Tae-o wears a plain sky-blue spring jacket, beige trousers and white sneakers.'),
'M':dict(h='Min-jae wears a plain olive-green sweatshirt and black trousers.',hs='Min-jae wears a plain olive-green short-sleeved T-shirt and black trousers.',o='Min-jae wears a plain brown work jumper over an olive-green shirt and black trousers.',wk='Min-jae wears a plain dark-gray work jacket with a little dust on it, an olive-green T-shirt and black work trousers.'),
'G':dict(a='The mother-in-law wears a plain deep-green knit cardigan over a white blouse and gray trousers.',o='The mother-in-law wears a plain long gray wool coat over a deep-green cardigan and gray trousers.'),
'N':dict(a='The neighbor grandfather wears a plain brown knit vest over a white shirt and dark brown trousers.',o='The neighbor grandfather wears a plain dark-brown quilted jacket and dark brown trousers.'),
'X':dict(a='The sister-in-law wears a plain burgundy knit sweater and black trousers.',o='The sister-in-law wears a plain burgundy wool coat and black trousers.')}
SLV={'S':dict(h='navy-and-white striped sleeves pushed up',n='navy-and-white striped sleeves',hs='bare forearms',ns='bare forearms'),'M':dict(h='plain olive-green sleeves'),'T':dict(sw='a plain sky-blue sleeve')}
def sea(m,y,o,tree):return (m,f'{m} {y}. Outside: {o}',tree)
W0='bare leafless trees, cold midwinter air, no snow on the ground'
SEA={'oct25':sea('October','2025','trees with yellow and red autumn leaves, cool air','has a few orange-red leaves and many ripe orange persimmons'),'nov25':sea('November','2025','trees mostly bare with a few brown leaves left, chilly late-autumn air','is almost bare and has a few last orange persimmons at the top'),
'dec25':sea('December','2025',W0,'is bare and leafless'),'jan26':sea('January','2026',W0,'is bare and leafless'),'feb26':sea('February','2026','bare leafless trees, cold late-winter air, no snow on the ground','is bare and leafless'),
'mar26':sea('March','2026','bare branches with the first tiny buds, chilly early-spring air','has bare branches and tiny buds'),'apr26':sea('April','2026','pink cherry blossoms and small fresh pale-green leaves, mild spring air','has small fresh pale-green leaves'),
'jun26':sea('June','2026','full green leaves, warm early-summer air','is full of green leaves with no fruit'),'jul26':sea('July','2026','thick deep-green leaves, hot humid midsummer air','is full of deep-green leaves with no fruit'),
'aug26':sea('August','2026','thick deep-green leaves, hot midsummer air','is full of deep-green leaves with small green unripe persimmons'),'sep26':sea('September','2026','green leaves just starting to turn, mild early-autumn air','has green leaves and pale yellow-orange persimmons'),
'oct26':sea('October','2026','trees with yellow and red autumn leaves, cool air','has orange-red leaves and many ripe orange persimmons'),'nov26':sea('November','2026','trees mostly bare with a few brown leaves left, chilly late-autumn air','is almost bare and has a few last orange persimmons at the top'),
'dec26':sea('December','2026',W0,'is bare and leafless'),'jan27':sea('January','2027',W0,'is bare and leafless'),'mar27':sea('March','2027','bare branches with the first tiny buds and white magnolia, chilly early-spring air','has bare branches and tiny buds'),
'mar97':sea('March','1997','bare branches with the first tiny buds, chilly early-spring air','')}
TIME={'night':('night','at night, the sky black, lamps on'),'eve':('evening','evening, the sky already dark blue, lamps on'),'am':('morning','morning daylight (daytime, no sunset)'),'day':('day','daytime light (daytime, no sunset)'),'late':('afternoon','late afternoon, low warm sunlight'),'rain':('day','a rainy daytime (daytime, no sunset), soft gray light, steady monsoon rain falling')}
HP="HOME PROPS: no picture frames, no plants, no clocks, no television and no decorations other than those described here."
L1="ROOM LAYOUT, first floor (always the same, never mirror): one modest living-dining room in an old Korean detached house with a warm brown wooden floor and plain cream walls; one large window with plain white curtains on the RIGHT wall and a plain gray-green fabric sofa in front of it; a plain wide opening to the front hall in the LEFT wall; the white kitchen with one plain white two-door fridge at the BACK; one round-cornered medium-brown wooden dining table with four matching chairs in front of the kitchen, the only table in the home."
HL="HALL LAYOUT (always the same, never mirror): a narrow front hall with a warm brown wooden floor and plain cream walls, looking inward from the front door: one low white shoe cabinet along the LEFT wall, the wide opening to the living room in the RIGHT wall, and the foot of one straight wooden staircase at the BACK END."
L2="ROOM LAYOUT, second-floor guest room (always the same, never mirror), seen from the door: one medium-brown wooden double bed with its head against the LEFT wall, one wide window with plain white curtains in the BACK wall, one small wooden desk with one wooden chair under the right side of the window, one low wooden chest of drawers against the RIGHT wall; plain cream walls, a warm brown wooden floor, one round white paper ceiling lamp and one plain white wall-mounted air conditioner above the chest."
LU="HALLWAY LAYOUT, second floor (always the same, never mirror), seen from the top of the stairs: a short hallway with a warm brown wooden floor and plain cream walls; one tall built-in white linen closet on the LEFT, the white door of the guest bathroom on the RIGHT, and the brown wooden door of the guest room at the END."
OUT="HOUSE EXTERIOR (always the same, never mirror): one old two-story red-brick Korean detached house with a flat roof and white window frames, one wide window on the second floor above the front door; NO outside staircase anywhere; a small concrete front yard with one persimmon tree on the RIGHT side, a low red-brick wall and one dark-green metal gate in the center."
CITY='The neighborhood is an ordinary low-rise residential hillside in Seoul with old brick houses; no famous landmark is visible, no N Seoul Tower; all signs are blank.'
I1="Place: Camera is INSIDE the first floor of Soyoung's house, ";I2="Place: Camera is INSIDE the second floor of Soyoung's house, "
TB="The round-cornered medium-brown wooden dining table in reference sheet C6 is the only table in the home."
P={'liv':('C6',I1+'in the living-dining room. '+L1+' '+HP),'tab':('C6',I1+'close to the dining table. '+TB+' The white kitchen or a plain cream wall is softly out of focus behind it; the window is outside the frame. '+HP),
'kit':('C6',I1+'at the plain white kitchen counter with white cabinets. '+HP),'fridge':('C6',I1+'in front of the plain white two-door fridge in the kitchen. '+HP),
'laun':(0,I1+'in a small clean laundry corner next to the kitchen: one plain white front-loading washing machine and one plain white dryer side by side, white tiled wall. '+HP),
'hall':('C6',I1+'in the front hall. '+HL+' '+HP),'stairs':('C6',I1+'on the straight indoor wooden staircase between plain cream walls that leads from the front hall to the second floor. '+HP),
'tae':(0,I1+"in Tae-o's small bedroom: one low wooden child's bed with plain pale-blue bedding against a plain cream wall, one small white lamp, a warm brown wooden floor, a wide plain floor mattress folded in the corner when it is not used. "+HP),
'bed':(0,I1+"in Soyoung's small bedroom: one low bed with plain gray bedding, one small wooden bedside drawer, plain cream walls, closed gray curtains. "+HP),
'gbath1':(0,I1+'in the small clean family bathroom with white tiles and one white bathtub. '+HP),
'gr':('C7',I2+'in the guest room. '+L2+' '+HP),'grold':('C7',I2+'in the same room before it became a guest room, now empty: plain cream walls, a warm brown wooden floor, one wide window with plain white curtains in the BACK wall, one round white paper ceiling lamp and one old low wooden chest of drawers against the RIGHT wall; there is NO bed, NO desk and NO air conditioner. '+HP),
'grpast':(0,'Place: Camera is INSIDE a simple sunny second-floor room of a Korean family house in 1997: a yellow-brown floor, plain cream walls, one wide window with white curtains and one low wooden chest of drawers; no bed.'),
'gbath':(0,I2+'in the small guest bathroom: white wall tiles, a pale gray tiled floor, one glass shower panel, one white sink with a plain round mirror. '+HP),'uph':('C7',I2+'in the hallway. '+LU+' '+HP),
'yard':('C8','Place: set in the small front yard of the house. '+OUT),'gate':('C8','Place: set at the front gate of the house in a narrow sloping alley. '+OUT),
'alley':(0,'Place: set in a narrow, clean, sloping residential alley with gray paving blocks between low red-brick garden walls.'),'neigh':(0,"Place: set in front of the neighbor's old red-brick house next door, with one plain brown metal gate in a low brick wall."),
'street':(0,'Place: set on a wide city sidewalk in front of a plain modern glass office building.'),'busstop':(0,'Place: set on a quiet neighborhood sidewalk at the bottom of the alley, beside a two-lane road with street trees.'),
'kinder':(0,'Place: set in front of a small two-story kindergarten with a cream-colored wall and a low white gate; the sign is blank.'),'school':(0,'Place: set in front of a modern Korean elementary school with a wide open gate and blank signs.'),
'interview':(0,'Place: Camera is INSIDE a plain modern office meeting room with white walls and one long gray desk.'),'sis':(0,"Place: Camera is INSIDE the sister-in-law's bright modern apartment living room: plain white walls, one beige sofa and one low plain white table."),
'airport':(0,'Place: Camera is INSIDE a bright modern airport arrival hall with a pale stone floor; all screens and signs are blank.'),'kroom':(0,'Place: Camera is INSIDE an ordinary Korean apartment living room with white walls and a plain brown sofa.'),'kroom2':(0,'Place: Camera is INSIDE a sunny living room in a foreign home with white walls and a plain light-gray sofa.'),
'cafe':(0,'Place: Camera is INSIDE a small modern cafe with white walls and light wooden tables; blank menu boards.'),'mart':(0,'Place: Camera is INSIDE a small clean neighborhood supermarket with white shelves of plain products and blank price tags.'),
'clinic':(0,'Place: Camera is INSIDE a small modern pediatric consulting room with white walls and one white desk.'),'clinicw':(0,'Place: Camera is INSIDE the waiting room of a small modern pediatric clinic with white walls and one pale-green bench; blank signs.'),
'site':(0,'Place: Camera is INSIDE a small plain worker dormitory room far from Seoul: pale walls, one narrow bed, one bare lamp.')}
OUTD={'yard','gate','alley','neigh','street','busstop','kinder','school'}
PROP={'NOTEBOOK':'NOTEBOOK (always the same as in reference sheet C9): one thick notebook with a plain dark-red cover.','DESK CALENDAR':'DESK CALENDAR (always the same as in reference sheet C9): one plain white paper sheet with a flat empty grid of exactly 5 rows x 7 columns.',
'STAIR DOOR':'STAIR DOOR (always the same): one plain white wooden door with a small silver lever handle and a small round lock, at the foot of the staircase.',
'CANADIAN':'CANADIAN COUPLE: exactly the two people in reference sheet C10 — the CANADIAN HUSBAND, about 70, tall, with a neat white beard, white hair and a plain checked-free blue shirt, and the CANADIAN WIFE, about 70, short, with curly white hair, a round pink face and a plain lilac sweater; no glasses.',
'TAIWANESE':'TAIWANESE GUESTS: exactly the two people in reference sheet C11 — the TAIWANESE MOTHER, about 60, with short straight black hair and a plain red padded coat, and the TAIWANESE DAUGHTER, about 30, with shoulder-length brown hair and a plain cream padded coat; no glasses.'}
PROP['CANADIAN']=PROP['CANADIAN'].replace('checked-free ','')
BANK='Korean banknotes are plain yellow 50,000-won notes stacked together, seen from a little distance, never one single note filling the frame.'
E1='Never hold the phone by fingertips at its bottom edge; the phone never floats in front of the body; only ONE phone in the image.'
BACK='PHONE SHOT: front view of HER face; the phone is held upright in ONE hand at chest height, the screen faces HER eyes, the viewer sees only the plain dark back of the phone, four fingers wrapped around the back and the thumb on the side edge. '+E1
FP='PHONE SHOT: first-person top-down view; her hands hold the phone naturally from the sides, the screen faces the viewer, and no finger covers the center of the screen. '+E1
CS='Character sheet on a plain white background: ONE Korean {} shown full body from the front, from the side, and one large face close-up. '
def lk(c):return re.sub(r'exactly the \w+ in reference sheet C\d+ — ','',LOOK[c])
NN=lambda c:900+int(c[1:]) if c[0]=='i' else int(c[:3])
SG=' Season-neutral reference sheet: no snow, no blossoms, no seasonal decorations.'
def pr0(k):return re.sub(r' \(always the same as in reference sheet C\d+\)|exactly the two people in reference sheet C\d+ — ','',PROP[k])
sheets=[('C1','소영 시트',CS.format('woman')+lk('S')+' '+WEAR['S']['h']+' In the side view she wears no apron. Kind, calm, slightly tired expression.'),
('C2','태오 시트',CS.format('boy')+lk('T')+' '+WEAR['T']['w']+' Curious, bright expression.'),('C3','민재 시트',CS.format('man')+lk('M')+' '+WEAR['M']['h']+' In the side view he wears the plain dark-gray work jacket. Quiet, dependable expression.'),
('C4','시어머니 시트',CS.format('elderly woman')+lk('G')+' '+WEAR['G']['a']+' Warm, playful expression.'),('C5','옆집 할아버지 시트',CS.format('elderly man')+lk('N')+' '+WEAR['N']['a']+' Stern but soft-hearted expression.'),
('C6','1층 시트','Place sheet, two wide views side by side with clear space between them, in daylight: the living-dining room, and the front hall. '+L1+' '+HL+' '+PROP['STAIR DOOR']+' '+HP+' No people.'),
('C7','2층 시트','Place sheet, two wide views side by side with clear space between them, in daylight: the guest room, and the second-floor hallway. '+L2+' The bed has plain white bedding. '+LU+' '+HP+' No people.'),
('C8','집 바깥 시트','Place sheet, two wide views side by side with clear space between them, in daylight: the house and gate seen from the alley, and the front yard seen from the gate. '+OUT+' The persimmon tree has plain green leaves. No people.'),
('C9','물건 시트','Object sheet on a plain light background, four separate objects in one row with clear space between them. '+pr0('NOTEBOOK')+' '+pr0('DESK CALENDAR')+' BEDDING SET: one white duvet, one white sheet and two white pillowcases, neatly folded in one stack. GUEST CARD: one small plain cream card with a blank face. No people.'),
('C10','캐나다 노부부 시트','Character sheet on a plain white background: TWO people standing side by side, full body from the front, and one large face close-up of each. '+pr0('CANADIAN')+' He wears beige trousers and brown walking shoes; she wears gray trousers and beige walking shoes. Gentle expressions.'),
('C11','대만 모녀 시트','Character sheet on a plain white background: TWO people standing side by side, full body from the front, and one large face close-up of each. '+pr0('TAIWANESE')+' Black trousers; the mother wears brown winter boots and the daughter white winter boots. Cheerful expressions.')]
POS={'026': 'Soyoung is on the LEFT side of the frame, Min-jae on the RIGHT side.', '028': 'Soyoung is on the LEFT side of the frame, Min-jae on the RIGHT side.', '033': 'Soyoung is on the LEFT side of the frame, Min-jae on the RIGHT side.', '122': 'Soyoung is on the LEFT side of the frame, Min-jae on the RIGHT side.', '124': 'Soyoung is on the LEFT side of the frame, Min-jae on the RIGHT side.', '236': 'Soyoung is on the LEFT side of the frame, Min-jae on the RIGHT side.', '250': 'Soyoung is on the LEFT side of the frame, Min-jae on the RIGHT side.', '245': 'Soyoung is on the LEFT side of the frame, Min-jae on the RIGHT side.', '256': 'Soyoung is on the LEFT side of the frame, Tae-o on the RIGHT side.', '241': "Min-jae's hands come from the RIGHT side of the frame, Soyoung's hands from the LEFT side.", '008': 'Soyoung is on the LEFT side of the frame, Tae-o on the RIGHT side.', '032': 'Soyoung is on the LEFT side of the frame, Tae-o on the RIGHT side.', '045': 'Soyoung is on the LEFT side of the frame, Tae-o on the RIGHT side.', '069': 'Soyoung is on the LEFT side of the frame, Tae-o on the RIGHT side.', '084': 'Soyoung is on the LEFT side of the frame, Tae-o on the RIGHT side.', '145': 'Soyoung is on the LEFT side of the frame, Tae-o on the RIGHT side.', '148': 'Soyoung is on the LEFT side of the frame, Tae-o on the RIGHT side.', '150': 'Soyoung is on the LEFT side of the frame, Tae-o on the RIGHT side.', '158': 'Soyoung is on the LEFT side of the frame, Tae-o on the RIGHT side.', '170': 'Soyoung is on the LEFT side of the frame, Tae-o on the RIGHT side.', '180': 'Soyoung is on the LEFT side of the frame, Tae-o on the RIGHT side.', '258': 'Soyoung is on the LEFT side of the frame, Tae-o on the RIGHT side.', '260': 'Soyoung is on the LEFT side of the frame, Tae-o on the RIGHT side.', '144': 'Soyoung is on the LEFT side of the frame, Tae-o on the RIGHT side.', '288': 'Soyoung is on the LEFT side of the frame, Tae-o on the RIGHT side.', '281': 'Soyoung is on the LEFT side of the frame, Tae-o on the RIGHT side.', '024': 'The mother-in-law is on the LEFT side of the frame, Soyoung on the RIGHT side.', '196': 'The mother-in-law is on the LEFT side of the frame, Soyoung on the RIGHT side.', '266': 'Soyoung is on the LEFT side of the frame, the mother-in-law on the RIGHT side.', '100': 'The neighbor grandfather is on the LEFT side of the frame, Soyoung on the RIGHT side.', '227': 'The neighbor grandfather is on the LEFT side of the frame, Soyoung on the RIGHT side.', '103': 'The neighbor grandfather is on the LEFT side of the frame, Tae-o on the RIGHT side.', '075': 'The bus and Tae-o are on the RIGHT side of the frame, Soyoung on the LEFT side.', '199': 'The mother-in-law is on the LEFT side of the frame, Tae-o on the RIGHT side.', '177': 'Min-jae with Tae-o is on the RIGHT side of the frame, Soyoung on the LEFT side.', '230': 'Soyoung is on the LEFT side of the frame, Tae-o in the middle, Min-jae on the RIGHT side.', '254': 'Tae-o is on the LEFT side of the frame, Min-jae on the RIGHT side.', '009': 'Tae-o runs in from the LEFT side of the frame, Min-jae is on the RIGHT side.', '007': 'The mother-in-law is on the LEFT side of the frame, the sister-in-law on the RIGHT side.', '265': 'The mother-in-law is on the LEFT side of the frame, the sister-in-law on the RIGHT side.', '151': 'The doctor is on the RIGHT side of the frame, Soyoung with Tae-o on the LEFT side.'}
src=[];ch=None
for l in open('../대본/src4.txt'):
    m=re.match(r'== (.*) ==',l)
    if m:ch=m[1]
    if l[:2] in('P|','G|'):
        a=l.rstrip('\n').split('|');src.append([(901+len(src) if ch=='오프닝' else len(src)-1),ch,a[0],a[1],a[2] if len(a)>2 else ''])
J=[{'id':a,'refs':[],'prompt':STYLE+' '+c+' '+(PLAIN+' '+HANDS if 'Character' in c else PLAIN+SG)} for a,_,c in sheets];cards=[]
for l in sorted((l.rstrip('\n') for f in '1234' for l in open(f'cuts{f}.txt')),key=lambda x:x.split('|')[0]):
    a=l.split('|');assert len(a) in(7,8),l
    cid,cast,se,tm,pl,shot,act=a[:7];fl=a[7] if len(a)>7 else '';n=NN(cid);raw=act
    cast=[] if cast=='-' else [x.split(':') for x in cast.split(',')];V,H='V' in fl,'H' in fl
    NP=bool(re.search(r'No people\.',act));crowd='crowd is the subject' in act;pb=[]
    if '[PH:back]' in act:act=act.replace('[PH:back]','').strip();pb.append(BACK)
    act=act.replace('[PH:fp]',FP);refs=[] if H else [NAME[c] for c,_ in cast if c in NAME]
    if P[pl][0]:refs.append(P[pl][0])
    tk=[k for k in PROP if k in act]
    if 'NOTEBOOK' in tk or ('DESK CALENDAR' in tk and n not in(253,254)):refs.append('C9')
    if 'CANADIAN' in tk:refs.append('C10')
    if 'TAIWANESE' in tk:refs.append('C11')
    t=[STYLE97 if se=='mar97' else STYLE,f'Camera: {shot}.',act]+pb+([POS[cid]] if cid in POS else [])
    for k in tk:
        x=PROP[k]
        if k=='DESK CALENDAR' and n in(253,254):x='DESK CALENDAR: one plain white paper sheet with a flat empty grid of exactly 6 rows x 7 columns.'
        if k=='DESK CALENDAR' and n==73:x=x.replace('one plain white paper sheet with','each one is a plain white paper sheet with')
        t.append(x)
    if 'banknote' in act:t.append(BANK)
    for c,w in cast:
        if H:t.append(f"Only {KO[c]+chr(39)+'s'} hands and {SLV[c][w]} are visible; the face is outside the frame.");continue
        x=(BACKL if V and c in BACKL else LOOK)[c]
        if 'E' in fl and c=='S':x=x.replace('round thin gold-rimmed glasses, ','')+' '+NOGL
        t+=[x,WEAR[c][w]]
    if not NP and not crowd and 'B' not in fl:t.append('Only the people or hands described here appear; nobody else.')
    pt=P[pl][1]
    if pl in('gate','yard'):pt+=f' The persimmon tree {SEA[se][2]}.'
    if pl in('hall','stairs'):
        door='STAIR DOOR' in act or n==30
        if n<30:pt+=' There is NO door at the foot of the staircase; it is open.'
        elif not door:pt+=' '+PROP['STAIR DOOR']+' It is closed.' if pl=='hall' else ''
        if n>36 and pl=='hall':pt+=' One simple wooden frame with a plain white blank certificate hangs on the LEFT wall above the shoe cabinet.'
        if n>33 and pl=='hall' and n!=223:pt+=' One small red fire extinguisher stands beside the shoe cabinet.'
    if pl in('fridge','kit','liv') and 49<n<900:pt+=' One small cream card with a blank face is held on the fridge door by a plain round gray magnet.'
    if pl=='uph' and n in(262,275):pt+=' A long row of small plain blank cards in soft colors is fixed on the white-cream wall.'
    if pl=='gr' and n>33 and 'mattress' not in act:pt+=' The bedding is plain white.'
    t.append(pt)
    ob=[r for r in refs if r in('C6','C7','C8')]
    if ob and TIME[tm][0] in('night','evening'):t.append('Do not copy the daylight of the reference sheet; this scene is after dark.')
    if pl in OUTD:t.append(CITY)
    st=SEA[se][1]
    if pl not in OUTD:st=st.replace('Outside:','Outside the window:' if pl in('liv','gr','grold','grpast') else 'Outside, not visible in this indoor shot:')
    t.append(f'SEASON: {st}; {TIME[tm][1]}.')
    if 'T' in fl:t.append('Keep the top 15% of the frame calm and simple (plain sky or roof) for small graphics added later; no head or face enters the top 15%.')
    t.append('Keep the bottom 15% of the frame plain for subtitles.')
    if 'O' in fl:t.append('Text will be added later by hand: the paper or screen surface is flat, evenly lit and has no letters or numbers, only the empty shapes described here, and no finger covers its center.')
    if ob:t.append(f"Use reference sheet {ob[0]} only for the look and layout of the place; this is a new composition with its own camera angle and framing as described above; do not copy the reference composition.")
    if 'C9' in refs:t.append('Use reference sheet C9 only for the look of the objects named here; do not copy its row of objects.')
    cr=[r for r in refs if r in('C1','C2','C3','C4','C5','C10','C11')]
    if cr:t.append(f"Use reference sheet {', '.join(cr)} only for "+('hair and body shape in this back view; do not turn the face toward the camera; ' if V else 'faces, hair and body shape; ')+'the pose, clothes and framing are new as described here.')
    if not NP and not any(c=='S' for c,_ in cast) and 'not Soyoung' not in raw:t.append('Soyoung is not in this image.')
    t.append(PLAIN+('' if NP else ' '+HANDS))
    refs=list(dict.fromkeys(refs));pr=re.sub(r'\.\.','.',' '.join(t))
    J.append({'id':cid,'refs':refs,'prompt':pr,'month':SEA[se][0],'time':TIME[tm][0],**({'overlay':True} if 'O' in fl else {}),**({'crowd':True} if crowd else {})})
    cards.append((cid,se,tm,pl,cast,fl,shot,refs,raw))
pics={s[0] for s in src if s[2]=='P'};assert sorted({NN(c[0]) for c in cards})==sorted(pics),pics^{NN(c[0]) for c in cards}
json.dump(J,open('cuts.json','w'),ensure_ascii=False,indent=1)
need=[]
for x in ['C1=gold','C6=HOME PROPS','C7=HOME PROPS','C8=NO outside staircase','C9=always the same','C10=CANADIAN HUSBAND','C11=TAIWANESE MOTHER']:need+=['--need',x]
r=subprocess.run([sys.executable,CHK,'cuts.json','--report','check.md']+need,capture_output=True,text=True)
print('\n'.join(x for x in r.stdout.splitlines() if '×' in x or '→' in x or re.search(r'\| ○ \|  \| \S',x)),r.stderr)
bad=[]
for x,c in zip(J[len(sheets):],cards):
    p=x['prompt'];ks=[k for k,_ in c[4]]
    def b(q,m):
        if q:bad.append(x['id']+' '+m)
    b('No people.' in p and 'exactly two arms' in p,'사람 없는데 팔');b('phone' in c[8].lower() and 'screen' in c[8] and 'PH:' not in c[8] and 'O' not in c[5],'화면 확인')
    b(p.count('PHONE SHOT')>1,'휴대폰 구도 둘');b(len(x['refs'])>5,'참고 많음')
    for k,w in dict(S='Soyoung',T='Tae-o',M='Min-jae',G='mother-in-law',N='neighbor grandfather',X='sister-in-law').items():
        z=c[8].replace('not '+w,'').replace(w+"'s room",'').replace('or Min-jae','').lower()
        b(w.lower() in z and k not in ks,w+' 카드 없음');b(k in ks and w.lower() not in z and not('H' in c[5] and re.search(r'\bher\b',z)),w+' 언급 없음')
    b('[PH:back]' in c[8] and ks[0]!='S','뒷면 문장 her');b(re.search(r'\b(barcode|brand|airbnb)\b',c[8],re.I),'금지어')
print('추가 점검:',*(bad or ['0건']),sep='\n ')
print(len(J),'그림',len(cards),'그래픽 문장',sum(s[2]=='G' for s in src),collections.Counter(c[3] for c in cards).most_common(8))
pickle.dump((src,cards,J,sheets),open('/tmp/airbnb_prompt.pkl','wb'))
if r.returncode:os.remove('cuts.json');sys.exit('오류')
