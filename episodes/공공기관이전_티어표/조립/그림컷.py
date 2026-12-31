#!/usr/bin/env python3
"""멈춘 그림을 짧은 컷 여러 개로 나누고, 주인공과 배경을 다른 속도로 움직여 깊이감을 준다(크레딧 0).

그림을 새로 그리지 않으므로 얼굴이 바뀌지 않는다. opencv-python-headless 와 ffmpeg 필요.
shot(그림, 초, 시작, 끝, mask=주인공 흑백 그림, grow=주인공이 더 커지는 비율, blur=배경 흐림)
시작과 끝은 (x, y, 배율). x,y 는 화면 가운데가 볼 자리(0~1), 배율 1 은 그림 전체.
"""
import subprocess
import cv2
import numpy as np

W, H, FPS = 1920, 1080, 30


def shot(src, sec, a, b, mask=None, grow=0.0, blur=0.0, ease='slow'):
    im = cv2.imread(src)
    ih, iw = im.shape[:2]
    fw = min(iw, ih * W / H)
    n = round(sec * FPS)
    fg = None
    if mask:
        m = cv2.imread(mask, 0)
        fg = im.astype(np.float32)
        ma = m.astype(np.float32) / 255
        ys, xs = np.where(m > 128)
        cx, cy = (xs.min() + xs.max()) / 2, ys.max()
        im = cv2.inpaint(im, cv2.dilate((m > 10).astype(np.uint8), np.ones((7, 7))), 5, cv2.INPAINT_TELEA)
        if blur:
            im = cv2.GaussianBlur(im, (0, 0), blur)
    for i in range(n):
        t = i / max(1, n - 1)
        t = 1 - (1 - t) ** 3 if ease == 'fast' else 0.8 * t + 0.2 * t * t * (3 - 2 * t)
        x, y, z = (p + (q - p) * t for p, q in zip(a, b))
        k = W / (fw / z)
        left = min(max(x * iw - W / k / 2, 0), iw - W / k)
        top = min(max(y * ih - H / k / 2, 0), ih - H / k)
        f = cv2.warpAffine(im, np.float32([[k, 0, -left * k], [0, k, -top * k]]), (W, H),
                           flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        if fg is not None:
            g = 1 + grow * t
            M = np.float32([[k * g, 0, (cx - g * cx - left) * k], [0, k * g, (cy - g * cy - top) * k]])
            p = cv2.warpAffine(fg, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
            al = cv2.warpAffine(ma, M, (W, H), flags=cv2.INTER_LINEAR)[..., None]
            f = np.clip(p * al + f * (1 - al), 0, 255).astype(np.uint8)
        yield cv2.addWeighted(f, 1.35, cv2.GaussianBlur(f, (0, 0), 1.6), -0.35, 0)


def write(out, shots):
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}',
                          '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', out],
                         stdin=subprocess.PIPE)
    for s in shots:
        for f in s:
            p.stdin.write(f.tobytes())
    p.stdin.close()
    if p.wait():
        raise SystemExit('영상 만들기 실패')
