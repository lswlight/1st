# 직업 티어표 계산. 단위: 만 원(월). 표준 라이브러리만 사용. 실행: python3 tier.py
# 세 줄로 맞춘다: A 차 굴리고 남은 돈(할부·세금 전) / B 할부 뺀 뒤 / C 세금·보험료까지 뺀, 손에 쥐는 돈

# 법인택시: 근로자 몫 = 국민연금 4.75, 건강 3.595, 장기요양 0.4724, 고용 0.9 (%) / 소득세·지방세 약 3.6만은 가정
beob = 2828 / 12
beob_c = beob * (1 - (4.75 + 3.595 + 0.4724 + 0.9) / 100) - 3.6

gaein_b = 420 - 130                      # 9탄 대본. 차 교체 적립 15만 원까지 뺀 값
gaein_c = gaein_b - (27 + 25 + 25)

coup_b = 559 - 170                       # 11탄 대본. 할부 70만 원 포함해 뺀 값
coup_a = coup_b + 70
coup_c = coup_b - (37 + 32 + 40)

truck_a = 1100 - 320 - 220               # 1탄 영상. 하반기 평균 기준
truck_b = truck_a - 165
truck_c = 340                            # 영상의 "약 340만 원 남짓"

bae_side_c = (2150 - 445) / 12           # 2탄 영상. 부업, 세금 75만 원까지 뺀 값
bae_side_a = (2150 - 445 + 75) / 12
bae_full_a = 381 - 95                    # 전업: 국토교통부 2022년 조사(6개 도시 1,200명, 월 25.3일)
bae_full_c = bae_full_a - (27 + 25 + 25) # 세금·보험료는 수입이 비슷한 개인택시 값을 빌린 가정

money = {
    "법인택시": (beob, beob, beob_c), "개인택시": (gaein_b, gaein_b, gaein_c),
    "배달(부업, 영상)": (bae_side_a, bae_side_a, bae_side_c),
    "배달(전업, 조사)": (bae_full_a, bae_full_a, bae_full_c),
    "쿠팡 새벽배송": (coup_a, coup_b, coup_c), "5톤 트럭": (truck_a, truck_b, truck_c),
}
print("월, 만 원        A     B     C   C×12")
for k, (a, b, c) in money.items():
    print(f"{k:12s} {a:5.0f} {b:5.0f} {c:5.0f} {c*12:6.0f}")

def cost_pt(x):   # 시작 비용
    return 5 if x <= 100 else 4 if x <= 500 else 3 if x <= 3000 else 2 if x <= 10000 else 1
def pay_pt(c):    # 손에 쥐는 돈
    return 5 if c >= 330 else 4 if c >= 270 else 3 if c >= 240 else 2 if c >= 200 else 1

# 몸: 걸리는 항목 수(주 50시간 넘음, 밤·새벽 일, 짐·계단, 1년 안에 다치거나 아픔, 외박)
# 자유: 스스로 정하는 것 수(출근 시간, 쉬는 날)
# 위험: 걸리는 항목 수(빚 1,000만 이상, 그만두면 원금 깨질 수 있음, 쉬어도 고정비 월 50만 이상, 단가·계약을 남이 정함)
jobs = {  # 시작 비용, C, 몸, 자유, 위험, 주당 시간(동점일 때)
    "법인택시":     (0,     beob_c,     2, 0, 1, 60),
    "개인택시":     (14500, gaein_c,    1, 2, 1, 45),
    "배달":         (270,   bae_full_c, 4, 2, 1, 55),
    "쿠팡 새벽배송": (2906,  coup_c,     4, 0, 4, 55),
    "5톤 트럭":     (11500, truck_c,    4, 1, 4, 65),
}
def pts(j):
    s, c, body, free, risk, _ = jobs[j]
    return [cost_pt(s), pay_pt(c), max(1, 5 - body), 1 + 2 * free, max(1, 5 - risk)]
for w in (1, 2, 3):
    tot = {j: sum(pts(j)) + (w - 1) * pts(j)[1] for j in jobs}
    order = sorted(jobs, key=lambda j: (-tot[j], jobs[j][5]))
    print(f"버는 돈 {w}배:", " > ".join(f"{j} {tot[j]}" for j in order))
print("점수(시작 비용, 버는 돈, 몸, 자유, 위험):", {j: pts(j) for j in jobs})
