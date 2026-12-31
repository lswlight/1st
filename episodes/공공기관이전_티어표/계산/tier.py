# 공공기관 이전 티어표 계산. 단위: 만 원, 5년(60개월). 표준 라이브러리만. 실행: python3 tier.py
# 모두 서울 -> 부산으로 옮긴다고 본다. 이사비는 실비 지원이라 받는 돈과 쓰는 돈 양쪽에서 뺀다.
import itertools
M = 60
SOLO, FAM = 20+25+20, 20+50+20          # 월 수당: 기본 + 조기(단신/가족) + 원거리(경상)
solo, fam = SOLO*24, FAM*24             # 2년만 준다
KTX = 5.44*2                            # 서울-부산 왕복(2026년 9월 인하 뒤)
UI = 6.81*240                           # 실업급여 상한 x 240일(50세 미만, 10년 이상 가입 가정)

def calc(room=80, train=50, food=40, settle=350, deal=2000, car=50, pay=290, rest=M):
    weekend = -(room+train+food)*M - settle + solo
    family = -deal - car*M + fam
    quit_ = family - pay*rest + UI
    single = -settle - KTX*M + solo     # 서울 방을 빼고 비슷한 값의 부산 방으로. 서울은 한 달에 한 번
    return dict(독신=single, 외벌이=family, 전근부부=family, 주말부부=weekend, 배우자퇴직=quit_)

def money_pt(x): return 5 if x>=0 else 4 if x>=-3000 else 3 if x>=-6000 else 2 if x>=-10000 else 1
# 지원금(가족 5, 단신 4) / 가족 시간(매일 5, 독신 3, 주말만 2) / 집안 월급(그대로 5, 아직 모름 3, 하나 잃음 1) / 되돌리기(서울 집 그대로거나 방만 빼면 됨 5, 온 집이 옮김 1)
S = dict(독신=(4,3,5,5), 외벌이=(5,5,5,1), 전근부부=(5,5,3,1), 주말부부=(4,2,5,5), 배우자퇴직=(5,5,1,1))
def total(net, w=2): return {k: sum(S[k]) + w*money_pt(net[k]) for k in S}
rank = lambda t: ' > '.join(f'{k} {v}' for k, v in sorted(t.items(), key=lambda x: -x[1]))

if __name__ == '__main__':
    b = calc()
    print('월 수당 단신', SOLO, '가족', FAM, '/ 2년 합계', solo, fam, '/ 실업급여', round(UI))
    print('공식 최대 합계', 350+fam, '/ KTX 왕복', KTX, '/ 매주 4회', round(KTX*4, 1))
    print('5년', {k: round(v) for k, v in b.items()})
    for w in (1, 2, 3): print(f'돈 {w}배:', rank(total(b, w)))
    print('독신이 매주 서울에 가면', round(-350-50*M+solo))
    print('주말부부 3년째부터 1년', -(80+50+40)*12)
    be = next(m for m in range(61) if calc(rest=m)['배우자퇴직'] < b['주말부부'])
    print('배우자가 같은 월급으로 다시 일하면 주말부부보다 나은 마지막 달:', be-1)
    orders = {}
    for r,t,f,s,d,c,p in itertools.product((60,80,100),(45,55),(30,50),(200,500),(1000,3000),(42,58),(290,410)):
        n = calc(r,t,f,s,d,c,p); o = tuple(sorted(S, key=lambda k: -total(n)[k])); orders[o] = orders.get(o,0)+1
    print('메일의 낮은 값~높은 값을 모두 섞었을 때 순위:', orders)
