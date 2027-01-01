"""녹음을 새 순서로 잇는다: python3 목소리.py <전체 녹음 wav(8:10)> <나올 wav>"""
import subprocess, sys
import 컷 as K
t, seg = 0, list(K.INTRO.values())
for n, d in K.ALL.items():
    if n > 8 and n not in K.SKIP: seg.append((t, d))
    t += d
m = []
for a, d, *x in seg:                                  # 이어진 구간은 합쳐서 자르는 곳을 줄인다
    if x: m.append([a, d, *x]); continue
    if m and len(m[-1]) == 2 and abs(m[-1][0]+m[-1][1]-a) < 1e-6: m[-1][1] += d
    else: m.append([a, d])
def one(i, a, d, lead=0, n=None):
    n = n or d; q = f'[0]atrim={a}:{a+n},asetpts=PTS-STARTPTS,afade=in:d=0.02,afade=out:st={n-.02:.3f}:d=0.02'; return q+(f',adelay={int(lead*1000)}:all=1,apad=whole_dur={d}' if lead else '')+f'[s{i}];'
f = ''.join(one(i, *q) for i, q in enumerate(m))+''.join(f'[s{i}]' for i in range(len(m)))+f'concat=n={len(m)}:v=0:a=1'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', sys.argv[1], '-filter_complex', f, sys.argv[2]], check=True); print(m, sum(q[1] for q in m), K.start(78))
