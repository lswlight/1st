# 달마다의 돈 계산(단위: 만 원, 모두 가정). 표준 라이브러리만 사용.
N=[8,10,17,22,21,18,15,11,17,22,17,12]
VAR=(76*0.8+76*0.5+190*0.35)/190          # 세탁 8천/팀, 소모품 5천/팀, 전기·가스·수도 3,500/박
START=[90,45,90,70,15,20,8.75]            # 침대, 침구3벌, 가구·가전, 냉난방기, 소방·안전, 문·잠금, 등록비
CAN=[(2,.50),(3,.25),(3,.25)]             # 8월 취소 3건: 박수, 수수료율
QUILT={3:15}                              # 3월에 새로 산 이불 한 벌
cf=sum(n*11.5*r for n,r in CAN)
rows=[]
for m,n in enumerate(N,1):
    p=11.5 if m>=7 else 10
    pre=16 if m==5 else (n if m<5 else 0)
    s=n*p; f=pre*p*.03+(n-pre)*p*.155; v=n*VAR+QUILT.get(m,0); c=cf if m==8 else 0
    rows.append((m,n,s,f,v,c,s-f-v-c))
if __name__=='__main__':
    acc=-sum(START)
    for r in rows:
        acc+=r[-1]; print('%2d월 %2d박 매출%6.1f 수수료%5.1f 비용%5.1f 취소%5.1f 월수입%6.1f 누적%7.1f'%(*r,acc))
    T=[sum(r[i] for r in rows) for i in range(1,7)]
    print('합계',[round(x,1) for x in T],'첫비용',sum(START),'잔액',round(T[-1]-sum(START),1),'월',round((T[-1]-sum(START))/12,1))
    print('취소',[(n,n*11.5,round(n*11.5*r,3)) for n,r in CAN],cf)
