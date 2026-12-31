"""민이 사진의 눈 깜빡임을 새로 만든다. 얼굴 점(mediapipe)으로 눈꺼풀 선을 찾아 윗눈꺼풀 살을 아래로 늘린다. 눈 둘레는 깨끗한 사진에서 가져온다.
사용: python3 눈깜빡임.py <lsq 폴더> <장면 번호> <깜빡이는 시각,...>   o번호/ f번호/ -> e번호/000.png~ (말이 끝난 뒤 입 다문 프레임까지)"""
import sys, os, numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates, gaussian_filter, gaussian_filter1d
D, n, BL = sys.argv[1], sys.argv[2], [float(x) for x in sys.argv[3].split(',')]
V = np.load(f'{D}/lm{n}.npz')['V'][0][:, :2]; base = np.asarray(Image.open(f'{D}/b{n}.png').convert('RGB')).astype(float)
EYES = (([33, 246, 161, 160, 159, 158, 157, 173, 133], [33, 7, 163, 144, 145, 153, 154, 155, 133]), ([362, 398, 384, 385, 386, 387, 388, 466, 263], [362, 382, 381, 380, 374, 373, 390, 249, 263]))
def closed(c):
    im = base.copy()
    for up, lo in EYES:
        U, L = V[up], V[lo]; x0, x1 = int(U[0, 0])-6, int(U[-1, 0])+7; X = np.arange(x0, x1); h = (L[:, 1]-U[:, 1]).max()
        u = gaussian_filter1d(np.interp(X, U[:, 0], U[:, 1]), 1.5)-1.5; l = gaussian_filter1d(np.interp(X, L[:, 0], L[:, 1]), 1.5)-.5; l = np.maximum(l, u); t = u-h*.85; v = u+c*(l-u)      # 새 윗눈꺼풀 선
        y0, y1 = int(t.min())-2, int(l.max())+6; Y = np.arange(y0, y1)[:, None].astype(float)
        s = np.where(Y < v, t+(Y-t)*(u-t)/np.maximum(v-t, .1), Y); s = np.where(Y < t, Y, s)
        for ch in range(3): im[y0:y1, x0:x1, ch] = map_coordinates(base[..., ch], [s, np.broadcast_to(X, s.shape)], order=1)
        w = np.exp(-((Y-v-.4)/1.25)**2)*np.clip((v-u)/3, 0, 1)*np.clip(np.minimum(X-x0-4, x1-X-5)/6, 0, 1)*.8; im[y0:y1, x0:x1] = im[y0:y1, x0:x1]*(1-w[..., None])+np.array([58, 36, 34])*w[..., None]      # 속눈썹 줄(부드럽게)
    return im
def mask():
    m = np.zeros(base.shape[:2]); P = V[[33, 263, 159, 386, 145, 374]]; h = P[4:, 1].max()-P[2:4, 1].min(); m[int(P[2:4, 1].min()-h*1.9):int(P[4:, 1].max()+h*.75), int(P[0, 0]-14):int(P[1, 0]+14)] = 1
    return gaussian_filter(m, 3)[..., None]
if __name__ == '__main__':
    M = mask(); C = {c: closed(c) for c in (0, .35, .75, 1)}; S = [.35, 1, 1, .75, .35]; os.makedirs(f'{D}/e{n}', exist_ok=True); N = len(os.listdir(f'{D}/f{n}')); K = len(os.listdir(f'{D}/o{n}')); st = {}
    for b in BL:
        for j, c in enumerate(S): st[int(b*25)+j] = c
    for i in range(N):
        q = f'{D}/e{n}/{i:03d}.png'; c = st.get(i, 0); a = np.asarray(Image.open(f'{D}/o{n}/{i:03d}.png').convert('RGB')).astype(float) if i < K else base
        Image.fromarray((a*(1-M)+C[c]*M).round().clip(0, 255).astype('uint8')).save(q, compress_level=1)
    print(n, N, flush=True)
