"""쿠팡·개인택시 재사용 컷: 고른 그림을 1920x1080으로 맞추고 작은 흠을 고친다.
사용법: python3 그림고르기.py <원본 폴더> <완성그림 폴더>
원본 이름: c번호 = 쿠팡 편, t번호 = 개인택시 편 (인계.md 표 참고)"""
import sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
S, O = sys.argv[1], sys.argv[2]
W, H = 1920, 1080

def poly(size, pts, blur=1):
    m = Image.new('L', size, 0); d = ImageDraw.Draw(m)
    for p in pts: d.polygon(p, fill=255)
    return np.asarray(m.filter(ImageFilter.GaussianBlur(blur)), float)[..., None] / 255

def fix_c008(im):
    """중앙선을 트럭의 왼쪽(그림의 오른쪽)으로 옮긴다."""
    a = np.asarray(im, float); o = lambda ps: [(x+700, y+600) for x, y in ps]
    lum = a.mean(2, keepdims=True)
    # 옛 노란 중앙선 -> 흰 차선
    m = poly(im.size, [o([(985, 170), (1290, 22), (1300, 34), (1150, 122), (985, 212)])])
    sat = np.clip((a[..., :1]-a[..., 2:]-20)/14, 0, 1)*m
    a = a*(1-sat)+(lum*np.array([1.03, 1.0, .90]))*sat
    # 트럭 옆 흰 점선 -> 노란 점선
    m = poly(im.size, [o([(1318, 28), (1222, 120), (1150, 215), (1050, 380), (835, 685), (900, 690),
                          (1025, 480), (1150, 300), (1200, 215), (1258, 122), (1322, 36)])])
    m[688:724] = 0  # 횡단보도는 그대로
    base = np.asarray(im.convert('L').filter(ImageFilter.GaussianBlur(45)), float)[..., None]
    k = np.clip((lum-base-14)/22, 0, 1)*m
    a = a*(1-k)+(lum*np.array([1.28, .98, .38]))*k
    return Image.fromarray(np.clip(a, 0, 255).astype('uint8'))

def fix_c004(im):
    """창틀에 남은 남색 얼룩을 지운다."""
    im.paste(im.crop((564, 640, 604, 686)), (564, 688)); return im

def fix_t139(im):
    """뒤 바퀴 위 주황 조각과 지붕등 옆 네모 자국을 지운다."""
    a = np.asarray(im, float); lum = a.mean(2, keepdims=True)
    m = poly(im.size, [[(1028, 850), (1080, 850), (1080, 960), (1028, 960)]])
    k = np.clip((a[..., :1]-a[..., 2:]-25)/30, 0, 1)*m
    a = a*(1-k)+np.clip(lum*.35+148, 0, 235)*np.array([1, 1, 1.01])*k
    src = np.asarray(im, float)
    up = src.copy(); up[553:620] = src[486:553][::-1]
    m = poly(im.size, [[(1496, 552), (1531, 552), (1524, 562), (1503, 617), (1496, 617)],
                       [(1676, 552), (1706, 552), (1706, 612), (1692, 612)]])
    a = a*(1-m)+up*m
    return Image.fromarray(np.clip(a, 0, 255).astype('uint8'))

FIX = {'c008': fix_c008, 'c004': fix_c004, 't139': fix_t139}
PICK = {'002': 't004', '003': 'c008', '010': 't157', '012': 'c041', '015': 'c004', '017': 'c062', '019': 'c069',
        '021': 'c095', '022': 'c109', '024': 'c125', '026': 'c037', '004_쿠팡': 'c111',
        '081': 't026', '084': 't139', '085': 't138', '086': 't142', '087': 't141', '089': 't145',
        '090': 't125', '098': 't181'}

def one(kv):
    cut, src = kv
    im = Image.open(f'{S}/{src}.png').convert('RGB')
    if src in FIX: im = FIX[src](im)
    im.resize((W, H), Image.LANCZOS).save(f'{O}/{cut}.jpg', quality=94, subsampling=0)

def panel(path, box, size):
    """box = 가운데 x, 가운데 y, 높이 (0~1 비율)"""
    im = Image.open(path).convert('RGB'); w, h = im.size
    ch = box[2]*h; cw = ch*size[0]/size[1]
    x = min(max(box[0]*w-cw/2, 0), w-cw); y = min(max(box[1]*h-ch/2, 0), h-ch)
    return im.crop((int(x), int(y), int(x+cw), int(y+ch))).resize(size, Image.LANCZOS)

def strips(cut, items):
    n = len(items); g = 10; w = (W-g*(n-1))//n
    c = Image.new('RGB', (W, H), (18, 22, 32))
    for i, (p, b) in enumerate(items):
        ww = W-i*(w+g) if i == n-1 else w
        c.paste(panel(p, b, (ww, H)), (i*(w+g), 0))
    c.save(f'{O}/{cut}.jpg', quality=94, subsampling=0)

if __name__ == '__main__':
    with ThreadPoolExecutor(4) as ex: list(ex.map(one, PICK.items()))
    strips('093', [(f'{O}/062.png', (.34, .5, 1)), (f'{O}/085.jpg', (.615, .62, .80))])
    strips('099', [(f'{O}/028.png', (.42, .5, 1)), (f'{O}/003.jpg', (.50, .56, .78))])
    strips('101', [(f'{O}/033.png', (.40, .5, 1)), (f'{O}/076.png', (.5, .5, 1)), (f'{S}/t181.png', (.68, .66, .6)),
                   (f'{S}/t176.png', (.64, .6, .8)), (f'{S}/c191.png', (.54, .5, 1))])
    # 캐릭터 카드·장비 칸에 쓸 크게 자른 그림
    panel(f'{S}/c191.png', (.55, .42, .78), (900, 1100)).save(f'{O}/카드_쿠팡_민재.jpg', quality=94)
    fix_c008(Image.open(f'{S}/c008.png').convert('RGB')).crop((960, 580, 1860, 1240)).save(f'{O}/카드_1톤트럭.jpg', quality=94)
    panel(f'{O}/039.png', (.265, .475, .65), (900, 1222)).save(f'{O}/카드_트럭_도현.jpg', quality=94)
