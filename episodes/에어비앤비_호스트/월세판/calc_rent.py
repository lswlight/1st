# 월세판 돈 계산(단위: 만 원, 모두 가정). 예약·수수료·비용은 대본/calc.py 와 같다.
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','대본'))
import calc
REMODEL={'도배·장판·페인트':250,'손님 욕실':450,'창호·단열':350,'전기·조명':150,'방수·철거·폐기물':200}
RENT_OLD,RENT_NEW,WORK_MONTHS=80,130,2
extra=RENT_NEW-RENT_OLD
run=sum(r[-1] for r in calc.rows); setup=sum(calc.START); rem=sum(REMODEL.values())
acc=-(setup+rem+extra*WORK_MONTHS)
print('문 열기 전',round(acc,1),'(리모델링',rem,'준비',setup,'공사 중 월세 차액',extra*WORK_MONTHS,')')
for r in calc.rows:
    acc+=r[-1]-extra; print('%2d월 운영%6.1f 월세차액 뺀%6.1f 누적%8.1f'%(r[0],r[-1],r[-1]-extra,acc))
y2=sum(n*11.5*(1-.155)-n*calc.VAR for n in calc.N)-extra*12
print('1년 운영',round(run,1),'1년 뒤',round(acc,1),'| 2년째(같은 예약, 취소 없음)',round(y2,1),'2년 끝',round(acc+y2,1))
print('월세 130 전부를 비용으로 보면 1년 뒤',round(-setup-rem+run-RENT_NEW*(12+WORK_MONTHS),1))
