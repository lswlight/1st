"""1편 조립. 소리: 민이가 말할 때 원본 소리 0, 말 없는 거리 소리만 작게. 화면 1920x1080 30fps."""
import subprocess,os,sys,numpy as np,wave,glob
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont,ImageFilter
R='../raw/';SR=48000;FPS=30;B='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
# 종류, 소리(파일,시작,끝), 화면[(클립,시작,비율 또는 초)], 큰글자, 작은글자
L=[('M',('05A',0,4.9),[('13',1)],'백만 원은\n벌까?','','m1'),
('V',('05A',5.74,10.98),[('10',5.3)],'',''),
('V',('05A',11.78,15.08),[('03',2)],'',''),
('U',('11.mp4',17.85,21.75),[('11',17.85)],'가게 10곳?',''),
('V',('05A',15.98,19.44),[('09',9.6)],'1,000원짜리 어묵',''),
('U',('11.mp4',53.3,54.75),[('11',61.5)],'',''),
('V',('05A',20.3,24.76),[('10',12)],'',''),
('V',('05A',25.48,29.78),[('09',12.6)],'백만 원은 벌까?',''),
('M',('01',0,6.35),[('06',0)],'새벽시장\n이야기','','m4'),
('U',('02.mp4',.15,6.35),[('02',.15)],'',''),
('V',('01',6.75,13.9),[('04',14.3)],'',''),
('U',('05.mp4',0,2.75),[('05',0)],'',''),
('V',('01',14.3,20.6),[('06',13.2)],'20년 넘은 시장',''),
('V',('01',20.9,25.65),[('06',22)],'',''),
('U',('07.mp4',14.1,17.55),[('07',21.5)],'',''),
('V',('01',26.3,33.7),[('08',21.3)],'',''),
('V',('01',33.95,36.78),[('07',32.3)],'',''),
('V',('02',0,2.85),[('09',0)],'',''),
('V',('02',2.9,6.1),[('08',10.4)],'',''),
('U',('11.mp4',49.15,52.8),[('11',30)],'1,000원',''),
('V',('02',6.95,13.9),[('07',2.2)],'',''),
('V',('06',0,7.34),[('06',0,3),('10',5.3)],'100개 = 5만 원','재료비를 절반으로 가정'),
('V',('06',7.94,11.64),[('09',0)],'어묵 2,000개','한 달에 백만 원을 남기려면'),
('V',('06',12.46,18.84),[('09',9.6)],'3분에 1개','평일 새벽 4시~8시 30분 기준, 재료비 절반 가정'),
('V',('02',22.9,29.1),[('07',8.3,1.62),('07*',9.92)],'월 120만 원',''),
('V',('02',29.6,36.1),[('10',19.5)],'',''),
('M',('02',36.2,40.58),[('09',10)],'아침 8시 30분','평일에 천막을 걷는 시간','m2'),
('V',('03',0,5.95),[('12',0,2.9),('13',0)],'',''),
('U',('13.mp4',2.35,8.3),[('13',2.35)],'',''),
('V',('03',6.35,9.6),[('call',0)],'',''),
('U',('14.m4a',4.05,10.6),[('call',0)],'',''),
('U',('14.m4a',10.65,13.3),[('call',0)],'일요일',''),
('U',('14.m4a',20.4,26.95),[('call',0)],'',''),
('V',('03',9.9,15.3),[('13',4.2)],'',''),
('M',('03',15.6,24.3),[('10',5.3)],'30곳 → 200곳','평일 → 일요일 (대구 중구)','m3'),
('V',('03',24.4,30.5),[('11',15.2)],'',''),
('U',('15.mp4',1.2,5.15),[('15',1.2)],'',''),
('V',('03',30.95,36.65),[('15',16)],'','')]
L+=[('M',('04',6.76,13.82),[('10',12)],'일요일에는?','2편에서 계속','m1'),
('M',('04',14.95,20.45),[('09',12)],'여러분 동네는?','댓글로 알려 주세요','m4')]
SPEED=1.1   # 민이 나레이션 1.1배(CLAUDE.md). 소리는 atempo로 미리 바꿔 둔 파일을 쓰고, 여기서는 자를 시각만 맞춘다. 본인·아버지 목소리는 그대로.
L=[(l[0],(l[1][0],l[1][1]/SPEED,l[1][2]/SPEED) if l[0]!='U' else l[1],*l[2:]) for l in L]
def pcm(f):
    p=f+'.wav' if not f.endswith(('mp4','m4a')) else R+f
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-vn','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
C={}
def seg(a):
    f,s,e=a
    if f not in C: C[f]=pcm(f)
    x=C[f][int(s*SR):int(e*SR)].astype(float)
    if f.endswith(('mp4','m4a')):   # 본인 목소리: 바람 소리 줄이기
        X=np.fft.rfft(x);h=np.fft.rfftfreq(len(x),1/SR);X*=1/(1+(95/np.maximum(h,1))**6);x=np.fft.irfft(X,len(x))
    n=SR//20;r=np.sqrt((x[:len(x)//n*n].reshape(-1,n)**2).mean(1));t=r[r>max(r.max()*.18,1e-5)];x*=10**(-18.5/20)/np.sqrt((t**2).mean())
    pk=.84;x=np.where(abs(x)>.6,np.sign(x)*(.6+(pk-.6)*np.tanh((abs(x)-.6)/(pk-.6))),x)
    k=int(.03*SR);x[:k]*=np.linspace(0,1,k);x[-k:]*=np.linspace(1,0,k);return x
amb=pcm('11.mp4')[int(.5*SR):int(7.4*SR)].astype(float);o=SR;w=np.linspace(0,1,o)**.5
loop=amb[:-o].copy();loop[:o]=loop[:o]*w+amb[-o:]*w[::-1];loop*=10**(-43/20)/np.sqrt((loop**2).mean())
A=[];T=[];t=0
for i,l in enumerate(L):
    pad=.3 if l[0]=='U' else .42
    y=seg(l[1]) if l[1] else np.zeros(4*SR)
    n=round((len(y)/SR+pad)*FPS);z=np.zeros(n*SR//FPS);z[int(.12*SR):int(.12*SR)+len(y)]=y[:len(z)-int(.12*SR)]
    A.append(z);T.append((t,n));t+=n
a=np.concatenate(A);g=np.repeat([(.7 if 'm4a' in l[1][0] else 0.) if l[0]=='U' else 1. for l in L],[len(z) for z in A]);k=SR//8
g=np.convolve(g,np.ones(k)/k,'same');a+=np.resize(loop,len(a))*g
w_=wave.open('a.wav','wb');w_.setparams((1,2,SR,0,'NONE',''));w_.writeframes((a*32767).clip(-32767,32767).astype('<i2').tobytes());w_.close()
F=lambda s:ImageFont.truetype(B,s,index=1)
def text(d,xy,s,sz,anc,col='white'): d.text(xy,s,font=F(sz),fill=col,anchor=anc,stroke_width=max(4,sz//14),stroke_fill=(10,12,20))
def fit(s,w,mx):   # 폭에 맞는 가장 큰 글자
    while max(F(mx).getlength(x) for x in s.split('\n'))>w: mx-=2
    return mx
# 민이 장면 배치: 화면(x,y,w,h)과 민이를 오른쪽으로 미는 거리. 옆으로 손을 뻗은 사진(m3)은 손끝이 화면을 덮지 않고 바로 옆에서 가리키게 한다.
def lay(l): return ((40,60,960,540),182) if l[5]=='m3' else ((60,60,960,540),0)
def over(i,l):
    im=Image.new('RGBA',(1920,1080),(0,0,0,0));d=ImageDraw.Draw(im)
    if l[0]=='M':
        x0,y0,w0,h0=lay(l)[0];d.rounded_rectangle((x0-2,y0-2,x0+w0+2,y0+h0+2),28,outline=(255,255,255,255),width=5)
        im.save(f'v/p{i}.png');im=Image.new('RGBA',(1920,1080),(0,0,0,0));d=ImageDraw.Draw(im)   # 순서: 패널 테두리 → 움직이는 민이(comp.py의 h번호.mov) → 글자
        q=l[3].split('\n');z=fit(l[3],1000,190 if len(q)==1 else 180 if not l[4] else 158)
        ys={(1,1):[765],(2,0):[725,935],(2,1):[700,870]}[len(q),int(bool(l[4]))]
        for y,x in zip(ys,q): text(d,(540,y),x,z,'mm','#FFD84A')
        if l[4]: text(d,(540,945 if len(q)==1 else 1005),l[4],fit(l[4],1000,84),'mm')
    else:
        if l[3]: text(d,(390,330) if l[3]=='일요일' else (960,900 if '월 1' in l[3] else 200),l[3],200 if l[3]=='일요일' else fit(l[3],1700,230),'mm','#FFD84A')
        if l[4]: text(d,(960,390),l[4],84,'mm')
    im.save(f'v/o{i}.png')
CALL=next(i for i,l in enumerate(L) if l[2][0][0]=='call')
# 휴대폰 원본은 HDR(HLG, BT.2020)이다. 밝기 곡선은 그대로 두고 색 영역만 일반 영상(BT.709)으로 바꾼다. 표시를 남기면 HDR 화면에서 붉고 진하게 나온다.
SDR='setparams=color_trc=bt709,zscale=min=2020_ncl:pin=2020:tin=709:rin=limited:m=709:p=709:t=709:r=limited,format=yuv420p'
OV='scale=out_color_matrix=bt709:out_range=tv,format=yuva444p'
T709=['-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv']
def shot(i):
    l=L[i];n=T[i][1];over(i,l);inp=[];fc=[];left=n
    size='1920:1080'
    for j,v in enumerate(l[2]):
        m=left if j==len(l[2])-1 else round(v[2]*FPS);left-=m;c=v[0]
        if c=='call': inp+=['-ss',f'{(T[i][0]-T[CALL][0])/FPS:.4f}','-i','call.mp4']   # call.py가 만든 통화 화면
        elif c[-1]=='*': inp+=['-loop','1','-framerate',str(FPS),'-i','sign.png']
        else: inp+=(['-noautorotate'] if c in('10','15') else [])+['-ss',str(v[1]),'-i',R+c+'.mp4']
        cv='null' if c=='call' else 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p' if c[-1]=='*' else SDR
        fc.append(f'[{j}:v]{cv},fps={FPS},trim=end_frame={m},setpts=PTS-STARTPTS,scale={size}:flags=lanczos,setsar=1,format=yuv420p[c{j}]')
    k=len(l[2]);fc.append(''.join(f'[c{j}]' for j in range(k))+f'concat=n={k}:v=1[x]')
    # 민이 장면: 뒤는 같은 시장 영상을 흐리고 어둡게, 왼쪽은 또렷한 패널
    (X,Y,W,H),DX=lay(l) if l[0]=='M' else ((0,0,2,2),0)
    fc.append(('[x]split[p][q];[q]scale=160:90,gblur=sigma=5,scale=1920:1080:flags=bicubic,eq=brightness=-0.06:saturation=0.9[b];[p]scale='+f'{W}:{H}'+':flags=lanczos[s];[b][s]overlay='+f'{X}:{Y}'+'[y];' if l[0]=='M' else '[x]null[y];')+(f'[{k}:v]{OV}[q0];[{k+1}:v]{OV}[q1];[{k+2}:v]{OV}[q2];[y][q0]overlay=0:0:eof_action=repeat[y1];[y1][q1]overlay={DX}:0:eof_action=repeat[y2];[y2][q2]overlay=0:0:eof_action=repeat,format=yuv420p[o]' if l[0]=='M' else f'[{k}:v]{OV}[q0];[y][q0]overlay=0:0:eof_action=repeat,format=yuv420p[o]'))
    r=subprocess.run(['ffmpeg','-v','error','-y',*inp,*(['-i',f'v/p{i}.png','-i',f'v/h{i}.mov'] if l[0]=='M' else []),'-i',f'v/o{i}.png','-filter_complex',';'.join(fc),'-map','[o]','-frames:v',str(n),'-an','-c:v','libx264','-preset','veryfast','-crf','19','-threads','2',*T709,f'v/s{i:02}.mp4'],capture_output=True,text=True)
    if r.returncode: sys.exit(f'{i} {r.stderr[:500]}')
subprocess.run(['ffmpeg','-v','error','-y','-ss','9.92','-i',R+'07.mp4','-vf',SDR+',crop=640:360:560:0','-frames:v','1','sign.png'],check=True)
with ThreadPoolExecutor(3) as p: list(p.map(shot,[i for i in range(len(L)) if 'ONLY' not in os.environ or str(i) in os.environ['ONLY'].split(',')]))
open('v/l.txt','w').write(''.join(f"file 's{i:02}.mp4'\n" for i in range(len(L))))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i','v/l.txt','-i','a.wav','-c:v','copy','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart','ep1.mp4'],check=True)
for l,(s,n) in zip(L,T): print(f'{s/30:6.1f} {n/30:4.1f} {l[0]} {l[1]} {[v[:2] for v in l[2]]} {l[3]}')
print('total',t/30)
