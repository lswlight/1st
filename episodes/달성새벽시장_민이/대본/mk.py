"""대사.txt 를 읽어 시간을 재고 대본_3판.md 를 만든다. python3 mk.py"""
import sys,pathlib
H=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(H.parents[1]/'법인택시/대본'))
from spoken import talk
GAP=.6
for P in ('1편_평일','2편_일요일','2편_토요일'):
    t=0;n=0;o=[];mini=0;sec=[];own=0
    for l in (H/f'대사_{P}.txt').read_text('utf-8').splitlines():
        if not l or l.startswith('# '): continue
        if l.startswith('## '):
            o+=['',f'### {l[3:]} ({int(t)//60}:{int(t)%60:02d})','','| 번호 | 시간 | 종류 | 초 | 대사 | 화면 |','|---|---|---|---|---|---|'];sec.append((l[3:],t));continue
        k,d,v=l.split('|');n+=1
        k,_,c=k.partition('@');s=float(c) if c else 4.0 if '(' in d and '토요일' not in P else talk(d)/(1.1 if '토요일' in P else 1)   # 2편 토요일부터 민이 1.1배. @초: 녹음된 말 길이
        own+=s if k in('본인','통화') else 0
        if s>8: print('너무 긺',n,round(s,1),d)
        o.append(f'| {n} | {int(t)//60}:{int(t)%60:02d} | {k} | {s:.1f} | {d} | {v} |')
        mini+=k=='민이';t+=s+GAP
    total=f'{int(t)//60}분 {int(t)%60}초'
    head=(H/f'머리말_{P}.md').read_text('utf-8')+(H/'머리말_공통.md').read_text('utf-8');head=head.replace('{총길이}',total).replace('{문장}',str(n)).replace('{민이}',str(mini)).replace('{본인}',str(round(own)))
    (H/f'대본_{P}.md').write_text(head+'\n'.join(o)+'\n','utf-8')
    print(P,total,n,'문장, 민이',mini,[(a,round(b)) for a,b in sec])
