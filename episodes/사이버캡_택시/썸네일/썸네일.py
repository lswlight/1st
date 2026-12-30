"""썸네일 3장: 챗GPT 실사 사진 위에 글자를 얹는다. 사용: PRETENDARD=<폰트 폴더> python3 썸네일.py <사진 폴더(1·2·3.png)> <나올 폴더>"""
import importlib.util, os, sys
from PIL import Image, ImageDraw, ImageFilter
H = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location('last', H+'/../../직업티어표/조립/썸네일.py'); s = importlib.util.module_from_spec(sp); sp.loader.exec_module(s)
def seat(im):
    """1번: 무인택시 오른쪽 의자 앞에 비친 운전대 자국을 왼쪽 의자로 덮는다"""
    b = (268, 420, 364, 485); c = im.crop(b); m = Image.new('L', c.size); ImageDraw.Draw(m).rectangle((7, 5, 88, 60), fill=255)
    im.paste(c, (409, 420), m.filter(ImageFilter.GaussianBlur(3))); return im
def main(src, out):
    os.makedirs(out, exist_ok=True)
    def op(n): im = Image.open(f'{src}/{n}.png').convert('RGB'); return (seat(im) if n == 1 else im).resize((1920, 1080), Image.LANCZOS)
    im = op(1); print(1, s.t(ImageDraw.Draw(im), '누가 살아남을까?', 960, 820, 205, s.Y, 'm')); im.save(out+'/썸네일_1.jpg', quality=94)
    im = op(2); print(2, s.t(ImageDraw.Draw(im), '택시, 끝났다?', 60, 50, 222, s.Y)); im.save(out+'/썸네일_2.jpg', quality=94)
    im = op(3); print(3, s.mix(ImageDraw.Draw(im), [('사이버캡 ', s.Y), ('vs', s.HOT), (' 택시', s.WH)], 960, 70, 225)); im.save(out+'/썸네일_3.jpg', quality=94)
main(*sys.argv[1:3])
