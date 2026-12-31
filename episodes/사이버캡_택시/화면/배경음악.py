"""직업티어표의 음악.py 를 빌려 날이 바뀔 때마다 곡이 바뀌는 잔잔한 음악을 깐다(크레딧 0). 사용: python3 배경음악.py <작업 폴더> <all.wav> <나올 wav>"""
import sys; sys.path.insert(0, '/home/user/1st/episodes/직업티어표/조립')
import 음악 as M
LEN = [27.72, 59.2, 49.97, 78.78, 41.45, 77.37, 93.56, 47.79, 35.22]; GAPS = [.5, .8, .8, .8, .8, .8, .8, .9]; O = [0]
for l, g in zip(LEN, GAPS): O.append(O[-1]+l+g)
S = [0]+[o-.5 for o in O[2:]]+[O[8]+LEN[8]+8.2]                                   # 오프닝·첫째 날은 한 곡
Q = [(O[1]+47.8, O[1]+58.8), (O[5]+59, O[5]+77), (O[6]+63, O[6]+93.5), (O[7]+24, O[7]+36.5)]   # 조용히: 잠 못 드는 밤, 무너진 면허값, 남는 돈, 할머니
M.SONG = (M.SONG*2)[:len(S)-1]; M.plan = lambda: (S, Q); M.main(*sys.argv[2:4])
