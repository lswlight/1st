"""자막(조립-1·2): 대본 원문 글, 한 줄 24자 안, 숫자·단위·한 글자 낱말·'씨' 앞뒤에서 끊지 않음 → build/subs.json, subs_lines.txt"""
import json, re, os
D = "."
TL = json.load(open(f'{D}/timeline.json'))
MAX = 28
NUM = re.compile(r'\d')


def can_break(toks, i):
    """toks[i] 뒤에서 끊어도 되나"""
    a, b = toks[i], toks[i + 1]
    if a.endswith((',', '.', '?', '!', '"', '。')): return True
    core_a, core_b = a.strip('"\''), b.strip('"\',.?!')
    if len(core_a) <= 1 or len(core_b) <= 1: return False          # 한 글자 낱말 앞뒤
    if NUM.search(a): return False                                  # 숫자 뒤(단위·숫자 낱말)
    if core_b.startswith(('씨', '원', '만', '천', '억')): return False
    if core_a in ('약', '모두', '한', '두', '세', '네', '몇', '그', '이', '저', '첫'): return False
    return True


def split_line(text):
    """허용된 띄어쓰기에서만 나눔, 한 덩어리 26자 안, 구두점 뒤 우선, 짧은 꼬리 피함(동적 계획)"""
    toks = text.split(' '); n = len(toks)
    ok = [can_break(toks, i) for i in range(n - 1)]
    def cost(i, j):  # toks[i:j]
        s = ' '.join(toks[i:j]).replace('"', '').rstrip('.,'); L = len(s)
        c = 0.0
        if L > MAX: c += 400 + 60 * (L - MAX)
        if L <= 6 and n > 1: c += 120
        c += 0.15 * (L - 20) ** 2 if L > 20 else 0.05 * (20 - L) ** 2
        if j < n and toks[j - 1].endswith((',', '.', '?', '!')): c -= 25
        return c + 30
    best = [0.0] + [1e18] * n; prev = [0] * (n + 1)
    for j in range(1, n + 1):
        for i in range(j):
            if i > 0 and not ok[i - 1]: continue
            v = best[i] + cost(i, j)
            if v < best[j]: best[j], prev[j] = v, i
    cuts, j = [], n
    while j > 0: cuts.append((prev[j], j)); j = prev[j]
    return [' '.join(toks[i:j]) for i, j in reversed(cuts)]


MAN = {int(l.split('\t')[0]): l.rstrip('\n').split('\t')[1].split(' | ') for l in open(f'{D}/subs_manual.txt') if l.strip()}
cues, lines_txt = [], []
for c in TL['lines']:
    parts = MAN.get(c['no']) or split_line(c['text']); pos = 0
    if c['no'] in MAN: assert ' '.join(parts) == c['text'], c['no']
    st = []
    for p in parts:
        k = c['text'].find(p, pos); pos = k + len(p)
        st.append((c['ct'][k], c['ct'][min(pos, len(c['ct']) - 1)], p))
    for j, (a, b, p) in enumerate(st):
        end = st[j + 1][0] - 0.03 if j + 1 < len(st) else c['t0'] + c['dur'] + 0.25
        a = max(a - 0.05, c['t0'])
        txt = p.replace('"', '').strip()
        if not txt.endswith(('?', '!')): txt = txt.rstrip('.,')
        cues.append([round(a, 3), round(max(end, a + 0.7), 3), txt, c['no']])
        lines_txt.append(f"{c['no']}\t{txt}")
for j in range(len(cues) - 1): cues[j][1] = min(cues[j][1], cues[j + 1][0] - 0.02)
json.dump(cues, open(f'{D}/subs.json', 'w'), ensure_ascii=False)
open(f'{D}/subs_lines.txt', 'w').write('\n'.join(lines_txt) + '\n')
print(len(cues), '자막, 가장 긴', max(len(c[2]) for c in cues), '자')
# 원문 대조: 자막을 이으면 대본 줄과 같은가(따옴표·끝 마침표 제외)
norm = lambda s: re.sub(r'["\s.,]', '', s)
bad = 0
for c in TL['lines']:
    j = ''.join(x[2] for x in cues if x[3] == c['no'])
    if norm(j) != norm(c['text']): bad += 1; print('다름', c['no'], c['text'], '|', j)
print('원문 대조 다른 줄', bad)
