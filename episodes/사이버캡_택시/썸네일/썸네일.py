"""썸네일 3장: 챗GPT 실사 사진 위에 글자를 얹는다. 사용: PRETENDARD=<폰트 폴더> python3 썸네일.py <사진 폴더(1·2·3.png)> <나올 폴더>"""
import importlib.util, os, sys
from PIL import Image, ImageDraw, ImageFilter
H = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location('last', H+'/../../직업티어표/조립/썸네일.py'); s = importlib.util.module_from_spec(sp); sp.loader.exec_module(s)
def seat(im):
    """1번: 무인택시 오른쪽 의자 앞에 비친 운전대 자국을 왼쪽 의자로 덮는다"""
    b = (268, 420, 364, 485); c = im.crop(b); m = Image.new('L', c.size); ImageDraw.Draw(m).rectangle((7, 5, 88, 60), fill=255)
    im.paste(c, (409, 420), m.filter(ImageFilter.GaussianBlur(3))); return im
def put(im, c, q, alpha=235):
    """글자 그림 c(투명 배경)를 네 점 q(왼위·오위·오아래·왼아래, 원본 좌표)에 맞춰 붙인다"""
    k = 1920/1672; q = [(x*k, y*k) for x, y in q]; x0, y0 = int(min(x for x, _ in q))-2, int(min(y for _, y in q))-2
    w, h = int(max(x for x, _ in q))+3-x0, int(max(y for _, y in q))+3-y0; Z = 8; import numpy as np
    A, B = [], []
    for (u, v), (x, y) in zip(((0, 0), (c.width, 0), (c.width, c.height), (0, c.height)), [((x-x0)*Z, (y-y0)*Z) for x, y in q]):
        A += [[x, y, 1, 0, 0, 0, -u*x, -u*y], [0, 0, 0, x, y, 1, -v*x, -v*y]]; B += [u, v]
    l = c.transform((w*Z, h*Z), Image.PERSPECTIVE, tuple(np.linalg.solve(np.array(A, float), np.array(B, float))), Image.BICUBIC).resize((w, h), Image.LANCZOS)
    im.paste(l, (x0, y0), l.getchannel('A').point(lambda a: a*alpha//255))
def lamp():
    c = Image.new('RGBA', (400, 200), (30, 40, 70, 0)); ImageDraw.Draw(c).text((200, 100), '택시', font=s.F(190), fill=(30, 40, 70, 255), anchor='mm'); return c
def plate():
    """Lee가 정한 글자. 앞의 두 자리 숫자를 빼서 실제 번호판과 겹치지 않게 함"""
    K = (22, 20, 14); c = Image.new('RGBA', (1040, 220), K+(0,)); d = ImageDraw.Draw(c)
    d.text((75, 66), '서', font=s.F(80), fill=K+(255,), anchor='mm'); d.text((75, 156), '울', font=s.F(80), fill=K+(255,), anchor='mm'); d.text((590, 110), '바 1406', font=s.F(184), fill=K+(255,), anchor='mm'); return c
R = lambda x, y, X, Y: [(x, y), (X, y), (X, Y), (x, Y)]
TAXI = {1: (R(1281, 343.5, 1328, 364), R(1338, 599, 1461, 627)), 2: (R(1052, 356.5, 1067.5, 365), R(1061, 425, 1088, 433.5)), 3: (R(1391, 455.5, 1420, 469.5), [(1015.5, 612), (1027.5, 612.5), (1027.5, 625), (1016, 624)])}
def main(src, out):
    os.makedirs(out, exist_ok=True)
    def op(n):
        im = Image.open(f'{src}/{n}.png').convert('RGB'); im = (seat(im) if n == 1 else im).resize((1920, 1080), Image.LANCZOS)
        for c, q in zip((lamp(), plate()), TAXI[n]): put(im, c, q)
        im.save(f'{out}/사진_{n}.png'); return im
    im = op(1); print(1, s.t(ImageDraw.Draw(im), '누가 살아남을까?', 960, 820, 205, s.Y, 'm')); im.save(out+'/썸네일_1.jpg', quality=94)
    im = op(2); print(2, s.t(ImageDraw.Draw(im), '택시, 끝났다?', 60, 50, 222, s.Y)); im.save(out+'/썸네일_2.jpg', quality=94)
    im = op(3); print(3, s.mix(ImageDraw.Draw(im), [('사이버캡 ', s.Y), ('vs', s.HOT), (' 택시', s.WH)], 960, 70, 225)); im.save(out+'/썸네일_3.jpg', quality=94)
def new(src, out):
    """새 문구(Lee 2026-12-31): 차마다 값을 붙이고 아래에 질문. 4번은 인트로 첫 장면과 같은 사진(첫화면_민이_v1을 4.png로)"""
    for n, src_n in ((4, 4), (5, 1)):
        im = Image.open(f'{src}/{src_n}.png').convert('RGB'); im = (seat(im) if src_n == 1 else im).resize((1920, 1080), Image.LANCZOS)
        for c, q in zip((lamp(), plate()), TAXI[3 if n == 4 else 1]): put(im, c, q)
        d = ImageDraw.Draw(im); L, R_, y = (480, 1440, 60) if n == 4 else (395, 1540, 50); z = 215 if n == 4 else 190
        s.t(d, '사이버캡', L, y, 92, s.WH, 'm'); s.t(d, '택시', R_, y, 92, s.WH, 'm'); s.t(d, '4천만', L, y+120, z, s.Y, 'm'); s.t(d, '1.4억', R_, y+120, z, s.HOT, 'm')
        print(n, s.t(d, '택시기사 사라질까?', 960, 838, 196, s.Y, 'm')); im.save(f'{out}/썸네일_{n}.jpg', quality=94)
def easy(src, out):
    """모르는 사람도 아는 말로 바꾼 안(6: 무인택시·개인택시)과 가장 센 장면 안(7: 빈 운전석). 유튜브 A/B 시험용"""
    im = Image.open(src+'/4.png').convert('RGB').resize((1920, 1080), Image.LANCZOS)
    for c, q in zip((lamp(), plate()), TAXI[3]): put(im, c, q)
    d = ImageDraw.Draw(im); s.t(d, '무인택시', 480, 55, 112, s.WH, 'm'); s.t(d, '개인택시', 1440, 55, 112, s.WH, 'm'); s.t(d, '4천만', 480, 190, 205, s.Y, 'm'); s.t(d, '1.4억', 1440, 190, 205, s.HOT, 'm')
    s.t(d, '택시기사 사라질까?', 960, 838, 196, s.Y, 'm'); im.save(out+'/썸네일_6.jpg', quality=94)
    im = Image.open(src+'/2.png').convert('RGB').resize((1920, 1080), Image.LANCZOS)
    for c, q in zip((lamp(), plate()), TAXI[2]): put(im, c, q)
    d = ImageDraw.Draw(im); s.t(d, '기사 없는 택시', 60, 50, 190, s.WH); s.t(d, '4천만 원', 60, 815, 235, s.Y); im.save(out+'/썸네일_7.jpg', quality=94)
def top(src, out):
    """8: 텔레비전은 위쪽 절반만 보여 주므로 질문을 위로, 값은 각 차 아래로"""
    im = Image.open(src+'/4.png').convert('RGB').resize((1920, 1080), Image.LANCZOS)
    for c, q in zip((lamp(), plate()), TAXI[3]): put(im, c, q)
    d = ImageDraw.Draw(im); s.t(d, '택시기사 사라질까?', 960, 55, 212, s.Y, 'm')
    for a, b, x, c in (('무인택시', '4천만', 365, s.WH), ('개인택시', '1.4억', 1490, s.HOT)): s.t(d, a, x, 770, 92, s.WH, 'm'); s.t(d, b, x, 880, 170, c, 'm')
    im.save(out+'/썸네일_8.jpg', quality=94)
def event(src, out):
    """9: 주제 대신 사건을 말하는 안. 놀란 민이를 크게 자르고 글자는 모두 위쪽에"""
    im = Image.open(src+'/2.png').convert('RGB').resize((1920, 1080), Image.LANCZOS)
    for c, q in zip((lamp(), plate()), TAXI[2]): put(im, c, q)
    im = im.crop((320, 0, 1920, 900)).resize((1920, 1080), Image.LANCZOS); d = ImageDraw.Draw(im)
    print(9, s.t(d, '1.4억 주고 산 택시', 50, 35, 138, s.WH), s.t(d, '못 판다고?', 50, 180, 225, s.Y)); im.save(out+'/썸네일_9.jpg', quality=94)
    s.t(d, '무인택시 4천만', 50, 905, 118, s.WH); im.save(out+'/썸네일_10.jpg', quality=94)  # 큰 차가 1.4억 택시로 보이지 않게 이름표
def dday(src, out, tag='D-24'):
    """11(A)·12(B): 10번·8번 왼쪽 위에 붉은 상자와 흰 글자로 날짜를 넣고, 글자를 그 아래로 내린다(Lee 2026-12-31)"""
    im = Image.open(src+'/2.png').convert('RGB').resize((1920, 1080), Image.LANCZOS)
    for c, q in zip((lamp(), plate()), TAXI[2]): put(im, c, q)
    im = im.crop((320, 0, 1920, 900)).resize((1920, 1080), Image.LANCZOS); d = ImageDraw.Draw(im)
    print(s.band(d, tag, 40, 30, 88), s.t(d, '1.4억 주고 산 택시', 50, 188, 130, s.WH), s.t(d, '못 판다고?', 50, 322, 200, s.Y)); s.t(d, '무인택시 4천만', 50, 905, 118, s.WH); im.save(out+'/썸네일_11.jpg', quality=94)
    im = Image.open(src+'/4.png').convert('RGB').resize((1920, 1080), Image.LANCZOS)
    for c, q in zip((lamp(), plate()), TAXI[3]): put(im, c, q)
    d = ImageDraw.Draw(im); print(s.band(d, tag, 40, 30, 88), s.t(d, '택시기사 사라질까?', 960, 182, 178, s.Y, 'm'))
    for a, b, x, c in (('무인택시', '4천만', 365, s.WH), ('개인택시', '1.4억', 1490, s.HOT)): s.t(d, a, x, 770, 92, s.WH, 'm'); s.t(d, b, x, 880, 170, c, 'm')
    im.save(out+'/썸네일_12.jpg', quality=94)
if __name__ == '__main__': (dday if sys.argv[3:] == ['dday'] else event if sys.argv[3:] == ['event'] else top if sys.argv[3:] == ['top'] else easy if sys.argv[3:] == ['easy'] else new if sys.argv[3:] == ['new'] else main)(*sys.argv[1:3])
