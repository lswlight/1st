"""1편 조립. 소리: 민이가 말할 때 원본 소리 0, 말 없는 거리 소리만 작게. 화면 1920x1080 30fps."""
import subprocess,os,sys,numpy as np,wave,glob
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont,ImageFilter
R='../raw/';SR=48000;FPS=30;B='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
E04=os.path.exists('04.wav')
# 종류, 소리(파일,시작,끝), 화면[(클립,시작,비율 또는 초)], 큰글자, 작은글자
L=[('M',('00B',0,5.12),[('13',1)],'왜 텅 비었을까?',''),
('V',('00B',5.68,9.1),[('03',2)],'',''),
('U',('11.mp4',17.85,21.75),[('11',17.85)],'가게 10곳?',''),
('V',('00B',9.3,13.75),[('09',9.6)],'1,000원짜리 어묵',''),
('U',('11.mp4',53.3,54.75),[('11',61.5)],'',''),
('V',('00B',14.1,18.8),[('10',3)],'',''),
('V',('00B',19.2,23.08),[('09',12.6)],'',''),
('M',('01',0,6.35),[('06',0)],'',''),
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
('V',('02',6.95,13.9),[('07',2.2,5.1),('06',9.7)],'',''),
('V',('02',14.2,22.4),[('06',0,3),('10',5)],'100개 = 5만 원','재료비를 절반으로 가정'),
('V',('02',22.9,29.1),[('07',8.3,1.62),('07*',9.92)],'월 120만 원',''),
('V',('02',29.6,36.1),[('10',19.5)],'',''),
('M',('02',36.2,40.58),[('09',10)],'아침 8시 30분','평일에 천막을 걷는 시간'),
('V',('03',0,5.95),[('12',0,2.9),('13',0)],'',''),
('U',('13.mp4',2.35,8.3),[('13',2.35)],'',''),
('V',('03',6.35,9.6),[('call',0)],'',''),
('U',('14.m4a',4.05,10.6),[('call',0)],'',''),
('U',('14.m4a',10.65,13.3),[('call',0)],'일요일',''),
('U',('14.m4a',20.4,26.95),[('call',0)],'',''),
('V',('03',9.9,15.3),[('13',4.2)],'',''),
('M',('03',15.6,24.3),[('10',2)],'30곳 → 200곳','평일 → 일요일 (대구 중구 집계)'),
('V',('03',24.4,30.5),[('11',15.2)],'',''),
('U',('15.mp4',1.2,5.15),[('15',1.2)],'',''),
('V',('03',30.95,36.65),[('15',16)],'','')]
L+=[('M',('04',*map(float,os.environ['E04'].split(','))),[('10',8)],'일요일에는?','2편에서 계속')] if E04 else [('M',None,[('10',8)],'일요일에는?','(마무리 목소리는 녹음 기다리는 중)')]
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
def over(i,l):
    im=Image.new('RGBA',(1920,1080),(0,0,0,0));d=ImageDraw.Draw(im)
    if l[0]=='M':
        bg=Image.open('mini.png').convert('RGB').resize((1920,1081),Image.LANCZOS).crop((0,0,1920,1080)).convert('RGBA')
        m=Image.new('L',bg.size,255);ImageDraw.Draw(m).rounded_rectangle((70,120,850,559),24,fill=0);bg.putalpha(m);im=bg;d=ImageDraw.Draw(im)
        d.rounded_rectangle((68,118,852,561),26,outline=(255,255,255,255),width=5)
        if l[3]: text(d,(460,700),l[3],104,'mm','#FFD84A')
        if l[4]: text(d,(460,805),l[4],44,'mm')
    else:
        if l[3]: text(d,(960,900 if '월 1' in l[3] else 190),l[3],150,'mm','#FFD84A')
        if l[4]: text(d,(960,310),l[4],52,'mm')
    im.save(f'v/o{i}.png')
im=Image.new('RGB',(1920,1080),(14,16,26));d=ImageDraw.Draw(im)
d.ellipse((820,400,1100,680),fill=(46,52,78));d.ellipse((912,452,1008,548),fill=(190,196,215));d.pieslice((860,560,1060,760),180,360,fill=(190,196,215))
d.ellipse((820,400,1100,680),outline=(90,100,140),width=5);d.text((960,770),'아버지',font=F(92),fill='white',anchor='mm');d.text((960,875),'통화 중',font=F(44),fill='#8FE0A0',anchor='mm');im.save('call.png')
def shot(i):
    l=L[i];n=T[i][1];over(i,l);inp=[];fc=[];left=n
    size='780:440' if l[0]=='M' else '1920:1080'
    for j,v in enumerate(l[2]):
        m=left if j==len(l[2])-1 else round(v[2]*FPS);left-=m;c=v[0]
        if c=='call': inp+=['-loop','1','-framerate',str(FPS),'-i','call.png']
        elif c[-1]=='*': inp+=['-loop','1','-framerate',str(FPS),'-i','sign.png']
        else: inp+=(['-noautorotate'] if c in('10','15') else [])+['-ss',str(v[1]),'-i',R+c+'.mp4']
        fc.append(f'[{j}:v]fps={FPS},trim=end_frame={m},setpts=PTS-STARTPTS,scale={size}:flags=lanczos,setsar=1,format=yuv420p[c{j}]')
    k=len(l[2]);fc.append(''.join(f'[c{j}]' for j in range(k))+f'concat=n={k}:v=1[x]')
    fc.append((f'[x]pad=1920:1080:70:120[y];' if l[0]=='M' else '[x]null[y];')+f'[y][{k}:v]overlay=0:0:eof_action=repeat,format=yuv420p[o]')
    r=subprocess.run(['ffmpeg','-v','error','-y',*inp,'-i',f'v/o{i}.png','-filter_complex',';'.join(fc),'-map','[o]','-frames:v',str(n),'-an','-c:v','libx264','-preset','veryfast','-crf','19','-threads','2',f'v/s{i:02}.mp4'],capture_output=True,text=True)
    if r.returncode: sys.exit(f'{i} {r.stderr[:500]}')
subprocess.run(['ffmpeg','-v','error','-y','-ss','9.92','-i',R+'07.mp4','-vf','crop=640:360:560:0','-frames:v','1','sign.png'],check=True)
with ThreadPoolExecutor(3) as p: list(p.map(shot,[i for i in range(len(L)) if 'ONLY' not in os.environ or str(i) in os.environ['ONLY'].split(',')]))
open('v/l.txt','w').write(''.join(f"file 's{i:02}.mp4'\n" for i in range(len(L))))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i','v/l.txt','-i','a.wav','-c:v','copy','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart','ep1.mp4'],check=True)
for l,(s,n) in zip(L,T): print(f'{s/30:6.1f} {n/30:4.1f} {l[0]} {l[1]} {[v[:2] for v in l[2]]} {l[3]}')
print('total',t/30)
