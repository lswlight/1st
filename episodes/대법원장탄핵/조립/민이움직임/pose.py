"""사진 한 장을 그대로 두고 팔·머리·몸만 부드럽게 움직인다. 얼굴은 새로 그리지 않으므로 생김새가 바뀌지 않는다"""
import cv2, numpy as np
S = 1920/1672; B = cv2.resize(cv2.imread('/tmp/claude-0/s/985512971823/scratchpad/film/img/110.png'), (1920, 1080), interpolation=cv2.INTER_LANCZOS4); H, W = B.shape[:2]
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
# 팔 오려내기: 화면은 단색 남색이라 색으로 나눈다
scr = np.array([40, 14, 6], np.float32)
def arm():
    f = B.astype(np.float32); b, g, r = f[..., 0], f[..., 1], f[..., 2]
    navy = np.clip((b-np.maximum(g, r)-9)/14, 0, 1)            # 남색일수록 1
    a = 1-navy; roi = np.zeros((H, W), np.float32); P = (np.array([[408, 560], [455, 562], [540, 470], [600, 405], [735, 405], [735, 470], [620, 560], [520, 660], [470, 700], [425, 692], [400, 650]])*S).astype(np.int32); cv2.fillPoly(roi, [P], 1)
    return cv2.GaussianBlur(a, (0, 0), .8)*cv2.GaussianBlur(roi, (0, 0), 1.2)

ss = lambda x, a, b: (lambda p: p*p*(3-2*p))(np.clip((x-a)/(b-a), 0, 1))
A = arm(); EL = np.array([497, 712], np.float32); WR = np.array([655, 572], np.float32); AX = (WR-EL)/np.linalg.norm(WR-EL)
RR = np.hypot(XX-EL[0], YY-EL[1])
def plate():
    """팔을 지운 바탕: 팔꿈치에서 먼 곳만 옆의 남색 화면으로 메운다"""
    m = cv2.dilate((A > .02).astype(np.uint8), np.ones((19, 19)))*ss(RR, 62, 92).astype(np.float32); m[:, :int(448*S)] *= 0
    m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 2)[..., None]; src = np.roll(B, -460, 1).astype(np.float32); lo = cv2.GaussianBlur(B, (0, 0), 25).astype(np.float32)
    return B*(1-m)+src*m
P = plate(); w_arm = ss(RR, 45, 165)
def rot(x, y, c, a):
    k, s_ = np.cos(a), np.sin(a); dx, dy = x-c[0], y-c[1]; return c[0]+k*dx+s_*dy, c[1]-s_*dx+k*dy      # a 만큼 시계 방향으로 돌린 그림의 원래 자리
AP = np.dstack([B.astype(np.float32)*A[..., None], A*255])
hw = ss(YY, 210, 470)                                            # 머리: 위는 1, 어깨에서 0
hx = np.exp(-np.clip(np.abs(XX-275)-150, 0, None)**2/(2*70**2)); HEAD = (1-hw)*hx*(1-ss(XX, 400, 428))
BODY = np.exp(-np.clip(np.abs(XX-285)-230, 0, None)**2/(2*90**2))*ss(YY, 250, 420)*(1-ss(YY, 620, 1000))
def pose(face, arm_deg, wrist_deg, head_deg, nod, breath):
    """face: 입과 눈이 바뀐 원래 크기 사진(없으면 B)"""
    base = P if face is None else np.where((YY < 480)[..., None] & (XX < 560)[..., None], face, P)
    a, w = np.radians(arm_deg), np.radians(wrist_deg)
    x, y = rot(XX, YY, EL, a*w_arm); d = (x-WR[0])*AX[0]+(y-WR[1])*AX[1]; x, y = rot(x, y, WR, w*ss(d, -25, 55))
    q = cv2.remap(AP, x.astype(np.float32), y.astype(np.float32), cv2.INTER_CUBIC, borderValue=0); al = np.clip(q[..., 3:]/255, 0, 1)
    f = np.clip(q[..., :3]+base*(1-al), 0, 255).astype(np.float32)
    h = np.radians(head_deg)*HEAD; x, y = rot(XX, YY, (285, 400), h); y = y-nod*HEAD+breath*BODY
    return np.clip(cv2.remap(f, x.astype(np.float32), y.astype(np.float32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE), 0, 255).astype(np.uint8)
def key(t, K):
    for (a, u), (b, v) in zip(K, K[1:]):
        if t <= b: return u+(v-u)*float(ss(t, a, b)) if t > a else u
    return K[-1][1]
def natural(t): return dict(head_deg=(.55*np.sin(t*1.15)+.3*np.sin(t*2.3+1)), nod=2.2*np.sin(t*1.9+.5)+1.3*np.sin(t*3.7), breath=2.2*np.sin(t*1.6))
if __name__ == '__main__':
    import sys
    o = [pose(None, d, e, 0, 0, 0)[60:, :1100] for d, e in ((0, 0), (15, 5), (30, 10), (45, 12))]
    cv2.imwrite('m.png', cv2.resize(np.vstack([np.hstack(o[:2]), np.hstack(o[2:])]), None, fx=.8, fy=.8, interpolation=cv2.INTER_AREA))
