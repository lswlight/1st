"""녹음원고3.txt -> 녹음원고3_읽기.txt. 숫자와 등급 글자를 읽는 소리로 바꾸고 장마다 파일 이름을 붙인다."""
import os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H+'/../../법인택시/대본')
from spoken import num
NAMES = ['00_오프닝','01_맵과스탯','02_D등급','03_C등급','04_B등급','05_A등급','06_S등급','07_결론']
FIX = [('2년이면','이 년이면'),('2년뿐','이 년뿐'),('37퍼센트','삼십칠 퍼센트'),('5,200원','5,200 원'),('174곳','백일흔네 곳'),('86.9퍼센트','팔십육 점 구 퍼센트'),('43.5퍼센트','사십삼 점 오 퍼센트'),
       ('38.8퍼센트','삼십팔 점 팔 퍼센트'),('76.8퍼센트','칠십육 점 팔 퍼센트'),
       ('D부터','디부터'),('D예요','디예요'),('C등급','씨등급'),('C예요','씨예요'),('B등급','비등급'),('B예요','비예요'),
       ('A등급','에이등급'),('A예요','에이예요'),('S예요','에스예요')]
secs=[]
for l in open(H+'/녹음원고3.txt',encoding='utf-8').read().splitlines():
    if l.startswith('['): secs.append([]); continue
    if not l.strip(): continue
    n,s=l.split(' ',1)
    for a,b in FIX: s=s.replace(a,b)
    s=re.sub(r'\d[\d,]*\d|\d',num,s); assert not re.search(r'[0-9A-Za-z%.](?=[0-9A-Za-z%])|[0-9A-Za-z%]',s),s
    secs[-1].append((int(n),s))
assert len(secs)==8 and [n for x in secs for n,_ in x]==list(range(1,73))
out=[]
for name,ls in zip(NAMES,secs):
    out+=[f'===== {name}_{ls[0][0]:03d}-{ls[-1][0]:03d}.wav =====']+[f'{n:03d} {s}' for n,s in ls]+['']
open(H+'/녹음원고3_읽기.txt','w',encoding='utf-8').write('\n'.join(out))
