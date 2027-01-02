"""2편(토요일) 조립. python build2.py [장면번호,…] 민이가 말할 때 원본 소리 0, 얼굴은 자동으로 찾아 흐리게(YuNet), 번호판 등은 손으로 적은 자리(HIDE)를 흐리게. 1920x1080 30fps, BT.709."""
import subprocess,os,shutil,sys,numpy as np,wave,cv2
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import itertools;from flow import slow
R='../raw2/';SR=48000;FPS=30
# 종류(P 오뎅 먹는 민이 / M 말하는 민이 / V 목소리 / U 본인), 소리, 화면[(클립,시작,초)], 큰글자
# 종류에 S(현장 소리만), C(수요일|토요일 나란히)를 더함. 화면 네 번째 값: {'sp':재생 속도, 'cr':(왼쪽,위,확대)} — 글자·번호가 있는 쪽을 화면 밖으로 뺀다.
# 맨 끝 숫자 = 초안 1의 장면 번호(그대로 쓰는 장면)
M_='070708'
L=[('P','q00',[('072545',.2,1.5),(M_,88.7)],''),   # 썸네일과 같은 화면은 1.5초만, 그 뒤는 시장 화면을 꽉 차게(Lee)
('V','q01',[('../raw/10',5.3)],'수요일',1),
('U','ua',[(M_,13.2)],'토요일',2),
('V','q02',[(M_,138.2)],'토요일은 다를까?',3),
('V','r00',[('../raw/09',12.6,2.6),(M_,37.9)],'30곳 ~ 200곳'),
('V','r01',[(M_,116.4)],'그 사이 어디쯤?'),
('V','r02',[(M_,150.9)],''),
('U','ub',[('063025',.85)],'',4),
('U','uc',[('063025',19.5)],'눈 온 새벽',5),
('V','q03',[('063025',10.6)],'',6),
('U','ud',[('070247',.2)],'7시 2분',7),
('U','ue',[('070247',6.7)],'',8),
('U','uf',[('070247',31.3)],'',9),
('V','q04',[(M_,158.2,2.4),(M_,264.6)],'',10),
('M','q05',[('072545',.3)],'뭐부터 먹지?','h5'),
('U','ug',[(M_,21.9)],'',12),
('V','q06',[('073021',6.6,3.2),('072545',2.9)],'꼬치오뎅'),
('V','q07',[('073021',14.9)],'배추전'),
('S',2.8,[('073021',19.44)],''),
('V','r03',[(M_,127.6)],'열빙어 튀김'),
('V','q08',[(M_,100.6,2.1),('072050',18)],'염통꼬치'),
('V','r06',[('072050',10)],''),
('S',2.8,[('072050',30.4)],''),
('V','r04',[(M_,54.3)],'여긴 뭐지?'),
('V','r05',[(M_,69.3,4.88,{'sp':.84,'cr':(.22,0,1.55)})],'콩국 & 도넛'),
('V','r18',[(M_,43.6)],'아직 절반!'),
('V','q09',[('072819',1)],'꼬마김밥'),
('V','r07',[('072819',9)],''),
('V','q10',[('071233',1)],'',17),
('V','r08',[(M_,259.3,4.2,{'sp':.66,'cr':(0,0,2.0)})],'바비큐 트럭'),
('V','r09',[(M_,285.2)],'메추리구이'),
('S',2.2,[(M_,290.03)],''),
('V','q11',[('071508',.4)],'',18),
('V','r11',[(M_,174.8,3.7,{'sp':.75,'cr':(0,.459,1.85)})],''),
('V','r19',[(M_,267.9,4,{'sp':.58,'cr':(0,.12,1.5)})],''),
('V','r12',[(M_,31.2)],'이제 장보기'),
('V','q12',[('073236',.1)],'',19),
('V','r21',[(M_,247.05,4.2,{'sp':.6})],''),
('V','q13',[('073236',13)],'',20),
('U','uq',[('073236',18)],''),
('V','r13',[(M_,234.2,4.1,{'sp':.6})],''),
('V','r20',[(M_,83.9,3.6,{'sp':.45})],''),
('V','r10',[(M_,144.9,3.5,{'sp':.53})],'빵 수레'),
('U','un',[(M_,147.7)],''),
('V','q14',[(M_,202.4)],'',21),
('C','r14',[('../raw/10',12),(M_,120.9,3.3,{'sp':.6})],''),
('V','r15',[('../raw/09',9.8,2.3),('../raw/10',18.5)],'수요일'),
('V','r16',[(M_,49.2)],'토요일'),
('U','up',[(M_,224.6)],''),
('U','uh',[(M_,218)],'확실히 다르다',22),
('U','ui',[('070247',36.2)],'',23),
('V','q15',[('071354',0)],'',24),
('U','uo',[(M_,194.6)],''),
('U','uj',[(M_,210)],'',25),
('V','r17',[(M_,240.6,3.0),(M_,276.3)],'천천히 깨어나는 시장'),
('V','q16',[(M_,89.2)],'',26),
('V','q17',[(M_,293.4)],''),
('U','ur',[(M_,164.9)],''),
('U','uk',[('071354',5)],'일요일은?',28),
('V','q18',[(M_,168.6,2.0),('071703',4)],'',29),
('M','q19',[('073021',7.4,2.6),('071508',.4)],'뭐부터 드실래요?','h19'),
('E',3.0,[],'')]   # 구독·좋아요 장표: 사이버캡 편과 같은 민이 윙크 셀카 + 단추(Lee)
OLD={i:l[-1] for i,l in enumerate(L) if isinstance(l[-1],int)};KEY={(l[1] if l[0] not in 'SE' else f'S{i}'):i for i,l in enumerate(L)}
HIDE={};ZOOM={};YMAX={};DRIVE=set();YMAX={(0,0):0,(0,1):430,(KEY['r21'],0):480,(KEY['r08'],0):430,(KEY['r10'],0):330}
FOOD={KEY[k] for k in ('q06','q07','q08','r06','q09','r07','r05','r12','r13','uq')}|{i for i,l in enumerate(L) if l[0]=='S' and l[2][0][0]!=M_}
if os.path.exists('2편_초안2_가릴자리.py'): exec(open('2편_초안2_가릴자리.py').read())
def rd(f):
    w=wave.open(f+'.wav');return np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.
def seg(n):
    x=rd(n);h=SR//20;r=np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1));t=r[r>max(r.max()*.18,1e-5)];x=x*10**(-18.5/20)/np.sqrt((t**2).mean());pk=.84;x=np.where(abs(x)>.6,np.sign(x)*(.6+(pk-.6)*np.tanh((abs(x)-.6)/(pk-.6))),x);k=int(.02*SR);x[:k]*=np.linspace(0,1,k);x[-k:]*=np.linspace(1,0,k);return x
amb=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss','0.5','-t','6.9','-i','../raw/11.mp4','-vn','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float);o=SR;w=np.linspace(0,1,o)**.5   # 1편과 같은 말 없는 거리 소리
loop=amb[:-o].copy();loop[:o]=loop[:o]*w+amb[-o:]*w[::-1];loop*=10**(-43/20)/np.sqrt((loop**2).mean())
A=[];T=[];t=0
for l in L:
    if l[0]=='S':   # 현장 소리만
        n=round(l[1]*FPS);v=l[2][0];z=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(v[1]),'-t',str(l[1]+.1),'-i',R+v[0]+'.mp4','-vn','-ac','1','-ar',str(SR),'-af','highpass=f=90','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)[:n*SR//FPS].copy();z*=10**(-23/20)/np.sqrt((z**2).mean());z=np.clip(z,-.7,.7);k=SR//6;z[:k]*=np.linspace(0,1,k);z[-k:]*=np.linspace(1,0,k);A.append(z);T.append((t,n));t+=n;continue
    if l[0]=='E': n=round(l[1]*FPS);A.append(np.zeros(n*SR//FPS));T.append((t,n));t+=n;continue
    y=seg(l[1]);n=round((len(y)/SR+(.3 if l[0]=='U' else .42))*FPS);z=np.zeros(n*SR//FPS);a=int(.12*SR);z[a:a+len(y)]=y[:len(z)-a];A.append(z);T.append((t,n));t+=n
a=np.concatenate(A);g=np.repeat([0. if l[0] in 'US' else 1. for l in L],[len(z) for z in A]);g=np.convolve(g,np.ones(SR//8)/(SR//8),'same');a+=np.resize(loop,len(a))*g;k=int(1.2*SR);a[-k:]*=np.linspace(1,0,k)
q=wave.open('a3.wav','wb');q.setparams((1,2,SR,0,'NONE',''));q.writeframes((a*32767).clip(-32767,32767).astype('<i2').tobytes());q.close()
W,Y,G='#FFFFFF','#FFD92E','#4DF08A'
def big(parts,w,mx=400,rot=-2.5,sh=.14,st=.085):   # 썸네일과 같은 두껍고 기울어진 글씨
    z=mx;s=''.join(p for p,_ in parts);B=lambda z:ImageFont.truetype('blackhan.ttf',z)
    while B(z).getlength(s)>w*.93: z-=3
    f=B(z);o=int(z*st);b=f.getbbox(s);H=int(b[3]-b[1]+o*4);m=Image.new('RGBA',(int(b[2]+o*4),H));d=ImageDraw.Draw(m);d.text((o*2,o*2-b[1]),s,font=f,fill='#08080C',stroke_width=o,stroke_fill='#08080C');x=o*2
    for p,c in parts: d.text((x,o*2-b[1]),p,font=f,fill=c);x+=f.getlength(p)
    e=int(H*sh);return m.transform((m.width+e,H),Image.AFFINE,(1,sh,-e,0,1,0),Image.BICUBIC).rotate(-rot,expand=True,resample=Image.BICUBIC)
def lay(im,m,x,y):
    k=Image.new('RGBA',im.size);q=Image.new('RGBA',m.size);q.putalpha(m.getchannel('A').point(lambda v:v*200//255));k.paste(q,(x+10,y+14),q);im.alpha_composite(k.filter(ImageFilter.GaussianBlur(10)));t=Image.new('RGBA',im.size);t.paste(m,(x,y),m);im.alpha_composite(t)
def words(l):
    im=Image.new('RGBA',(1920,1080))
    if l[0]=='P': lay(im,big([('달성공원',W)],1230),-18,-14);lay(im,big([('새벽시장',Y)],1230),-18,352);lay(im,big([('2탄 (토요일)',G)],1130),-8,752)
    elif l[0]=='M': m=big([(l[3],Y)],1060,230);lay(im,m,540-m.width//2,690)
    elif l[0]=='C': lay(im,big([('수요일',W)],700,200),60,40);lay(im,big([('토요일',G)],700,200),1020,40)
    elif l[3]: m=big([(l[3],G if '요일' in l[3] else Y)],1500,230);lay(im,m,60,40)
    return np.asarray(im).astype(np.float32)
def put(o,rgb,al): al=al[...,None];return o*(1-al)+rgb*al
SDR='setparams=color_trc=bt709,zscale=min=2020_ncl:pin=2020:tin=709:rin=limited:m=709:p=709:t=709:r=limited,format=yuv420p'
SP=lambda f:subprocess.Popen(f,stdout=subprocess.PIPE)
def frames(vs,n):
    left=n
    for j,v in enumerate(vs):
        m=left if j==len(vs)-1 else round(v[2]*FPS);left-=m;o=v[3] if len(v)>3 else {}
        p=SP(['ffmpeg','-v','error',*(['-noautorotate'] if 'raw/10' in v[0] else []),'-ss',str(v[1]),'-i',R+v[0]+'.mp4','-vf',SDR+(f',crop=iw/{o["cr"][2]}:ih/{o["cr"][2]}:iw*{o["cr"][0]}:ih*{o["cr"][1]}' if 'cr' in o else '')+f',fps={FPS},scale=1920:1080,tpad=stop_mode=clone:stop_duration=3,scale=in_color_matrix=bt709:in_range=tv,format=bgr24','-frames:v',str(int(m*o.get('sp',1))+4),'-f','rawvideo','-'])
        g=(np.frombuffer(p.stdout.read(1920*1080*3),np.uint8).reshape(1080,1920,3) for _ in range(int(m*o.get('sp',1))+4))
        for x in (slow(g,m,o['sp']) if 'sp' in o else itertools.islice(g,m)): yield j,x
        p.stdout.close();p.wait()
def both(vs,n):   # 왼쪽 수요일 | 오른쪽 토요일
    for (_,x),(_,y) in zip(frames([vs[0]],n),frames([vs[1]],n)):
        z=np.concatenate([x[:,480:1440],y[:,480:1440]],1);z[:,956:964]=255;yield 0,z
def blur(im,x,y,w,h,ov=1):
    x0,y0,x1,y1=[int(v) for v in (max(x,0),max(y,0),min(x+w,1920),min(y+h,1080))]
    if x1-x0<4 or y1-y0<4:return
    c=im[y0:y1,x0:x1];k=cv2.resize(cv2.resize(c,(max(2,(x1-x0)//22),max(2,(y1-y0)//22)),interpolation=cv2.INTER_AREA),(x1-x0,y1-y0),interpolation=cv2.INTER_CUBIC);m=np.zeros(c.shape[:2],np.float32)
    if ov: cv2.ellipse(m,((x1-x0)//2,(y1-y0)//2),((x1-x0)//2,(y1-y0)//2),0,0,360,1,-1)
    else: m[:]=1
    m=cv2.GaussianBlur(m,(0,0),3)[...,None];im[y0:y1,x0:x1]=(c*(1-m)+k*m).astype(np.uint8)
def card(i):   # 사진은 아주 천천히 커지고, 단추는 0.15초에 톡 나타난다
    n=T[i][1];b=cv2.cvtColor(np.asarray(Image.open('wink.png').convert('RGB').resize((1920,1081),Image.LANCZOS).crop((0,0,1920,1080))),cv2.COLOR_RGB2BGR);u=np.asarray(Image.open('btn.png').convert('RGBA')).astype(np.float32);u=cv2.copyMakeBorder(u,0,660,0,920,cv2.BORDER_CONSTANT);u[...,:3]*=u[...,3:]/255
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','18','-threads','2','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv',f'v3/s{i:02}.mp4'],stdin=subprocess.PIPE)
    for k in range(n):
        tt=k/FPS;z=1+.02*tt/3;f=cv2.warpAffine(b,np.float32([[z,0,1400*(1-z)],[0,z,400*(1-z)]]),(1920,1080),flags=cv2.INTER_LINEAR).astype(np.float32);q=np.clip((tt-.15)/.3,0,1);s_=0 if q==0 else 1+1.9*(q-1)**3+.9*(q-1)**2   # 살짝 튀며 멈춤
        if s_>0: s_*=1.0;m=cv2.warpAffine(u,np.float32([[s_,0,430*(1-s_)+40],[0,s_,175*(1-s_)+40]]),(1920,1080),flags=cv2.INTER_AREA);f=f*(1-m[...,3:]/255)+m[...,2::-1]
        e.stdin.write(f.clip(0,255).astype(np.uint8).tobytes())
    e.stdin.close();e.wait();print(i,'장표',n/30,flush=True)
def shot(i):
    if L[i][0]=='E': return card(i)
    l=L[i];n=T[i][1];F=[];S_=[];B=[];det=cv2.FaceDetectorYN.create('yunet.onnx','',(1600,900),.42,.3,500)
    dt=cv2.FaceDetectorYN.create('yunet.onnx','',(1280,1080),.42,.3,500)
    wd=words(l);wa=wd[...,3]/255.;wc=wd[...,2::-1]
    if l[0]=='P': q=Image.new('RGBA',(1920,1080));lay(q,big([('2탄 (토요일)',G)],1500,230),60,40);q=np.asarray(q).astype(np.float32);wa2=q[...,3]/255.;wc2=q[...,2::-1]
    if l[0]=='P': mn=np.asarray(Image.open('n5c.png'));mov=None
    if l[0]=='M': mov=SP(['ffmpeg','-v','error','-i',f'v/{l[4]}.mov','-f','rawvideo','-pix_fmt','rgba','-'])
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','18','-threads','2','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv',f'v3/s{i:02}.mp4'],stdin=subprocess.PIPE)
    D=12;buf=[];nf=0;last=None
    def out(k,im,boxes,lf):
        im=im.copy()
        for x,y,w,h in boxes: blur(im,x-w*.25,y-h*.3,w*1.5,h*1.55)
        H=HIDE.get(i)
        if H:
            for h in (H if isinstance(H[0][0],(tuple,list)) else [H]):
                ts=[c[0] for c in h];tt=k/FPS
                if ts[0]-.05<=tt<=ts[-1]+.05: blur(im,*[np.interp(tt,ts,[c[q] for c in h]) for q in (1,2,3,4)],ov=0)
        f=im.astype(np.float32);tt=k/FPS
        if l[0]=='P' and tt>=1.5: e.stdin.write(put(f,wc2,wa2).clip(0,255).astype(np.uint8).tobytes());return
        if l[0]=='P':   # 썸네일과 같은 화면. 민이는 숨 쉬듯 아주 작게만 움직인다
            z=1.45*(1+.012*min(tt/4,1));M=np.float32([[z,0,1560-1498*z+1],[0,z,8-8*z]]);m=cv2.warpAffine(mn,M,(1920,1080),flags=cv2.INTER_LINEAR);f=put(f,m[...,2::-1].astype(np.float32),m[...,3]/255.)
        if l[0]=='M':
            b=cv2.resize(cv2.GaussianBlur(cv2.resize(im,(160,90)),(0,0),5),(1920,1080),interpolation=cv2.INTER_CUBIC).astype(np.float32)*.88;s=cv2.resize(im,(960,540),interpolation=cv2.INTER_AREA);f=b;cv2.rectangle(f,(35,55),(1005,605),(255,255,255),-1);f[60:600,40:1000]=s
            m=np.frombuffer(mov.stdout.read(1920*1080*4),np.uint8).reshape(1080,1920,4);M=np.float32([[1,0,120],[0,1,0]]);m=cv2.warpAffine(m,M,(1920,1080));f=put(f,m[...,2::-1].astype(np.float32),m[...,3]/255.)
        if wa.any(): f=put(f,wc,wa)
        e.stdin.write(f.clip(0,255).astype(np.uint8).tobytes())
    al=[];k=0
    for j,im in (both if l[0]=='C' else frames)(l[2],n):   # 앞뒤 10프레임의 얼굴 자리를 모두 가린다
        bx=[]
        if i in ZOOM: z=ZOOM[i];im=cv2.resize(im[:z*9//16,:z],(1920,1080),interpolation=cv2.INTER_CUBIC)
        if k%3==0 and i not in FOOD and i not in DRIVE:
            for x in (0,576,1152):   # 6조각으로 나눠 1.67배 키워서 작은 얼굴까지 찾는다
                for y in (0,432):
                    r=dt.detect(cv2.resize(im[y:y+648,x:x+768],(1280,1080)))[1]
                    for v in (r if r is not None else []):
                        a,b,w,h=v[:4]*.6
                        if 12<=w<190 and y+b+h/2<YMAX.get((i,j),1080): bx.append((a+x,b+y,w,h))
            nf+=len(bx)
        if k%2==0 and i not in FOOD:
            r=det.detect(cv2.resize(im,(1600,900)))[1];bx+=[] if r is None else [tuple(np.array(v[:4])*1.2) for v in r if v[2]*1.2<190 and (v[1]+v[3]/2)*1.2<YMAX.get((i,j),1080)];nf+=len(bx)
        buf.append((k,im,j));al.append((j,bx));k+=1
        if len(buf)>D: c=buf.pop(0);out(c[0],c[1],[b for jj,q in al[max(0,c[0]-D):c[0]+D+1] if jj==c[2] for b in q],0)
    for c in buf: out(c[0],c[1],[b for jj,q in al[max(0,c[0]-D):c[0]+D+1] if jj==c[2] for b in q],0)
    e.stdin.close();e.wait();print(i,l[0],l[1],n/30,'얼굴',nf,flush=True)
if __name__=='__main__':
    cv2.setNumThreads(2);z=[int(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 and sys.argv[1]!='join' else [] if len(sys.argv)>1 else [i for i in range(len(L)) if i not in OLD]
    os.makedirs('v3',exist_ok=True)
    for i,o in OLD.items(): shutil.copyfile(f'v/s{o:02}.mp4',f'v3/s{i:02}.mp4')
    with ThreadPoolExecutor(3) as p: list(p.map(shot,z))
    if 'join' in sys.argv or len(sys.argv)==1:
        open('v3/l.txt','w').write(''.join(f"file 's{i:02}.mp4'\n" for i in range(len(L))))
        subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i','v3/l.txt','-i','a3.wav','-c:v','copy','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart','ep2b.mp4'],check=True)
        for i,(l,(s,n)) in enumerate(zip(L,T)): print(f'{s/30:6.1f} {n/30:4.1f} {i} {l[0]} {l[1]} {l[3]}')
    print('total',t/30)
