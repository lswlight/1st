#!/usr/bin/env python3
"""만화책 느낌으로 그림을 움직인다(크레딧 0): 초당 10장으로 끊어 움직이기, 칸 나누기, 주인공 따로 움직이기, 흔들림.

제미나이가 2026-12-31 메일로 보낸 모션 코믹 방법에서 우리 규칙에 맞는 것만 옮겼다.
도형(집중선·말풍선·망점)은 그리지 않고 우리 그림만 잘라 쓴다. opencv-python-headless 와 ffmpeg 필요.
"""
import subprocess
import cv2
import numpy as np

W, H, FPS, STEP = 1920, 1080, 30, 3  # STEP 3 = 초당 10장


class Pic:
    """그림 한 장. mask(주인공 흑백 그림)를 주면 배경과 주인공을 나눈다."""
    def __init__(self, src, mask=None):
        self.im = cv2.imread(src)
        self.h, self.w = self.im.shape[:2]
        self.ma = None
        if mask:
            m = cv2.imread(mask, 0)
            ys, xs = np.where(m > 128)
            self.cx, self.cy = float(xs.min() + xs.max()) / 2, float(ys.max())
            self.ma = m.astype(np.float32) / 255
            self.bg = cv2.inpaint(self.im, cv2.dilate((m > 10).astype(np.uint8), np.ones((7, 7))), 5, cv2.INPAINT_TELEA)
            self.soft = cv2.GaussianBlur(self.bg, (0, 0), 2.2)

    def view(self, cam, size=(W, H), grow=1.0, up=0.0, tilt=0.0, soft=False, shake=(0, 0)):
        """cam=(x, y, 배율)로 본 화면. grow·up·tilt 는 주인공만 키우고 들고 기울인다."""
        w, h = size
        x, y, z = cam
        k = max(w / self.w, h / self.h) * z
        left = min(max(x * self.w - w / k / 2, 0), self.w - w / k) + shake[0]
        top = min(max(y * self.h - h / k / 2, 0), self.h - h / k) + shake[1]
        base = np.float32([[k, 0, -left * k], [0, k, -top * k]])
        opt = dict(flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        if self.ma is None:
            f = cv2.warpAffine(self.im, base, size, **opt)
        else:
            f = cv2.warpAffine(self.soft if soft else self.bg, base, size, **opt)
            R = cv2.getRotationMatrix2D((self.cx, self.cy), tilt, grow)
            R[1, 2] -= up
            M = (np.vstack([base, [0, 0, 1]]) @ np.vstack([R, [0, 0, 1]]))[:2]
            p = cv2.warpAffine(self.im, M, size, **opt).astype(np.float32)
            a = cv2.warpAffine(self.ma, M, size, flags=cv2.INTER_LINEAR)[..., None]
            f = np.clip(p * a + f * (1 - a), 0, 255).astype(np.uint8)
        return cv2.addWeighted(f, 1.35, cv2.GaussianBlur(f, (0, 0), 1.6), -0.35, 0)


def mix(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b))


def full(pic, sec, a, b, walk=0.0, grow=0.0, soft=False, hit=0.0):
    """화면 가득 한 컷. walk=걷듯이 들썩이는 높이, hit=처음에 흔들리는 세기."""
    n = round(sec * FPS)
    for i in range(0, n, STEP):
        s = i // STEP
        t = i / max(1, n - 1)
        up = walk * [0, .7, 1, .6][s % 4]
        tilt = walk * .05 * [1, .4, -1, -.4][s // 2 % 4] if walk else 0
        q = hit * max(0, 1 - s / 5)
        f = pic.view(mix(a, b, 1 - (1 - t) ** 3 if hit else t), grow=1 + grow * t, up=up, tilt=tilt, soft=soft,
                     shake=(q * (-1) ** s, q * .6 * (-1) ** (s // 2)))
        for _ in range(min(STEP, n - i)):
            yield f


def page(sec, panels, paper=(238, 243, 246)):
    """만화 한 쪽. panels=[(그림, 칸(x,y,w,h), 시작 cam, 끝 cam, 나오는 때(초), 들어오는 쪽(x,y))]"""
    n = round(sec * FPS)
    for i in range(0, n, STEP):
        f = np.full((H, W, 3), paper, np.uint8)
        for pic, (x, y, w, h), a, b, at, come in panels:
            s = (i - round(at * FPS)) // STEP
            if s < 0:
                continue
            off = [.45, .12, -.02, 0][min(s, 3)]
            t = min(1, s * STEP / max(1, n - at * FPS))
            v = cv2.copyMakeBorder(pic.view(mix(a, b, t), (w - 16, h - 16)), 8, 8, 8, 8, cv2.BORDER_CONSTANT, value=(20, 18, 18))
            px, py = round(x + come[0] * off * W), round(y + come[1] * off * H)
            x0, y0, x1, y1 = max(px, 0), max(py, 0), min(px + w, W), min(py + h, H)
            if x1 > x0 and y1 > y0:
                f[y0:y1, x0:x1] = v[y0 - py:y1 - py, x0 - px:x1 - px]
        for _ in range(min(STEP, n - i)):
            yield f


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
