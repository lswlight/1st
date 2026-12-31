"""영상에 나오는 계산 두 가지. 가상 계산이며 실제 학생들의 생각을 알아낸 것이 아니다.  python3 총회_다시열기.py
1) 계명대 2호 안건: 1,921명 중 1,904명 찬성, 정족수 2,032명. 모자란 111명이 와서 전부 반대했다면?
2) 경상국립대: 재적 23,373명, 표결 4,737명, 찬성 4,684명. 전교생 찬성률을 바꿔 놓고
   실제 표와 맞는 참석률을 거꾸로 구한 뒤, 학생을 한 명씩 뽑아 총회를 1,000번 다시 연다."""
import numpy as np
print("[계명대] 실제 1,904/1,921 =",f"{1904/1921:.1%} → 111명 부족, 불성립")
print("[계명대] 111명이 와서 모두 반대: 1,904/2,032 =",f"{1904/2032:.1%} → 인원을 채우고 과반도 넘음")
N,CAME,YES=23373,4737,4684
r=np.random.default_rng(20261231)
print(f"[경상국립대] 온 학생 중 찬성 {YES/CAME:.1%} / 전교생 중 찬성표 {YES/N:.1%} / 표결에 없던 학생 {N-CAME:,}명 {(N-CAME)/N:.1%}")
print(f"[경상국립대] 전교생 찬성률로 가능한 범위 {YES/N:.1%} ~ {(YES+N-CAME)/N:.1%}")
A=round(N*.989);s=[]
for _ in range(1000):
    come=r.random(N)<CAME/N;s.append(come[:A].sum()/come.sum())
print(f"  전교생 찬성 98.9%, 모두 똑같이 {CAME/N:.1%}가 온다고 놓음 → 1,000번 평균 {np.mean(s):.1%} ({min(s):.1%}~{max(s):.1%})")
for p in (.9,.7,.5,.3):
    A=round(N*p);qa,qb=YES/A,(CAME-YES)/(N-A);s=[]
    prob=np.where(np.arange(N)<A,qa,qb)
    for _ in range(1000):
        come=r.random(N)<prob;s.append(come[:A].sum()/come.sum())
    s=np.array(s);print(f"  전교생 찬성 {p:.0%}: 찬성 학생 {qa:.1%}, 나머지 {qb:.2%}가 온다고 놓음 → 1,000번 평균 {s.mean():.1%} ({s.min():.1%}~{s.max():.1%})")
