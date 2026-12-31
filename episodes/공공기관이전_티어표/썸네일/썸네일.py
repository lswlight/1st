"""챗GPT 실사 사진 위에 확정 문구를 얹는다. 사용: PRETENDARD=<폰트 폴더> python3 썸네일.py <사진.png> <나올 파일.jpg>"""
import importlib.util, os, sys
from PIL import Image, ImageDraw
H = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location('last', H+'/../../직업티어표/조립/썸네일.py'); s = importlib.util.module_from_spec(sp); sp.loader.exec_module(s)
im = Image.open(sys.argv[1]).convert('RGB').resize((1920, 1080), Image.LANCZOS); d = ImageDraw.Draw(im)
print(s.t(d, '연봉 1억 3천', 60, 70, 230, s.Y), s.t(d, '그래도 떠난다?', 60, 370, 190, s.WH))
im.save(sys.argv[2], quality=94)
