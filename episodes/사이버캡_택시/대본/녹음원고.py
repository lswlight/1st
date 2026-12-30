"""대사.txt -> 녹음원고.txt. 숫자를 한글 읽기로 바꾸고 장마다 파일 이름을 붙인다."""
import os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H+'/../../법인택시/대본')
from spoken import num
NAMES = ['00_오프닝', '01_사이버캡', '02_한국에는언제', '03_먼저겪은도시', '04_뉴욕', '05_만수대무인택시', '06_세갈래길', '07_팔까버틸까', '08_마무리']
FIX = [('100대쯤', '백 대쯤'), ('19대로', '열아홉 대로'), ('2대 2', '이 대 이')]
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
