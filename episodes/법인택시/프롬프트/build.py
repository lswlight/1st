"""cuts.txt + 대본/src.txt -> 장면 프롬프트 문서. promptcheck 오류가 있으면 결과를 지우고 멈춘다."""
import re,json,subprocess,sys,os
CHK='/home/user/lswlight/4th/skills/youtube-studio/scripts/promptcheck.py'
STYLE='Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9.'
TAIL='No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.'
SEO='Seo-jin is exactly the woman in reference sheet C1: an ordinary 34-year-old Korean woman, long straight reddish-brown hair, light everyday makeup, no moles or marks on her face'
W={'w':'a plain loose-fitting gray crew-neck knit sweater under an open dark navy padded coat, dark trousers',
   'm':'a plain loose-fitting gray crew-neck knit sweater, dark trousers',
   's':'a plain loose-fitting light gray short-sleeve cotton T-shirt, dark trousers'}
WM=dict(January='w',February='w',December='w',March='m',April='m',May='m',September='m',October='m',July='s',August='s')
PARK='Mr. Park is exactly the man in reference sheet C2: a Korean man in his 60s, thinning white hair, no glasses, '
SEA=dict(January='bare leafless trees, cold midwinter air, people wear thick padded coats',February='bare leafless trees, small patches of old snow, people wear thick padded coats',
 March='yellow forsythia in bloom, trees with the first small buds, cool early-spring air, people wear light jackets',April='cherry trees in bloom, mild spring air, people wear light clothes',
 May='fresh green leaves, warm spring air, people wear light clothes',July='dense green trees, hot midsummer air, people wear short sleeves',August='dense green trees, hot humid summer air, people wear short sleeves',
 September='green trees just starting to turn, mild air, people wear long-sleeve shirts',October='yellow ginkgo leaves, cool autumn air, people wear light coats',December='bare leafless trees, cold winter air, people wear thick padded coats, no snow on the ground')
LIGHT=dict(night='night, dark sky, streetlights on',dawn='dawn before sunrise, pale blue sky',morning='early morning, soft low light',daytime='clear daylight, no sunset',evening='early evening after sunset, dark blue sky, lights on')
IN=('CAR INTERIOR (reference C3, identical in every shot, never change it): the interior of a current-model Hyundai Sonata sedan, Korean LEFT-HAND DRIVE; the steering wheel and the driver are always on the car\'s LEFT side and the front passenger seat is on the RIGHT; '
 'one wide curved panoramic display runs from behind the steering wheel to the center of the dashboard; four-spoke steering wheel; column-type shift lever on the right side of the steering column; slim horizontal air vents; black dashboard, black leather-look seats, light gray ceiling. '
 'Taxi equipment in fixed places: slim digital taxi meter on the center of the dashboard just below the display, one tablet in a black holder just right of the steering wheel, small card reader on the center console.')
EX=('CAR EXTERIOR (reference C8, identical in every shot, never change it): the same current-model Hyundai Sonata sedan taxi, plain silver body, one thin full-width horizontal LED light bar across the front, wide dark lower grille, H-shaped full-width LED rear lights, silver alloy wheels, Hyundai emblem on the front and rear, small plain white taxi roof light, blank yellow license plate, no stripes and no lettering on the body.')
LOT='LOT LAYOUT (reference C4): an open-air taxi company lot, a low plain office building at the back, parked identical silver Hyundai Sonata taxis in rows on both sides, plain concrete ground.'
CAM=dict(
 PASS='Camera at the front passenger seat looking left at the driver; the front of the car and the windshield are on the RIGHT side of the picture; the driver\'s own window is behind the driver. Medium close-up.',
 SIDE='Camera outside the driver\'s left window; the front of the car is on the LEFT side of the picture; the empty passenger seat is behind the driver. Medium shot.',
 WIND='Camera outside in front of the windshield looking in; the driver is on the RIGHT side of the picture, the front passenger seat is empty and on the LEFT. Medium close-up.',
 BACK='Camera in the middle of the rear seat looking forward; the driver is on the LEFT side of the picture, seen from behind and slightly from the right; the empty front passenger seat is on the RIGHT.',
 REAR='Camera between the front seats looking back and down at the rear seat.',
 FRONT='Camera at the middle of the front seats looking straight ahead through the windshield; the steering wheel is at the LEFT edge of the picture. Traffic keeps to the right, the yellow center line is on the left.',
 WIDE='Wide shot from the sidewalk at eye level. Traffic keeps to the right-hand side of the road; the driver sits on the car\'s left side.',
 OUTB='Medium-wide shot from behind the car, slightly to its side; the driver\'s seat is on the car\'s LEFT side.',
 STAND='Medium shot at eye level; she stands on the right third of the picture and the taxi is on the left.',
 MID='Medium shot at eye level, slightly from the side.',MIDP='Medium close-up on Mr. Park at eye level.',DESK='Over-the-shoulder close shot from slightly above.',LOT='Slow, high wide shot over the lot.')
CAM['WAIT']='Medium shot at eye level; she stands on the right third of the picture, the empty parking space is on the left.'
INC={'PASS','SIDE','WIND','BACK','REAR','FRONT','OUTB'};EXC={'SIDE','WIND','OUTB','WIDE','STAND','LOT'}
ROOM=dict(C5='OFFICE LAYOUT (reference C5): a small plain taxi company office, one service counter on the left, one table with two chairs on the right, one window at the back.',
 C6='The student is exactly the boy in reference sheet C6: a Korean high school boy, short black hair, plain navy school uniform, no badge.',
 C7='ROOM LAYOUT (reference C7): a small modern Korean studio apartment, one table by the window on the left, a single bed at the back right.')
def wear(m): return W[WM[m]]
SHEETS=[('C1','윤서진',f'Character sheet on a plain light gray background: front, three-quarter, side and back views plus one face close-up of the same woman, an ordinary 34-year-old Korean woman, long straight reddish-brown hair, light everyday makeup, natural friendly face, average build, no moles or marks on her face. Bottom row, the same woman in three outfits: (1) {W["m"]}; (2) {W["w"]}; (3) {W["s"]}.'),
('C2','맞교대 기사(박 기사님)','Character sheet on a plain light gray background: front, three-quarter and side views plus one face close-up of the same Korean man in his 60s, thinning white hair, no glasses, kind wrinkled face, average build. Outfits: (1) plain beige work jacket over a dark shirt; (2) plain short-sleeve light blue shirt; (3) dark brown padded coat.'),
('C3','쏘나타 택시 실내(고정)',IN+' Sheet with three clean views of exactly the same interior, nobody inside: from the front passenger seat looking left at the driver\'s seat, from the middle of the rear seat looking forward, and from between the front seats looking at the rear seat. Clear daylight, no sunset.'),
('C8','쏘나타 택시 외부(고정)',EX+' Sheet with four clean views of exactly the same car, nobody inside: front left three-quarter, rear right three-quarter, driver\'s left side, straight front. Clear daylight, no sunset.'),
('C4','차고지',LOT+' Two clean views, nobody there: one in clear daylight, one in the evening with floodlights on.'),
('C5','회사 사무실',ROOM['C5']+' One wide view, nobody there, daylight.'),
('C6','학생','Character sheet on a plain light gray background: front and side views plus one face close-up of a Korean high school boy, short black hair, plain navy school uniform with no badge.'),
('C7','서진의 원룸',ROOM['C7']+' One wide view in the evening, nobody there, one lamp on.')]
S={};n=0
for l in open('../대본/src.txt',encoding='utf-8'):
    if '|' in l: n+=1;S[n]=l.strip().split('|')
rows=[l.rstrip('\n').split('|') for l in open('cuts.txt',encoding='utf-8') if l.strip() and l[0]!='#']
assert [int(r[0]) for r in rows]==[k for k,v in S.items() if v[0]!='패널'],'컷 번호와 대본이 안 맞음'
chars=lambda d:len(re.sub(r'[\s,.!?"\'「」]','',d))
NAME=dict(C1='서진',C2='맞교대 기사',C3='쏘나타 실내',C4='차고지',C5='사무실',C6='학생',C7='원룸',C8='쏘나타 외부')
def flow(t,sheet=False):  # Flow는 C1 같은 번호를 모르므로 붙인 그림을 내용으로 부른다
    t=t.replace('Camera: Camera','Camera:')
    if sheet: t=re.sub(r' \(reference C\d, identical in every shot, never change it\)| \(reference C\d\)','',t)
    for c,n in dict(C1='woman',C2='older man',C6='student').items(): t=t.replace(f'in reference sheet {c}',f'in the attached {n} character sheet')
    for c,n in dict(C3='car interior',C4='taxi lot',C5='office',C7='apartment',C8='car exterior').items(): t=t.replace(f'reference {c}',f'match the attached {n} image')
    assert not re.search(r'\bC\d\b',t),t; return t
GR={};GT=[]
for l in open('groups.txt',encoding='utf-8'):
    if l[0]=='#' or not l.strip(): continue
    nm,a,rest,txt=l.strip().split('|');GT.append((nm,a,rest))
    for x in [a]+rest.split(): GR[x]=(nm,a,txt)
# 이어지는 묶음은 달·시간대가 같아야 한다(한강은 장소만 같음)
M={r[0]:(r[1],r[2]) for r in rows}
for nm,a,rest in GT:
    for x in rest.split():
        assert x in M and int(x)>0
        if nm!='한강 길가': assert M[x][0]==M[a][0],(nm,x,M[x],M[a])
LK=[l.strip().split('|') for l in open('links.txt',encoding='utf-8') if l.strip() and l[0]!='#']
ids=[r[0] for r in rows];END={a:(b,e,t) for a,b,e,t in LK}
for a,b,_,_ in LK: assert ids[ids.index(a)+1]==b,(a,b)
js=[];doc=[];sec=[];out=json.loads('[]')
for i,name,p in SHEETS: js.append(dict(id=i,refs=[],prompt=flow(f'{STYLE} {p} {TAIL}',True)))
for no,mon,tm,refs,cam,scene,mot in rows:
    k,d=S[int(no)][0],S[int(no)][2];refs=refs.split();who=[]
    if 'Seo-jin' in scene: 
        assert 'C1' in refs,no
        who.append(SEO+f', wearing {wear(mon)}'+'.')
    if 'Mr. Park' in scene:
        assert 'C2' in refs,no
        who.append(PARK+('a plain short-sleeve light blue shirt.' if mon in('July','August') else 'a dark brown padded coat.'))
    if 'Seo-jin' not in scene: refs=[r for r in refs if r!='C1']
    refs=[r for r in refs if r!='C3'];place=[]
    if cam in INC: refs.append('C3');place.append(IN)
    if cam in EXC or (cam not in INC and re.search('taxi',scene)) or 'C4' in refs: refs.append('C8');place.append(EX)
    if 'C4' in refs: place.append(LOT)
    place+=[ROOM[r] for r in refs if r in ROOM]
    link='';prev=''
    if no in GR:
        nm,a,txt=GR[no];place.append(f'CONTINUITY: {txt}.')
        if a!=no:
            refs.append(f'S{a}');prev=f' The attached previous shot shows only the look of this place and its light; take the people, clothes, season and framing from this text.'
        link=f'\n- 이어지는 묶음: {nm}'+(' (이 묶음의 기준 컷, 먼저 만든다)' if a==no else f' ({a.zfill(2)}.png을 함께 붙인다)')
    if 'Seo-jin' in scene and cam in('PASS','SIDE','WIND','BACK'): place.append('Her seatbelt is fastened.')
    if refs: who.append('Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition.'+prev)
    img=' '.join([STYLE,f'Camera: {CAM[cam]}',f'Scene: {scene}',*who,'Place: Seoul, South Korea, 2026.',*place,f'SEASON: {mon} 2026, {SEA[mon]}. Time: {LIGHT[tm]}.',TAIL]);img=flow(img)
    dur=chars(d)/4.94+.5;D=4 if dur<=4 else 6 if dur<=6 else 8
    if k=='말': vid=f'The start image comes to life. {mot} The car stays exactly as in the start image. She speaks Korean in a calm, natural voice of a woman in her 30s, lips matching the words: "{d}" The camera stays still. Quiet ambient sound, no music. No subtitles or on-screen text.'
    else: vid=f'The start image comes to life. {mot} Any car stays exactly as in the start image. Natural real-time motion; nobody talks to the camera. Slight handheld movement. Ambient sound only, no speech, no music. No subtitles or on-screen text.'
    e=END[no][1] if no in END else 'the movement settles into a calm, steady moment'
    a='Ambient sound only' if k!='말' else 'Quiet ambient sound'
    assert vid.count(a)==1; vid=vid.replace(a,f'In the last second, {e}. '+a)
    nx=ids[ids.index(no)+1] if no!=ids[-1] else None
    nxt=f'{nx}번으로 이어짐: {END[no][2]}' if no in END else (f'{nx}번으로 장면이 바뀜' if nx else '영상 끝')
    js.append(dict(id=no,refs=refs,prompt=img,month=mon,time='night' if tm in('night','evening') else tm));sec.append((no,k,D))
    doc.append(f'### {no}번 · {k} · {D}초 · {mon} {tm}\n\n- 대사: {d}\n- 화면: {S[int(no)][1]}\n- 끝: {nxt}\n- 붙일 그림: {", ".join(r+" "+NAME[r] if r in NAME else f"앞 컷 {r[1:].zfill(2)}.png" for r in refs) or "없음"}{link}\n\n시작 그림 ({no.zfill(2)}.png)\n```\n{img}\n```\n영상 ({no.zfill(2)}.mp4)\n```\n{vid}\n```\n')
json.dump(js,open('cuts.json','w'),ensure_ascii=False,indent=1)
r=subprocess.run([sys.executable,CHK,'cuts.json','--need','C1=reddish-brown','--need','C2=white hair','--need','C3=Korean LEFT-HAND DRIVE','--need','C8=full-width horizontal LED light bar','--need','C4=LOT LAYOUT','--report','점검표.md'],capture_output=True,text=True)
print('\n'.join(x for x in r.stdout.splitlines() if '×' in x or '컷 ' in x or '주의' in x))
if r.returncode: os.remove('cuts.json');sys.exit('오류: 문서를 만들지 않음')
c=[sum(x[2]==q for x in sec) for q in(4,6,8)]
print('컷',len(sec),'4/6/8초',c,'그림',len(js),'Veo 3.1 Lite 10크레딧 기준',len(sec)*10)
def why(a,b):
    A,B=int(a),int(b);w=[]
    if (M[a][0]!=M[b][0]): w.append('달이 바뀜')
    elif M[a][1]!=M[b][1]: w.append('시간대가 바뀜')
    else: w.append('장소가 바뀜')
    mid=[k for k in range(A+1,B) if S[k][0]=='패널']
    if mid: w.append('사이에 숫자 화면 '+', '.join(map(str,mid)))
    if (A,B) in((7,8),(15,16),(28,29),(49,50)): w.append('장 카드')
    return ' · '.join(w)
tr='\n'.join(f'| {a}→{b} | '+(f'이어짐 | {END[a][2]}' if a in END else f'바뀜 | {why(a,b)}')+' |' for a,b in zip(ids,ids[1:]))
print('전환',len(ids)-1,'이어짐',len(END))
gt='\n'.join(f'| {n} | {a} | {r} |' for n,a,r in GT)
pan='\n'.join(f'| {k} | {v[2]} | {v[1]} |' for k,v in S.items() if v[0]=='패널')
sh='\n'.join(f'### {i} {nm}\n```\n{flow(f"{STYLE} {p} {TAIL}",True)}\n```\n' for i,nm,p in SHEETS)
head=open('머리.md',encoding='utf-8').read() if os.path.exists('머리.md') else ''
open('법인택시_장면프롬프트_3판_Flow.md','w',encoding='utf-8').write(f'{head}\n## 이어지는 컷 묶음 {len(GT)}개\n\n| 장소·때 | 기준 컷 | 이어지는 컷 |\n|---|---|---|\n{gt}\n\n## 앞 컷 끝 → 다음 컷 시작 {len(ids)-1}곳\n\n| 컷 | 구분 | 어떻게 |\n|---|---|---|\n{tr}\n\n## 기준 그림 {len(SHEETS)}장\n\n{sh}\n## 장면 {len(sec)}컷 (시험할 4번·28번과 그 기준 컷 1번·26번이 맨 앞)\n\n'+'\n'.join(sorted(doc,key=lambda x:not re.match('### (1|4|26|28)번',x)))+f'\n## 직접 만드는 패널 {len(S)-len(sec)}개 (크레딧 0)\n\n| 번호 | 대사 | 화면 |\n|---|---|---|\n{pan}\n')
