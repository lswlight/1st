"""한 파일에 이어 읽은 녹음 -> 문장별 wav + 받아쓰기 점수(chk.json). 목소리.py 앞 단계.
사용(받아쓰기 도구가 있는 파이썬으로): python3 자르기.py <긴 wav> <원고 txt> <나올 폴더> [회차]
원고는 한 줄에 "번호 탭 읽는 말"(001~103, 카드는 K1~K7). 문장 경계는 받아쓴 글자를 원고와 맞춰 찾고, 그 근처의 가장 긴 쉼에서 자른다."""
import difflib, json, os, sys, wave
import numpy as np
from 목소리 import pcm, cl
def main(f, txt, d, n='1'):
    from faster_whisper import WhisperModel
    m = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8', cpu_threads=2); os.makedirs(d, exist_ok=True)
    L = [l.rstrip('\n').split('\t') for l in open(txt) if l.strip()]; x = pcm(f, 16000); hi = pcm(f, 48000)
    seg, _ = m.transcribe(x, language='ko', condition_on_previous_text=False, word_timestamps=True); hyp, T = '', []
    for s in seg:
        for w in s.words: c = cl(w.word); hyp += c; T += [w.start+(w.end-w.start)*(i+.5)/len(c) for i in range(len(c))]
    ref = ''.join(cl(t) for _, t in L); mp = np.full(len(ref), np.nan)
    for a, b, k in difflib.SequenceMatcher(None, ref, hyp, False).get_matching_blocks():
        for i in range(k): mp[a+i] = T[b+i]
    ok = ~np.isnan(mp); mp = np.interp(np.arange(len(ref)), np.flatnonzero(ok), mp[ok])
    h = 160; e = np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0, len(x)-h, h)]); q = e < max(.004, e.max()*.02); gaps = []; i = 0
    while i < len(q):
        j = i
        while j < len(q) and q[j]: j += 1
        if j-i >= 12: gaps.append((i/100, j/100))
        i = max(j, i+1)
    cut, p = [0.], 0
    for _, t in L[:-1]:
        p += len(cl(t)); a, b = mp[p-1], mp[min(p, len(ref)-1)]; c = [g for g in gaps if g[1] > a-.4 and g[0] < b+.4]
        g = max(c, key=lambda g: g[1]-g[0]) if c else (a, b); cut.append((g[0]+g[1])/2)
    cut.append(len(x)/16000); R = {}
    for (k, t), a, b in zip(L, cut, cut[1:]):
        y = x[int(a*16000):int(b*16000)]; s, _ = m.transcribe(y, language='ko', condition_on_previous_text=False); got = ' '.join(z.text.strip() for z in s)
        o = f'{k}_t{n}.wav'; w = np.clip(hi[int(a*48000):int(b*48000)], -1, 1)
        with wave.open(f'{d}/{o}', 'wb') as W: W.setnchannels(1); W.setsampwidth(2); W.setframerate(48000); W.writeframes((w*32767).astype(np.int16).tobytes())
        v = np.flatnonzero(abs(y) > .01); r = difflib.SequenceMatcher(None, cl(t), cl(got)).ratio(); R[o] = dict(score=round(r, 3), dur=round((v[-1]-v[0])/16000, 2) if len(v) else 0, text=got)
        print(o, R[o]['score'], R[o]['dur'], '' if r >= .95 else f'{t} // {got}', flush=True)
    json.dump(R, open(f'{d}/chk_{L[0][0]}_t{n}.json', 'w'), ensure_ascii=False, indent=0)
if __name__ == '__main__': main(*sys.argv[1:])
