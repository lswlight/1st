"""src.txt -> 표.md, 녹음원고.txt. 길이 계산은 직업티어표 spoken.py. 「그림」은 4·6·8초 컷(남는 시간 0.5~1.3초)에 맞춘다."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../직업티어표/대본'))
from spoken import chars, clip, R
V=sys.argv[1] if len(sys.argv)>1 else ''
t=0; n=0; out=[]; rec=[]; cnt={}; bad=[]; host=[]; run=mx=0
f=lambda x:f'{int(x)//60}:{int(x)%60:02d}'
for l in open(f'src{V}.txt',encoding='utf-8'):
    l=l.strip()
    if not l: continue
    if l.startswith('=='):
        h=l.strip('= '); s0=t; t+=0 if h=='오프닝' else 3; run=0
        out.append(f'\n### {h} ({f(s0)})\n\n| 번호 | 시간 | 종류 | 말 | 컷 | 대사 | 화면 |\n|---|---|---|---|---|---|---|'); rec.append(f'\n[{h}]'); continue
    p=l.split('|'); n+=1; i=n
    if len(p)==4: i=p.pop(0)   # 4판부터 번호를 직접 적는다(그림·녹음 번호가 밀리지 않게)
    k,s,d=p; c=chars(d); T=c/R; cl=clip(d)
    if k=='그림' and (cl is None or cl-T>1.31): bad.append((i,c,d))
    if k!='그림' and T>8: bad.append((i,c,d))
    if k in('민이','인터뷰'): host.append(t)
    run=run+1 if k in('패널','티어표') else 0; mx=max(mx,run)
    out.append(f'| {i} | {f(t)} | {k} | {T:.1f}초 | {f"{cl}초" if k=="그림" else "편집"} | {d} | {s} |'); rec.append(f'{i} {d}')
    a=cnt.setdefault(k,[0,0]); a[0]+=1; a[1]+=T; t+=cl if k=='그림' and cl else T+.5+(1.5 if '망설' in s else 0)
open(f'표{V}.md','w',encoding='utf-8').write('\n'.join(out)+'\n'); open(f'녹음원고{V}.txt','w',encoding='utf-8').write('\n'.join(rec).strip()+'\n')
print('문장',n,'길이',f(t),{k:(a,round(b)) for k,(a,b) in cnt.items()},'패널·티어표 연속',mx)
g=[b-a for a,b in zip(host,host[1:])]; print('민이 등장',[f(x) for x in host],'가장 긴 공백',round(max(g)),'초')
for b in bad: print('고칠 곳',*b)
