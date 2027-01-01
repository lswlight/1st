#!/usr/bin/env python3
"""멈춘 그림 한 장을 천천히 당기거나 옮겨 영상으로 만든다(얼굴이 바뀌지 않음, 크레딧 0).

사용: python3 그림카메라.py <그림> <나올 mp4> <초> <시작 x,y,배율> <끝 x,y,배율>
x,y 는 화면 가운데가 볼 자리(그림의 0~1), 배율 1 은 그림 전체.
"""
import subprocess, sys
from PIL import Image

W, H, FPS = 1920, 1080, 30


def main(src, out, sec, a, b):
    im = Image.open(src).convert('RGB')
    iw, ih = im.size
    fw = min(iw, ih * W / H)                      # 16:9 로 볼 수 있는 가장 큰 너비
    n = round(float(sec) * FPS)
    a, b = ([float(v) for v in s.split(',')] for s in (a, b))
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                          '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', out],
                         stdin=subprocess.PIPE)
    for i in range(n):
        t = i / max(1, n - 1)
        t = 0.75 * t + 0.25 * t * t * (3 - 2 * t)  # 처음과 끝만 살짝 부드럽게
        x, y, z = (p0 + (p1 - p0) * t for p0, p1 in zip(a, b))
        w = fw / z
        h = w * H / W
        left = min(max(x * iw - w / 2, 0), iw - w)
        top = min(max(y * ih - h / 2, 0), ih - h)
        f = im.transform((W, H), Image.AFFINE, (w / W, 0, left, 0, h / H, top), Image.BICUBIC)
        p.stdin.write(f.tobytes())
    p.stdin.close()
    if p.wait():
        sys.exit('영상 만들기 실패')


if __name__ == '__main__':
    if len(sys.argv) != 6:
        sys.exit(__doc__)
    main(*sys.argv[1:])
