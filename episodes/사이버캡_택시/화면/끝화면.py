"""맨 끝 화면(Lee가 준 민이 윙크 셀카, 2026-12-31). 왼쪽 위에 좋아요·구독 단추 그림(글자 문구는 쓰지 않음), 그 아래는 유튜브 끝 화면(다음 영상)을 얹을 빈자리.
사용: python3 끝화면.py <작업 폴더(end.png 가 있는 곳)>  -> end.jpg"""
import os, sys
from PIL import Image
H_ = os.path.dirname(os.path.abspath(__file__))
if __name__ == '__main__':
    os.chdir(sys.argv[1]); im = Image.open('end.png').convert('RGB'); W, H = im.size; im = im.resize((1920, int(H*1920/W)+1), Image.LANCZOS).crop((0, 0, 1920, 1080))
    b = Image.open(f'{H_}/재료/구독좋아요_단추.png'); im.paste(b, (0, 0), b); im.save('end.jpg', quality=94)
