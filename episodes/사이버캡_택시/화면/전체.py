"""84문장 전체 조립. 자막·모션그래픽 없음. 오프닝.py 의 함수(사진에 입 모양 얹기, 동그라미 전환)를 그대로 쓴다.
사용: PRETENDARD=<폰트> python3 전체.py <작업 폴더> [still 초,초,... | part 번호 전체개수 | join]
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
def panel(F_, s, x0, tx):
    """민이 크게: 사진 왼쪽 위 (x0,0)부터 s배. tx: [(글, x, y, 크기, 색, 나오는 때)]"""
    def f(t):
        im, _ = cam(F_.at(t), s+.004*t, x0+960/s, 540/s)
        for w, x, y, n, c, a in tx: txt(im, w, x, y, n, c, 'Black', a=on(t, a, .2), st=10)
        return im, ((1311-x0)*s, 225*s, s)
    return f
V_ = np.asarray(Image.open('j.png').convert('RGB').filter(ImageFilter.GaussianBlur(1.2))).astype(float)
AL = Image.fromarray((np.clip((V_[..., 0]-V_[..., 2]+17)/11, 0, 1)*255).astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.8)).crop((740, 0, 1672, 700)).resize((1491, 1120), Image.LANCZOS)
def mini(F_, pages):
    """숫자 화면 위에 민이가 서서 말함"""
    def f(t):
        im = src([p for a, p in pages if t >= a or a == 0][-1]).copy(); x, y = 708, 88; sh = Image.new('L', im.size, 0); sh.paste(AL, (x, y)); im.paste((10, 12, 22), (0, 0), sh.filter(ImageFilter.GaussianBlur(22)).point(lambda v: int(v*.5)))
        im.paste(F_.at(t).crop((740, 0, 1672, 700)).resize((1491, 1120), Image.LANCZOS), (x, y), AL); return im, (x+571*1.6, y+225*1.6, 1.6)
    return f
CL = (2.57, 805)
M_ = [  # (시작, 말 끝, 화면, 앞이 이어지나, 뒤가 이어지나)
 (ti(2, 16.4), ti(2, 22.55), panel(face('o2.png', 's17', 1.3, 4.0), *CL, [('구경만', 80, 330, 190, WHITE, 4.2), ('가능', 80, 540, 230, Y_, 4.5)]), 0, 0),
 (ti(3, 36.1), ti(3, 41.65), panel(face('o2.png', 's29', 2.0, 4.6), *CL, [('만수', 80, 270, 210, WHITE, 2.4), ('vs', 80, 470, 150, HOT, 2.9), ('무인택시', 80, 680, 190, Y_, 3.2)]), 0, 0),
 (ti(3, 65.8), ti(3, 71.2), panel(face('o2.png', 's34', 1.7, 4.4), *CL, [('2 : 2', 80, 430, 330, Y_, .7)]), 0, 0),
 (ti(4, 35.55), ti(4, 41.45), panel(face('o3.png', 's42', 1.6, 4.2), *CL, [('3년 뒤', 80, 430, 290, Y_, .8)]), 0, 0),
 (ti(5, 71.65), ti(5, 77.4), panel(face('o3.png', 's55', 2.0, 4.5), *CL, [('면허값만', 80, 330, 190, WHITE, 2.4), ('무너졌다', 80, 560, 190, R_, 3.0)]), 0, 0),
 (ti(6, 87.3), ti(6, 93.6), panel(face('o4.png', 's70', 1.5, 3.4, 5.4), 1.69, 534, [('면허값은', 90, 200, 150, WHITE, 3.6), ('마음대로 안 돼', 90, 390, 145, R_, 4.6)]), 0, 0),
 (ti(8, 0), ti(8, 7.05), mini(face('j.png', 's79', 2.3, 5.0), [(0, 'num/079n.jpg')]), 0, 1),
 (ti(8, 7.05), ti(8, 15.2), mini(face('j.png', 's80', .3, 3.9, 6.4), [(0, 'num/080_1n.jpg'), (4.6, 'num/080_2n.jpg')]), 1, 0),
 (ti(8, 27.65), ti(8, 32.15), panel(face('j.png', 's83', 1.6, 3.9), 1.69, 534, [('판다?', 90, 230, 230, R_, 1.6), ('버틴다?', 90, 500, 230, G_, 3.2)]), 0, 1),
 (ti(8, 32.15), 9999, panel(face('j.png', 's84', 1.2, 3.4, 5.6), 2.1, 700, [('다음 편도', 80, 300, 150, WHITE, .5), ('진짜 현실', 80, 500, 200, Y_, 2.6)]), 1, 0)]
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
 (2, -.4, pic('015', day='둘째 날')), (2, 6.0, pic('015', .02, .62, .4, 1.35)), (2, 7.6, pic('016')), (2, 12.6, pic('016', .02, .35, .35, 1.4)), (2, 22.4, num('018')), (2, 25.9, num('019')), (2, 31.7, pic('015', .015, .2, .4, 1.5)), (2, 38.1, pic('021')), (2, 44.8, pic('024')),
 (3, -.4, pic('023', day='셋째 날')), (3, 5.4, pic('024', .02, .3, .5, 1.1)), (3, 11.4, num('025')), (3, 16.9, pic('026', big_=('자율주행 택시 19대', 4.0))), (3, 23.5, num('027')), (3, 29.9, pic('028')), (3, 41.6, num('030')), (3, 48.1, num('031')), (3, 53.9, num('032')), (3, 59.8, num('033')), (3, 71.0, pic('035')),
 (4, -.4, pic('036', day='넷째 날')), (4, 7.1, pic('037')), (4, 14.1, num('038')), (4, 19.9, num('039')), (4, 25.5, pic('040', .015, .4, .5)), (4, 30.1, num('041')),
 (5, -.8, pic('043', .014, .45, .4, day='다섯째 날')), (5, 6.2, pic('044')), (5, 12.9, num('045')), (5, 18.9, num('046_1')), (5, 23.2, num('046_2')), (5, 26.3, pic('047')), (5, 32.4, pic('006', .012, .5, .6)), (5, 39.0, pic('049', .015, .35, .5)), (5, 43.8, num('050')), (5, 49.5, pic('051')), (5, 54.8, pic('052')), (5, 59.6, num('053')), (5, 64.9, pic('054')),
 (6, -.8, pic('056', day='여섯째 날')), (6, 5.7, pic('057')), (6, 12.7, num('058')), (6, 18.4, num('059')), (6, 24.1, num('060')), (6, 29.7, num('061')), (6, 35.6, num('062')), (6, 43.1, num('063')), (6, 50.0, pic('064')), (6, 55.4, pic('065')), (6, 63.2, num('066')), (6, 69.3, num('067')), (6, 75.5, num('068')), (6, 81.6, pic('069')),
 (7, -.8, pic('071', day='일곱째 날')), (7, 6.9, pic('072')), (7, 12.3, pic('073')), (7, 17.9, pic('074', .012, .62, .4, 1.25)), (7, 24.0, pic('075')), (7, 29.7, pic('075', .02, .42, .25, 1.7)), (7, 36.8, pic('077')), (7, 42.8, pic('077', .015, .25, .45, 1.35)),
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
    elif m == 'part':
        k, c = int(sys.argv[3]), int(sys.argv[4]); a, b = n*k//c, n*(k+1)//c; p = subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r {FP} -i - -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p p{k:02d}.mp4'.split(), stdin=subprocess.PIPE)
        with Pool(4) as q:
            for x in q.imap(fb2, range(a, b), 8): p.stdin.write(x)
        p.stdin.close(); print(k, p.wait(), b-a)
    else:
        open('p.txt', 'w').write(''.join(f'file p{k:02d}.mp4\n' for k in range(int(sys.argv[3]))))      # 소리는 배경음악.py 가 만든 mix.wav
        subprocess.run('ffmpeg -y -v error -f concat -i p.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart 사이버캡_전체.mp4'.split(), check=True)
    print(round(END, 2))
