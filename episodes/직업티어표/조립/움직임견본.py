"""움직임 견본: 67번(계단) + 72번(비 오는 밤), 12초, 1920x1080, 소리 없음, 크레딧 0.
사용: python3 움직임견본.py <글꼴 폴더(Pretendard)> <나올 파일.mp4>"""
import sys, os, math, random, subprocess
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FD, OUT = sys.argv[1], sys.argv[2]
IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '완성그림')
W, H, FPS, D = 1920, 1080, 30, 6.0
MINT, RED, YEL, WHITE = (72, 214, 178), (240, 92, 84), (255, 205, 64), (255, 255, 255)
_f = {}
def F(s, w='ExtraBold'):
    if (s, w) not in _f: _f[s, w] = ImageFont.truetype(f'{FD}/Pretendard-{w}.otf', s)
    return _f[s, w]
def cl(x): return max(0., min(1., x))
def ease(x): x = cl(x); return x*x*(3-2*x)
def pop(x):                       # 살짝 튀어나오며 나타남
    x = cl(x); return 1 + 2.2*(x-1)**3 + 1.2*(x-1)**2
def mix(a, b, t): return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))

def shot(im, z, cx, cy, dy=0.):   # 부드러운 확대(소수점 단위로 움직임)
    s = min(im.width/W, im.height/H)/z; w, h = W*s, H*s
    x = min(max(cx*im.width-w/2, 0), im.width-w); y = min(max(cy*im.height-h/2+dy, 0), im.height-h)
    return im.transform((W, H), Image.AFFINE, (s, 0, x, 0, s, y), Image.BICUBIC)

def panel(L, x, y, w, h, a=205): ImageDraw.Draw(L).rounded_rectangle((x, y, x+w, y+h), 22, fill=(18, 22, 34, int(a)))
def bar(L, x, y, w, h, v, col, segs=10):
    d = ImageDraw.Draw(L); d.rounded_rectangle((x, y, x+w, y+h), h//2, fill=(66, 72, 92, 255))
    if v > .01: d.rounded_rectangle((x, y, x+max(h, w*v), y+h), h//2, fill=col+(255,))
    for i in range(1, segs): d.line((x+w*i/segs, y+4, x+w*i/segs, y+h-4), fill=(18, 22, 34, 150), width=3)
def put(base, L, a=1., dx=0, dy=0):
    if a <= 0: return
    if a < 1: L.putalpha(L.getchannel('A').point(lambda v: int(v*a)))
    base.alpha_composite(L if not (dx or dy) else shift(L, dx, dy))
def shift(L, dx, dy):
    o = Image.new('RGBA', L.size); o.paste(L, (int(dx), int(dy))); return o
def new(): return Image.new('RGBA', (W, H))
def sub(base, t, lines):          # 아래 자막
    for a, b, s in lines:
        if a <= t < b:
            L = new(); ImageDraw.Draw(L).text((W/2, 985), s, font=F(58), anchor='mm', fill=WHITE, stroke_width=7, stroke_fill=(15, 15, 22))
            put(base, L, cl((t-a)/.12))

A67 = Image.open(f'{IMG}/067.png').convert('RGB'); A72 = Image.open(f'{IMG}/072.png').convert('RGB')

def cut67(t):
    step = abs(math.sin(math.pi*t/1.0))*2.2                     # 계단 한 칸마다 아주 작게 흔들림
    B = shot(A67, 1.03+.07*ease(t/D), .46, .40, step).convert('RGBA')
    # 체력 바: 계단 한 칸마다 줄어듦
    k = int(t); v = .86-.14*(min(k, 4)+ease((t-k)/.35)*(k < 5)) if t < 5 else .16
    v = max(.16, v); low = ease((.5-v)/.25); a = ease((t-.2)/.35)
    L = new(); panel(L, 60, 56, 560, 140); d = ImageDraw.Draw(L)
    d.text((92, 80), '배달', font=F(38), fill=MINT); d.text((588, 80), '체력', font=F(34, 'Bold'), fill=(225, 230, 240), anchor='ra')
    c = mix(MINT, RED, low)
    if low > .9: c = mix(c, WHITE, .25+.25*math.sin(t*9))
    bar(L, 92, 142, 496, 30, v, c); put(B, L, a, -40*(1-a))
    # 첫날 번 돈: 문장의 숫자가 나올 때 올라감
    n0 = 2.2
    if t > n0:
        p = pop((t-n0)/.4); q = 1-(1-cl((t-n0-.2)/1.5))**3; L = new(); panel(L, 1290, 56, 570, 236); d = ImageDraw.Draw(L)
        d.text((1575, 104), '첫날 3시간 30분', font=F(40, 'Bold'), fill=(225, 230, 240), anchor='mm')
        d.text((1575, 206), f'{int(round(29000*q/100)*100):,}원', font=F(100), fill=YEL, anchor='mm')
        put(B, L, cl((t-n0)/.2), 0, -36*(1-p))
    sub(B, t, [(.1, 1.75, '물론 초반은 약해요'), (1.75, 5.7, '첫날 세 시간 반에 2만 9,000원이었거든요')])
    return B

random.seed(7)
def drops(n, l0, l1, v0, v1, a): return [(random.uniform(-200, W+200), random.uniform(0, H+300), random.uniform(l0, l1), random.uniform(v0, v1), a) for _ in range(n)]
RAIN = drops(150, 26, 46, 1300, 1700, 70) + drops(60, 60, 110, 2200, 2900, 105)
RIP = [(random.uniform(0, W), random.uniform(790, 1075), random.uniform(0, 1.2)) for _ in range(46)]
def cut72(t):
    B = shot(A72, 1.03+.06*ease(t/D), .40, .42).convert('RGBA')
    L = new(); d = ImageDraw.Draw(L)
    for x, y, o in RIP:                                          # 바닥에 퍼지는 물방울
        if 300 < x < 1000: continue
        p = ((t+o) % 1.2)/.6
        if p < 1: r = 4+22*p; d.ellipse((x-r, y-r*.32, x+r, y+r*.32), outline=(220, 230, 250, int(120*(1-p))), width=2)
    for x, y, l, v, a in RAIN:                                   # 내리는 비
        yy = (y+v*t) % (H+300)-150; xx = x-(yy*.12)
        d.line((xx, yy, xx-l*.12, yy+l), fill=(225, 235, 255, a), width=2)
    B.alpha_composite(L)
    # 보상과 위험이 같이 올라감
    a = ease((t-1.5)/.35)
    if a > 0:
        L = new(); panel(L, 1240, 56, 620, 250); d = ImageDraw.Draw(L); g = ease((t-2.6)/1.8)
        for y, s, c in ((112, '보상', MINT), (212, '위험', RED)):
            d.text((1276, y+22), s, font=F(46), fill=WHITE, anchor='lm'); v = .3+.6*g
            bar(L, 1390, y, 370, 42, v, c)
            if g > 0:
                u = 5*math.sin(t*6); x = 1806
                d.polygon([(x-22, y+34+u), (x+22, y+34+u), (x, y+2+u)], fill=c+(int(255*cl(g*4)),))
        put(B, L, a, 40*(1-a))
    sub(B, t, [(.1, 1.75, '그런데 이 캐릭터는'), (1.75, 5.7, '비가 오면 보상과 위험이 같이 올라가요')])
    return B

def frame(a): return (cut67, cut72)[a[0]](a[1]/FPS).convert('RGB').tobytes()
def main():
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
        '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
    N = int(D*FPS)
    with Pool(4) as P:
        for b in P.imap(frame, [(c, i) for c in (0, 1) for i in range(N)], 4): p.stdin.write(b)
    p.stdin.close(); assert p.wait() == 0
if __name__ == '__main__': main()
