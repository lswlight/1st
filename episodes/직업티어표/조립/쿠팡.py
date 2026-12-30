"""11~27번(쿠팡 새벽배송, D등급) 영상. 소리 없음, 크레딧 0.
영상:  PRETENDARD=<글꼴 폴더> python3 쿠팡.py <나올 파일.mp4>
확인용 정지 화면:  ... python3 쿠팡.py --still <폴더>
숫자는 대본 2판과 계산/tier.py 에서 가져옴. 길이는 말 길이 + 0.6초(녹음 뒤 맞춤)."""
import sys
from 공통 import *
C = JOB['쿠팡']; MJ = '카드_쿠팡_민재.jpg'; TR = '카드_1톤트럭.jpg'
SAY = {  # 번호: (말 길이, 자막)
 '11': (3.0, '자, 맨 아래 칸의 주인공부터 만나 보죠'),
 '12': (4.9, '밤 여덟 시 반, 해가 지면 깨어나는|야행성 캐릭터가 등장해요'),
 '13': (4.5, '1톤 트럭이 전액 할부라서,|빈손으로도 고를 수 있어요'),
 '14': (5.1, '대신 이 장비에는,|벗을 수 없는 48개월 할부가 붙어 있어요'),
 '15': (5.5, '주특기는 물량이라,|하룻밤에 상자 280개 가까이를 해치워요'),
 '16': (4.5, '한 달 매출은 559만 원,|겉모습은 꽤 강해 보이죠'),
 '17': (5.5, '물량이 쏟아지는 11월에는,|700만 원을 넘기는 필살기도 나와요'),
 '18': (3.6, '다만 그 필살기는 열두 달에 딱 한 번이었어요'),
 '19': (4.9, '그런데 정산 날이 되면,|할부와 연료비와 보험료가 줄을 서요'),
 '20': (5.5, '다 떼고 남는 돈은 280만 원,|그래도 다섯 중에 두 번째로 많아요'),
 '21': (5.1, '문제는 회복이에요,|낮에 자는 잠으로는 체력이 다 안 차거든요'),
 '22': (5.1, '8월 새벽, 서민재 씨는|상자를 들고 내려오다 발목을 다쳤어요'),
 '23': (5.5, '닷새를 쉬었더니,|대신 뛸 차를 부르는 데만 45만 원이 들었어요'),
 '24': (5.1, '그만두려고 트럭 가격을 알아봤지만,|팔아도 할부가 남았어요'),
 '25': (4.3, '그래서 버는 돈과 시작 비용을 빼면,|전부 1점이에요'),
 '26': (4.9, '상자 하나에 얼마를 받을지도,|이 캐릭터는 정할 수가 없고요'),
 '27': (5.5, '공격은 센데 멈추는 순간 무너지는 캐릭터,|쿠팡 새벽배송은 D예요'),
}
def note(B, st=0): txt(B, '가정', W-60, 52, 30, WHITE if st else DIM, 'Bold', an='r', st=st)

def c11(t):
    B = stage(TIER['D']); board(B, lit='D' if t > .5 else None, g=on(t, .5)*(.86+.14*math.sin(t*5)))
    txt(B, '다섯 직업끼리 비교한 순위 · 가상 인물과 가정한 숫자 사용', W/2, 52, 30, GRAY, 'Bold', an='m'); return B
def ch(t):
    B = stage(TIER['D']); p = pop(t/.45)
    box(B, W/2-150, 250, 300, 300, TIER['D'], 255, 44, a=on(t, 0, .2), sc=p); txt(B, 'D', W/2, 402, 230, INK, 'Black', an='m', a=on(t, 0, .2), sc=p)
    txt(B, 'D등급', W/2, 660, 96, an='m', a=on(t, .5)); txt(B, '맨 아래 칸의 주인공은?', W/2, 770, 50, GRAY, 'Bold', an='m', a=on(t, .9)); return B
def c12(t):
    B = shot('012.jpg', 1.03+.06*ease(t/5.5), .6, .55); a = on(t, .3); chip(B, '밤 8시 30분', 80, 70, YEL, a, 42)
    a = on(t, 2.6); x = 80-50*(1-a); box(B, x, 170, 560, 200, a=a); box(B, x, 170, 12, 200, C, 255, 6, a=a)
    txt(B, '쿠팡 새벽배송', x+44, 236, 66, C, a=a); txt(B, '서민재 38세', x+44, 316, 44, a=a); return B
def c13(t):
    B = stage(C); note(B); a = on(t, .05); p = pop((t-.05)/.4)
    photo(B, MJ, 190, 110, 560, 760, a=a, sc=p, line=C)
    txt(B, '쿠팡 새벽배송', 830, 160, 76, C, a=on(t, .2)); txt(B, '서민재 38세', 830, 246, 44, GRAY, 'Bold', a=on(t, .2))
    for i, (k, v, s) in enumerate([('활동 시간', '밤 8시 30분 ~ 아침 7시', .6), ('1톤 트럭', '2,900만 원 · 전액 4년 할부', 1.1), ('자격증', '6만 원', 1.6)]):
        a = on(t, s); y = 330+i*112; box(B, 830+30*(1-a), y, 900, 96, (38, 43, 60), 255, 18, a=a)
        txt(B, k, 862+30*(1-a), y+48, 38, GRAY, 'Bold', a=a); txt(B, v, 1060+30*(1-a), y+48, 44, a=a)
    a = on(t, 2.3); stat(B, 862, 760, '시작 비용', 3, cl((t-2.6)/.8), C, a, 840); return B
def c14(t):
    B = stage(C); note(B); a = on(t, .05)
    box(B, 190, 120, 760, 700, (30, 35, 50), 255, 28, C, a); txt(B, '장비', 236, 176, 44, GRAY, 'Bold', a=a)
    photo(B, TR, 236, 226, 668, 490, a=a); txt(B, '1톤 트럭', 570, 768, 54, an='m', a=a)
    a = on(t, 1.6, .2); sc = 1+.5*(1-out((t-1.6)/.35))
    box(B, 640, 150, 280, 110, RED, 255, 20, a=a, sc=sc); put(B, lock(WHITE, 62), 662, 173, a, sc); txt(B, '못 벗음', 822, 205, 46, an='m', a=a, sc=sc)
    a = on(t, 2.2); txt(B, '할부 48개월', 1040, 190, 84, YEL, a=a); txt(B, '한 달에 약 70만 원', 1040, 286, 50, a=a)
    for i in range(48):                       # 한 칸 = 한 달
        k = on(t, 2.4+i*.036, .18); box(B, 1040+(i % 12)*59, 390+(i//12)*96, 49, 80, mix((52, 58, 78), RED, k), 255, 10, a=a)
    txt(B, '한 칸이 한 달', 1744, 806, 34, GRAY, 'Bold', an='r', a=a); return B
def c15(t):
    B = shot('015.jpg', 1.03+.06*ease(t/6), .58, .5); note(B, 4); a = on(t, 1.4); y = 70-30*(1-a)
    box(B, 70, y, 590, 250, a=a); txt(B, '하룻밤에 옮긴 상자', 365, y+58, 42, GRAY, 'Bold', an='m', a=a)
    txt(B, f'약 {round(280*out((t-1.7)/2.2))}개', 365, y+158, 116, YEL, an='m', a=a); return B
def c16(t):
    B = stage(C); note(B); txt(B, '월평균 매출', W/2, 250, 58, GRAY, 'Bold', an='m', a=on(t, .1)); q = out((t-.3)/1.5)
    txt(B, f'{round(559*q)}만 원', W/2, 430, 210, YEL, an='m', a=on(t, .2)); bar(B, 360, 620, 1200, 76, .93*q, C, on(t, .2))
    a = on(t, 2.7, .25); chip(B, '겉모습은 강함', W/2, 756, C, a, 46, an='m'); return B
def c17(t):
    B = shot('017.jpg', 1.03+.07*ease(t/6), .55, .5); note(B, 4); a = on(t, .3); chip(B, '11월', 80, 70, YEL, a, 46)
    a = on(t, 2.3, .2); sc = 1+.35*(1-out((t-2.3)/.35)); box(B, 70, 180, 640, 250, a=a, sc=sc, line=YEL)
    txt(B, '필살기: 물량 폭발', 390, 242, 46, C, an='m', a=a, sc=sc); txt(B, '700만 원 +', 390, 344, 106, YEL, an='m', a=a, sc=sc); return B
def c18(t):
    B = stage(C); note(B); txt(B, '월 매출 700만 원을 넘긴 달', W/2, 190, 60, an='m', a=on(t, .05))
    for m in range(12):
        x, y = 330+(m % 6)*214, 300+(m//6)*200; a = on(t, .15+m*.06, .25); k = on(t, 1.6) if m == 10 else 0
        box(B, x, y, 190, 172, mix((44, 50, 70), YEL, k), 255, 22, a=a, sc=1+.08*k); txt(B, f'{m+1}월', x+95, y+86, 56, mix(DIM, INK, k), an='m', a=a)
    txt(B, '열두 달 가운데 한 달', W/2, 776, 60, YEL, an='m', a=on(t, 1.9)); return B
def c19(t):
    B = shot('019.jpg', 1.03+.05*ease(t/5.5), .5, .55); a = on(t, .3); box(B, 60, 50, 800, 260, a=a); txt(B, '매출', 100, 112, 44, a=a)
    v = 1.; xs = 100
    for s, n, d in ((1.9, '할부', 70), (2.8, '연료비', 100), (3.7, '보험료', 109)):
        k = on(t, s, .45); v -= d/559*k; xs += chip(B, n, xs, 214+24*(1-k), RED, k, 38, WHITE)+18
    bar(B, 210, 88, 610, 48, 1., mix(RED, INK, .25), a); w = int(610*v); put(B, _g(610, 48).crop((0, 0, w, 48)), 210, 88, a); return B
@lru_cache(None)
def _g(w, h):
    from 공통 import _box
    return _box(w, h, h//2, C, 255, None)
def c20(t):
    B = stage(C); note(B); X, K = 330, 1260/559; left = 559
    txt(B, '매출', X, 122, 44, GRAY, 'Bold'); txt(B, '559만 원', X+1260, 122, 54, an='r'); box(B, X, 164, 1260, 74, C, 255, 14)
    for i, (n, d) in enumerate([('차 할부', 70), ('운영비', 100), ('세금·보험료', 109)]):
        k = on(t, .3+i*.45, .4); y = 262+i*98; left -= d; x = X+left*K
        box(B, X, y, 1260, 74, (36, 41, 58), 255, 14); box(B, x+30*(1-k), y, d*K, 74, RED, 255, 14, a=k)
        txt(B, n, X+28, y+37, 42, GRAY, 'Bold', a=k); txt(B, f'−{d}만', x-24, y+37, 44, RED, an='r', a=k)
    k = on(t, 1.7, .4); box(B, X, 560, 280*K*max(.05, k), 90, YEL, 255, 14, a=k); txt(B, '손에 쥐는 돈', X+28, 605, 46, INK, a=k*on(t, 2))
    txt(B, '280만 원', X+280*K+36, 605, 84, YEL, a=k)
    a = on(t, 3.1); box(B, X, 700, 1260, 140, (38, 43, 60), 255, 20, a=a); stat(B, X+40, 770, '버는 돈', 4, cl((t-3.2)/.7), C, a, 700)
    txt(B, '×2 = 8점', X+770, 770, 48, YEL, a=on(t, 3.9)); chip(B, '다섯 중 2위', X+1230, 735, YEL, on(t, 3.4), 40, an='r'); return B
def c21(t):
    B = shot('021.jpg', 1.03+.05*ease(t/5.7), .5, .45); a = on(t, .3); box(B, 1200, 60, 650, 210, a=a); v = .14+.36*ease((t-1.2)/2.4)
    txt(B, '체력', 1240, 118, 46, a=a); txt(B, '낮잠으로 회복 중' if t < 3.7 else '절반에서 멈춤', 1810, 118, 38, C if t < 3.7 else RED, 'Bold', an='r', a=a)
    bar(B, 1240, 172, 570, 50, v, C if t < 3.7 else mix(C, RED, on(t, 3.7)), a); return B
def c22(t): return shot('022.jpg', 1.03+.05*ease(t/5.7), .56, .42)     # 다친 장면: 글자·막대 없이 조용히
def c23(t):
    B = stage((70, 80, 104)); note(B); txt(B, '닷새를 쉬는 동안', W/2, 160, 56, GRAY, 'Bold', an='m', a=on(t, .1))
    for i in range(5):
        a = on(t, .2+i*.22); x = 485+i*194; box(B, x, 230, 174, 150, (44, 50, 70), 255, 20, a=a)
        txt(B, f'{i+1}일', x+87, 280, 44, GRAY, 'Bold', an='m', a=a); txt(B, '쉼', x+87, 338, 40, DIM, 'Bold', an='m', a=a)
    a = on(t, 1.9); box(B, 330, 450, 610, 330, (38, 43, 60), 255, 24, a=a); txt(B, '대신 뛸 차', 635, 536, 50, GRAY, 'Bold', an='m', a=a); txt(B, '45만 원', 635, 666, 124, RED, an='m', a=a)
    a = on(t, 3.6); box(B, 980, 450, 610, 330, (38, 43, 60), 255, 24, a=a); txt(B, '못 번 매출', 1285, 536, 50, GRAY, 'Bold', an='m', a=a); txt(B, '119만 원', 1285, 666, 124, GRAY, an='m', a=a); return B
def c24(t):
    B = shot('024.jpg', 1.03+.05*ease(t/5.7), .5, .5); a = on(t, 2.5); box(B, 1130, 50, 730, 262, a=a)
    txt(B, '트럭 판 돈', 1166, 112, 40, a=a); bar(B, 1376, 90, 444, 44, .80*ease((t-2.6)/.7), C, a)
    txt(B, '남은 할부', 1166, 180, 40, a=a); bar(B, 1376, 158, 444, 44, ease((t-3.1)/.7), RED, a)
    txt(B, '팔아도 할부가 남음', 1495, 260, 40, YEL, an='m', a=on(t, 3.8)); return B
SC = [3, 4, 1, 1, 1]
WHY = ['', '', '긴 시간 · 밤일 · 계단 · 부상', '출근 시간도 쉬는 날도 못 정함', '할부 · 고정비 · 회사가 정한 단가']
def c25(t):
    B = stage(C); photo(B, MJ, 130, 110, 480, 720, a=on(t, 0, .2), line=C); txt(B, '쿠팡 새벽배송', 700, 150, 66, C); txt(B, '점수가 높을수록 좋음', 1790, 156, 32, DIM, 'Bold', an='r')
    for i, k in enumerate(STATS):
        s = .15 if i < 2 else 1.9+(i-2)*.38; y = 268+i*122; a = on(t, s, .25); box(B, 670, y-52, 1120, 106, (38, 43, 60), 255, 18, a=a)
        stat(B, 704, y, k, SC[i], cl((t-s-.1)/.5), C, a, 610, '×2' if i == 1 else ''); txt(B, WHY[i], 1344, y, 31, GRAY, 'Bold', a=a)
    return B
def c26(t):
    B = shot('026.jpg', 1.03+.07*ease(t/5.5), .62, .6); a = on(t, .7); box(B, 70, 60, 640, 230, a=a); txt(B, '상자 하나에 받는 돈', 110, 124, 46, a=a)
    k = on(t, 2.6, .25); txt(B, '? 원', 110, 220, 76, YEL, a=a); put(B, lock(RED, 74), 330, 180, k, 1+.4*(1-k)); txt(B, '직접 못 정함', 424, 220, 44, RED, a=k); return B
def c27(t):
    g = on(t, 3.0); B = stage(TIER['D']); board(B, lit='D' if t > 3 else None, g=g); x1, y1 = slot('D'); k = ease((t-2.9)/.55); w, h = 520, 690
    if k < 1:                                 # 큰 카드가 D 칸으로 들어감
        s = pop(t/.4)*(1+(128/690-1)*k); cx, cy = W/2+(x1+64-W/2)*k, 480+(y1+64-480)*k; a = on(t, 0, .15)
        L = _card(); im = L.resize((max(1, int(L.width*s)), max(1, int(L.height*s))), Image.BILINEAR); put(B, im, cx-im.width/2, cy-im.height/2, a*(1-cl((k-.8)/.2)))
    a = on(t, 3.35, .2)
    photo(B, MJ, x1, y1, 128, 128, (.1, .02, .95, .72), 14, a); txt(B, '쿠팡 새벽배송', x1+156, y1+42, 46, a=a); txt(B, '서민재', x1+156, y1+94, 34, GRAY, 'Bold', a=a)
    a = on(t, 3.8); txt(B, '합계', 1270, y1+64, 40, GRAY, 'Bold', an='r', a=a); txt(B, f'{round(14*out((t-3.8)/.7))}점', 1295, y1+62, 84, YEL, a=a); txt(B, '/ 30점', 1500, y1+72, 36, GRAY, 'Bold', a=a); return B
@lru_cache(None)
def _card():
    from 공통 import _box, _cut
    im = Image.new('RGBA', (520, 690), INK+(0,)); put_ = lambda s, x, y: im.alpha_composite(s, (x, y))
    put_(_box(520, 690, 30, (30, 35, 50), 255, C), 0, 0); put_(_cut(MJ, (0, 0, 1, .92), 472, 510, 20), 24, 24)
    d = ImageDraw.Draw(im); d.text((260, 592), '쿠팡 새벽배송', font=F(60), fill=C, anchor='mm'); d.text((260, 648), '서민재 38세', font=F(34, 'Bold'), fill=GRAY, anchor='mm'); return im

CUTS = []
for k, (s, _) in SAY.items():
    CUTS.append((k, s+.6))
    if k == '11': CUTS.append(('ch', 3.0))
def draw(k, t):
    B = globals()['ch' if k == 'ch' else 'c'+k](t)
    if k in SAY: sub(B, t, *SAY[k])
    return B
def frame(j): return draw(*j).tobytes()
def still(j): k, t, p = j; draw(k, t).save(p, quality=90)
if __name__ == '__main__':
    if sys.argv[1] == '--still':
        with Pool(4) as P: P.map(still, [(k, d*q, f'{sys.argv[2]}/{i:02d}_{k}_{n}.jpg') for i, (k, d) in enumerate(CUTS) for n, q in (('a', .5), ('b', .93))])
    else: print(render(CUTS, frame, sys.argv[1]), '초')
