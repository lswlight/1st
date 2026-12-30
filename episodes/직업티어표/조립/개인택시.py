"""79~95번(개인택시, S등급) 영상. 소리 없음, 크레딧 0. 사용법은 쿠팡.py 와 같음."""
import sys
from 공통 import *
J = '개인택시'; C = JOB[J]
SAY = {
 '79': (5.1, '그래서 1등은,|1억 4,500만 원짜리 캐릭터 개인택시예요'),
 '80': (5.1, '차보다 면허가 네 배나 비싸서,|시작 비용은 당연히 1점이에요'),
 '81': (4.9, '심지어 돈이 있어도,|교육 추첨에 붙어야만 고를 수가 있어요'),
 '82': (5.5, '그럼 엄청나게 세야 하는데,|한 달에 남는 돈은 213만 원이에요'),
 '83': (3.6, '0원짜리 기본 캐릭터와|고작 4만 원 차이죠'),
 '84': (4.9, '여기까지 보면 바가지 같지만,|이 캐릭터는 방어력이 달라요'),
 '85': (5.3, '첫 번째 기술은 시간이에요,|출근도 퇴근도 쉬는 날도 내 마음이죠'),
 '86': (5.3, '정만수 씨는 28년 만에 처음,|평일 낮에 아내와 병원에 갔어요'),
 '87': (5.1, '결재를 올릴 사람도,|교대 시간을 맞출 사람도 이제 없으니까요'),
 '88': (5.1, '두 번째는 면허예요,|게임을 그만둘 때 되팔 수 있는 장비거든요'),
 '89': (5.3, '법인택시는 열쇠를 놓고 가지만,|이쪽은 그만둬도 재산이 남아요'),
 '90': (5.5, '물론 무적은 아니라서,|새벽에 신호 앞에서 깜빡 잠든 날도 있었어요'),
 '91': (4.7, '새벽 운행을 그만둔 뒤로,|몸 부담은 4점까지 올라왔고요'),
 '92': (5.7, '면허 가격이 7,000만 원대까지 떨어진 적도 있으니,|위험은 4점이에요'),
 '93': (5.1, '그리고 마지막 결승,|배달과 개인택시가 18점으로 만났어요'),
 '94': (3.6, '동점이면 일하는 시간이|더 짧은 쪽이 이겨요'),
 '95': (4.9, '화려하지 않아도 끝까지 버티는 캐릭터,|개인택시가 S예요'),
}
def ch(t): return chapter(t, 'S', '마지막 한 장')
def c79(t):
    B = stage(TIER['S']); board(B, lit='S', g=on(t, .1)*(.8+.2*math.sin(t*5)))
    for j in RANK[:4]: row(B, j)
    box(B, 0, 0, W, H, (12, 14, 22), 222, 1, a=on(t, .3)); q = ease((t-2.6)/.8); w = abs(math.cos(math.pi*q)); im = bigcard(J) if q > .5 else back(); im = im.resize((max(2, int(im.width*w)), im.height), Image.BILINEAR)
    put(B, im, W/2-im.width/2, 480-345, on(t, .2)); a = on(t, 1.2); txt(B, '1억 4,500만 원', 1270, 480, 90, YEL, a=a, st=5); return B
def c80(t): B = entry(t, J, [('면허', '약 1억 1,500만 원 · 시세', .3), ('차', '2,800만 원', .9), ('기타', '160만 원', 1.4)], '모두', '약 1억 4,500만 원', 1, 2., 3.); note(B); return B
def c81(t): B = shot('081.jpg', 1.03+.06*ease(t/5.5), .5, .4); info(B, 1290, 60, 560, '돈만으로는 안 됨', '교육 추첨', YEL, on(t, 1.6), 96); return B
def c82(t): B = stage(C); note(B); flow(B, t, C, 420, [('차 유지비 · 차 바꿀 돈', 130), ('세금·보험료', 77)], '213만 원', 1.); stat(B, 540, 770, '버는 돈', 2, cl((t-4.2)/.5), C, on(t, 4.), 780, '×2'); return B
def c83(t):
    B = stage(C); note(B); txt(B, '한 달에 손에 쥐는 돈', W/2, 170, 56, GRAY, 'Bold', an='m', a=on(t, .05))
    for i, (j, v, s) in enumerate((('법인택시', 209, .1), (J, 213, .5))):
        a = on(t, s); y = 290+i*170; txt(B, j, 480, y+55, 54, JOB[j], an='r', a=a); w = int(880*v/213*max(.05, out((t-s)/.7))); box(B, 520, y, w, 110, JOB[j], 255, 16, a=a); txt(B, f'{"약 " if i == 0 else ""}{v}만 원', 1430, y+55, 60, a=a)
    txt(B, '차이는 4만 원', W/2, 730, 100, YEL, an='m', a=on(t, 1.7), sc=pop((t-1.7)/.4)); return B
def c84(t): B = shot('084.jpg', 1.03+.06*ease(t/5.5), .5, .5); chip(B, '방어력이 다름', 80, 70, C, on(t, 3., .25), 56); return B
def c85(t):
    B = shot('085.jpg', 1.03+.06*ease(t/5.9), .62, .55); chip(B, '기술 1: 시간', 80, 70, C, on(t, .4, .25), 56); x = 80
    for s, n in ((2.1, '출근'), (2.7, '퇴근'), (3.3, '쉬는 날')): x += chip(B, n, x, 188, YEL, on(t, s, .25), 46)+18
    chip(B, '모두 내 마음', 80, 290, WHITE, on(t, 4.1, .25), 46); return B
def c86(t): return shot('086.jpg', 1.03+.08*ease(t/5.9), .5, .5)
def c87(t): B = shot('087.jpg', 1.03+.06*ease(t/5.7), .4, .45); chip(B, '결재 없음', 1840, 60, WHITE, on(t, .8, .25), 46, an='r'); chip(B, '교대 없음', 1840, 162, WHITE, on(t, 2.3, .25), 46, an='r'); return B
def c88(t):
    B = stage(C); chip(B, '기술 2: 면허', W/2, 110, C, on(t, .3, .25), 60, an='m'); a = on(t, .8)
    box(B, 260, 290, 600, 360, (38, 43, 60), 255, 28, C, a); txt(B, '면허 시세', 560, 384, 50, GRAY, 'Bold', an='m', a=a); txt(B, '약 1억', 560, 484, 84, YEL, an='m', a=a); txt(B, '1,500만 원', 560, 580, 84, YEL, an='m', a=a)
    txt(B, '→', W/2, 470, 110, WHITE, 'Black', an='m', a=on(t, 1.9)); a = on(t, 2.2); box(B, 1060, 290, 600, 360, (38, 43, 60), 255, 28, a=a); txt(B, '그만둘 때', 1360, 400, 56, GRAY, 'Bold', an='m', a=a); txt(B, '되팔 수 있음', 1360, 530, 88, an='m', a=a)
    txt(B, '산 지 5년 안에는 제한 · 61세 이상은 예외', W/2, 760, 40, GRAY, 'Bold', an='m', a=on(t, 3.)); return B
def c89(t):
    B = shot('089.jpg', 1.03+.06*ease(t/5.9), .55, .5); a = on(t, .5); box(B, 60, 50, 800, 236, a=a); txt(B, '그만두면 남는 것', 100, 104, 38, GRAY, 'Bold', a=a)
    for i, (n, v, c, s) in enumerate((('법인택시', '없음', GRAY, .9), ('개인택시', '면허', YEL, 3.))): k = on(t, s); txt(B, n, 100+i*380, 172, 40, JOB[n], a=k); txt(B, v, 100+i*380, 236, 64, c, a=k)
    return B
def c90(t): return shot('090.jpg', 1.03+.08*ease(t/6.1), .35, .45)
def c91(t): return bigstat(t, J, '몸 부담', 4, '허리 통증은 남아 있음', '새벽 운행을 그만둔 뒤 기준', 2., 3.2)
def c92(t):
    B = stage(C); note(B); txt(B, '면허 시세', W/2, 150, 56, GRAY, 'Bold', an='m', a=on(t, .05))
    for i, (n, v, w, c, s) in enumerate((('지금', '약 1억 1,500만 원', 1., C, .2), ('낮았던 때', '7,000만 원대', 7500/11500, RED, 1.1))):
        a = on(t, s); y = 230+i*150; txt(B, n, 440, y+50, 48, GRAY, 'Bold', an='r', a=a); q = int(820*w*max(.05, out((t-s)/.8))); box(B, 480, y, q, 100, c, 255, 16, a=a); txt(B, v, 480+820*w+30, y+50, 52, a=a)
    txt(B, '넣은 돈을 되찾는 데 약 5년 8개월', W/2, 600, 46, GRAY, 'Bold', an='m', a=on(t, 2.4)); stat(B, 540, 740, '망할 위험', 4, cl((t-4.1)/.6), C, on(t, 3.8), 780); return B
def c93(t):
    B = shot('093.jpg', 1.0, .5, .5); s = 2.7
    txt(B, '결승', W/2, 110, 110, YEL, 'Black', an='m', a=on(t, .5, .2), st=8, sc=pop((t-.5)/.4))
    for x, j in ((480, '배달'), (1440, J)): a = on(t, s); box(B, x-230, 700, 460, 200, a=a, line=JOB[j]); txt(B, WHO[j][0], x, 752, 46, JOB[j], an='m', a=a); txt(B, '18점', x, 836, 104, YEL, an='m', a=a)
    return B
def c94(t):
    B = stage(C); note(B); txt(B, '동점이면: 한 주에 일하는 시간', W/2, 180, 60, GRAY, 'Bold', an='m', a=on(t, .05))
    for i, (j, v, s) in enumerate((('배달', 55, .3), (J, 45, .6))):
        a = on(t, s); y = 310+i*180; w = on(t, 2.1) if i else 0; txt(B, j, 480, y+60, 58, JOB[j], an='r', a=a); q = int(900*v/55*max(.05, out((t-s)/.8))); box(B, 520, y, q, 120, JOB[j], 255, 18, a=a); txt(B, f'{v}시간', 520+900*v/55+30, y+60, 68, a=a)
        if i: chip(B, '승리', 1540, y+18, YEL, w, 50)
    return B
def c95(t): return place(t, J, 2.8, RANK[:4])

CUTS = [('ch', 3.0)]+cuts_of(SAY); draw = run(globals())
def frame(j): return draw(*j).tobytes()
def still(j): k, t, p = j; draw(k, t).save(p, quality=90)
if __name__ == '__main__': main(CUTS, frame, still, sys.argv)
