"""오프닝(새 인트로 v6 여섯 문장 + 7~8번, 약 45초) 조립. 자막·모션그래픽 없음. 민이는 1번과 7번에서만 크게 나오고, 동그라미로 줄어들며 사라진다.
사용: PRETENDARD=<폰트> python3 오프닝.py <작업 폴더> [still 초,초,...]
작업 폴더: p.png(썸네일 3번 사진) j.png(재킷 사진) ga.npy·gb.npy(입 모양, 립싱크.py) 00.wav·01.wav(녹음)  num/(돈화면.py 그림)"""
import sys, os, math, wave, subprocess
sys.path.insert(0, '/home/user/1st/episodes/직업티어표/조립')
from 공통 import *
from PIL import ImageFilter
W_ = sys.argv[1]; os.chdir(W_); FP = 25; N_ = '/home/user/1st/episodes/사이버캡_택시/완성그림/'
Y_ = (255, 208, 60); HOT = (255, 92, 70); GAP = .5; L0 = 27.72; T7 = L0+GAP; END = T7+12.95
pl = lambda p: np.poly1d(np.polyfit(*zip(*p), 2))
class Face:
    """사진 한 장에 입 모양과 눈 깜빡임을 얹는다"""
    def __init__(s, f, box, eyes, npy, blinks):
        s.P = Image.open(f).convert('RGB'); s.b = box; s.w, s.h = (box[2]-box[0])*3, (box[3]-box[1])*3; s.G = np.load(npy) if os.path.exists(npy) else None; s.BL = blinks; s.E = eyes
        s.B = np.asarray(s.P.crop(box).resize((s.w, s.h), Image.LANCZOS)).astype(np.float32); y, x = np.mgrid[0:s.h, 0:s.w].astype(np.float32); s.c = x.astype(int); s.X = x/3+box[0]; s.Y = y/3+box[1]
        q = np.hypot((x/s.w-.5)/.39, (y/s.h-.738)/.22); m = np.clip((1-q)/.24, 0, 1); s.M = (m*m*(3-2*m))[..., None]; s.R = (q > .9) & (q < 1.05) & (y/s.h < .87)
    def at(s, t):
        A = s.B
        if s.G is not None:
            i = min(len(s.G)-1, max(0, int(t*FP))); G = np.asarray(Image.fromarray(s.G[i]).resize((s.w, s.h), Image.LANCZOS)).astype(np.float32); G += s.B[s.R].mean(0)-G[s.R].mean(0); A = s.B*(1-s.M)+G*s.M
        b = max([0]+[1-abs(t-x)/.11 for x in s.BL])
        if b > .02:
            sy = s.Y.copy(); ln = np.zeros_like(sy)
            for u, l, x0, x1 in s.E:
                a = u(s.X)-1.6; T = a-8; e = a+b*np.maximum(0, l(s.X)-a); m = (s.X >= x0) & (s.X <= x1) & (s.Y > T) & (s.Y <= e); sy[m] = (T+(s.Y-T)*(a-T)/np.maximum(e-T, 1))[m]
                ln = np.maximum(ln, (s.X >= x0)*(s.X <= x1)*np.clip(np.minimum(s.X-x0, x1-s.X)/5, 0, 1)*np.exp(-(s.Y-e)**2)*min(1, b*1.6))
            r = np.clip((sy-s.b[1])*3, 0, s.h-1.01); j = r.astype(int); f = (r-j)[..., None]; o = A[j, s.c]*(1-f)+A[j+1, s.c]*f; A = o*(1-.8*ln[..., None])+np.array([48, 30, 28])*.8*ln[..., None]
        im = s.P.copy(); im.paste(Image.fromarray(A.clip(0, 255).astype(np.uint8)).resize((s.b[2]-s.b[0], s.b[3]-s.b[1]), Image.LANCZOS), s.b[:2]); return im
JB = (1230, 114, 1392, 328); JE = (([(1251, 193), (1267, 185), (1285, 199)], [(1251, 196), (1267, 202), (1285, 200)]), ([(1325, 196), (1344, 180), (1361, 184)], [(1325, 197), (1344, 199), (1361, 187)]))      # 재킷 사진의 얼굴 상자와 눈꺼풀 점
def fit(f, box, npy, blinks):
    """재킷 사진에서 잰 눈꺼풀 점을 다른 자세 사진의 얼굴 상자로 옮긴다"""
    k = (box[2]-box[0])/(JB[2]-JB[0]); m = lambda P: [((x-JB[0])*k+box[0], (y-JB[1])*k+box[1]) for x, y in P]; return Face(f, box, [(pl(m(u)), pl(m(l)), m(u)[0][0], m(u)[2][0]) for u, l in JE], npy, blinks)
FA = fit('p2.png', (891, 455, 1054, 671), 'g_n1.npy', [2.0, 5.2])
FB = Face('j.png', (1230, 114, 1392, 328), [(pl([(1251, 193), (1267, 185), (1285, 199)]), pl([(1251, 196), (1267, 202), (1285, 200)]), 1251, 1286), (pl([(1325, 196), (1344, 180), (1361, 184)]), pl([(1325, 197), (1344, 199), (1361, 187)]), 1325, 1361)], 'gb.npy', [1.45, 4.6])
def cam(im, s, cx, cy):
    """im에서 (cx,cy)를 중심으로 s배 확대해 1920x1080"""
    k = 1/s; w, h = 1920*k, 1080*k; x = min(max(cx-w/2, 0), im.width-w); y = min(max(cy-h/2, 0), im.height-h); return im.transform((1920, 1080), Image.AFFINE, (k, 0, x, 0, k, y), Image.BICUBIC), ((cx-x)*s, (cy-y)*s)
def words(B, ps, x, y, n, a=1):
    L = [F(n, 'Black').getlength(p) for p, _ in ps]; x -= sum(L)/2
    for (p, c), l in zip(ps, L): txt(B, p, x, y, n, c, 'Black', a=a, st=10); x += l
MF = max([-1]+[int(x[:3]) for x in os.listdir('n1') if x.endswith('.png')]) if os.path.isdir('n1') else -1      # 움직이는 민이(힉스필드 영상 + 립싱크_새도구.py)
def minA(t):
    """새 인트로 v6 첫마디(4.4초). 썸네일 10번의 문구를 말과 함께 그대로 보여 준다"""
    im = Image.open(f'n1/{min(MF, int(t*FP)):03d}.png').convert('RGB') if MF > 0 else cam(FA.at(t), 1+.0035*t, 972, 640)[0]
    if t < 3.3: words(im, [('1.4억', Y_), (' 주고 산 택시', WHITE)], 960, 150, 185, 1-on(t, 3.1, .2))
    else: words(im, [('못 판다고?', Y_)], 960, 150, 235, on(t, 3.3, .12)*(1-on(t, 4.35, .15)))
    return im, (972, 480, 1)
PN = Image.new('L', (1920, 1080), 0); ImageDraw.Draw(PN).rounded_rectangle((48, 112, 1063, 967), 40, fill=255)      # 숫자 패널 자리(돈화면.py board)
def host(F_, f, pages, z=1.6, bot=640, x0=760, fx=1311, fy=225, X=1530):
    """민이를 허리 가까이까지 보이게 세우고 옆에 숫자 패널(Lee 2026-12-31: 옷 차이가 보이게). 패널이 민이 앞에 와서 가리키는 손을 가린다.
    f=사진, z=배율, bot=사진에서 쓸 아래 끝, (fx, fy)=사진 속 얼굴 가운데, X=화면에서 얼굴의 x"""
    A = np.asarray(Image.open(f).convert('RGB').filter(ImageFilter.GaussianBlur(1.2))).astype(float); d = np.abs(A-np.median(A[:300, 200:700].reshape(-1, 3), 0)).max(2); B = (x0, 0, A.shape[1], bot); S = (int((B[2]-x0)*z), int(bot*z))
    M = Image.fromarray((np.clip((d-9)/10, 0, 1)*255).astype('uint8')).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(7)).filter(ImageFilter.GaussianBlur(.8)).crop(B).resize(S, Image.LANCZOS); x, y = X-int((fx-x0)*z), 1080-S[1]
    sh = Image.new('L', (1920, 1080), 0); sh.paste(M, (x, y)); sh = sh.filter(ImageFilter.GaussianBlur(22)).point(lambda v: int(v*.5))
    def g(t):
        k = max(i for i, p in enumerate(pages) if t >= p[0]); im = src(pages[k][1]).copy()
        if k and t-pages[k][0] < .2: im = Image.blend(src(pages[k-1][1]), im, (t-pages[k][0])/.2)
        P = im.copy(); im.paste((10, 12, 22), (0, 0), sh); im.paste(F_.at(t).crop(B).resize(S, Image.LANCZOS), (x, y), M); im.paste(P, (0, 0), PN); return im, (X, y+fy*z, z)
    return g
def minB(t):
    """민이 소개(31초). 움직이는 민이를 1.5배로 키워 오른쪽에 세우고 패널을 왼쪽에(s7=정면 구간을 거꾸로 돌린 것 + 새 입 모양)"""
    k = max(int(x[:3]) for x in os.listdir('s7') if x.endswith('.png')); im, c = cam(Image.open(f's7/{min(k, int(t*FP)):03d}.png').convert('RGB'), 1.5, 640, 490); a = 1-on(t, 5.05, .3); im.paste(src('num/b007.jpg'), (0, 0), PN.point(lambda v: int(v*a))); return im, (972*1.5, (480-130)*1.5, 1.5)
SPOT = (1690, 850, 175)                                     # 동그란 민이의 자리: 오른쪽 아래 고정(Lee 2026-12-30)
def iris(bg, fg, c, u):
    """u=1 화면 가득 -> 오른쪽 아래 동그라미로 줄어듦 -> 잠깐 머묾 -> 0 사라짐. c=(얼굴 x, 얼굴 y, 사진 배율)"""
    if u >= 1: return fg
    if u <= .04: return bg
    k = ease((u-.34)/.66); v = max(.02, ease(u/.16)) if u < .16 else 1; R = SPOT[2]*v if v < 1 else SPOT[2]+(1600-SPOT[2])*k**1.4; g = (1.08/c[2])**(1-k)*v;      # 사라질 때는 얼굴째 작아짐
    x, y = SPOT[0]+(c[0]-SPOT[0])*k, SPOT[1]+(c[1]-SPOT[1])*k
    if c[2] == 1 and u > .34: R = min(R, max(SPOT[2], g*c[0]))      # 사진 왼쪽 끝이 늘어져 보이지 않게
    A = np.asarray(fg); X = np.clip((np.arange(1920)-x)/g+c[0], 0, 1919).astype(int); Y = np.clip((np.arange(1080)-y)/g+c[1], 0, 1079).astype(int)
    if g < .999: fg = fg.resize((max(1, round(1920*g)), max(1, round(1080*g))), Image.LANCZOS); A = np.asarray(fg); X = np.clip((np.arange(1920)-x+c[0]*g), 0, A.shape[1]-1).astype(int); Y = np.clip((np.arange(1080)-y+c[1]*g), 0, A.shape[0]-1).astype(int)
    P = Image.fromarray(A[Y][:, X]); yy, xx = np.mgrid[0:1080, 0:1920]; d = np.hypot(xx-x, yy-y); m = lambda R: Image.fromarray((np.clip(R-d+.5, 0, 1)*255).astype('uint8')); im = bg.copy(); im.paste(Y_, (0, 0), m(R+10*v)); im.paste(P, (0, 0), m(R)); return im
POPS = (.12, 3.3, 8.75, 26.55)
def pop(a, sr, T_):
    """큰 글자가 나올 때 작은 '톡'"""
    a = a.astype(float); n = int(.09*sr); x = np.arange(n)/sr; p = 7500*np.sin(2*np.pi*(520*x+430*(1-np.exp(-x*60))/60))*np.exp(-x*48)*np.minimum(1, x*900)
    for t0 in T_: a[int(t0*sr):int(t0*sr)+n] += p
    return a.clip(-32700, 32700).astype(np.int16)
SL = os.environ.get('SLIDE', '1') == '1'                         # 1=옆으로 빠지기(Lee가 고름, 기본), 0=동그라미
def slide(bg, fg, p):
    """민이 화면이 오른쪽으로 부드럽게 빠지고 다음 그림이 드러남. p=0 가득 -> 1 다 빠짐"""
    if p <= 0: return fg
    if p >= 1: return bg
    x = int(1920*p*p*(3-2*p)); im = bg.copy(); im.paste(fg.crop((0, 0, 1920-x, 1080)), (x, 0)); ImageDraw.Draw(im).rectangle((x-10, 0, x, 1080), fill=Y_); return im
@lru_cache(None)
def src(p): return Image.open(p).convert('RGB')
def still(p, t, z=.012, cx=.5, cy=.5, s0=1.0):
    im = src(p); b = max(1920/im.width, 1080/im.height); return cam(im, b*(s0+z*t), im.width*cx, im.height*cy)[0]
def big(im, s, a, col=WHITE, y=190, n=190, x=80): txt(im, s, x, y, n, col, 'Black', a=a, st=12); return im
C = [(4.3, lambda t: still(N_+'040.jpg', t, .016, .3, .5, 1.12)), (6.7, lambda t: still(N_+'040.jpg', t, .02, .3, .28, 2.0)), (8.45, lambda t: big(still(N_+'003.jpg', t, .016, .45, .6), '4천만 원', on(t, .3, .2)*(1-on(t, 2.75, .2)), Y_, 130, 190, 860)), (11.35, lambda t: still(N_+'009.jpg', t, .016)),
     (14.0, lambda t: still(N_+'043.jpg', t, .02, .35, .4)), (15.95, lambda t: still(N_+'043.jpg', t, .025, .33, .32, 1.7)), (18.1, lambda t: still(N_+'013.jpg', t, .02, .5, .3)), (21.35, lambda t: still(N_+'001.jpg', t, .012, .35, .75, 1.25)),
     (23.15, lambda t: still(N_+'056.jpg', t, .016)), (24.95, lambda t: end6(t)), (T7+3, lambda t: day1(t-2.6))]      # 인트로 v7_A(한 번에 이어 읽은 녹음): 문장 시작 0, 4.86, 8.59, 14.18, 18.33, 23.37초
def end6(t): return big(still(N_+'006.jpg', t, .012, .5, .6), '사라질까?', on(t, 1.6, .2), Y_, 330, 200, 830)
def day1(t): return big(still(N_+'004.jpg', t, .01), '첫째 날', on(t, .5, .25)*(1-on(t, 2.9, .3)), WHITE, 120, 130, 40)
def bg(t):
    k = max([i for i, c in enumerate(C) if t >= c[0]], default=0); im = C[k][1](t-C[k][0])
    if k and t-C[k][0] < .2: im = Image.blend(C[k-1][1](t-C[k-1][0]), im, (t-C[k][0])/.2)
    return im
def fr(i):
    t = i/FP
    if t < 5.7: f, c = minA(t); return f if t < 4.5 else slide(bg(t), f, (t-4.5)/.7) if SL else iris(bg(t), f, c, 1-(t-4.5)/1.2)
    u = t-T7
    if SL and -.7 <= u < 6.3: f, c = minB(max(0, u)); return f if 0 <= u < 5.55 else slide(bg(t), f, -u/.7 if u < 0 else (u-5.55)/.7)
    if not SL and -1 <= u < 6.65: f, c = minB(max(0, u)); return f if 0 <= u < 5.4 else iris(bg(t) if u < 0 else bg(t), f, c, 1+u if u < 0 else 1-(u-5.4)/1.25)
    return bg(t)
def fb(i): return fr(i).tobytes()
def audio():
    sr = 24000; rd = lambda n: np.frombuffer((w := wave.open(n)).readframes(w.getnframes()), np.int16); a = np.concatenate([rd('00.wav')[:int(L0*sr)], np.zeros(int(GAP*sr), np.int16), rd('01.wav')[:int(12.95*sr)]]); a = pop(a, sr, POPS); o = wave.open('op.wav', 'wb'); o.setparams((1, 2, sr, 0, 'NONE', '')); o.writeframes(a.tobytes()); o.close()
if __name__ == '__main__':
    if len(sys.argv) > 2:
        T = [float(x) for x in sys.argv[3].split(',')]; M = Image.new('RGB', (1920, 360*math.ceil(len(T)/3)))
        with Pool(4) as q:
            for j, im in enumerate(q.imap(fr, [int(t*FP) for t in T])): M.paste(im.resize((640, 360), Image.LANCZOS), (j % 3*640, j//3*360))
        M.save('still.jpg', quality=92); sys.exit()
    audio(); n = int(END*FP); p = subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r {FP} -i - -i op.wav -af loudnorm=I=-14:TP=-1.5 -ar 48000 -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart 오프닝_1차.mp4'.split(), stdin=subprocess.PIPE)
    with Pool(4) as q:
        for b in q.imap(fb, range(n), 8): p.stdin.write(b)
    p.stdin.close(); print(p.wait(), n)
