"""src2.txt -> 표 + 시간 계산. 초당 4.94자(9탄 실측), 문장 사이 0.5초, 장 카드 3초."""
import re
from spoken import chars as CH,clip
R,G,C=4.94,.5,3
t=0;n=0;out=[];plain=[];cnt={};run=0;mx=0;long=[];ints={}
f=lambda x:f'{int(x)//60}:{int(x)%60:02d}'
for l in open('src2.txt',encoding='utf-8'):
    l=l.strip()
    if not l: continue
    if l.startswith('=='):
        h=l.strip('= ');run=0
        if h!='오프닝':
            ints[h]=t; t+=C
        out.append(f'\n### {h} ({f(t)})\n')
        if h.startswith('1장'): out.append('(장 카드 아래 작은 글: 이 이야기는 전체가 가상의 내용입니다)\n')
        out.append('| 번호 | 시간 | 종류 | 말 길이 | 컷 길이 | 대사 | 화면 |\n|---|---|---|---|---|---|---|'); plain.append(l); continue
    k,s,d=l.split('|');n+=1
    chars=CH(d);dur=chars/R+G
    if clip(d) is None: long.append((n,round(dur,1)))
    run=run+1 if k=='패널' else 0;mx=max(mx,run)
    out.append(f'| {n} | {f(t)} | {k} | {chars/R:.1f}초 | {str(clip(d))+'초' if k!='패널' else '편집'} | {d} | {s} |');plain.append(f'{n} {d}')
    c=cnt.setdefault(k,[0,0]);c[0]+=1;c[1]+=dur;t+=dur
open('표2.md','w',encoding='utf-8').write('\n'.join(out)+'\n')
open('plain2.txt','w',encoding='utf-8').write('\n'.join(plain)+'\n')
print('문장',n,'길이',f(t),{k:(a,round(b)) for k,(a,b) in cnt.items()},'패널 연속 최대',mx,'8초 넘음',long,ints)
