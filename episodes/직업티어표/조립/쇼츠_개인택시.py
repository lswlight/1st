"""개인택시 쇼츠(세로 1080x1920, 게임 화면 느낌). 본편의 그림과 녹음만 다시 씀, 크레딧 0. 1등이 누구인지는 말하지 않는다.
사용: PRETENDARD=<폰트> python3 쇼츠_개인택시.py <녹음 폴더(001_t1.wav ...)> <나올 mp4>   |   견본: ... still <나올 jpg>"""
import json, sys, tempfile, wave
import 공통 as G
from 공통 import *
import 음악 as M
from 목소리 import take, SR
VW, VH = 1080, 1920; C = JOB['개인택시']; PANEL = (30, 35, 50); GREEN = (96, 220, 130)
SAY = {'1': '0원과 1억 4,500만 원,|운전 직업 1등은 어느 쪽일까요?', '80': '차보다 면허가 네 배나 비싸서,|시작 비용은 당연히 1점이에요',
       '82': '그럼 엄청나게 세야 하는데,|한 달에 남는 돈은 213만 원이에요', '83': '0원짜리 기본 캐릭터와|고작 4만 원 차이죠',
       '84': '여기까지 보면 바가지 같지만,|이 캐릭터는 방어력이 달라요', '85': '첫 번째 기술은 시간이에요,|출근도 퇴근도 쉬는 날도 내 마음이죠',
       '88': '두 번째는 면허예요,|게임을 그만둘 때 되팔 수 있는 장비거든요', '102': '여러분이라면 어떤 캐릭터를,|맨 윗자리에 놓으시겠어요?'}
KS = list(SAY); LEN = {k: math.ceil((VOICE[k]['x'][3]+(.26 if k != '102' else 1.5))*FPS)/FPS for k in KS}
T0 = {k: sum(LEN[x] for x in KS[:i]) for i, k in enumerate(KS)}; TOTAL = sum(LEN.values()); B2 = {k: VOICE[k]['x'][2] for k in KS}

@lru_cache(None)
def bg(col):
    im = Image.new('RGB', (VW//8, VH//8))
    for y in range(im.height):
        for x in range(im.width): im.putpixel((x, y), mix((15, 18, 29), mix((38, 44, 64), col, .2), cl(1-math.hypot((x/im.width-.5)*.9, y/im.height-.4)*1.5)))
    im = im.resize((VW, VH), Image.BICUBIC); d = ImageDraw.Draw(im, 'RGBA')
    for x in range(20, VW, 80): d.line((x, 0, x, VH), fill=(255, 255, 255, 8))
    for y in range(0, VH, 80): d.line((0, y, VW, y), fill=(255, 255, 255, 8))
    return im
@lru_cache(None)
def scan(w, h):
    im = Image.new('L', (w, h), 0); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, w-1, h-1), 28, fill=255); return im
def view(B, n, y, h, z, cx, cy, a=1.):
    """게임 화면 창에 그림을 넣음"""
    w = 1000; im = pic(n); s = min(im.width/w, im.height/h)/z; x = min(max(cx*im.width-w*s/2, 0), im.width-w*s); v = min(max(cy*im.height-h*s/2, 0), im.height-h*s)
    im = im.transform((w, h), Image.AFFINE, (s, 0, x, 0, s, v), Image.BICUBIC).convert('RGBA'); im.putalpha(scan(w, h)); put(B, im, 40, y, a); box(B, 38, y-2, w+4, h+4, C, 0, 30, C, a)
def hud(B, hp, gold, a=1.):
    """위쪽 캐릭터 상태 창"""
    box(B, 40, 130, 1000, 190, PANEL, 235, 26, C, a); photo(B, WHO['개인택시'][3], 58, 148, 154, 154, (.18, .06, .82, .58), 18, a)
    txt(B, '개인택시', 240, 186, 52, C, a=a); txt(B, 'Lv.58 정만수', 1010, 186, 38, GRAY, 'Bold', an='r', a=a)
    txt(B, '체력', 240, 244, 32, WHITE, 'Bold', a=a); bar(B, 320, 230, 690, 28, hp, GREEN if hp > .3 else RED, a); txt(B, '돈', 240, 290, 32, WHITE, 'Bold', a=a); txt(B, gold, 320, 290, 36, YEL, a=a)
def head(B, s, a=1., col=YEL, sc=1.): txt(B, s, VW/2, 400, 66, col, 'Black', an='m', a=a, st=6, sc=sc)
def stars(B, label, n, y, p, a=1.):
    box(B, 40, y, 1000, 120, PANEL, 240, 24, a=a); txt(B, label, 80, y+60, 48, a=a); c = RED if n == 1 else C
    for i in range(5): k = cl(p*n-i) if i < n else 0; box(B, 370+i*98, y+34, 86, 52, mix((66, 72, 92), c, k), 255, 10, a=a)
    txt(B, f'{n}점', 1005, y+60, 56, c, an='r', a=a*on(p, .5, .4))
def toast(B, s1, s2, y, a, col=YEL, p=1.):
    box(B, 70, y, 940, 176, INK, 235, 26, col, a, p); txt(B, s1, VW/2, y+52, 38, GRAY, 'Bold', an='m', a=a); txt(B, s2, VW/2, y+118, 68, col, an='m', a=a)

def c1(t, b):
    B = bg(C).copy(); head(B, '캐릭터를 고르세요', 1); sel = 0 if t < 1.0 else 1
    if t > b: sel = int(t*5) % 2
    for i, (j, who, v) in enumerate((('법인택시', '시작 비용', '0원'), ('개인택시', '시작 비용', '1억 4,500만'))):
        x = 40+i*510; on_ = sel == i; s = 1.0 if on_ else .955; col = JOB[j]
        box(B, x, 490, 490, 800, PANEL, 255, 30, YEL if on_ else (70, 78, 100), 1, s); photo(B, WHO[j][3], x+25, 515, 440, 480, (.08, .0, .92, .75), 20, sc=s)
        txt(B, WHO[j][0], x+245, 1050, 56, col, an='m', sc=s); txt(B, who, x+245, 1120, 36, GRAY, 'Bold', an='m', sc=s); txt(B, v, x+245, 1200, 84 if i == 0 else 66, YEL, an='m', sc=s)
        if on_: d = ImageDraw.Draw(B); k = 8*math.sin(t*9); d.polygon([(x+215, 448+k), (x+275, 448+k), (x+245, 480+k)], fill=YEL)
    return B
def c80(t, b):
    B = bg(C).copy(); q = out((t-.5)/1.9); hud(B, 1, '-'+('1억 ' if 14500*q >= 10000 else '')+f'{round(14500*q)%10000:,}만 원'); head(B, '장비 상점', 1)
    for i, (n, v, w, s) in enumerate((('면허', '약 1억 1,500만', 11500, .3), ('차', '2,800만', 2800, 1.0), ('기타', '160만', 160, 1.5))):
        a = on(t, s); y = 480+i*190; box(B, 40, y, 1000, 170, PANEL, 245, 24, a=a); txt(B, n, 84, y+58, 60, a=a); txt(B, v, 1000, y+58, 66, YEL, an='r', a=a); bar(B, 84, y+112, 916, 30, max(.035, w/11500*out((t-s)/.6)), C, a)
    a = on(t, b); stars(B, '시작 비용', 1, 1080, cl((t-b-.3)/.5), a); txt(B, '구매 완료', 1000, 1250, 44, GREEN, an='r', a=on(t, b+.7)); return B
def c82(t, b):
    B = bg(C).copy(); hud(B, .9, '-1억 4,500만 원'); head(B, '한 달 보상', 1)
    view(B, '087.jpg', 480, 480, 1.05+.06*t/6, .35, .45); a = on(t, b, .2); n = round(213*out((t-b)/1.2))
    box(B, 70, 1000, 940, 270, INK, 240, 28, YEL, a, pop((t-b)/.4)); txt(B, '비용 빼고 남는 돈', VW/2, 1062, 44, GRAY, 'Bold', an='m', a=a); txt(B, f'+{n}만 원', VW/2, 1178, 136, YEL, 'Black', an='m', a=a); return B
def c83(t, b):
    B = bg(C).copy(); hud(B, .9, '한 달 +213만 원'); head(B, '기본 캐릭터와 비교', 1)
    for i, (j, v, n, s) in enumerate((('법인택시', 209, '약 209만 원', .05), ('개인택시', 213, '213만 원', .35))):
        y = 480+i*270; a = on(t, s); box(B, 40, y, 1000, 244, PANEL, 245, 26, JOB[j], a); photo(B, WHO[j][3], 62, y+22, 200, 200, (.12, .02, .88, .62), 18, a); txt(B, WHO[j][0], 292, y+66, 50, JOB[j], a=a); txt(B, n, 1008, y+66, 58, an='r', a=a); bar(B, 292, y+138, 716, 62, v/213*out((t-s)/.7), JOB[j], a)
    a = on(t, b, .15); txt(B, '차이 4만 원', VW/2, 1160, 140, RED, 'Black', an='m', a=a, st=9, sc=pop((t-b)/.35)); return B
def c84(t, b):
    B = bg(C).copy(); g = on(t, b, .3); hud(B, .9, '한 달 +213만 원'); head(B, '숨은 능력치 발견', on(t, b)); 
    if t < b: head(B, '바가지 캐릭터?', 1, RED)
    view(B, '084.jpg', 480, 560, 1.12+.06*t/5, .46, .5)
    d = ImageDraw.Draw(B, 'RGBA'); k = pop((t-b)/.5)
    if g > 0:
        s = 150*k; X, Y = 860, 640; P = lambda q: [(X+x*s*q, Y+y*s*q) for x, y in ((0, -.72), (.62, -.48), (.58, .2), (.3, .58), (0, .8), (-.3, .58), (-.58, .2), (-.62, -.48))]
        d.polygon(P(1.12), fill=INK+(255,)); d.polygon(P(1), fill=C+(255,)); d.polygon(P(.72), fill=mix(C, INK, .55)+(255,)); txt(B, '방어', X, Y, 56, WHITE, 'Black', an='m', a=g)
    toast(B, '이 캐릭터의 진짜 능력', '방어력이 다름', 1090, g, C, pop((t-b)/.4)); return B
def c85(t, b):
    B = bg(C).copy(); hud(B, .9, '한 달 +213만 원'); head(B, '기술 1 · 시간', 1, C, pop(t/.4)); view(B, '085.jpg', 480, 560, 1.1+.06*t/6, .7, .55)
    for i, (s, n) in enumerate(((b, '출근'), (b+.75, '퇴근'), (b+1.35, '쉬는 날'))):
        a = on(t, s, .2); x = 40+i*340; box(B, x, 1070, 320, 200, PANEL, 250, 26, C, a, pop((t-s)/.35)); txt(B, n, x+160, 1136, 58, an='m', a=a); txt(B, '내 마음', x+160, 1212, 48, YEL, an='m', a=on(t, s+.15))
    return B
def c88(t, b):
    B = bg(C).copy(); hud(B, .9, '한 달 +213만 원'); head(B, '기술 2 · 면허', 1, C, pop(t/.4)); view(B, '089.jpg', 480, 560, 1.06+.06*t/6, .55, .5)
    toast(B, '개인택시 면허', '그만둘 때 되팔 수 있음', 1070, on(t, b, .2), YEL, pop((t-b)/.4)); txt(B, '산 지 5년 안에는 제한 · 61세 이상은 예외', VW/2, 1284, 34, GRAY, 'Bold', an='m', a=on(t, b+.8)); return B
def c102(t, b):
    B = bg(TIER['S']).copy(); head(B, '맨 윗자리의 주인공은?', 1); js = ['법인택시', '배달', '개인택시', '트럭', '쿠팡']
    box(B, 340, 470, 400, 330, mix(PANEL, TIER['S'], .25), 255, 30, TIER['S'], 1, 1+.02*math.sin(t*6)); txt(B, '1등', 540, 540, 60, TIER['S'], 'Black', an='m'); txt(B, '?', 540, 680, 190, WHITE, 'Black', an='m')
    for i, j in enumerate(js):
        a = on(t, .1+i*.22, .2); x = 40+i*202; box(B, x, 850, 192, 270, PANEL, 255, 20, JOB[j], a); photo(B, WHO[j][3], x+10, 860, 172, 178, (.12, .02, .88, .66), 14, a); txt(B, {'쿠팡': '새벽배송', '트럭': '5톤 트럭'}.get(j, j), x+96, 1080, 36, JOB[j], an='m', a=a)
    a = on(t, b); box(B, 90, 1160, 900, 130, YEL, 255, 65, a=a, sc=1+.02*math.sin(t*7)); txt(B, '5개 직업 순위는 본편에서', VW/2, 1225, 62, INK, 'Black', an='m', a=a); return B
def frame(i):
    t = i/FPS; k = [x for x in KS if T0[x] <= t+1e-6][-1]; u = t-T0[k]; B = globals()['c'+k](u, B2[k]); ps = SAY[k].split('|'); s = ps[1 if u >= B2[k] else 0]
    if G.F(64).getlength(s) > 960: txt(B, s, VW/2, 1390, int(64*960/G.F(64).getlength(s)), an='m', st=8)
    else: txt(B, s, VW/2, 1390, 64, an='m', st=8)
    bar(B, 40, 80, 1000, 10, t/TOTAL, C); txt(B, '운전 직업 티어표 · 숫자는 가정을 넣은 계산', VW/2, 1480, 32, DIM, 'Bold', an='m'); return B
def raw(i): return frame(i).tobytes()

def sound(d, o):
    chk = json.load(open(d+'/chk.json')); n = int(TOTAL*SR); v = np.zeros(n, np.float32); tmp = tempfile.mkdtemp()
    for k in KS: w = take(d, chk, f'{int(k):03d}')[1]; i = round((T0[k]+.12)*SR); assert i+len(w) <= n; v[i:i+len(w)] += w*.5
    def wr(p, z):
        with wave.open(p, 'wb') as h: h.setnchannels(1); h.setsampwidth(2); h.setframerate(SR); h.writeframes((np.clip(z, -1, 1)*32767).astype(np.int16).tobytes())
    wr(tmp+'/v.wav', v); M.BPM = 104; M.BAR = 240/M.BPM; M.SONG = [M.SONG[2], M.SONG[1], M.SONG[4]]; M.plan = lambda: ([0, T0['80'], T0['84'], TOTAL], []); M.main(tmp+'/v.wav', tmp+'/m.wav')
    e = np.zeros(n, np.float32)                                                             # 게임 효과음: 고르기, 돈, 기술 열림
    def beep(t, fs, L=.07, g=.05):
        for j, f in enumerate(fs): u = np.arange(int(L*SR*2))/SR; w = g*np.sign(np.sin(2*np.pi*f*u))*np.exp(-u/L*1.6); i = int((t+j*L)*SR); e[i:i+len(w)] += w[:max(0, n-i)]
    beep(1.0, [660]); [beep(B2['1']+j*.2, [660 if j % 2 else 880], g=.03) for j in range(8)]
    for s in (.3, 1.0, 1.5): beep(T0['80']+s, [988, 1319])
    beep(T0['82']+B2['82'], [784, 988, 1175, 1568]); beep(T0['83']+B2['83'], [392, 330, 262], .1); beep(T0['84']+B2['84'], [523, 659, 784, 1047]); beep(T0['85'], [659, 880])
    for s in (0, .75, 1.35): beep(T0['85']+B2['85']+s, [880, 1175], g=.04)
    beep(T0['88'], [659, 880]); beep(T0['88']+B2['88'], [784, 988, 1175, 1568]); beep(T0['102']+B2['102'], [523, 659, 784, 1047, 1319]); wr(tmp+'/e.wav', e)
    mixf = '[1]lowpass=f=5000,aformat=channel_layouts=stereo[e];[0][e]amix=inputs=2:duration=first:normalize=0'
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', tmp+'/m.wav', '-i', tmp+'/e.wav', '-filter_complex', mixf+',loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(r[r.rindex('{'):r.rindex('}')+1])
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', tmp+'/m.wav', '-i', tmp+'/e.wav', '-filter_complex', mixf+f",loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true", '-ar', '48000', o], check=True)
if __name__ == '__main__':
    if sys.argv[1] == 'still':
        S = Image.new('RGB', (8*360, 2*640))
        for i, k in enumerate(KS):
            for r, u in enumerate((B2[k]*.8, LEN[k]-.15)): S.paste(frame(int((T0[k]+u)*FPS)).resize((360, 640), Image.LANCZOS), (i*360, r*640))
        S.save(sys.argv[2], quality=90); print(round(TOTAL, 2), '초'); sys.exit()
    d, o = sys.argv[1:3]; a = tempfile.mkdtemp()+'/a.wav'; sound(d, a)
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{VW}x{VH}', '-r', str(FPS), '-i', '-', '-i', a, '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', o], stdin=subprocess.PIPE)
    with Pool(4) as P:
        for b in P.imap(raw, range(round(TOTAL*FPS)), 8): p.stdin.write(b)
    p.stdin.close(); assert p.wait() == 0; print(o, round(TOTAL, 2), '초')
