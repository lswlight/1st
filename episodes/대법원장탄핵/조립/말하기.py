"""말하는 민이: 고개와 몸은 그대로, 입(o<번호>/ 그림)·눈 깜빡임·작은 숨쉬기만. 폴더에는 face.png, lm.npz, (태블릿은 bgsrc.png, matte.npy), o<번호>/ 가 있다"""
import cv2, numpy as np, os
W, H = 1920, 1080; YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
ss = lambda x, a, b: (lambda p: p*p*(3-2*p))(np.clip((x-a)/(b-a), 0, 1))
EY = ([33,246,161,160,159,158,157,173,133],[33,7,163,144,145,153,154,155,133]), ([362,398,384,385,386,387,388,466,263],[362,382,381,380,374,373,390,249,263])
g1 = lambda v, s: cv2.GaussianBlur(np.pad(np.asarray(v, np.float32), 90, mode='edge').reshape(1, -1), (0, 0), s)[0, 90:-90]
BL = {0: .35, 1: 1, 2: 1, 3: .75, 4: .35}
class Min:
    def __init__(s, d):
        s.d = d; s.B = cv2.imread(d+'/face.png'); s.V = np.load(d+'/lm.npz')['P'][:, :2]; s.L = None; cx = s.V[1, 0]; s.w = (1-ss(YY, 560, 900))*ss(YY, 0, 90)*(1-ss(np.abs(XX-cx), 300, 430))
        if os.path.exists(d+'/bgsrc.png'):                                   # 얼굴과 몸 사진을 합친 자리의 왼쪽 조명 이음매를 감춘다
            M = np.clip(np.load(d+'/matte.npy')*1.9-.28, 0, 1); s.S = cv2.imread(d+'/bgsrc.png').astype(np.float32); s.L = ((1-ss(XX, 112, 126))*(1-M))[..., None]
    def blink(s, im, c):
        im = im.astype(np.float32); b0 = im.copy(); V = s.V
        for up, lo in EY:
            U, L = V[up], V[lo]; x0, x1 = int(U[0, 0])-6, int(U[-1, 0])+7; X = np.arange(x0, x1); h = (L[:, 1]-U[:, 1]).max(); u = g1(np.interp(X, U[:, 0], U[:, 1]), 1.5)-1.5; l = np.maximum(g1(np.interp(X, L[:, 0], L[:, 1]), 1.5)-.5, u); t = u-h*.85; v = u+c*(l-u)
            y0, y1 = int(t.min())-2, int(l.max())+6; Y = np.arange(y0, y1)[:, None].astype(np.float32); q = np.where(Y < v, t+(Y-t)*(u-t)/np.maximum(v-t, .1), Y); q = np.where(Y < t, Y, q).astype(np.float32)
            r = cv2.remap(b0, np.broadcast_to(X.astype(np.float32), q.shape).copy(), q, cv2.INTER_LINEAR); w = np.exp(-((Y-v-.4)/1.25)**2)*np.clip((v-u)/3, 0, 1)*np.clip(np.minimum(X-x0-4, x1-X-5)/6, 0, 1)*.8; im[y0:y1, x0:x1] = r*(1-w[..., None])+np.array([34, 36, 58])*w[..., None]
        return im
    def frame(s, n, t, ats, cx, cy, z):
        i = int(t*25); N = len(os.listdir(f'{s.d}/o{n}')); f = cv2.imread(f'{s.d}/o{n}/{min(i, N-1):03d}.png'); c = max([BL.get(i-int(a*25), 0) for a in ats]); f = s.blink(f, c) if c else f.astype(np.float32)
        if s.L is not None: f = f*(1-s.L)+s.S*s.L
        w, h = W/z, H/z; x0 = min(max(cx-w/2, 0), W-w); y0 = min(max(cy-h/2, 0), H-h); y = YY/z+y0; x = XX/z+x0
        y = y+1.3*np.sin(t*1.5)*cv2.remap(s.w, x.astype(np.float32), y.astype(np.float32), cv2.INTER_LINEAR); return np.clip(cv2.remap(f.astype(np.float32), x.astype(np.float32), y.astype(np.float32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE), 0, 255).astype(np.uint8)
