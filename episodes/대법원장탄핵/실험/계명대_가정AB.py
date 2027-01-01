"""계명대 1호 안건(탄핵소추 규탄)으로 총회를 1,000번 다시 연다. 가상 계산이며 실제 학생들의 생각을 조사한 것이 아니다.
재학생 20,319명, 표결 2,238명, 규탄 찬성 2,227명(99.5%).  python3 계명대_가정AB.py"""
import numpy as np
N,CAME,YES=20319,2238,2227
r=np.random.default_rng(20270101)
print(f"찬성 {YES/CAME:.1%} / 표결 참여 {CAME/N:.1%} / 표결에 없던 학생 {N-CAME:,}명 {(N-CAME)/N:.1%}")
def run(name,p,even=False):
    A=round(N*p);qa,qb=(CAME/N,)*2 if even else (YES/A,(CAME-YES)/(N-A));pr=np.where(np.arange(N)<A,qa,qb);s=[]
    for _ in range(1000):
        c=r.random(N)<pr;s.append(c[:A].sum()/c.sum())
    print(f"{name}: 탄핵 반대 {p:.1%}, 반대 학생 {qa:.1%}·나머지 {qb:.3%} 참석 → {qa/qb:.0f}배, 1,000번 평균 {np.mean(s):.1%} ({min(s):.1%}~{max(s):.1%})")
run("가정 A",YES/CAME,True);run("가정 B",.5);run("참고 90%",.9);run("참고 30%",.3)
