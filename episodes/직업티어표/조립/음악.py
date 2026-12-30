"""잔잔한 배경 음악을 직접 만들어 목소리 밑에 깐다(크레딧 0, 남의 곡 없음).
준비: apt-get install fluidsynth fluid-soundfont-gm(악기 소리, MIT 허가), pip install mido
사용: python3 음악.py <목소리 wav> <나올 wav>
장(티어) 카드가 나올 때마다 곡이 바뀌고 효과음(휙-쿵-반짝)이 나오며, 조용히 읽는 문장에서는 북과 멜로디가 빠진다."""
import json, os, random, subprocess, sys, tempfile
import mido
import numpy as np, wave
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from 목소리 import PARTS, cuts
SF, BPM, TPB = '/usr/share/sounds/sf2/FluidR3_GM.sf2', 76, 480; BAR = 240/BPM
QUIET = {'4', '5', '22', '23', '24', '38', '40', '41', '42', '73', '74', '90', '101'}
C = {'Am7': (45, [57, 60, 64, 67]), 'Fmaj7': (41, [57, 60, 64, 65]), 'Cmaj7': (48, [55, 59, 60, 64]), 'G6': (43, [55, 59, 62, 64]), 'Dm7': (50, [57, 60, 62, 65]), 'Em7': (40, [55, 59, 62, 64]),
     'Bbmaj7': (46, [57, 58, 62, 65]), 'F': (41, [57, 60, 65, 69]), 'C': (48, [55, 60, 64, 67]), 'G': (43, [55, 59, 62, 67]), 'D/F#': (42, [57, 62, 66, 69]), 'Am9': (45, [59, 60, 64, 67])}
# (화음 네 마디, 반주 악기, 멜로디 악기, 북): 4 전자피아노 0 피아노 24 기타 11 비브라폰
SONG = [('Am9 Fmaj7 Cmaj7 G6', 4, 11, 1), ('Fmaj7 G6 Em7 Am7', 4, 11, 1), ('Am7 Fmaj7 Dm7 Em7', 4, 11, 1), ('Dm7 Bbmaj7 F C', 24, 11, 1),
        ('Cmaj7 Am7 Fmaj7 G6', 4, 11, 1), ('Fmaj7 Em7 Dm7 Cmaj7', 4, 11, 1), ('G D/F# Em7 Cmaj7', 0, 11, 1), ('C G Am7 Fmaj7', 0, 11, 0)]
def plan():
    """곡이 바뀌는 시각과 조용한 구간(초)"""
    J = json.load(open(H+'/목소리.json')); t = 0; S = [0]; Q = []
    for p in PARTS:
        for k in cuts(p):
            L = J[k]['len'] if k != 'ch' else 3
            if k == 'ch': S.append(t)
            if k in QUIET: Q.append((t, t+L))
            t += L
    return S+[t], Q
def hits(S, path, sr=48000):
    """등급이 바뀔 때마다: 휙 올라오는 바람 소리 -> 카드가 찍히는 '쿵' -> 반짝이는 종소리(등급이 오를수록 높아짐)"""
    r = np.random.default_rng(3); z = np.zeros(int(S[-1]*sr)+sr*4); T = lambda d: np.arange(int(d*sr))/sr
    def add(t, w): i = max(0, int(t*sr)); z[i:i+len(w)] += w[:len(z)-i]
    def air(d, f0, f1):
        n = r.standard_normal(int(d*sr)); y = np.zeros_like(n); lo = bd = 0.; f = 2*np.sin(np.pi*np.linspace(f0, f1, len(n))/sr)
        for i in range(len(n)): lo += f[i]*bd; bd += f[i]*(n[i]-lo-.7*bd); y[i] = bd
        return y/abs(y).max()
    for i, t in enumerate(S[1:-1]):
        d = .5; u = T(d)/d; add(t-d+.05, .16*air(d, 500, 3800)*u**2.2)
        u = T(1.1); add(t+.05, .55*np.sin(2*np.pi*(52*u+34*(1-np.exp(-u*22))/22*2))*np.exp(-u*4.6)*np.minimum(1, u*400))
        u = T(.09); add(t+.05, .20*air(.09, 1800, 700)*np.exp(-u*45))
        for j, n in enumerate((0, 4, 7, 12)):                              # 도 미 솔 도
            f = 523.25*2**((n+min(i, 5)*2)/12); u = T(1.9); add(t+.42+j*.085, (.07 if j < 3 else .10)*np.exp(-u*3.1)*np.minimum(1, u*300)*(np.sin(2*np.pi*f*u)+.35*np.sin(4*np.pi*f*u)*np.exp(-u*4)+.12*np.sin(2*np.pi*5.4*f*u)*np.exp(-u*12)))
    with wave.open(path, 'wb') as h: h.setnchannels(1); h.setsampwidth(2); h.setframerate(sr); h.writeframes((np.clip(z, -1, 1)*32767).astype(np.int16).tobytes())
def main(voice, out):
    S, Q = plan(); assert len(S) == len(SONG)+1, S; rnd = random.Random(7); E = []
    quiet = lambda t: any(a-.2 <= t < b for a, b in Q)
    def note(t, ch, n, v, d): E.append((t, 1, ch, n, max(1, min(127, int(v+rnd.uniform(-4, 4)))))); E.append((t+d, 0, ch, n, 0))
    for i, (cs, acc, mel, dr) in enumerate(SONG):
        a, b = S[i], S[i+1]; cs = cs.split(); B = BAR/4; E += [(a, 2, 0, acc, 0), (a, 2, 3, mel, 0)]; last = 72; n = 0
        while a+n*BAR < b-.8:
            t = a+n*BAR; root, ch = C[cs[n % 4]]; end = min(BAR, b-t); q = quiet(t+BAR/2)
            for x in ch: note(t, 1, x, 46, end-.05)                    # 깔리는 소리
            if not q: note(t, 2, root-12 if root > 45 else root, 62, min(end, B*2.6))
            if not q and end > B*3: note(t+B*2.5, 2, root-12 if root > 45 else root, 50, B*1.2)
            for j, x in enumerate([0, 2, 1, 3, 2, 1, 3, 2] if n % 2 else [0, 1, 2, 3, 1, 2, 3, 1]):
                u = t+j*B/2+(B*.06 if j % 2 else 0)
                if u < b-.6 and not (q and j % 4) and not (j in (3, 6) and rnd.random() < .35): note(u, 0, ch[x], (52 if j % 4 == 0 else 42)-(10 if acc == 24 else 0), B*1.4)
            if n % 4 in (1, 2, 3) and n > 1:                            # 드문드문 나오는 멜로디
                for u in rnd.sample([0, 1, 1.5, 2, 3], 2 if n % 4 != 3 else 1):
                    if t+u*B < b-2 and not quiet(t+u*B): last = min((x+12*o for x in ch for o in (1, 2)), key=lambda z: abs(z-last-rnd.choice([-3, 2, 4]))+(z == last)*3); note(t+u*B, 3, last, 48, B*1.8)
            if dr and n >= 2 and not q:
                for j in range(8):
                    u = t+j*B/2
                    if u > b-1: break
                    note(u, 9, 42, 24 if j % 2 else 32, .1)
                    if j in (0, 5): note(u, 9, 36, 48, .1)
                    if j in (2, 6): note(u, 9, 37, 34, .1)
            n += 1
    m = mido.MidiFile(ticks_per_beat=TPB); tr = mido.MidiTrack(); m.tracks.append(tr); tr.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(BPM)))
    for ch, pr in ((1, 89), (2, 32)): tr.append(mido.Message('program_change', channel=ch, program=pr))
    for ch, vol, rv, pan in ((0, 92, 60, 54), (1, 62, 80, 64), (2, 96, 20, 64), (3, 70, 90, 80), (9, 60, 40, 64)):
        for c, v in ((7, vol), (91, rv), (10, pan)): tr.append(mido.Message('control_change', channel=ch, control=c, value=v))
    now = 0
    for t, k, ch, x, v in sorted(E, key=lambda e: (e[0], (1, 2, 0)[e[1]] if e[1] != 0 else 0)):
        tick = round(t*BPM/60*TPB); d = max(0, tick-now); now += d
        tr.append(mido.Message('program_change', channel=ch, program=x, time=d) if k == 2 else mido.Message('note_on' if k else 'note_off', channel=ch, note=x, velocity=v, time=d))
    tmp = tempfile.mkdtemp(); m.save(tmp+'/a.mid'); T = S[-1]
    subprocess.run(['fluidsynth', '-ni', '-g', '0.6', '-r', '48000', '-F', tmp+'/a.wav', SF, tmp+'/a.mid'], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    # 말이 나오면 음악이 조금 내려가고, 장 카드에서는 살짝 올라온다
    hits(S, tmp+'/h.wav')
    f = (f'[0]lowpass=f=6500,equalizer=f=1800:t=q:w=1.2:g=-4,loudnorm=I=-28:TP=-9:LRA=5,aresample=48000,afade=t=in:d=1.5,afade=t=out:st={T-3}:d=3,atrim=0:{T}[m];'
         f'[2]aformat=channel_layouts=stereo,atrim=0:{T}[h];'
         '[1]aformat=channel_layouts=stereo,asplit[v][k];[m][k]sidechaincompress=threshold=0.05:ratio=2:attack=150:release=900:knee=6[d];[d]asplit[d1][d2];[v][d1][h]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.84:level=0[o]')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', tmp+'/a.wav', '-i', voice, '-i', tmp+'/h.wav', '-filter_complex', f, '-map', '[o]', '-ar', '48000', out, '-map', '[d2]', '-ar', '48000', out.replace('.wav', '_음악만.wav')], check=True)
    print('곡 바뀌는 시각', [round(x, 1) for x in S])
if __name__ == '__main__': main(*sys.argv[1:3])
