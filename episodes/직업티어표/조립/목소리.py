"""녹음 -> 화면 맞춤표(목소리.json)와 전체 목소리 트랙.
사용(받아쓰기 도구가 있는 파이썬으로): python3 목소리.py <녹음 폴더> <나올 wav>
녹음 폴더에는 001_t1.wav 처럼 문장 번호_회차 파일과 chk.json(회차별 점수)이 있다. 카드(장이 바뀌는 화면)를 읽은 K1~K7_1회차 파일이 있으면 카드에서도 말한다. 녹음 파일은 저장소에 넣지 않는다.
맞춤표: 문장마다 실제 시각 x 와 화면 시각 v 를 짝지어, 토막 자막과 그림 움직임이 말과 같은 때에 나오게 한다."""
import importlib, json, math, os, re, subprocess, sys, wave
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, H+'/../대본']
from spoken import num
FPS, SR, HEAD, TAIL, CHD = 30, 48000, .12, .55, .5   # FPS 는 공통.py 와 같게
PARTS = ['오프닝', '쿠팡', '트럭', '법인택시', '배달', '개인택시', '마무리']
cl = lambda s: re.sub(r'[^0-9a-z가-힣]', '', re.sub(r'\d[\d,]*', num, s).lower())
def pcm(f, r): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ar', str(r), '-ac', '1', '-f', 's16le', '-'], capture_output=True, check=True).stdout, np.int16).astype(np.float32)/32768
def say(p):
    """부분 파일의 SAY 사전만 읽음(그림 도구 없이)"""
    s = open(f'{H}/{p}.py').read(); i = s.index('SAY = {'); return eval(s[i+6:s.index('\n}', i)+2])
def cuts(p):
    s = open(f'{H}/{p}.py').read(); after = re.search(r"cuts_of\(SAY, '(\d+)'\)", s); out = [] if after else ['ch']
    for k in say(p): out += [k]+(['ch'] if after and k == after[1] else [])
    return out
def take(d, chk, i):
    """점수가 가장 높은 회차를 골라 앞뒤 무음을 자르고 문장끼리 크기를 맞춤"""
    f = max((x for x in chk if x.startswith(f'{i}_')), key=lambda x: (chk[x]['score'], x)); w = pcm(f'{d}/{f}', SR); a = np.flatnonzero(abs(w) > .01)
    w = w[max(0, a[0]-SR//40):a[-1]+SR//10].copy(); n = SR//100; w[:n] *= np.linspace(0, 1, n); w[-n:] *= np.linspace(1, 0, n)
    on = w[abs(w) > .02]; return f, w*10**(np.clip(20*np.log10(.12/np.sqrt((on**2).mean())), -6, 6)/20)
def clen(J, p, k): return J[k]['len'] if k != 'ch' else J.get('ch_'+p, 3)
def has(chk, p): return any(x.startswith(f'K{PARTS.index(p)+1}_') for x in chk)
def track(d, o):
    """목소리.json 의 길이대로 문장을 놓은 전체 목소리(절반 크기로 저장해 잘리지 않게 함)"""
    chk = json.load(open(d+'/chk.json')); J = json.load(open(H+'/목소리.json')); out = []
    for p in PARTS:
        for k in cuts(p):
            c = np.zeros(round(clen(J, p, k)*SR), np.float32); out.append(c)
            if k == 'ch' and not has(chk, p): continue
            w = take(d, chk, f'K{PARTS.index(p)+1}' if k == 'ch' else f'{int(k):03d}')[1]; b = round((CHD if k == 'ch' else HEAD)*SR); c[b:b+len(w)] = w*.5
    z = np.concatenate(out); assert abs(z).max() < 1
    with wave.open(o, 'wb') as h: h.setnchannels(1); h.setsampwidth(2); h.setframerate(SR); h.writeframes((z*32767).astype(np.int16).tobytes())
    print('전체', round(len(z)/SR, 2), '초')
def main(d, o):
    from faster_whisper import WhisperModel
    m = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8', cpu_threads=4); chk = json.load(open(d+'/chk.json')); J = {}
    for p in PARTS:
        S = say(p)
        for k in cuts(p):
            if k == 'ch':
                if has(chk, p): J['ch_'+p] = round(math.ceil(max(3, CHD+len(take(d, chk, f'K{PARTS.index(p)+1}')[1])/SR+.4)*FPS)/FPS, 4)
                continue
            f, w = take(d, chk, f'{int(k):03d}'); dur = len(w)/SR
            t16 = np.interp(np.arange(0, len(w), 3), np.arange(len(w)), w).astype(np.float32); seg, _ = m.transcribe(t16, language='ko', condition_on_previous_text=False, word_timestamps=True)
            words = [x for s in seg for x in s.words]; tot = sum(len(cl(x.word)) for x in words); s0, line = S[k]; ps = line.split('|')
            nc = [len(cl(x)) for x in ps]; ne = [len(x.replace(' ', '')) for x in ps]; x, v = [0, HEAD], [0, HEAD]
            for q in range(1, len(ps)):
                goal = sum(nc[:q])/sum(nc)*tot; c = 0; best = (9e9, 0)
                for y in words: best = min(best, (abs(c-goal), y.start)); c += len(cl(y.word))
                x.append(HEAD+best[1]); v.append(HEAD+s0*sum(ne[:q])/sum(ne))
            L = math.ceil((HEAD+dur+TAIL)*FPS)/FPS; x += [HEAD+dur, L]; v += [HEAD+s0, s0+.6]
            assert all(b > a for a, b in zip(x, x[1:])), (k, x); J[k] = dict(len=round(L, 4), x=[round(z, 3) for z in x], v=[round(z, 3) for z in v])
            print(k, f, chk[f]['score'], f'{dur:.2f}초', J[k]['x'], flush=True)
    json.dump(J, open(H+'/목소리.json', 'w'), ensure_ascii=False, indent=0); track(d, o)
if __name__ == '__main__': main(*sys.argv[1:3])
