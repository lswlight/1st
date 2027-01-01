"""직업티어표의 음악.py 를 빌려 장이 바뀔 때마다 곡이 바뀌는 잔잔한 음악을 깐다(크레딧 0). 사용: python3 배경음악.py <full.wav> <나올 wav>"""
import os, sys; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H+'/../../직업티어표/조립')
import 음악 as M
from 컷 import start
S = [0]+[start(n) for n in (9, 17, 41, 60, 66)]+[start(78)]
Q = [(start(a), start(b)) for a, b in ((2, 3), (4, 5), (8, 9), (24, 26), (37, 39), (47, 48), (56, 57), (66, 67), (75, 76))]   # 조용히: 질문과 반전
M.SONG = [('Am7 Fmaj7 Dm7 Em7', 4, 11, 0), ('Dm7 Bbmaj7 F C', 24, 11, 0), ('Am9 Fmaj7 Cmaj7 G6', 4, 11, 1), ('Fmaj7 Em7 Dm7 Cmaj7', 4, 11, 1), ('Fmaj7 G6 Em7 Am7', 4, 11, 0), ('G D/F# Em7 Cmaj7', 0, 11, 0)]
M.plan = lambda: (S, Q); M.main(*sys.argv[1:3])
