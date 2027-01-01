"""본편 영상을 만든다. 순서: 글자 → 컷별 영상(여러 개를 나눠 동시에) → 잇기
python3 만들기.py 글자 <작업폴더> / 컷 <작업폴더> <컷 번호들> / 그림 <작업폴더> <컷:초 …> / 잇기 <작업폴더> <음악까지 섞은 wav> <나올 mp4>
작업폴더: img/(그림 원본) bar/(막대 프레임) bar2/(두 배 크기 정지 프레임)"""
import json, os, subprocess, sys
import cv2, numpy as np
import 컷 as K
from 말하기 import Min
cv2.setNumThreads(1); W, H, FPS = 1920, 1080, 30; D = sys.argv[2]; C, L = K.C, K.LEN
TAG = 'AI 재현 이미지 · 실제 촬영 아님'
ez = lambda p: 1-(1-min(1, max(0, p)))**3
def words():
    J = {}
    for n, c in C.items():
        st, h, s, z = c.get('style'), c['h'], c['s'], c.get('z'); o = ''; s = s.replace('|', '<br>')
        if st == 'thumb':
            a, b, q = h.split('|'); o = f'<h1 style="left:80px;text-align:left;top:70px;font-size:150px">{a}</h1><h1 style="left:70px;text-align:left;top:225px;font-size:320px;letter-spacing:-14px;color:#ff3b2e;-webkit-text-stroke:14px #fff;paint-order:stroke fill">{b}</h1><h1 style="left:80px;text-align:left;top:640px;font-size:150px;color:#ffd23f">{q}</h1>'
        elif st == 'left': a, b = h.split('|'); o = f'<h1 style="left:80px;text-align:left;top:150px;font-size:300px;letter-spacing:-12px">{a}</h1><h1 style="left:80px;text-align:left;top:520px;font-size:150px">{b}</h1>'
        elif st == 'mini': a, b = h.split('|'); o = f'<h1 style="left:180px;width:520px;top:330px;font-size:118px">{a}</h1><h1 style="left:1215px;width:600px;top:330px;font-size:104px">{b}</h1>'
        elif st == 'boxes': a, b = h.split('|'); o = f'<h1 style="left:330px;width:620px;top:600px;font-size:170px">{a}</h1><h1 style="left:970px;width:620px;top:600px;font-size:170px">{b}</h1><div class=s style="left:330px;width:620px;top:800px;font-size:46px">탄핵 반대</div><div class=s style="left:970px;width:620px;top:800px;font-size:46px">탄핵 찬성</div><h1 style="top:80px;font-size:120px">{s}</h1>'
        elif st == 'ask': a, b = c['h2'].split('|'); o = f'<h1 style="top:250px;font-size:210px;letter-spacing:-8px">{a}</h1><h1 style="top:530px;font-size:170px;letter-spacing:-6px">{b}</h1>'
        elif st == 'screen' or (c['t'] == 'talk' and not c['g'] and st != 'mini'): o = f'<h1 style="left:850px;width:1010px;top:330px;font-size:190px">{h}</h1>'
        elif c['t'] == 'brief': o = f'<h1 style="left:850px;width:1010px;top:84px;font-size:{z or 118}px">{h}</h1><div class=s style="left:850px;width:1010px;top:836px;font-size:37px">{s}</div>'
        elif h:
            f = 250 if c.get('big') else z or (112 if c['t'] == 'bar' else 132); y = 44 if c['t'] == 'bar' else 70
            o = f'<h1 style="top:{y}px;font-size:{f}px">{h}</h1>'
            o += f'<div class=s style="left:0;width:1920px;' + ('bottom:70px;font-size:36px' if c['t'] == 'bar' else f'top:{y+f*1.12+12}px;font-size:40px' if s.count('<br>') == 0 else f'top:{y+f*1.12+10}px;font-size:28px') + f'">{s}</div>'
        if o: J[f'{n}h'] = o
        if c.get('h0'): J[f'{n}m'] = f'<h1 style="left:850px;width:1010px;top:330px;font-size:180px">{c["h0"]}</h1>'
        J[f'{n}g'] = f'<div class=g style="left:40px">{"출처: "+c["src"] if c["src"] else ""}</div><div class=g style="right:40px">{TAG}</div>'
        for i, (p, a, b, _) in enumerate(c.get('cards', [])):
            x = 130 if p in 'Ll' else 1010
            J[f'{n}c{i}'] = (f'<div class=c style="left:{x}px;top:360px;width:780px;height:330px"><div style="font-size:40px;color:#c9d2e6;padding-top:54px">{a}</div><div style="font-size:84px;font-weight:900;letter-spacing:-3px;padding-top:26px;white-space:nowrap">{b}</div></div>' if p in 'LR'
                else f'<div class=c style="left:{x+60}px;top:800px;width:660px;height:150px;font-size:66px;font-weight:900;letter-spacing:-2px;line-height:140px;white-space:nowrap">{b}</div>')
    json.dump(J, open(D+'/글자.json', 'w'), ensure_ascii=False); subprocess.run(['node', K.H+'/글자.cjs', D], check=True)
_i, _t, _m = {}, {}, {}
def img(k):
    if k not in _i:
        p = f'{D}/img/{k}.png'; i = cv2.imread(p if os.path.exists(p) and k != '109' else f'{D}/img/{k}.jpg'); h, w = i.shape[:2]
        if w/h > 1.8: q = int(h*16/9); i = i[:, (w-q)//2:(w-q)//2+q]
        i = cv2.resize(i, (2560, 1440), interpolation=cv2.INTER_LANCZOS4); _i[k] = cv2.addWeighted(i, 1.35, cv2.GaussianBlur(i, (0, 0), 2.2), -.35, 0)
    return _i[k]
def zoom(i, x, y, z, w=W, h=H):
    """그림의 (x, y)를 가운데로 z배. 소수점 위치까지 움직여 떨림이 없다"""
    ih, iw = i.shape[:2]; s = w/iw*z; hw, hh = .5/z, .5/z; x = min(1-hw, max(hw, x)); y = min(1-hh, max(hh, y))
    return cv2.warpAffine(i, np.float32([[s, 0, w/2-x*iw*s], [0, s, h/2-y*ih*s]]), (w, h), flags=cv2.INTER_AREA if s < .6 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def text(k):
    if k not in _t:
        p = f'{D}/t_{k}.png'
        if not os.path.exists(p): _t[k] = None; return None
        i = cv2.imread(p, -1); ys, xs = np.nonzero(i[..., 3]); 
        if not len(ys): _t[k] = None; return None
        y0, y1, x0, x1 = ys.min(), ys.max()+1, xs.min(), xs.max()+1; i = i[y0:y1, x0:x1].astype(np.float32); a = i[..., 3:]/255; _t[k] = (y0, x0, i[..., :3]*a, a)
    return _t[k]
def put(f, k, o=1, dx=0, dy=0, cut=None):
    q = text(k)
    if q is None or o <= 0: return
    y, x, c, a = q
    if cut: c, a = c[:cut-y], a[:cut-y]
    y += int(round(dy)); x += int(round(dx)); h, w = a.shape[:2]; y0, y1, x0, x1 = max(0, y), min(H, y+h), max(0, x), min(W, x+w)
    if y1 <= y0 or x1 <= x0: return
    c, a = c[y0-y:y1-y, x0-x:x1-x]*o, a[y0-y:y1-y, x0-x:x1-x]*o; r = f[y0:y1, x0:x1]; f[y0:y1, x0:x1] = (r*(1-a)+c).astype(np.uint8)
def shade(f, top=.62, n=420):
    a = 1-top*(np.linspace(1, 0, n)**1.3)[:, None, None]; f[:n] = (f[:n]*a).astype(np.uint8)
def pick(c, t, T, w=W, h=H):
    g = c['g']; at = c.get('at', 1)*T
    def one(j, a, b): k, x, y, z0, z1 = g[j]; p = min(1, max(0, (t-a)/(b-a))); return zoom(img(k), x, y, z0+(z1-z0)*p, w, h)
    if len(g) == 1: return one(0, 0, T)
    if t < at: return one(0, 0, at)
    f = one(1, at, T); q = (t-at)/.3
    return f if q >= 1 else cv2.addWeighted(f, q, one(0, 0, at), 1-q, 0)
_b = {}
def barimg(c, t, T):
    n, d, *at = c['clip']; i = int(round(min(t, d)*30)); still = d == 0; p = f'{D}/bar{2 if still else ""}/{n}_{int((at or [0])[0]*30) if still else i:04d}.jpg'
    if n == 51 and not still and 0 < i < 114: p = f'{D}/bar/51_0000.jpg'
    if p not in _b: _b.clear(); _b[p] = cv2.imread(p)
    x, y, a, b = c.get('zoom', (.5, .5, 1, 1.03)); e = t/T; e = e*e*(3-2*e) if 'zoom' in c else e; return zoom(_b[p], x, y, a+(b-a)*e)
def frame(n, t):
    c, T = C[n], L[n]; t = min(t, T-1/FPS); hd = c.get('hd', .15); e = ez((t-hd)/.5); dy = 34*(1-e)
    if c['t'] == 'bar': f = barimg(c, t, T)
    elif c['t'] == 'talk':
        q = c.get('cut', 99); z = c.get('zm') or 1.5 if c['d'] == 'f3' else 1.12
        if t < q+.3:
            if c['d'] not in _m: _m[c['d']] = Min(f'{D}/../mv/{c["d"]}')
            f = _m[c['d']].frame(c.get('o', n), t, c['blink'], *((560, 400) if c['d'] == 'f3' else (960, 480)), z+.008*t)
            p = ez((t-.4)/.5); put(f, f'{n}m', p, 0, 34*(1-p))
        if t >= q: a = min(1, (t-q)/.3); k = pick(c, t-q, T-q); shade(k); f = k if a >= 1 else cv2.addWeighted(k, a, f, 1-a, 0)
    elif c['t'] == 'full':
        f = pick(c, t, T)
        if c['h'] and c.get('style') != 'mini': shade(f, *((.9, 460) if n in (31, 37, 39, 61, 62, 63) else (.78, 420) if n in (6, 14, 64, 73) else ()))
    else:
        f = zoom(img(c['m']), .5, .5, 1+.018*t/T).copy()
        if c['g']:
            q = ez(t/.45); w, h, x, y = 1010, 568, 850, 262; g = c.get('grow')
            if g:
                u = min(1, max(0, (t-g)/1.1)); u = u*u*(3-2*u); w, h, x, y = (int(round(a+(b-a)*u)) for a, b in zip((w, h, x, y), (W, H, 0, 0)))
            k = pick(c, t, T, w, h)
            if g and u > .4 and w == W: shade(k)
            y += int(round(24*(1-q))); y = min(y, H-h); f[y:y+h, x:x+w] = (f[y:y+h, x:x+w]*(1-q)+k*q).astype(np.uint8)
            if g and u > 0:                                                  # 카드가 커지면 글자도 가운데로
                dx = -395*u if text(f'{n}h') else 0; put(f, f'{n}h', e, dx, dy, 400); put(f, f'{n}g'); return f
    for i, q in enumerate(c.get('cards', [])):
        p = ez((t-q[3])/.7); put(f, f'{n}c{i}', p, (-260 if q[0] in 'Ll' else 260)*(1-p))
    if c.get('style') == 'thumb': e, dy = 1, 0
    put(f, f'{n}h', e, 0, dy); put(f, f'{n}g'); return f
def shot(n):
    N = round(L[n]*FPS); b = [k for k in C if k < n]; prev = frame(b[-1], 99) if b else None
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-an', '-c:v', 'libx264', '-threads', '1', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-vf', 'scale=out_color_matrix=bt709', f'{D}/v_{n:02d}.mp4'], stdin=subprocess.PIPE)
    X = 9
    for i in range(N):
        f = frame(n, i/FPS)
        if prev is not None and i < X: a = (i+1)/(X+1); f = cv2.addWeighted(f, a, prev, 1-a, 0)
        p.stdin.write(np.ascontiguousarray(f).tobytes())
    p.stdin.close(); assert p.wait() == 0; _i.clear(); _t.clear()
if __name__ == '__main__':
    m = sys.argv[1]
    if m == '글자': words()
    elif m == '컷':
        for n in map(int, sys.argv[3:]): shot(n); print(n, end=' ', flush=True)
    elif m == '그림':
        for q in sys.argv[3:]: n, t = q.split(':'); cv2.imwrite(f'{D}/p_{int(n):02d}_{t}.jpg', frame(int(n), float(t)))
    else:
        open(D+'/l.txt', 'w').write(''.join(f"file 'v_{n:02d}.mp4'\n" for n in C))
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-i', D+'/l.txt', '-i', sys.argv[3], '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', sys.argv[4]], check=True)
