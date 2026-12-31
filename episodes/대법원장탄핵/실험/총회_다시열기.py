"""경상국립대 총회를 가상으로 1,000번씩 다시 연다. 실제 표결: 23,373명 중 4,737명 참석, 찬성 4,684명.
가정: 전교생 찬성률이 p일 때, 실제 표가 나오게 하는 참석률을 거꾸로 구해 학생 한 명씩 올지 말지 뽑는다.
실제 전교생 찬성률이 얼마인지 알아내는 계산이 아니다. 같은 결과가 여러 경우에 나올 수 있는지만 본다."""
import numpy as np
N,CAME,YES=23373,4737,4684
r=np.random.default_rng(20261231)
print(f"참석자 중 찬성 {YES/CAME:.2%} / 전교생 중 확인된 찬성 {YES/N:.2%} / 오지 않은 학생 {N-CAME:,}명 {(N-CAME)/N:.1%}")
print(f"가능한 범위 {YES/N:.1%} ~ {(YES+N-CAME)/N:.1%}")
for p in (.989,.9,.7,.5,.3):
    A=round(N*p);B=N-A;qa,qb=YES/A,(CAME-YES)/B
    a=r.binomial(A,qa,1000);b=r.binomial(B,min(qb,1),1000);s=a/(a+b)
    print(f"전교생 찬성 {p:.1%}: 찬성 학생 참석률 {qa:.1%}, 나머지 {qb:.2%} ({qa/qb:.0f}배) → 1,000번 평균 {s.mean():.1%}, 범위 {s.min():.1%}~{s.max():.1%}")
