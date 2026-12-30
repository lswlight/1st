"""96~103번(최종 순위) 영상. 소리 없음, 크레딧 0. 사용법은 쿠팡.py 와 같음."""
import sys
from 공통 import *
G = (150, 170, 220)
SAY = {
 '96': (3.4, '완성된 표를 보면,|이상한 점이 하나 있어요'),
 '97': (4.3, '공격력 1등과 2등이,|맨 아래 두 칸에 있다는 거예요'),
 '98': (5.3, '반대로 위쪽 세 자리는,|버는 돈이 모두 210만 원 안팎이었어요'),
 '99': (4.9, '남보다 더 번 돈은 공짜가 아니라,|잠과 허리로 낸 값이었어요'),
 '100': (5.1, '하지만 버는 돈을 세 배로 치면,|1등은 5톤 트럭으로 바뀌어요'),
 '101': (5.1, '게임과 다른 건 하나,|이 캐릭터들은 다시 시작하기가 어려워요'),
 '102': (4.7, '여러분이라면 어떤 캐릭터를,|맨 윗자리에 놓으시겠어요?'),
 '103': (4.9, '다음 편에서도 우리 곁에 있는|직업의 1년을 정산해 볼게요'),
}
def ch(t):
    B = stage(G); txt(B, '최종 순위', W/2, 400, 170, an='m', a=on(t, 0, .2), sc=pop(t/.45))
    for i, k in enumerate('SABCD'): a = on(t, .5+i*.12); box(B, W/2-390+i*160, 540, 140, 140, TIER[k], 255, 24, a=a); txt(B, k, W/2-320+i*160, 611, 100, INK, 'Black', an='m', a=a)
    return B
def full(B):
    board(B)
    for j in RANK: row(B, j, lab=False)   # 합계 글자 자리에 연수입이 들어감
# 연수입: 계산/tier.py 의 C(세금·보험료까지 뺀 한 달 돈) x 12, 십만 원 단위로 반올림
YR = {'개인택시': '2,560', '배달': '2,510', '법인택시': '2,510', '트럭': '4,080', '쿠팡': '3,360'}
def years(B, t):
    for i, j in enumerate(RANK):
        a = on(t, .3+i*.12, .25); y = BY+'SABCD'.index(WHO[j][6])*RH; txt(B, f'연 약 {YR[j]}만 원', 1070, y+74, 46, WHITE, 'Bold', an='m', a=a)
    txt(B, '연수입: 세금까지 내고 남은 한 달 돈 × 12 · 5톤 트럭은 자리 잡은 뒤 기준 · 가정', W/2, 52, 32, GRAY, 'Bold', an='m', a=on(t, .3))
def c96(t): B = stage(G); full(B); years(B, t); return B
def c97(t):
    B = stage(G); full(B); years(B, 9); k = on(t, .5); box(B, BX-10, BY-10, 1440, RH*3, (17, 20, 31), 190, 10, a=k)
    for i, (r, n, s) in enumerate((('C', '버는 돈 1등', .6), ('D', '버는 돈 2등', 1.4))):
        j = next(j for j in RANK if WHO[j][6] == r); a = on(t, s, .25); y = BY+'SABCD'.index(r)*RH; box(B, BX-7, y-7, 1434, RH+2, TIER[r], 0, 20, YEL, a); box(B, 890, y+4, 360, RH-20, (38, 43, 60), 255, 10, a=a); txt(B, f'연 약 {YR[j]}만 원', 1070, y+44, 46, YEL, 'Bold', an='m', a=a); chip(B, n, 1070, y+80, YEL, a, 36, an='m')
    return B
def c98(t):
    B = shot('098.jpg', 1.03+.05*ease(t/5.9), .6, .6); note(B, 4); a = on(t, .8); box(B, 70, 60, 820, 330, a=a); txt(B, '한 달에 손에 쥐는 돈', 110, 112, 40, GRAY, 'Bold', a=a)
    for i, (j, v, s) in enumerate((('개인택시', '213만 원', 1.2), ('배달', '약 209만 원', 1.8), ('법인택시', '약 209만 원', 2.4))): k = on(t, s); y = 184+i*76; txt(B, WHO[j][6], 130, y, 54, TIER[WHO[j][6]], 'Black', a=k); txt(B, j, 210, y, 50, JOB[j], a=k); txt(B, v, 850, y, 56, YEL, an='r', a=k)
    return B
def c99(t): return shot('099.jpg', 1.0+.03*ease(t/5.5), .5, .5)
R2 = {'개인택시': 18, '배달': 18, '법인택시': 17, '트럭': 16, '쿠팡': 14}; R3 = {'트럭': 21, '개인택시': 20, '배달': 20, '법인택시': 19, '쿠팡': 18}
def c100(t):
    B = stage(G); a = on(t, .1); q = ease((t-1.9)/1.1); o2, o3 = list(R2), list(R3)
    txt(B, '버는 돈을', 880, 120, 60, GRAY, 'Bold', an='r', a=a); w = chip(B, '두 배' if q < .5 else '세 배', 900, 70, YEL, a, 58); txt(B, '로 치면', 912+w, 120, 60, GRAY, 'Bold', a=a)
    for j in sorted(R2, key=lambda j: j != '트럭', reverse=True):
        y = 200+134*(o2.index(j)+(o3.index(j)-o2.index(j))*q); v = R2[j]+(R3[j]-R2[j])*q; top = j == '트럭' and q > .95; box(B, 300, y, 1320, 120, (38, 43, 60), 255, 20, YEL if top else None, a)
        photo(B, WHO[j][3], 316, y+10, 100, 100, WHO[j][4], 14, a); txt(B, WHO[j][0], 446, y+60, 46, JOB[j], a=a); bar(B, 800, y+40, 620, 40, v/25, JOB[j], a); txt(B, f'{round(v)}점', 1590, y+60, 56, YEL if top else WHITE, an='r', a=a)
    return B
def c101(t): return shot('101.jpg', 1.0+.03*ease(t/5.7), .5, .5)
def c102(t):
    B = stage(G); board(B)
    for i, j in enumerate(RANK):
        k = cl((t-.2-i*.12)/.6)
        if k < 1: n, _, _, f, bx, *_ = WHO[j]; x, y = slot(WHO[j][6]); photo(B, f, x, y+k*k*900, 128, 128, bx, 14, 1-k); txt(B, n, x+156, y+42+k*k*900, 46, a=1-k)
    a = on(t, 2.2)*(.7+.3*math.sin(t*5)); box(B, BX-7, BY-7, 1434, RH+2, TIER['S'], 0, 20, YEL, a); txt(B, '여러분의 1등은?', BX+798, BY+74, 80, YEL, an='m', a=on(t, 2.2)); return B
def c103(t): return shot(pick('103.png', '085.jpg'), 1.1-.07*ease(t/5.5), .5, .5)

CUTS = [('ch', 3.0)]+cuts_of(SAY); draw = run(globals())
def frame(j): return draw(*j).tobytes()
def still(j): k, t, p = j; draw(k, t).save(p, quality=90)
if __name__ == '__main__': main(CUTS, frame, still, sys.argv)
