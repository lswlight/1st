"""대사.txt 를 읽어 시간을 재고 대본_1판.md 를 만든다. python3 mk.py"""
import sys,pathlib
H=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(H.parents[1]/'법인택시/대본'))
from spoken import talk
GAP=.6
t=0;n=0;o=[];mini=0;sec=[]
for l in (H/'대사.txt').read_text('utf-8').splitlines():
    if not l or l.startswith('# '): continue
    if l.startswith('## '):
        o+=['',f'### {l[3:]} ({int(t)//60}:{int(t)%60:02d})','','| 번호 | 시간 | 종류 | 초 | 대사 | 화면 |','|---|---|---|---|---|---|'];sec.append((l[3:],t));continue
    k,d,v=l.split('|');n+=1;s=talk(d)
    if s>8: print('너무 긺',n,round(s,1),d)
    o.append(f'| {n} | {int(t)//60}:{int(t)%60:02d} | {k} | {s:.1f} | {d} | {v} |')
    mini+=k=='민이';t+=s+GAP
total=f'{int(t)//60}분 {int(t)%60}초'
head=(H/'머리말.md').read_text('utf-8').replace('{총길이}',total).replace('{문장}',str(n)).replace('{민이}',str(mini))
(H/'대본_1판.md').write_text(head+'\n'.join(o)+'\n','utf-8')
print(total,n,'문장, 민이',mini,[(a,round(b)) for a,b in sec])
