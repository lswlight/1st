"""녹음을 새 순서로 잇는다: python3 목소리.py <전체 녹음 wav(8:10)> <나올 wav>"""
import subprocess, sys
import 컷 as K
t, seg = 0, list(K.INTRO.values())
for n, d in K.ALL.items():
    if n > 8 and n not in K.SKIP: seg.append((t, d))
    t += d
m = []
for a, d in seg:                                  # 이어진 구간은 합쳐서 자르는 곳을 줄인다
    if m and abs(m[-1][0]+m[-1][1]-a) < 1e-6: m[-1][1] += d
    else: m.append([a, d])
f = ''.join(f'[0]atrim={a}:{a+d},asetpts=PTS-STARTPTS,afade=in:d=0.01,afade=out:st={d-.01}:d=0.01[s{i}];' for i, (a, d) in enumerate(m))+''.join(f'[s{i}]' for i in range(len(m)))+f'concat=n={len(m)}:v=0:a=1'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', sys.argv[1], '-filter_complex', f, sys.argv[2]], check=True); print(m, sum(d for _, d in m), K.start(78))
