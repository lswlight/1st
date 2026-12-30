"""직업 티어표 영상 공통 도구: 글자, 막대, 능력치 칸, 티어표, 자막, 렌더링. (Pillow + ffmpeg, 크레딧 0)"""
import os, math, json, subprocess
import numpy as np
from functools import lru_cache
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1920, 1080, 30
HERE = os.path.dirname(os.path.abspath(__file__)); IMG = os.path.join(HERE, '..', '완성그림')
FD = os.environ.get('PRETENDARD', '')
WHITE, GRAY, DIM = (255, 255, 255), (196, 204, 220), (120, 130, 152)
YEL, RED, INK = (255, 205, 64), (240, 92, 84), (18, 22, 34)
JOB = {'쿠팡': (104, 156, 255), '트럭': (255, 154, 72), '법인택시': (200, 208, 222), '배달': (72, 214, 178), '개인택시': (255, 200, 80)}
TIER = {'S': (255, 112, 112), 'A': (255, 170, 92), 'B': (255, 218, 102), 'C': (150, 216, 120), 'D': (112, 170, 255)}
STATS = ['시작 비용', '버는 돈', '몸 부담', '워라밸', '망할 위험']

def cl(x): return max(0., min(1., x))
def ease(x): x = cl(x); return x*x*(3-2*x)
def out(x): return 1-(1-cl(x))**3
def pop(x): x = cl(x); return 1+2.2*(x-1)**3+1.2*(x-1)**2
def on(t, a, d=.35): return ease((t-a)/d)
def mix(a, b, t): return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))

@lru_cache(None)
def F(s, w='ExtraBold'): return ImageFont.truetype(f'{FD}/Pretendard-{w}.otf', s)
@lru_cache(None)
def pic(n): return Image.open(f'{IMG}/{n}').convert('RGB')
def shot(n, z, cx, cy):
    im = pic(n); s = min(im.width/W, im.height/H)/z; w, h = W*s, H*s
    x = min(max(cx*im.width-w/2, 0), im.width-w); y = min(max(cy*im.height-h/2, 0), im.height-h)
    return im.transform((W, H), Image.AFFINE, (s, 0, x, 0, s, y), Image.BICUBIC)

def put(B, im, x, y, a=1., sc=1.):
    """im(RGBA)을 왼쪽 위 (x, y)에 얹음. sc는 가운데를 기준으로 한 크기."""
    if a <= .004: return
    if abs(sc-1) > .002:
        w, h = max(1, int(im.width*sc)), max(1, int(im.height*sc)); x += (im.width-w)/2; y += (im.height-h)/2
        im = im.resize((w, h), Image.BILINEAR)
    m = im.getchannel('A')
    if a < .996: m = m.point(lambda v: int(v*a))
    B.paste(im, (round(x), round(y)), m)

@lru_cache(4000)
def _txt(s, size, col, w, st):
    f = F(size, w); b = f.getbbox(s, anchor='ls', stroke_width=st); p = 4
    im = Image.new('RGBA', (int(b[2]-b[0])+2*p, int(b[3]-b[1])+2*p), (15, 15, 22, 0) if st else col+(0,))
    ImageDraw.Draw(im).text((p-b[0], p-b[1]), s, font=f, fill=col, anchor='ls', stroke_width=st, stroke_fill=(15, 15, 22))
    return im, p-b[0], p-b[1], f.getlength(s)
def txt(B, s, x, y, size, col=WHITE, w='ExtraBold', an='l', a=1., st=0, sc=1.):
    """y는 글자 높이의 가운데. an: l 왼쪽 / m 가운데 / r 오른쪽"""
    im, ox, oy, L = _txt(s, size, col, w, st)
    x -= {'l': 0, 'm': L/2, 'r': L}[an]
    put(B, im, x-ox, y+size*.36-oy, a, sc); return L

@lru_cache(400)
def _box(w, h, r, col, al, line):
    k = 2; im = Image.new('RGBA', (w*k, h*k), col+(0,)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w*k-1, h*k-1), r*k, fill=col+(al,), outline=(line+(255,)) if line else None, width=3*k if line else 0)
    return im.resize((w, h), Image.LANCZOS)
def box(B, x, y, w, h, col=INK, al=205, r=22, line=None, a=1., sc=1.): put(B, _box(int(w), int(h), r, col, al, line), x, y, a, sc)
def bar(B, x, y, w, h, v, col, a=1., track=(66, 72, 92)):
    put(B, _box(w, h, h//2, track, 255, None), x, y, a)
    n = int(w*cl(v))
    if n > 3: put(B, _box(w, h, h//2, col, 255, None).crop((0, 0, n, h)), x, y, a)
def chip(B, s, x, y, col, a=1., size=36, fg=INK, an='l'):
    w = int(F(size).getlength(s))+44; h = int(size*1.75); x -= {'l': 0, 'm': w/2, 'r': w}[an]
    box(B, x, y, w, h, col, 255, h//2, a=a); txt(B, s, x+w/2, y+h/2, size, fg, an='m', a=a); return w

@lru_cache(None)
def _cut(n, bx, w, h, r):
    im = pic(n); im = im.crop(tuple(int(v*(im.width, im.height)[i % 2]) for i, v in enumerate(bx)))
    s = max(w/im.width, h/im.height); im = im.resize((math.ceil(im.width*s), math.ceil(im.height*s)), Image.LANCZOS)
    x, y = (im.width-w)//2, (im.height-h)//2; im = im.crop((x, y, x+w, y+h)).convert('RGBA')
    im.putalpha(_box(w, h, r, WHITE, 255, None).getchannel('A')); return im
def photo(B, n, x, y, w, h, bx=(0, 0, 1, 1), r=22, a=1., sc=1., line=None):
    put(B, _cut(n, bx, w, h, r), x, y, a, sc)
    if line: box(B, x-3, y-3, w+6, h+6, line, 0, r+3, line, a, sc)

@lru_cache(None)
def _stage(col):
    im = Image.new('RGB', (W//8, H//8))
    for y in range(im.height):
        for x in range(im.width):
            q = cl(1-math.hypot((x/im.width-.5)*1.3, y/im.height-.36)*1.25)
            im.putpixel((x, y), mix((17, 20, 31), mix((38, 44, 64), col, .16), q))
    im = im.resize((W, H), Image.BICUBIC); d = ImageDraw.Draw(im, 'RGBA')
    for x in range(0, W, 80): d.line((x, 0, x, H), fill=(255, 255, 255, 7))
    for y in range(20, H, 80): d.line((0, y, W, y), fill=(255, 255, 255, 7))
    return im
def stage(col): return _stage(col).copy()

@lru_cache(None)
def lock(col, s=64):
    k = 4; im = Image.new('RGBA', (s*k, s*k), col+(0,)); d = ImageDraw.Draw(im); u = s*k/64
    d.arc((17*u, 4*u, 47*u, 40*u), 180, 360, fill=col, width=int(7*u))
    d.rectangle((17*u, 21*u, 24*u, 32*u), fill=col); d.rectangle((40*u, 21*u, 47*u, 32*u), fill=col)
    d.rounded_rectangle((9*u, 29*u, 55*u, 61*u), int(7*u), fill=col); d.ellipse((28*u, 38*u, 36*u, 46*u), fill=INK+(255,)); d.rectangle((30*u, 43*u, 34*u, 54*u), fill=INK+(255,))
    return im.resize((s, s), Image.LANCZOS)

def stat(B, x, y, label, n, p, col, a=1., w=620, mult=''):
    """능력치 한 줄. n점(5점 만점), p는 차오르는 정도 0~1"""
    txt(B, label, x, y, 42, WHITE, 'Bold', a=a)
    x0 = x+210; cw = (w-210-110)//5
    for i in range(5):
        k = cl(p*n-i) if i < n else 0
        box(B, x0+i*cw, y-19, cw-10, 38, mix((66, 72, 92), RED if n == 1 else col, k), 255, 9, a=a)
    txt(B, f'{n}점', x+w, y, 44, RED if n == 1 else col, an='r', a=a*on(p, .6, .4))
    if mult: txt(B, mult, x+w+18, y, 40, YEL, a=a)

BX, BY, RH = 250, 92, 160
def board(B, placed=(), lit=None, g=0., a=1.):
    """티어표. placed: [(등급, 직업, 그림, 자르기, 보임)]"""
    for i, k in enumerate('SABCD'):
        y = BY+i*RH; L = g if k == lit else 0
        box(B, BX+176, y, 1244, RH-12, mix((38, 43, 60), TIER[k], .30*L), 255, 14, a=a)
        box(B, BX, y, 164, RH-12, mix(mix(TIER[k], INK, .45 if lit else 0), TIER[k], L), 255, 14, a=a)
        txt(B, k, BX+82, y+(RH-12)/2, 92, INK, 'Black', an='m', a=a)
        if L > .02: box(B, BX-7, y-7, 1434, RH+2, TIER[k], 0, 20, TIER[k], a*L)
def slot(k): return BX+196, BY+'SABCD'.index(k)*RH+10

def note(B, st=0): txt(B, '가정', W-60, 52, 30, WHITE if st else DIM, 'Bold', an='r', st=st)
def chapter(t, k, line):
    B = stage(TIER[k]); p = pop(t/.45); a = on(t, 0, .2)
    box(B, W/2-150, 250, 300, 300, TIER[k], 255, 44, a=a, sc=p); txt(B, k, W/2, 402, 230, INK, 'Black', an='m', a=a, sc=p)
    txt(B, f'{k}등급', W/2, 660, 96, an='m', a=on(t, .5)); txt(B, line, W/2, 770, 50, GRAY, 'Bold', an='m', a=on(t, .9)); return B
def nametag(B, job, name, col, a, y=170, x0=80):
    x = x0-50*(1-a); box(B, x, y, 560, 200, a=a); box(B, x, y, 12, 200, col, 255, 6, a=a)
    txt(B, job, x+44, y+66, 66, col, a=a); txt(B, name, x+44, y+146, 44, a=a)
def fill(w, h, col): return _box(w, h, h//2, col, 255, None)

# 직업별 카드: 이름, 사람, 나이, 그림, 작은 얼굴 자르기, 합계, 등급
WHO = {'쿠팡': ('쿠팡 새벽배송', '서민재', 38, '카드_쿠팡_민재.jpg', (.1, .02, .95, .72), 14, 'D'),
       '트럭': ('5톤 트럭', '김도현', 44, '카드_트럭_도현.jpg', (.1, .02, .95, .72), 16, 'C'),
       '법인택시': ('법인택시', '윤서진', 34, '카드_법인택시_서진.jpg', (.1, .0, .9, .66), 17, 'B'),
       '배달': ('배달', '정민석', 43, '카드_배달_민석.jpg', (.1, .02, .9, .68), 18, 'A'),
       '개인택시': ('개인택시', '정만수', 58, '카드_개인택시_만수.jpg', (.1, .02, .9, .68), 18, 'S')}
RANK = ['쿠팡', '트럭', '법인택시', '배달', '개인택시']      # 공개 순서(D → S)
def row(B, j, a=1., p=1., lab=True):
    """티어표 칸에 놓인 카드. p: 합계 점수가 올라가는 정도"""
    n, who, _, f, bx, tot, k = WHO[j]; x, y = slot(k)
    photo(B, f, x, y, 128, 128, bx, 14, a); txt(B, n, x+156, y+42, 46, a=a); txt(B, who, x+156, y+94, 34, GRAY, 'Bold', a=a)
    a *= ease(p*4); txt(B, "합계", 1270, y+64, 40, GRAY, "Bold", an="r", a=a*lab); txt(B, f'{round(tot*out(p))}점', 1295, y+62, 84, YEL, a=a); txt(B, '/ 30점', 1500, y+72, 36, GRAY, 'Bold', a=a)
@lru_cache(None)
def bigcard(j):
    n, who, age, f, *_ = WHO[j]; im = Image.new('RGBA', (520, 690), INK+(0,))
    im.alpha_composite(_box(520, 690, 30, (30, 35, 50), 255, JOB[j]), (0, 0)); im.alpha_composite(_cut(f, (0, 0, 1, .92), 472, 510, 20), (24, 24))
    d = ImageDraw.Draw(im); d.text((260, 592), n, font=F(60), fill=JOB[j], anchor='mm'); d.text((260, 648), f'{who} {age}세', font=F(34, 'Bold'), fill=GRAY, anchor='mm'); return im
def place(t, j, t0, before=()):
    """큰 카드가 t0초에 제 등급 칸으로 들어가고 합계가 올라감. before: 먼저 놓인 직업"""
    k = WHO[j][6]; B = stage(TIER[k]); board(B, lit=k if t > t0+.1 else None, g=on(t, t0+.1)); x, y = slot(k); q = ease((t-t0)/.55)
    for b in before: row(B, b)
    if q < 1:
        s = pop(t/.4)*(1+(128/690-1)*q); cx, cy = W/2+(x+64-W/2)*q, 480+(y+64-480)*q; L = bigcard(j)
        im = L.resize((max(1, int(L.width*s)), max(1, int(L.height*s))), Image.BILINEAR); put(B, im, cx-im.width/2, cy-im.height/2, on(t, 0, .15)*(1-cl((q-.8)/.2)))
    row(B, j, on(t, t0+.45, .2), cl((t-t0-.9)/.7)); return B
def statcard(t, j, sc, why, order=(0, 1), t2=1.9):
    """능력치 다섯 줄. order에 든 줄은 처음부터, 나머지는 t2초부터 차례로"""
    B = stage(JOB[j]); n, _, _, f, *_ = WHO[j]; photo(B, f, 130, 110, 480, 720, a=on(t, 0, .2), line=JOB[j]); txt(B, n, 700, 150, 66, JOB[j]); txt(B, '점수가 높을수록 좋음', 1790, 156, 32, DIM, 'Bold', an='r'); r = 0
    for i, k in enumerate(STATS):
        if i in order: s = .15
        else: s = t2+r*.38; r += 1
        y = 268+i*122; a = on(t, s, .25); box(B, 670, y-52, 1120, 106, (38, 43, 60), 255, 18, a=a)
        stat(B, 704, y, k, sc[i], cl((t-s-.1)/.5), JOB[j], a, 610, '×2' if i == 1 else ''); txt(B, why[i], 1344, y, 31, GRAY, 'Bold', a=a)
    return B
def rest5(B, t, l, r, tl=1.9, tr=3.6):
    """닷새 쉼 + 두 숫자(이름, 값, 색)"""
    txt(B, '닷새를 쉬는 동안', W/2, 160, 56, GRAY, 'Bold', an='m', a=on(t, .1))
    for i in range(5):
        a = on(t, .2+i*.22); x = 485+i*194; box(B, x, 230, 174, 150, (44, 50, 70), 255, 20, a=a)
        txt(B, f'{i+1}일', x+87, 280, 44, GRAY, 'Bold', an='m', a=a); txt(B, '쉼', x+87, 338, 40, DIM, 'Bold', an='m', a=a)
    for x, s, (n, v, c) in ((330, tl, l), (980, tr, r)):
        a = on(t, s); box(B, x, 450, 610, 330, (38, 43, 60), 255, 24, a=a); txt(B, n, x+305, 536, 50, GRAY, 'Bold', an='m', a=a); txt(B, v, x+305, 666, 124, c, an='m', a=a)
def flow(B, t, col, total, items, left, dt=.45):
    """매출에서 하나씩 빼서 남는 돈까지. 막대 길이는 실제 비율. items: [(이름, 만 원)]"""
    X, K, n = 330, 1260/total, len(items); st = min(98, 294//n); h = st-(24 if n < 4 else 14); rest = total
    txt(B, '매출', X, 122, 44, GRAY, 'Bold'); txt(B, f'{total:,}만 원', X+1260, 122, 54, an='r'); box(B, X, 164, 1260, 74, col, 255, 14)
    for i, (s, d) in enumerate(items):
        k = on(t, .3+i*dt, .4); y = 262+i*st; rest -= d; x = X+rest*K; box(B, X, y, 1260, h, (36, 41, 58), 255, 12); box(B, x+30*(1-k), y, d*K, h, RED, 255, 12, a=k)
        txt(B, s, X+28, y+h/2, 42 if n < 4 else 36, GRAY, 'Bold', a=k); txt(B, f'−{d}만', x-24, y+h/2, 44 if n < 4 else 40, RED, an='r', a=k)
    s = .35+n*dt; k = on(t, s, .4); box(B, X, 560, rest*K*max(.05, k), 90, YEL, 255, 14, a=k); txt(B, '손에 쥐는 돈', X+28, 605, 46, INK, a=k*on(t, s+.3)); txt(B, left, X+rest*K+36, 605, 84, YEL, a=k)

def pick(*ns):
    """앞에서부터 있는 그림을 고름(아직 안 온 그림은 뒤의 임시 그림)"""
    return next((n for n in ns if os.path.exists(f'{IMG}/{n}')), ns[-1])
def info(B, x, y, w, head, val, col=YEL, a=1., size=104, h=240):
    """그림 위 숫자 상자: 작은 제목 + 큰 값"""
    box(B, x, y, w, h, a=a); txt(B, head, x+w/2, y+62, 44, GRAY, 'Bold', an='m', a=a); txt(B, val, x+w/2, y+h-84, size, col, an='m', a=a)
def entry(t, j, items, head, total, n, ts, t2):
    """캐릭터 카드 + 시작 비용. ts: 합계가 나오는 때, t2: 점수가 나오는 때"""
    B = stage(JOB[j]); name, who, age, f, *_ = WHO[j]; C = JOB[j]; photo(B, f, 190, 110, 560, 760, a=on(t, .05), sc=pop((t-.05)/.4), line=C)
    txt(B, name, 830, 160, 76, C, a=on(t, .2)); txt(B, f'{who} {age}세', 830, 246, 44, GRAY, 'Bold', a=on(t, .2)); y0 = 300+(3-len(items))*44
    for i, (k, v, s) in enumerate(items):
        a = on(t, s); y = y0+i*88; x = 830+30*(1-a); box(B, x, y, 900, 76, (38, 43, 60), 255, 16, a=a); txt(B, k, x+32, y+38, 38, GRAY, 'Bold', a=a); txt(B, v, x+300, y+38, 42, a=a)
    a = on(t, ts); txt(B, head, 862, 632, 44, GRAY, 'Bold', a=a); txt(B, total, 1080, 630, 84, YEL, a=a)
    stat(B, 862, 770, '시작 비용', n, cl((t-t2-.3)/.6), C, on(t, t2), 840); return B
def bigstat(t, j, label, n, tag, why='', t1=.4, t2=2.):
    """능력치 하나를 크게"""
    B = stage(JOB[j]); c = RED if n == 1 else JOB[j]; txt(B, label, W/2, 190, 74, an='m', a=on(t, .05))
    for i in range(5): k = cl((t-t1)/.8*5-i) if i < n else 0; box(B, 410+i*224, 300, 204, 150, mix((52, 58, 78), c, k), 255, 26, a=on(t, .05), sc=1+.08*math.sin(math.pi*k))
    txt(B, f'{n}점', W/2, 580, 160, c, an='m', a=on(t, t1+.6)); chip(B, tag, W/2, 710, YEL, on(t, t2, .25), 48, an='m')
    if why: txt(B, why, W/2, 850, 36, GRAY, 'Bold', an='m', a=on(t, t2+.3))
    return B
def duel(t, l, r, rows):
    """맞대결. rows: [(능력치, 왼쪽 점수, 오른쪽 점수, 나오는 때)]"""
    B = stage(JOB[l]); cs = JOB[l], JOB[r]
    for x, j in ((130, l), (1390, r)): photo(B, WHO[j][3], x, 110, 400, 560, (.02, 0, .98, .82), a=on(t, .05), line=JOB[j]); txt(B, WHO[j][0], x+200, 740, 54, JOB[j], an='m', a=on(t, .1))
    txt(B, 'VS', W/2, 160, 110, YEL, 'Black', an='m', a=on(t, .2), sc=pop((t-.2)/.4))
    for i, (k, p, q, s) in enumerate(rows):
        y = 270+i*186; a = on(t, s, .25); w = on(t, s+.35, .25); box(B, 580, y, 760, 160, (38, 43, 60), 255, 20, a=a); txt(B, k, W/2, y+80, 46, an='m', a=a)
        for x, v, c, win in ((680, p, cs[0], p > q), (1240, q, cs[1], q > p)):
            if win: box(B, x-84, y+16, 168, 128, c, 60, 18, c, a*w)
            txt(B, f'{v}점', x, y+80, 76, mix(GRAY, c, w) if win else WHITE if p == q else mix(GRAY, DIM, w), an='m', a=a)
    return B
@lru_cache(None)
def _rain():
    import random; r = random.Random(7); g = lambda n, *v: [(r.uniform(-200, W+200), r.uniform(0, H+300), r.uniform(*v[:2]), r.uniform(*v[2:4]), v[4]) for _ in range(n)]
    return g(150, 26, 46, 1300, 1700, 70)+g(60, 60, 110, 2200, 2900, 105)
def rain(B, t):
    d = ImageDraw.Draw(B, 'RGBA')
    for x, y, l, v, a in _rain(): yy = (y+v*t) % (H+300)-150; xx = x-yy*.12; d.line((xx, yy, xx-l*.12, yy+l), fill=(225, 235, 255, a), width=2)
@lru_cache(None)
def back(s=1.):
    """뒤집힌 카드(직업을 알 수 없음)"""
    im = Image.new('RGBA', (520, 690), INK+(0,)); im.alpha_composite(_box(520, 690, 30, (44, 52, 78), 255, (150, 162, 196))); im.alpha_composite(_box(440, 610, 22, (34, 40, 60), 255, (92, 104, 138)), (40, 40))
    ImageDraw.Draw(im).text((260, 345), '?', font=F(300, 'Black'), fill=(150, 162, 196), anchor='mm'); return im.resize((int(520*s), int(690*s)), Image.LANCZOS)
@lru_cache(None)
def sil(kind, w=300, col=YEL):
    """카드 뒷면에 비치는 차 그림자: 택시 / 오토바이 / 1톤 / 5톤"""
    k = 4; im = Image.new('RGBA', (300*k, 220*k), col+(0,)); d = ImageDraw.Draw(im); R = lambda a, b, c, e, r=6: d.rounded_rectangle((a*k, b*k, c*k, e*k), r*k, fill=col); hole = (34, 40, 60)
    P = lambda *p, f=col: d.polygon([(x*k, y*k) for x, y in p], fill=f)
    def wheel(x, y, r): d.ellipse(((x-r-5)*k, (y-r-5)*k, (x+r+5)*k, (y+r+5)*k), fill=hole); d.ellipse(((x-r)*k, (y-r)*k, (x+r)*k, (y+r)*k), fill=col)
    if kind == '택시':
        R(22, 112, 280, 164, 18); P((70, 116), (104, 70), (190, 70), (232, 116)); R(130, 52, 166, 68, 4); P((88, 110), (110, 80), (142, 80), (142, 110), f=hole); P((152, 110), (152, 80), (184, 80), (208, 110), f=hole); wheel(82, 164, 22); wheel(224, 164, 22)
    elif kind == '오토바이':
        R(46, 62, 120, 118, 6); P((70, 122), (178, 122), (190, 150), (90, 156)); P((186, 60), (208, 56), (240, 160), (212, 160), (178, 128)); R(172, 52, 214, 62, 4); wheel(88, 168, 24); wheel(236, 168, 24)
    else:
        big = kind == '5톤'; R(14 if big else 50, 34 if big else 62, 204 if big else 190, 152, 4); P((210 if big else 196, 152), (210 if big else 196, 56 if big else 84), (262 if big else 236, 56 if big else 84), (286 if big else 256, 108 if big else 118), (286 if big else 256, 152))
        P((226, 68), (257, 68), (274, 106), (226, 106), f=hole) if big else P((208, 94), (232, 94), (246, 118), (208, 118), f=hole); r = 24 if big else 19; R(14 if big else 50, 148, 286 if big else 256, 162, 3)
        for x in ((58, 112, 246) if big else (94, 224)): wheel(x, 166, r)
    return im.resize((w, int(w*220/300)), Image.LANCZOS)

def sub(B, t, dur_say, line):
    """자막: '|' 로 나눈 토막을 글자 수에 맞춰 차례로 보여 줌(녹음 뒤 실제 시각으로 바꿀 것)"""
    ps = line.split('|'); n = [len(p.replace(' ', '')) for p in ps]; c = .12
    for i, p in enumerate(ps):
        e = c+dur_say*n[i]/sum(n)
        if c <= t < e or (i == len(ps)-1 and t >= e): txt(B, p.strip(), W/2, 990, 58, an='m', st=7, a=cl((t-c)/.12) if i == 0 else 1)
        c = e

VOICE = json.load(open(f'{HERE}/목소리.json')) if os.path.exists(f'{HERE}/목소리.json') else {}   # 목소리.py 가 만듦. 없으면 어림 길이
def warp(k, t):
    """실제 시각 -> 화면 시각: 자막 토막과 움직임이 녹음과 같은 때에 나오게 함"""
    return float(np.interp(t, VOICE[k]['x'], VOICE[k]['v'])) if k in VOICE else t
def cuts_of(say, ch_after=None):
    c = []
    for k, (s, _) in say.items(): c.append((k, s+.6)); c += [('ch', 3.0)] if k == ch_after else []
    return c
def run(g):
    """각 직업 파일의 공통 끝부분: draw, frame, still"""
    def draw(k, t):
        B = g['ch' if k == 'ch' else 'c'+k](t)
        if k in g['SAY']: sub(B, t, *g['SAY'][k])
        return B
    return draw
def main(cuts, frame, still, a):
    """<파일.mp4> 또는 --still <폴더> [문장 번호 ...]"""
    p = os.path.splitext(os.path.basename(a[0]))[0]; cuts = [(k, VOICE[k]['len'] if k in VOICE else VOICE.get('ch_'+p, d) if k == 'ch' else d) for k, d in cuts]
    if a[1] == '--still':
        with Pool(4) as P: P.map(still, [(k, warp(k, d*q), f'{a[2]}/{i:02d}_{k}_{n}.jpg') for i, (k, d) in enumerate(cuts) if len(a) < 4 or k in a[3:] for n, q in (('a', .5), ('b', .93))])
    else: print(render(cuts, frame, a[1]), '초')

def render(cuts, frame, path):
    """cuts: [(이름, 길이 초)]. 소리 없는 1080p 영상"""
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
        '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', path], stdin=subprocess.PIPE)
    jobs = [(c, warp(c, i/FPS)) for c, d in cuts for i in range(round(d*FPS))]
    with Pool(4) as P:
        for b in P.imap(frame, jobs, 6): p.stdin.write(b)
    p.stdin.close(); assert p.wait() == 0
    return len(jobs)/FPS
