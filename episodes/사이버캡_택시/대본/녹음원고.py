"""대사.txt -> 녹음원고.txt. 숫자를 한글 읽기로 바꾸고 장마다 파일 이름을 붙인다."""
import os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H+'/../../법인택시/대본')
from spoken import num
NAMES = ['00_오프닝', '01_첫째날', '02_둘째날', '03_셋째날', '04_넷째날', '05_다섯째날', '06_여섯째날', '07_일곱째날', '08_마무리']
FIX = [('100대쯤', '백 대쯤'), ('19대가', '열아홉 대가'), ('3분의 1', '삼분의 일'), ('2대 2', '이 대 이')]
secs = []; n = 0
for l in open(H+'/대사.txt', encoding='utf-8').read().splitlines():
    if l.startswith('# '): secs.append([]); continue
    n += 1; s = l.split('|')[1]
    for a, b in FIX: s = s.replace(a, b)
    s = re.sub(r'\d[\d,]*\d|\d', num, s); assert not re.search(r'[0-9A-Za-z%]', s), s
    secs[-1].append((n, s))
assert len(secs) == len(NAMES)
out = []
for name, ls in zip(NAMES, secs):
    out += [f'===== {name}_{ls[0][0]:03d}-{ls[-1][0]:03d}.wav =====']+[f'{i:03d} {s}' for i, s in ls]+['']
open(H+'/녹음원고.txt', 'w', encoding='utf-8').write('\n'.join(out))
