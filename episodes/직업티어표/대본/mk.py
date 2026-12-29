"""src.txt(종류|화면|대사) -> 표.md, plain.txt. 초당 4.94자, 문장 사이 0.5초, 장 카드 3초."""
import sys
from spoken import chars as CH,clip
V=sys.argv[1] if len(sys.argv)>1 else ''  # 2판은 python3 mk.py 2
R,G,C=4.94,.5,3
t=0;n=0;out=[];plain=[];cnt={};run=mx=0;bad=[]
f=lambda x:f'{int(x)//60}:{int(x)%60:02d}'
for l in open(f'src{V}.txt',encoding='utf-8'):
    l=l.strip()
    if not l: continue
    if l.startswith('=='):
        h=l.strip('= ');run=0
        if h!='오프닝': t+=C
        out.append(f'\n### {h} ({f(t-(0 if h=="오프닝" else C))})\n')
        if h.startswith('1장'): out.append('(장 카드 아래 작은 글: 이 이야기는 전체가 가상의 내용입니다)\n')
        out.append('| 번호 | 시간 | 종류 | 말 길이 | 컷 길이 | 대사 | 화면 |\n|---|---|---|---|---|---|---|');plain.append(l);continue
    k,s,d=l.split('|');n+=1;c=CH(d);T=c/R;film=k in('재사용','새영상');cl=clip(d)
    if film and (cl is None or cl-T>1.31): bad.append((n,c,d))
    if not film and T>7.5: bad.append((n,c,d))
    run=0 if film else run+1;mx=max(mx,run)
    out.append(f'| {n} | {f(t)} | {k} | {T:.1f}초 | {str(cl)+"초" if film else "편집"} | {d} | {s} |');plain.append(f'{n} {d}')
    a=cnt.setdefault(k,[0,0]);a[0]+=1;a[1]+=T+G;t+=T+G
open(f'표{V}.md','w',encoding='utf-8').write('\n'.join(out)+'\n')
open(f'plain{V}.txt','w',encoding='utf-8').write('\n'.join(plain)+'\n')
print('문장',n,'길이',f(t),{k:(a,round(b)) for k,(a,b) in cnt.items()},'패널·티어표 연속 최대',mx)
print(*[o for o in out if o.startswith('\n###')]);print('길이 고칠 곳(4초 14~17, 6초 24~27, 8초 34~37자):');[print(*b) for b in bad]
