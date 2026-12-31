"""84문장 전체 조립. 자막·모션그래픽 없음. 오프닝.py 의 함수(사진에 입 모양 얹기, 동그라미 전환)를 그대로 쓴다.
사용: PRETENDARD=<폰트> python3 전체.py <작업 폴더> [still 초,초,... | clip 시작-끝,... | part 번호 전체개수 | join]
작업 폴더: 오프닝.py 의 것에 더해 rec/00~08.wav, o2·o3·o4.png(날마다 바뀌는 옷), g_s17~g_s84.npy(입 모양), mix.wav(배경음악.py)"""
import 오프닝 as O
from 오프닝 import *
LEN = [43.5, 51.4, 49.97, 78.78, 41.45, 77.37, 93.56, 47.79, 37.06]; GAPS = [.35, .8, .8, .8, .8, .8, .8, .9]; OFF = [0]
for l, g in zip(LEN, GAPS): OFF.append(OFF[-1]+l+g)
END = OFF[8]+LEN[8]+1.6
E2 = [(pl([(1251, 193), (1267, 185), (1285, 199)]), pl([(1251, 196), (1267, 202), (1285, 200)]), 1251, 1286), (pl([(1325, 196), (1344, 180), (1361, 184)]), pl([(1325, 197), (1344, 199), (1361, 187)]), 1325, 1361)]
face = lambda f, n, *b: Face(f, (1230, 114, 1392, 328), E2, f'g_{n}.npy', list(b))
ti = lambda i, s: OFF[i]+s
G_ = (120, 240, 170); R_ = (255, 140, 130)
V2 = np.asarray(Image.open('o2.png').convert('RGB').filter(ImageFilter.GaussianBlur(1.2))).astype(float); BX = (900, 0, 1640, 422); ZZ = 2.3; SZ = (int(740*ZZ), int(422*ZZ))
def cut(A):
    """바탕과 색이 다른 곳을 사람으로 본다(회색 옷도 잡히게 바탕색과의 거리로)"""
    b = np.median(A[:300, 200:700].reshape(-1, 3), 0); d = np.abs(A-b).max(2); m = Image.fromarray((np.clip((d-9)/10, 0, 1)*255).astype('uint8')).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(7)); return m.filter(ImageFilter.GaussianBlur(.8)).crop(BX).resize(SZ, Image.LANCZOS)
AL2 = cut(V2)
judge = lambda F_, pages: jacket(F_, pages, AL2, BX, ZZ)
nb = lambda *p: [(a, f'num/b{n}.jpg') for a, n in p]
M_ = [  # (시작, 말 끝, 화면, 앞이 이어지나, 뒤가 이어지나). 민이가 나오면 옆에 숫자 패널도 처음부터 같이 나온다(Lee 2026-12-30)
 (ti(3, 36.1), ti(3, 41.65), judge(face('o2.png', 's29', 2.0, 4.6), nb((0, '029'))), 0, 0),
 (ti(3, 65.8), ti(3, 71.2), judge(face('o2.png', 's34', 1.7, 4.4), nb((0, '034'))), 0, 0),
 (ti(8, 0), ti(8, 7.05), jacket(face('j.png', 's79', 2.3, 5.0), nb((0, '079'))), 0, 1),
 (ti(8, 7.05), ti(8, 15.2), jacket(face('j.png', 's80', .3, 3.9, 6.4), nb((0, '080_1'), (4.4, '080_2'))), 1, 0),
 (ti(8, 27.65), ti(8, 32.15), jacket(face('j.png', 's83', 1.6, 3.9), nb((0, '083_1'), (2.8, '083_2'))), 0, 1),
 (ti(8, 32.15), 9999, jacket(face('j.png', 's84', 1.2, 3.4, 5.6), nb((0, '084'))), 1, 0)]
def pic(n, z=.012, cx=.5, cy=.5, s0=1., day=None, big_=None):
    p = f'{N_}{n}.jpg'
    def f(t):
        im = still(p, t, z, cx, cy, s0)
        if day: big(im, day, on(t, .3, .25)*(1-on(t, 3.0, .3)), WHITE, 150, 160)
        if big_: big(im, big_[0], on(t, big_[1], .2), Y_, 170, 150)
        return im
    return f
num = lambda n: (lambda t: src(f'num/{n}.jpg'))
C2 = [(1, 6.0, pic('004', .01, day=None)), (1, 9.6, pic('008')), (1, 13.6, pic('009')), (1, 20.5, pic('004', .012, .32, .35, 1.45)), (1, 27.2, pic('008', .02, .4, .4, 1.25)), (1, 29.0, num('011')), (1, 34.2, num('012')), (1, 40.3, pic('013', .02, .55, .3)), (1, 42.5, num('002_2')), (1, 46.5, pic('043', .014, .45, .4)),
 (2, -.4, pic('015', day='둘째 날')), (2, 6.0, pic('015', .02, .62, .4, 1.35)), (2, 7.6, pic('016')), (2, 12.6, pic('016', .02, .35, .35, 1.4)), (2, 16.3, pic('017', .012, .6, .55, 1.1, big_=('구경만 가능', 4.3))), (2, 22.4, num('018')), (2, 25.9, num('019')), (2, 31.7, pic('015', .015, .2, .4, 1.5)), (2, 38.1, pic('021')), (2, 44.8, pic('024')),
 (3, -.4, pic('023', day='셋째 날')), (3, 5.4, pic('024', .02, .3, .5, 1.1)), (3, 11.4, num('025')), (3, 16.9, pic('026', big_=('자율주행 택시 19대', 4.0))), (3, 23.5, num('027')), (3, 29.9, pic('028')), (3, 41.6, num('030')), (3, 48.1, num('031')), (3, 53.9, num('032')), (3, 59.8, num('033')), (3, 71.0, pic('035')),
 (4, -.4, pic('036', day='넷째 날')), (4, 7.1, pic('037')), (4, 14.1, num('038')), (4, 19.9, num('039')), (4, 25.5, pic('040', .015, .4, .5)), (4, 30.1, num('041')), (4, 35.4, pic('040', .02, .3, .6, 1.3, big_=('3년 뒤', .7))),
 (5, -.8, pic('043', .014, .45, .4, day='다섯째 날')), (5, 6.2, pic('044')), (5, 12.9, num('045')), (5, 18.9, num('046_1')), (5, 23.2, num('046_2')), (5, 26.3, pic('047')), (5, 32.4, pic('006', .012, .5, .6)), (5, 39.0, pic('049', .015, .35, .5)), (5, 43.8, num('050')), (5, 49.5, pic('051')), (5, 54.8, pic('052')), (5, 59.6, num('053')), (5, 64.9, pic('054')), (5, 71.7, pic('052', .015, .5, .45, 1.25, big_=('면허값만 무너졌다', 2.4))), (5, 75.6, pic('057', .015, .4, .4, 1.1)),
 (6, -.8, pic('056', day='여섯째 날')), (6, 5.7, pic('057')), (6, 12.7, num('058')), (6, 18.4, num('059')), (6, 24.1, num('060')), (6, 29.7, num('061')), (6, 35.6, num('062')), (6, 43.1, num('063')), (6, 50.0, pic('064')), (6, 55.4, pic('065')), (6, 63.2, num('066')), (6, 69.3, num('067')), (6, 75.5, num('068')), (6, 81.6, pic('069')), (6, 87.1, pic('069', .015, .4, .5, 1.45)), (6, 91.0, num('070')),
 (7, -.8, pic('071', day='일곱째 날')), (7, 6.9, pic('072')), (7, 12.3, pic('073')), (7, 17.9, pic('074', .012, .62, .4, 1.25)), (7, 24.0, pic('075')), (7, 29.7, pic('075', .02, .42, .25, 1.7)), (7, 36.8, pic('077')), (7, 42.8, pic('077', .015, .48, .55, 1.3)),
 (8, -.3, num('079n')), (8, 13.0, pic('079')), (8, 22.3, num('082'))]
K = [(ti(i, s), f) for i, s, f in C2]
def bg2(t):
    k = max(i for i, c in enumerate(K) if t >= c[0]); im = K[k][1](t-K[k][0]); d = .35 if t < K[k][0]+.4 and C2[k][1] < 0 else .2
    return Image.blend(K[k-1][1](t-K[k-1][0]), im, (t-K[k][0])/d) if k and t-K[k][0] < d else im
def fr2(i):
    t = i/FP
    if t < T7+7: return O.fr(i)
    for a, b, f, pre, post in M_:
        if a <= t < b: return f(t-a)[0]
        if not pre and a-1 <= t < a: im, c = f(0); return iris(bg2(t), im, c, 1+t-a)
        if not post and b <= t < b+1.1: im, c = f(t-a); return iris(bg2(t), im, c, 1-(t-b)/1.1)
    return bg2(t)
def fb2(i): return fr2(i).tobytes()
def small(i): return fr2(i).resize((1280, 720), Image.LANCZOS).tobytes()
def audio2():
    sr = 24000; o = []
    for i in range(9): w = wave.open(f'../rec/0{i}.wav'); o += [np.frombuffer(w.readframes(w.getnframes()), np.int16), np.zeros(int((GAPS[i] if i < 8 else 1.6)*sr), np.int16)]
    w = wave.open('all.wav', 'wb'); w.setparams((1, 2, sr, 0, 'NONE', '')); w.writeframes(np.concatenate(o).tobytes()); w.close()
if __name__ == '__main__':
    n = int(END*FP); m = sys.argv[2]
    if m == 'still':
        T = [float(x) for x in sys.argv[3].split(',')]; M = Image.new('RGB', (1920, 216*math.ceil(len(T)/5)))
        with Pool(4) as q:
            for j, im in enumerate(q.imap(fr2, [int(t*FP) for t in T])): M.paste(im.resize((384, 216), Image.LANCZOS), (j % 5*384, j//5*216))
        M.save('still.jpg', quality=92)
    elif m == 'clip':                                                # 몇 군데만 이어서 보기: clip 시작-끝,시작-끝,...
        R = [tuple(float(v) for v in r.split('-')) for r in sys.argv[3].split(',')]; I = [i for a, b in R for i in range(int(a*FP), int(b*FP))]
        A = ';'.join(f'[1:a]atrim={int(a*FP)/FP}:{int(b*FP)/FP},asetpts=PTS-STARTPTS[a{k}]' for k, (a, b) in enumerate(R))+';'+''.join(f'[a{k}]' for k in range(len(R)))+f'concat=n={len(R)}:v=0:a=1[a]'
        p = subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s 1280x720 -r {FP} -i - -i mix.wav -filter_complex {A} -map 0:v -map [a] -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart 민이만.mp4'.split(), stdin=subprocess.PIPE)
        with Pool(4) as q:
            for x in q.imap(small, I, 8): p.stdin.write(x)
        p.stdin.close(); print(p.wait(), len(I)/FP)
    elif m == 'part':
        k, c = int(sys.argv[3]), int(sys.argv[4]); a, b = n*k//c, n*(k+1)//c; p = subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r {FP} -i - -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p p{k:02d}.mp4'.split(), stdin=subprocess.PIPE)
        with Pool(4) as q:
            for x in q.imap(fb2, range(a, b), 8): p.stdin.write(x)
        p.stdin.close(); print(k, p.wait(), b-a)
    else:
        open('p.txt', 'w').write(''.join(f'file p{k:02d}.mp4\n' for k in range(int(sys.argv[3]))))      # 소리는 배경음악.py 가 만든 mix.wav
        subprocess.run('ffmpeg -y -v error -f concat -i p.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart 사이버캡_전체.mp4'.split(), check=True)
    print(round(END, 2))
