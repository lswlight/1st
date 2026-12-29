"""cuts.txt + 대본/src.txt -> 장면 프롬프트 문서. promptcheck 오류가 있으면 결과를 지우고 멈춘다."""
import re,json,subprocess,sys,os
sys.path.insert(0,'../대본')
from spoken import clip,talk
CHK='/home/user/lswlight/4th/skills/youtube-studio/scripts/promptcheck.py'
STYLE='Photorealistic live-action film still, natural skin texture, realistic Korean TV documentary look, 35mm lens, 16:9.'
TAIL='No readable text, no subtitles, no watermark. The Hyundai emblem on the car is allowed; no other logos. No objects beyond those described. Every person has two arms, two hands and five fingers on each hand.'
SEO='Seo-jin is exactly the woman in reference sheet C1: an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, no moles or marks on her face'
rd=lambda f:[l.rstrip('\n').split('|') for l in open(f,encoding='utf-8') if l.strip() and l[0]!='#']
CK={a:(k,e) for a,k,e in rd('clothes.txt')}
DAY={};DL=rd('days.txt')
for nm,cs,o,p in DL:
    for c in cs.split(): assert c not in DAY,c; DAY[c]=(nm,o,p)
PARK='Mr. Park is exactly the man in reference sheet C2: a Korean man in his 60s, thinning white hair, no glasses, '
SEA=dict(January='bare leafless trees, cold midwinter air, people wear thick padded coats',February='bare leafless trees, small patches of old snow, people wear thick padded coats',
 March='yellow forsythia in bloom, trees with the first small buds, cool early-spring air, people wear light jackets',April='cherry trees in bloom, mild spring air, people wear light clothes',
 May='fresh green leaves, warm spring air, people wear light clothes',June='full green leaves, warm early-summer air, people wear short sleeves',July='dense green trees, hot midsummer air, people wear short sleeves',**{'early September':'trees still full and green, late-summer heat, people still wear short sleeves'},August='dense green trees, hot humid summer air, people wear short sleeves',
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
 C6='The student is exactly the boy in reference sheet C6: a Korean high school boy, short black hair, plain summer school uniform with a white short-sleeve shirt and navy trousers, no badge.',
 C7='ROOM LAYOUT (reference C7): a small modern Korean studio apartment, one table by the window on the left, a single bed at the back right.')
LOOK='an ordinary 34-year-old Korean woman, long softly wavy glossy reddish-brown hair worn down, clear bright eyes, fresh natural makeup with a healthy glow, warm friendly smile, healthy balanced build, upright relaxed posture, no jewelry, no glasses, no moles or marks on her face'
OLD='a Korean man in his 60s, thinning white hair, no glasses, kind wrinkled face, average build'
FIRST={'C1':'C1a','C2':'C2a'}
def csheet(i):
    who=LOOK if i[:2]=='C1' else OLD;b=FIRST[i[:2]]
    return ('' if i==b else 'Exactly the same person, face and hairstyle as in the attached character sheet; only the clothes change. ')+f'Character sheet on a plain light gray background: front, three-quarter, side and back full-body views plus one face close-up of the same person, {who}. The person wears exactly the same single outfit in every view: {CK[i][1]}.'
SHEETS=[(i,('서진' if i[:2]=='C1' else '맞교대 기사')+' — '+CK[i][0]+(' (이 사람 그림 중 가장 먼저 만든다)' if i==FIRST[i[:2]] else f' ({FIRST[i[:2]]}.png을 붙여서 만든다)'),csheet(i)) for i in CK]+[
('C3','쏘나타 택시 실내(고정)',IN+' Sheet with three clean views of exactly the same interior, nobody inside: from the front passenger seat looking left at the driver\'s seat, from the middle of the rear seat looking forward, and from between the front seats looking at the rear seat. Clear daylight, no sunset.'),
('C8','쏘나타 택시 외부(고정)',EX+' Sheet with four clean views of exactly the same car, nobody inside: front left three-quarter, rear right three-quarter, driver\'s left side, straight front. Clear daylight, no sunset.'),
('C4','차고지',LOT+' Two clean views, nobody there: one in clear daylight, one in the evening with floodlights on.'),
('C5','회사 사무실',ROOM['C5']+' One wide view, nobody there, daylight.'),
('C6','학생','Character sheet on a plain light gray background: front and side views plus one face close-up of a Korean high school boy, short black hair, plain summer school uniform with a white short-sleeve shirt and navy trousers with no badge.'),
('C7','서진의 원룸',ROOM['C7']+' One wide view in the evening, nobody there, one lamp on.')]
S={};n=0
for l in open('../대본/src2.txt',encoding='utf-8'):
    if '|' in l: n+=1;S[n]=l.strip().split('|')
rows=[l.rstrip('\n').split('|') for l in open('cuts.txt',encoding='utf-8') if l.strip() and l[0]!='#']
assert [int(r[0]) for r in rows]==[k for k,v in S.items() if v[0]!='패널'],'컷 번호와 대본이 안 맞음'
chars=lambda d:len(re.sub(r'[\s,.!?"\'「」]','',d))
TONE={**dict.fromkeys(['1','8','10','55','65','66'],'cheerful and lively'),**dict.fromkeys(['3','7','60','63'],'steady and honest'),**dict.fromkeys(['22','44','46','48'],'a little tired and quiet')}
NAME={i:('서진 ' if i[:2]=='C1' else '맞교대 기사 ')+CK[i][0] for i in CK}|dict(C3='쏘나타 실내',C4='차고지',C5='사무실',C6='학생',C7='원룸',C8='쏘나타 외부')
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
        who.append(SEO+f', wearing exactly {CK[DAY[no][1]][1]}'+'.')
    if 'Mr. Park' in scene:
        assert 'C2' in refs,no
        who.append(PARK+'wearing exactly '+CK[DAY[no][2]][1]+'.')
    if 'Seo-jin' not in scene: refs=[r for r in refs if r!='C1']
    refs=[r for r in refs if r!='C3'];place=[]
    if cam in INC: refs.append('C3');place.append(IN)
    if cam in EXC or (cam not in INC and re.search('taxi',scene)) or 'C4' in refs: refs.append('C8');place.append(EX)
    if 'C4' in refs: place.append(LOT)
    place+=[ROOM[r] for r in refs if r in ROOM]
    refs=[DAY[no][1] if r=='C1' else DAY[no][2] if r=='C2' else r for r in refs]
    refs=list(dict.fromkeys(refs));link='';prev=''
    if no in GR:
        nm,a,txt=GR[no];place.append(f'CONTINUITY: {txt}.')
        if a!=no:
            refs.append(f'S{a}');prev=f' The attached previous shot shows only the look of this place and its light; take the framing from this text.'+(' Take the people, clothes and season only from this text.' if nm=='한강 길가' else ' Anyone who also appears in it wears exactly the same clothes, shoes and hairstyle as in it.')
        link=f'\n- 이어지는 묶음: {nm}'+(' (이 묶음의 기준 컷, 먼저 만든다)' if a==no else f' ({a.zfill(2)}.png을 함께 붙인다)')
    if 'Seo-jin' in scene and cam in('PASS','SIDE','WIND','BACK'): place.append('Her seatbelt is fastened.')
    if refs: who.append('Use the attached images only for the people, the car and the place; a completely new camera angle and framing; do not copy the reference composition.'+prev)
    if k=='말': place.append('LOOK: soft flattering key light on her face, shallow depth of field, the background softly blurred'+(' with glowing city lights.' if tm in('night','evening') else '.')+' Natural upper-body framing with her face as the focus.')
    img=' '.join([STYLE,f'Camera: {CAM[cam]}',f'Scene: {scene}',*who,'Place: Seoul, South Korea, 2026.',*place,f'SEASON: {mon} 2026, {SEA[mon]}. Time: {LIGHT[tm]}.',TAIL]);img=flow(img)
    D=clip(d);assert D and D-talk(d)<=1.3,('말이 컷 길이와 안 맞음(넘치거나 빈 시간이 김)',no,D,round(talk(d),1),d)
    if k=='말': vid=f'The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. {mot} The car stays exactly as in the start image. She speaks Korean in the same clear, bright voice of a woman in her 30s in every shot, {TONE[no]}, lips matching the words: "{d}" She starts speaking right away, says only these words once, and finishes just before the clip ends. The camera stays still. Quiet ambient sound, no music. No subtitles or on-screen text.'
    else: vid=f'The start image comes to life. Everyone keeps exactly the same clothes, hair and face as in the start image; nobody puts on or takes off anything. {mot} Any car stays exactly as in the start image. Natural real-time motion; nobody speaks and no one moves their lips as if talking. Slight handheld movement. Ambient sound only, no speech, no music. No subtitles or on-screen text.'
    e=END[no][1] if no in END else 'the movement settles into a calm, steady moment'
    a='Ambient sound only' if k!='말' else 'Quiet ambient sound'
    assert vid.count(a)==1; vid=vid.replace(a,f'In the last second, {e}. '+a)
    nx=ids[ids.index(no)+1] if no!=ids[-1] else None
    nxt=f'{nx}번으로 이어짐: {END[no][2]}' if no in END else (f'{nx}번으로 장면이 바뀜' if nx else '영상 끝')
    js.append(dict(id=no,refs=refs,prompt=img,month=mon.split()[-1],time='night' if tm in('night','evening') else tm));sec.append((no,k,D))
    doc.append(f'### {no}번 · {k} · {D}초(말 {talk(d):.1f}초) · {mon} {tm}\n\n- 대사: {d}\n- 화면: {S[int(no)][1]}\n{'- 날: '+DAY[no][0]+chr(10) if no in DAY else ''}- 끝: {nxt}\n- 붙일 그림: {", ".join(r+" "+NAME[r] if r in NAME else f"앞 컷 {r[1:].zfill(2)}.png" for r in refs) or "없음"}{link}\n\n시작 그림 ({no.zfill(2)}.png)\n```\n{img}\n```\n영상 ({no.zfill(2)}.mp4)\n```\n{vid}\n```\n')
# 옷 점검: 같은 날=같은 옷, 이어지는 컷=같은 날, 날이 바뀌면 바로 앞에 보인 옷과 달라야 함
see=[r[0] for r in rows if 'Seo-jin' in r[5] or 'Mr. Park' in r[5]]
assert set(ids)==set(DAY),('날이 빠지거나 남음',set(ids)^set(DAY))
assert all(DAY[c][1]!='-' for c in see),'사람이 보이는데 옷이 없음'
pairs=[(a,b) for a,b,_,_ in LK]+[(a,x) for nm,a,r in GT if nm!='한강 길가' for x in r.split()]
bad=[(a,b) for a,b in pairs if a in DAY and b in DAY and DAY[a][0]!=DAY[b][0]]
bad+=[(a,b,'날이 바뀌었는데 같은 옷') for a,b in zip(see,see[1:]) if DAY[a][0]!=DAY[b][0] and (DAY[a][1]==DAY[b][1] or DAY[a][2] and DAY[a][2]==DAY[b][2])]
bad+=[(nm,'한 날에 달이 둘') for nm,cs,_,_ in DL if len({M[c][0] for c in cs.split()})>1]
assert not bad,('옷 오류',bad)
print('날',len(DL),'이어지는 쌍',len(pairs),'옷 오류',len(bad))
wt='\n'.join(f'| {nm} | {", ".join(cs.split())} | '+(f'{o} {CK[o][0]}' if o!='-' else '인물 안 보임')+' | '+(f'{p} {CK[p][0]}' if p else '')+' |' for nm,cs,o,p in DL)
json.dump(js,open('cuts.json','w'),ensure_ascii=False,indent=1)
r=subprocess.run([sys.executable,CHK,'cuts.json',*[x for i in CK for x in('--need',f'{i}={CK[i][1]}')],'--need','C3=Korean LEFT-HAND DRIVE','--need','C8=full-width horizontal LED light bar','--need','C4=LOT LAYOUT','--report','점검표.md'],capture_output=True,text=True)
print('\n'.join(x for x in r.stdout.splitlines() if '×' in x or '컷 ' in x or '주의' in x))
if r.returncode: os.remove('cuts.json');sys.exit('오류: 문서를 만들지 않음')
c=[sum(x[2]==q for x in sec) for q in(4,6,8)]
print('컷',len(sec),'4/6/8초',c,'그림',len(js),'Veo 3.1 Lite 10크레딧 기준',len(sec)*10)
def why(a,b):
    A,B=int(a),int(b);w=[]
    if (M[a][0]!=M[b][0]): w.append('날이 바뀜' if M[a][0].split()[-1]==M[b][0].split()[-1] else '달이 바뀜')
    elif M[a][1]!=M[b][1]: w.append('시간대가 바뀜')
    else: w.append('장소가 바뀜')
    mid=[k for k in range(A+1,B) if S[k][0]=='패널']
    if mid: w.append('사이에 숫자 화면 '+', '.join(map(str,mid)))
    if (A,B) in((7,8),(22,23),(33,35),(48,49),(59,60)): w.append('장 카드')
    return ' · '.join(w)
tr='\n'.join(f'| {a}→{b} | '+(f'이어짐 | {END[a][2]}' if a in END else f'바뀜 | {why(a,b)}')+' |' for a,b in zip(ids,ids[1:]))
print('전환',len(ids)-1,'이어짐',len(END))
gt='\n'.join(f'| {n} | {a} | {r} |' for n,a,r in GT)
pan='\n'.join(f'| {k} | {v[2]} | {v[1]} |' for k,v in S.items() if v[0]=='패널')
sh='\n'.join(f'### {i} {nm}\n```\n{flow(f"{STYLE} {p} {TAIL}",True)}\n```\n' for i,nm,p in SHEETS)
head=open('머리.md',encoding='utf-8').read() if os.path.exists('머리.md') else ''
open('법인택시_장면프롬프트_8판_Flow.md','w',encoding='utf-8').write(f'{head}\n## 이어지는 컷 묶음 {len(GT)}개\n\n| 장소·때 | 기준 컷 | 이어지는 컷 |\n|---|---|---|\n{gt}\n\n## 날마다 입는 옷\n\n| 이야기 속 날 | 컷 | 서진 | 맞교대 기사 |\n|---|---|---|---|\n{wt}\n\n## 앞 컷 끝 → 다음 컷 시작 {len(ids)-1}곳\n\n| 컷 | 구분 | 어떻게 |\n|---|---|---|\n{tr}\n\n## 기준 그림 {len(SHEETS)}장\n\n{sh}\n## 장면 {len(sec)}컷 (시험할 3번·22번과 그 기준 컷 1번·20번이 맨 앞)\n\n'+'\n'.join(sorted(doc,key=lambda x:not re.match('### (1|3|20|22)번',x)))+f'\n## 직접 만드는 패널 {len(S)-len(sec)}개 (크레딧 0)\n\n| 번호 | 대사 | 화면 |\n|---|---|---|\n{pan}\n')
