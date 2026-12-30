"""28~45번(5톤 트럭, C등급) 영상. 소리 없음, 크레딧 0. 사용법은 쿠팡.py 와 같음.
부상·빚·고장 장면(40, 41, 42)과 가족 장면(38)은 글자를 거의 얹지 않고 조용히."""
import sys
from 공통 import *
C = JOB['트럭']; CP = JOB['쿠팡']; DH = '카드_트럭_도현.jpg'; P38 = '../그림시험/038_트럭_웹툰풍_휴대폰뒷면.jpg'
SAY = {
 '28': (5.3, '다음은 덩치로 보나 버는 돈으로 보나,|이 도로의 대형 몬스터예요'),
 '29': (5.1, '입장료만 1억 1,500만 원이라,|시작 비용은 바로 1점이고요'),
 '30': (5.1, '자리를 잡으면 한 달 매출이 1,100만 원,|숫자만 보면 최종 보스죠'),
 '31': (5.3, '하지만 덩치만큼 많이 먹어서,|연료비만 320만 원이 나가요'),
 '32': (5.3, '할부와 세금까지 다 먹이고 나면,|주인 몫은 340만 원이에요'),
 '33': (5.3, '처음부터 센 것도 아니에요,|첫 달에는 오히려 40만 원을 잃었죠'),
 '34': (4.7, '그래도 버는 돈은 5점,|다섯 캐릭터 중 유일한 만점이에요'),
 '35': (5.3, '이 캐릭터의 숨은 기술은 기다리기예요,|짐 하나에 세 시간 넘게요'),
 '36': (4.9, '돌아올 짐을 못 구하면,|15만 원을 길에 뿌리며 빈 차로 와요'),
 '37': (5.1, '게다가 일주일에 나흘은,|집이 아니라 운전석 뒤에서 자야 해요'),
 '38': (5.3, '둘째 아이 운동회 날에도,|김도현 씨는 영상통화로만 응원했어요'),
 '39': (5.3, '그래도 약속을 꼭 지키며 단골을 얻자,|빈 차로 오는 날이 줄었어요'),
 '40': (5.1, '가장 바쁜 11월 새벽,|고속도로에서 엔진 경고등이 켜졌어요'),
 '41': (4.7, '수리비는 380만 원,|닷새 동안 매출은 0원이었어요'),
 '42': (4.9, '차는 멈춰 있는데,|할부금 날짜는 하루도 멈춰 주지 않았어요'),
 '43': (4.9, '일감을 고를 수 있어서 자유는 3점,|몸과 위험은 1점이에요'),
 '44': (4.9, '쿠팡과 붙이면 시작 비용은 지지만,|버는 돈과 자유로 이겨요'),
 '45': (4.7, '가장 세지만 집에 못 돌아오는 캐릭터,|5톤 트럭은 C예요'),
}
def ch(t): return chapter(t, 'C', '덩치가 가장 큰 캐릭터')
def c28(t): B = shot('028.png', 1.03+.08*ease(t/5.9), .42, .6); nametag(B, '5톤 트럭', '김도현 44세', C, on(t, 2.9), 70); return B
def c29(t):
    B = stage(C); note(B); photo(B, DH, 190, 110, 560, 760, a=on(t, .05), sc=pop((t-.05)/.4), line=C)
    txt(B, '5톤 트럭', 830, 160, 76, C, a=on(t, .2)); txt(B, '김도현 44세', 830, 246, 44, GRAY, 'Bold', a=on(t, .2))
    for i, (k, v, s) in enumerate([('트럭', '7,500만 원 · 전액 대출', .4), ('번호판', '3,500만 원', .75), ('세금·보험', '500만 원', 1.1)]):
        a = on(t, s); y = 300+i*88; x = 830+30*(1-a); box(B, x, y, 900, 76, (38, 43, 60), 255, 16, a=a); txt(B, k, x+32, y+38, 38, GRAY, 'Bold', a=a); txt(B, v, x+250, y+38, 42, a=a)
    a = on(t, 1.5); txt(B, '입장료', 862, 632, 44, GRAY, 'Bold', a=a); txt(B, '1억 1,500만 원', 1080, 630, 84, YEL, a=a)
    stat(B, 862, 770, '시작 비용', 1, cl((t-3.1)/.4), C, on(t, 2.8), 840); return B
def c30(t):
    B = stage(C); note(B); txt(B, '자리 잡은 뒤 월평균 매출', W/2, 190, 54, GRAY, 'Bold', an='m', a=on(t, .1)); q = out((t-.4)/1.8)
    txt(B, f'{round(1100*q):,}만 원', W/2, 370, 210, YEL, an='m', a=on(t, .2)); a = on(t, .3)
    for y, n, v, c in ((560, '5톤 트럭', 1100*q, C), (664, '쿠팡 새벽배송', 559*cl(q*1100/559), CP)):
        txt(B, n, 560, y+33, 42, GRAY, 'Bold', an='r', a=a); bar(B, 600, y, 1000, 66, v/1100, c, a)
    chip(B, '최종 보스', W/2, 784, C, on(t, 3.3, .25), 46, an='m'); return B
def c31(t):
    B = shot('031.png', 1.03+.06*ease(t/5.9), .5, .5); note(B, 4); a = on(t, 1.9); box(B, 70, 60, 620, 250, a=a); txt(B, '한 달 연료비', 380, 124, 44, GRAY, 'Bold', an='m', a=a)
    txt(B, f'{round(320*out((t-2.2)/1.8))}만 원', 380, 222, 116, RED, an='m', a=a); return B
def c32(t):
    B = stage(C); note(B); flow(B, t, C, 1100, [('연료비', 320), ('보험·수수료·통행료·정비', 220), ('할부', 165), ('세금·보험료', 55)], '약 340만 원', .55)
    txt(B, '자리 잡은 뒤 한 달', W/2, 750, 40, GRAY, 'Bold', an='m', a=on(t, 3.2)); return B
def c33(t):
    B = shot('033.png', 1.03+.06*ease(t/5.9), .4, .42); note(B, 4); a = on(t, 2.7); box(B, 1250, 90, 600, 250, a=a); txt(B, '첫 달', 1550, 154, 46, GRAY, 'Bold', an='m', a=a)
    txt(B, '−40만 원', 1550, 252, 112, RED, an='m', a=a); return B
def c34(t):
    B = stage(C); txt(B, '버는 돈', W/2, 190, 70, an='m', a=on(t, .05))
    for i in range(5): k = cl((t-.4)/.8*5-i); box(B, 410+i*224, 300, 204, 150, mix((52, 58, 78), C, k), 255, 26, a=on(t, .05), sc=1+.08*math.sin(math.pi*k))
    txt(B, '5점', 740, 580, 150, C, an='m', a=on(t, 1.3)); txt(B, '×2 = 10점', 1180, 584, 110, YEL, an='m', a=on(t, 1.8)); chip(B, '다섯 중 유일한 만점', W/2, 730, YEL, on(t, 2.3, .25), 48, an='m'); return B
def glass(B, x, y, v, a):                      # 모래시계. v: 떨어진 모래 0~1
    k = 3; w, h = 110, 170; im = Image.new('RGBA', (w*k, h*k), YEL+(0,)); d = ImageDraw.Draw(im); P = lambda *p: [(px*k, py*k) for px, py in p]
    f = 1-v; d.polygon(P((18+34*(1-f), 20+58*(1-f)), (92-34*(1-f), 20+58*(1-f)), (58, 80), (52, 80)), fill=YEL)
    b = v; d.polygon(P((18, 150), (92, 150), (92-30*b*.5, 150-46*b), (18+30*b*.5, 150-46*b)), fill=YEL)
    if 0 < v < 1: d.line(P((55, 80), (55, 148)), fill=YEL, width=3*k)
    d.line(P((14, 16), (52, 84), (14, 152)), fill=WHITE, width=5*k, joint='curve'); d.line(P((96, 16), (58, 84), (96, 152)), fill=WHITE, width=5*k, joint='curve')
    for yy in (8, 152): d.rounded_rectangle((6*k, yy*k, 104*k, (yy+11)*k), 5*k, fill=WHITE)
    put(B, im.resize((w, h), Image.LANCZOS), x, y, a)
def c35(t):
    B = shot('035.png', 1.03+.06*ease(t/5.9), .55, .55); note(B, 4); a = on(t, 1.2); box(B, 70, 60, 660, 230, a=a); q = cl((t-1.5)/3); glass(B, 104, 90, q, a)
    txt(B, '숨은 기술: 기다리기', 244, 124, 44, C, a=a); m = int(180*q); txt(B, '3시간 넘게' if q >= 1 else f'{m//60}시간 {m%60:02d}분', 244, 220, 80, YEL, a=a); return B
def c36(t):
    B = shot('036.png', 1.03+.06*ease(t/5.5), .62, .5); note(B, 4); a = on(t, .5); chip(B, '짐칸: 비어 있음', 80, 70, WHITE, a, 44)
    a = on(t, 2); box(B, 70, 180, 600, 240, a=a); txt(B, '길에 뿌린 돈', 370, 244, 44, GRAY, 'Bold', an='m', a=a); txt(B, f'−{round(15*out((t-2.2)/1.5))}만 원', 370, 338, 110, RED, an='m', a=a); return B
def c37(t):
    B = shot('037.png', 1.03+.05*ease(t/5.7), .4, .6); a = on(t, .3); box(B, 1060, 50, 800, 236, a=a); txt(B, '일주일', 1096, 106, 40, GRAY, 'Bold', a=a)
    txt(B, '차에서 자는 밤: 나흘', 1824, 106, 40, YEL, an='r', a=on(t, 1.7))
    for i in range(7): k = on(t, .7+i*.25, .2) if i < 4 else 0; box(B, 1096+i*105, 152, 94, 100, mix((66, 72, 92), YEL, k), 255, 16, a=a); txt(B, '차' if i < 4 else '집', 1143+i*105, 202, 44, mix(GRAY, INK, k), an='m', a=a*(k if i < 4 else 1))
    return B
def c38(t): return shot(P38, 1.03+.06*ease(t/5.9), .4, .45)
def c39(t):
    B = shot('039.png', 1.03+.05*ease(t/5.9), .45, .6); a = on(t, 1.6); box(B, 210, 30, 1500, 108, a=a); g = ease((t-2)/2)
    for x, n, w, v, c in ((250, '단골', 110, .15+.65*g, C), (890, '빈 차로 오는 날', 290, .8-.5*g, RED)): txt(B, n, x, 84, 40, a=a); bar(B, x+w, 63, 480, 42, v, c, a)
    return B
@lru_cache(None)
def glow():
    n = 340; im = Image.new('L', (n, n)); im.putdata([int(150*cl(1-math.hypot(x-n/2, y-n/2)/(n/2))**2) for y in range(n) for x in range(n)]); o = Image.new('RGBA', (n, n), (255, 168, 40)); o.putalpha(im); return o
def c40(t):                                    # 경고등만 천천히 깜빡임
    z = 1.03+.09*ease(t/5.7); B = shot('040.png', z, .529, .463); u = .5-.5/z; f = lambda c: min(max(c-.5/z, 0), 1-1/z)
    put(B, glow(), (.529-f(.529))*z*W-170, (.463-f(.463))*z*H-170, .5-.5*math.cos(t*3.2)); return B
def c41(t): B = stage((70, 80, 104)); note(B); rest5(B, t, ('수리비', '380만 원', RED), ('닷새 매출', '0원', GRAY), 1.1, 2.4); return B
def c42(t): return shot('042.png', 1.03+.06*ease(t/5.5), .35, .5)
SC = [1, 5, 1, 3, 1]
WHY = ['', '', '긴 시간 · 밤일 · 짐 · 외박', '일감을 고를 수 있음', '대출 · 고정비 · 남이 정한 운임']
def c43(t): return statcard(t, '트럭', SC, WHY, t2=.7)
def c44(t):
    B = stage(C)
    for x, f, n, c in ((130, DH, '5톤 트럭', C), (1390, '카드_쿠팡_민재.jpg', '쿠팡 새벽배송', CP)): photo(B, f, x, 110, 400, 560, (.02, 0, .98, .82), a=on(t, .05), line=c); txt(B, n, x+200, 740, 54, c, an='m', a=on(t, .1))
    txt(B, 'VS', W/2, 160, 110, YEL, 'Black', an='m', a=on(t, .2), sc=pop((t-.2)/.4))
    for i, (k, l, r, s) in enumerate((('시작 비용', 1, 3, .9), ('버는 돈', 5, 4, 2.5), ('시간 자유', 3, 1, 3.3))):
        y = 270+i*186; a = on(t, s, .25); w = on(t, s+.35, .25); box(B, 580, y, 760, 160, (38, 43, 60), 255, 20, a=a); txt(B, k, W/2, y+80, 46, an='m', a=a)
        for x, v, c, win in ((680, l, C, l > r), (1240, r, CP, r > l)):
            if win: box(B, x-84, y+16, 168, 128, c, 60, 18, c, a*w)
            txt(B, f'{v}점', x, y+80, 76, mix(GRAY, c, w) if win else mix(GRAY, DIM, w), an='m', a=a)
    return B
def c45(t): return place(t, '트럭', 2.6, ['쿠팡'])

CUTS = [('ch', 3.0)]+cuts_of(SAY)
def draw(k, t):
    B = globals()['ch' if k == 'ch' else 'c'+k](t)
    if k in SAY: sub(B, t, *SAY[k])
    return B
def frame(j): return draw(*j).tobytes()
def still(j): k, t, p = j; draw(k, t).save(p, quality=90)
if __name__ == '__main__': main(CUTS, frame, still, sys.argv)
