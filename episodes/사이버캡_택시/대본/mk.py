"""대사.txt -> 대본 표. 말 길이와 컷 길이(4·6·8초)를 재고, 남는 시간이 0.5~1.3초를 벗어나면 알려 준다."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H+'/../../법인택시/대본')
from spoken import talk, clip
KIND = {'새': '새 그림', '재': '재사용', '패': '숫자 화면', '게': '게임 화면', '정': '민이'}
out, n, t, cnt, bad = [], 0, 0., {}, []
for l in open(H+'/대사.txt', encoding='utf-8').read().splitlines():
    if l.startswith('# '):
        if out: t += 3
        out += ['', f'### {l[2:]} ({int(t)//60}:{int(t)%60:02d})', '', '| 번호 | 시간 | 종류 | 말 | 컷 | 대사 | 화면 |', '|---|---|---|---|---|---|---|']; continue
    k, s, v = l.split('|'); n += 1; d = talk(s); c = clip(s); cnt[k] = cnt.get(k, 0)+1
    if c is None or c-d > 1.31: bad.append((n, round(d*4.94), s))
    out.append(f'| {n} | {int(t)//60}:{int(t)%60:02d} | {KIND[k]} | {d:.1f} | {c}초 | {s} | {v} |'); t += d+.6
print(n, '문장', f'{int(t)//60}분 {int(t)%60}초', {KIND[k]: v for k, v in cnt.items()})
for b in bad: print(b)
open(H+'/표.md', 'w', encoding='utf-8').write('\n'.join(out)+'\n')
