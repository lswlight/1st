"""썸네일 3장(유튜브 A/B 테스트): 챗GPT 실사 사진 위에 글자를 얹는다. 사용: PRETENDARD=<폰트 폴더> python3 썸네일.py <사진 폴더(A·B·C.png)> <나올 폴더>"""
import glob, os, sys
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFont
FP = glob.glob(os.environ['PRETENDARD']+'/**/Pretendard-Black.[ot]tf', recursive=True)[0]; F = lambda s: ImageFont.truetype(FP, s)
W, H = 1920, 1080; Y, WH, R, K, HOT = (255, 214, 0), (255, 255, 255), (214, 30, 30), (0, 0, 0), (255, 62, 48)
def base(p, top=False):
    im = Image.open(p).convert('RGB').resize((W, H), Image.LANCZOS); im = ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(1.08)).enhance(1.12)
    g = Image.new('L', (1, H) if top else (W, 1))
    for i in range(H if top else W): g.putpixel((0, i) if top else (i, 0), int(190*max(0, 1-i/(H*.55 if top else W*.66))**.7))
    g = g.resize((W, H))
    if not top:   # 아래쪽(차가 있는 곳)은 어둡게 하지 않음
        v = Image.new('L', (1, H)); [v.putpixel((0, i), int(255*max(0, min(1, (760-i)/220)))) for i in range(H)]; g = ImageChops.multiply(g, v.resize((W, H)))
    return Image.composite(Image.new('RGB', (W, H), (6, 12, 28)), im, g)
def t(d, s, x, y, size, c, an='l'):
    """x: 왼쪽(또는 가운데) 끝, y: 글자 윗선. 글자 오른쪽 끝과 아랫선을 돌려줌"""
    f = F(size); l, tp, r, b = d.textbbox((0, 0), s, font=f); x = x-l if an == 'l' else x-(l+r)/2
    d.text((x+7, y-tp+9), s, font=f, fill=K, stroke_width=16, stroke_fill=K); d.text((x, y-tp), s, font=f, fill=c, stroke_width=14, stroke_fill=K); return x+r, y+b-tp
def mix(d, parts, cx, y, size):
    """색이 다른 토막을 한 줄로, 가운데 맞춤"""
    f = F(size); s = ''.join(p for p, _ in parts); l, tp, r, b = d.textbbox((0, 0), s, font=f); x0 = cx-(l+r)/2
    d.text((x0+7, y-tp+9), s, font=f, fill=K, stroke_width=16, stroke_fill=K); d.text((x0, y-tp), s, font=f, fill=K, stroke_width=14, stroke_fill=K); n = ''
    at = []
    for p, c in parts: at.append((x0+d.textlength(n+p, font=f)-d.textlength(p, font=f), p, c)); n += p
    for x, p, c in at:   # 다른 색 글자는 테두리를 흰색으로
        if c == HOT: d.text((x, y-tp), p, font=f, fill=WH, stroke_width=14, stroke_fill=WH)
    for x, p, c in at: d.text((x, y-tp), p, font=f, fill=c)
    return x0+r, y+b-tp
def band(d, s, x, y, size, an='l'):
    f = F(size); w = d.textlength(s, font=f)+70; h = size*1.45; x = x if an == 'l' else x-w/2
    d.rounded_rectangle((x, y, x+w, y+h), 20, fill=R); d.text((x+35, y+h/2), s, font=f, fill=WH, anchor='lm'); return x+w, y+h
def main(src, out, tag='D-26', hot='1'):
    """tag: 왼쪽 위 붉은 상자에 흰 글자로 넣는 말. hot: C에서 다른 색으로 넣는 글자(1 또는 1등)"""
    os.makedirs(out, exist_ok=True); im = base(src+'/A.png'); d = ImageDraw.Draw(im); T = lambda: print(band(d, tag, 50, 36, 96))
    T(); e, _ = t(d, '0원', 60, 212, 160, WH); t(d, 'vs', e+45, 262, 96, R); print('A', t(d, '1억 4,500만 원', 60, 384, 172, Y)); print(band(d, '운전 직업 1등은?', 60, 560, 84)); im.save(out+'/썸네일_A.jpg', quality=94)
    im = base(src+'/B.png'); d = ImageDraw.Draw(im); T(); print('B', t(d, '제일 많이 벌면', 60, 208, 170, WH), t(d, '1등일까?', 60, 398, 205, Y)); im.save(out+'/썸네일_B.jpg', quality=94)
    im = base(src+'/C.png', True); d = ImageDraw.Draw(im); T(); print('C', t(d, '택시 배달 쿠팡 트럭', W/2, 206, 178, WH, 'm'), mix(d, [('직업 ', Y), (hot, HOT), ('1등은?'[len(hot):], Y)], W/2, 396, 215)); im.save(out+'/썸네일_C.jpg', quality=94)
if __name__ == '__main__': main(*sys.argv[1:5])
