"""1~10번(오프닝과 1장) 영상. 11번은 쿠팡.py에 있음. 소리 없음, 크레딧 0. 사용법은 쿠팡.py 와 같음."""
import sys
from 공통 import *
G = (150, 170, 220)
SAY = {
 '1': (4.9, '0원과 1억 4,500만 원,|운전 직업 1등은 어느 쪽일까요?'),
 '2': (4.9, '비싼 장비를 사면 더 세진다고,|다들 그렇게 믿고 시작했어요'),
 '3': (4.9, '그런데 막상 도로에 나가 보니,|돈보다 체력이 먼저 줄었어요'),
 '4': (5.5, '빗길에 넘어지고,|발목을 다치고,|고속도로에서는 차가 멈춰 섰어요'),
 '5': (5.5, '어떤 사람은 트럭을 팔아도,|빚이 120만 원 남는다는 걸 알았어요'),
 '6': (5.1, '그래서 다섯 직업의|연수입과 위험을 따져,|순위를 매겨 봤어요'),
 '7': (5.3, '택시 둘, 배달, 새벽배송,|5톤 트럭.|제일 많이 버는 쪽이 1등일까요?'),
 '8': (5.5, '스탯은 다섯 개, 시작 비용, 버는 돈,|몸 부담, 워라밸, 망할 위험이에요'),
 '9': (5.1, '이 게임의 목표는 먹고사는 거라,|버는 돈은 점수를 두 배로 줘요'),
 '10': (4.9, '단, 매출은 속임수가 많아서,|세금까지 내고 남은 돈만 볼게요'),
}
def c1(t):
    n = pick('001.png'); z = 1.03+.05*ease(t/5.5)
    if os.path.exists(f'{IMG}/{n}'): B = shot(n, z, .5, .6); y = 150
    else:                                      # 임시: 098의 주황 택시 + 085의 흰 택시
        B = Image.new('RGB', (W, H), INK); B.paste(shot('098.jpg', 1.9, .86, .72).crop((480, 0, 1436, H)), (0, 0)); B.paste(shot('085.jpg', 1.75, .62, .62).crop((480, 0, 1436, H)), (964, 0)); y = 150
    box(B, 0, 0, W, 470, (10, 12, 22), 120, 1)       # 첫 화면부터 글자가 보임
    txt(B, '0원', 330, y+40, 190, WHITE, 'Black', an='m', st=10); txt(B, 'VS', 660, y+50, 90, RED, 'Black', an='m', st=8); txt(B, '1억 4,500만 원', 1290, y+40, 150, YEL, 'Black', an='m', st=10)
    txt(B, '운전 직업 1등은?', W/2, y+220, 110, an='m', st=9, sc=1+.04*math.sin(math.pi*cl((t-2.6)/.5))); return B
def c2(t):
    B = shot('002.jpg', 1.03+.07*ease(t/5.5), .5, .5); a = on(t, .5); box(B, 70, 60, 760, 240, a=a); g = ease((t-.9)/2)
    for i, (n, c) in enumerate((('장비 가격', YEL), ('버는 돈', JOB['배달']))): txt(B, n, 110, 132+i*96, 46, c, a=a); bar(B, 340, 112+i*96, 450, 42, .15+.8*g, c, a)
    return B
def c3(t):
    B = shot('003.jpg', 1.03+.1*ease(t/5.5), .5, .65); a = on(t, .4); box(B, 70, 60, 760, 240, a=a)
    for i, (n, c, v) in enumerate((('돈', YEL, .8-.12*ease((t-2)/2.5)), ('체력', RED, .95-.8*ease((t-1.8)/2.8)))): txt(B, n, 110, 132+i*96, 50, c, a=a); bar(B, 260, 112+i*96, 530, 42, v, c, a)
    return B
def c4(t):
    s = 5.5/27; e1, e2 = .12+8*s, .12+14*s                # 자막 토막과 같이 바뀜
    if t < e1: B = shot('073.png', 1.03+.05*t/e1, .5, .5); rain(B, t); return B
    if t < e2: return shot('004_쿠팡.jpg', 1.03+.05*(t-e1)/(e2-e1), .5, .5)
    return shot('004_트럭.png', 1.03+.07*(t-e2)/(6.1-e2), .5, .5)
def c5(t):
    B = stage((70, 80, 104)); note(B)
    for i, (n, w, c, s) in enumerate((('트럭을 판 돈', 900, (150, 162, 196), .4), ('남은 할부', 1060, RED, 1.2))):
        a = on(t, s); y = 240+i*180; txt(B, n, 480, y+60, 54, GRAY, 'Bold', an='r', a=a); box(B, 520, y, max(40, int(w*out((t-s)/.8))), 120, c, 255, 16, a=a)
    a = on(t, 2.4); txt(B, '모자란 돈', 700, 710, 60, GRAY, 'Bold', an='m', a=a); txt(B, '120만 원', 1140, 706, 140, RED, an='m', a=a); return B
CX = [W/2+(i-2)*330 for i in range(5)]
def backs(B, t, lit=-1., y=300, t0=.6):
    for i, k in enumerate(('택시', '택시', '오토바이', '1톤', '5톤')):
        a = on(t, t0+i*.14, .3); yy = y+90*(1-pop((t-t0-i*.14)/.45)); put(B, back(.58), CX[i]-150, yy, a)
        if i < lit: g = cl(lit-i); box(B, CX[i]-122, yy+28, 245, 344, (34, 40, 60), 255, 14, a=g); s = sil(k, 220); put(B, s, CX[i]-110, yy+120, g)
def c6(t): B = stage(G); board(B, a=on(t, .05)); box(B, 0, 0, W, 900, (12, 14, 22), 120, 1, a=on(t, .5)); backs(B, t); return B
def c7(t):
    B = stage(G); board(B); box(B, 0, 0, W, 900, (12, 14, 22), 120, 1); L = sum(cl((t-s)/.35) for s in (.15, .4, .9, 1.5, 2.5)); backs(B, t, L, t0=-9)
    txt(B, '1등은?', W/2, 180, 130, YEL, 'Black', an='m', a=on(t, 3.7, .2), st=8, sc=pop((t-3.7)/.4)); return B
def ch(t):
    B = stage(G); p = pop(t/.45); txt(B, '스탯 보는 법', W/2, 400, 150, an='m', a=on(t, 0, .2), sc=p)
    for i in range(5): box(B, W/2-300+i*122, 540, 108, 44, YEL, 255, 12, a=on(t, .5+i*.12))
    txt(B, '이 이야기는 전체가 가상의 내용입니다', W/2, 760, 44, GRAY, 'Bold', an='m', a=on(t, .3)); return B
WHY = ['적게 들수록 높은 점수', '손에 쥐는 돈이 많을수록', '덜 힘들수록 높은 점수', '출근 시간·쉬는 날을 내가 정할수록', '잃을 돈이 적을수록']
def lines(B, t, ts, x2=0.):
    txt(B, '점수가 높을수록 좋음', W-190, 130, 40, YEL, 'Bold', an='r', a=on(t, .3)); txt(B, '스탯 다섯 개', 190, 130, 60)
    for i, k in enumerate(STATS):
        a = on(t, ts[i], .25); y = 200+i*132; h = YEL if i == 1 and x2 > 0 else None; box(B, 190, y, 1540, 114, mix((38, 43, 60), YEL, .16*x2 if i == 1 else 0), 255, 20, h, a)
        txt(B, k, 236, y+57, 54, a=a); txt(B, WHY[i], 1690, y+57, 38, GRAY, 'Bold', an='r', a=a)
        for n in range(5): box(B, 560+n*92, y+34, 80, 46, mix((66, 72, 92), YEL, cl((t-ts[i]-.1)/.4*5-n)), 255, 10, a=a)
def c8(t): B = stage(G); lines(B, t, [1.25, 1.85, 2.55, 3.2, 3.9]); return B
def c9(t):
    B = stage(G); k = on(t, 2.2); lines(B, t+9, [0]*5, k); txt(B, '×2', 1050, 389, 84, YEL, 'Black', a=k, sc=pop((t-2.2)/.4)); a = on(t, 3.6, .25); chip(B, '합계 30점', W/2, 40, YEL, a, 48, an='m'); return B
def c10(t):
    B = shot('010.png' if os.path.exists(f'{IMG}/010.png') else '010.jpg', 1.03+.06*ease(t/5.5), .45, .6); a = on(t, .6); box(B, 70, 60, 860, 250, a=a)
    txt(B, '매출', 116, 128, 60, mix(WHITE, DIM, on(t, 1.4)), a=a); k = on(t, 1.4, .3); box(B, 108, 124, int(20+130*k), 8, RED, 255, 4, a=k); txt(B, '세금까지 내고 남은 돈', 116, 236, 72, YEL, a=on(t, 2.3)); return B

CUTS = cuts_of(SAY, '7'); draw = run(globals())
def frame(j): return draw(*j).tobytes()
def still(j): k, t, p = j; draw(k, t).save(p, quality=90)
if __name__ == '__main__': main(CUTS, frame, still, sys.argv)
