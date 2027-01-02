"""2편(토요일) 조립. python build2.py [장면번호,…] 민이가 말할 때 원본 소리 0, 얼굴은 자동으로 찾아 흐리게(YuNet), 번호판 등은 손으로 적은 자리(HIDE)를 흐리게. 1920x1080 30fps, BT.709."""
import subprocess,os,sys,numpy as np,wave,cv2
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont,ImageFilter
R='../raw2/';SR=48000;FPS=30
# 종류(P 오뎅 먹는 민이 / M 말하는 민이 / V 목소리 / U 본인), 소리, 화면[(클립,시작,초)], 큰글자
L=[('P','q00',[('072545',.2)],''),
('V','q01',[('../raw/10',5.3)],'수요일'),
('U','ua',[('070708',13.2)],'토요일'),
('V','q02',[('070708',138.2)],'토요일은 다를까?'),
('U','ub',[('063025',.85)],''),
('U','uc',[('063025',19.5)],'눈 온 새벽'),
('V','q03',[('063025',10.6)],''),
('U','ud',[('070247',.2)],'7시 2분'),
('U','ue',[('070247',6.7)],''),
('U','uf',[('070247',31.3)],''),
('V','q04',[('070708',158.2,2.4),('070708',264.6)],''),
('M','q05',[('072545',.3)],'뭐부터 먹지?','t5'),
('U','ug',[('070708',21.9)],''),
('V','q06',[('073021',6.6,3.2),('072545',2.9)],''),
('V','q07',[('073021',17.6)],''),
('V','q08',[('072050',18)],''),
('V','q09',[('072819',1)],''),
('V','q10',[('071233',1)],''),
('V','q11',[('071508',.4)],''),
('V','q12',[('073236',.1)],''),
('V','q13',[('073236',13)],''),
('V','q14',[('070708',202.4)],''),
('U','uh',[('070708',218)],'확실히 다르다'),
('U','ui',[('070247',36.2)],''),
('V','q15',[('071354',0)],''),
('U','uj',[('070708',210)],''),
('V','q16',[('070708',89.2)],''),
('V','q17',[('070708',286)],''),
('U','uk',[('071354',5)],'일요일은?'),
('V','q18',[('070708',168.6,2.0),('071703',4)],''),
('M','q19',[('073021',7.4,2.6),('071508',.4)],'뭐부터 드실래요?','t19')]
HIDE={}   # 장면번호:[(초,x,y,w,h),…] 사이는 직선으로 이음
ZOOM={24:1536,28:1536}   # 왼쪽 위만 남기고 확대: 아래쪽 번호판과 얼굴을 화면 밖으로
YMAX={(12,0):430,(26,0):300,(29,1):0}   # (장면,클립): 이 높이 아래에서 찾은 것은 얼굴이 아니라 메뉴판·솥
DRIVE={1,4,5,6,7,8}   # 차 안에서 찍은 어두운 길: 큰 화면으로만 찾는다
FOOD={0,11,13,14,15,16,17,18,19,20,27,30}   # 사람 얼굴이 없는 음식·손 장면: 얼굴 찾기를 끈다
if os.path.exists('hide.py'): exec(open('hide.py').read())
def rd(f):
    w=wave.open(f+'.wav');return np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.
def seg(n):
    x=rd(n);h=SR//20;r=np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1));t=r[r>max(r.max()*.18,1e-5)];x=x*10**(-18.5/20)/np.sqrt((t**2).mean());pk=.84;x=np.where(abs(x)>.6,np.sign(x)*(.6+(pk-.6)*np.tanh((abs(x)-.6)/(pk-.6))),x);k=int(.02*SR);x[:k]*=np.linspace(0,1,k);x[-k:]*=np.linspace(1,0,k);return x
amb=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss','0.5','-t','6.9','-i','../raw/11.mp4','-vn','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float);o=SR;w=np.linspace(0,1,o)**.5   # 1편과 같은 말 없는 거리 소리
loop=amb[:-o].copy();loop[:o]=loop[:o]*w+amb[-o:]*w[::-1];loop*=10**(-43/20)/np.sqrt((loop**2).mean())
A=[];T=[];t=0
for l in L:
    y=seg(l[1]);n=round((len(y)/SR+(.3 if l[0]=='U' else .42))*FPS);z=np.zeros(n*SR//FPS);a=int(.12*SR);z[a:a+len(y)]=y[:len(z)-a];A.append(z);T.append((t,n));t+=n
a=np.concatenate(A);g=np.repeat([0. if l[0]=='U' else 1. for l in L],[len(z) for z in A]);g=np.convolve(g,np.ones(SR//8)/(SR//8),'same');a+=np.resize(loop,len(a))*g
q=wave.open('a.wav','wb');q.setparams((1,2,SR,0,'NONE',''));q.writeframes((a*32767).clip(-32767,32767).astype('<i2').tobytes());q.close()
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
    elif l[3]: m=big([(l[3],G if '요일' in l[3] else Y)],1500,230);lay(im,m,60,40)
    return np.asarray(im).astype(np.float32)
def put(o,rgb,al): al=al[...,None];return o*(1-al)+rgb*al
SDR='setparams=color_trc=bt709,zscale=min=2020_ncl:pin=2020:tin=709:rin=limited:m=709:p=709:t=709:r=limited,format=yuv420p'
SP=lambda f:subprocess.Popen(f,stdout=subprocess.PIPE)
def frames(vs,n):
    left=n
    for j,v in enumerate(vs):
        m=left if j==len(vs)-1 else round(v[2]*FPS);left-=m
        p=SP(['ffmpeg','-v','error',*(['-noautorotate'] if 'raw/10' in v[0] else []),'-ss',str(v[1]),'-i',R+v[0]+'.mp4','-vf',SDR+f',fps={FPS},scale=1920:1080,tpad=stop_mode=clone:stop_duration=3,scale=in_color_matrix=bt709:in_range=tv,format=bgr24','-frames:v',str(m),'-f','rawvideo','-'])
        for _ in range(m): yield j,np.frombuffer(p.stdout.read(1920*1080*3),np.uint8).reshape(1080,1920,3)
        p.stdout.close();p.wait()
def blur(im,x,y,w,h,ov=1):
    x0,y0,x1,y1=[int(v) for v in (max(x,0),max(y,0),min(x+w,1920),min(y+h,1080))]
    if x1-x0<4 or y1-y0<4:return
    c=im[y0:y1,x0:x1];k=cv2.resize(cv2.resize(c,(max(2,(x1-x0)//22),max(2,(y1-y0)//22)),interpolation=cv2.INTER_AREA),(x1-x0,y1-y0),interpolation=cv2.INTER_CUBIC);m=np.zeros(c.shape[:2],np.float32)
    if ov: cv2.ellipse(m,((x1-x0)//2,(y1-y0)//2),((x1-x0)//2,(y1-y0)//2),0,0,360,1,-1)
    else: m[:]=1
    m=cv2.GaussianBlur(m,(0,0),3)[...,None];im[y0:y1,x0:x1]=(c*(1-m)+k*m).astype(np.uint8)
def shot(i):
    l=L[i];n=T[i][1];F=[];S_=[];B=[];det=cv2.FaceDetectorYN.create('yunet.onnx','',(1600,900),.42,.3,500)
    dt=cv2.FaceDetectorYN.create('yunet.onnx','',(1280,1080),.42,.3,500)
    wd=words(l);wa=wd[...,3]/255.;wc=wd[...,2::-1]
    if l[0]=='P': mn=np.asarray(Image.open('n5c.png'));mov=None
    if l[0]=='M': mov=SP(['ffmpeg','-v','error','-i',f'v/{l[4]}.mov','-f','rawvideo','-pix_fmt','rgba','-'])
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','18','-threads','2','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv',f'v/s{i:02}.mp4'],stdin=subprocess.PIPE)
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
        if l[0]=='P':   # 썸네일과 같은 화면. 민이는 숨 쉬듯 아주 작게만 움직인다
            z=1.45*(1+.012*min(tt/4,1));M=np.float32([[z,0,1560-1498*z+1],[0,z,8-8*z]]);m=cv2.warpAffine(mn,M,(1920,1080),flags=cv2.INTER_LINEAR);f=put(f,m[...,2::-1].astype(np.float32),m[...,3]/255.)
        if l[0]=='M':
            b=cv2.resize(cv2.GaussianBlur(cv2.resize(im,(160,90)),(0,0),5),(1920,1080),interpolation=cv2.INTER_CUBIC).astype(np.float32)*.88;s=cv2.resize(im,(960,540),interpolation=cv2.INTER_AREA);f=b;cv2.rectangle(f,(35,55),(1005,605),(255,255,255),-1);f[60:600,40:1000]=s
            m=np.frombuffer(mov.stdout.read(1920*1080*4),np.uint8).reshape(1080,1920,4);M=np.float32([[1,0,120],[0,1,0]]);m=cv2.warpAffine(m,M,(1920,1080));f=put(f,m[...,2::-1].astype(np.float32),m[...,3]/255.)
        if wa.any(): f=put(f,wc,wa)
        e.stdin.write(f.clip(0,255).astype(np.uint8).tobytes())
    al=[];k=0
    for j,im in frames(l[2],n):   # 앞뒤 10프레임의 얼굴 자리를 모두 가린다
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
    cv2.setNumThreads(2);z=[int(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 and sys.argv[1]!='join' else [] if len(sys.argv)>1 else range(len(L))
    with ThreadPoolExecutor(3) as p: list(p.map(shot,z))
    if 'join' in sys.argv or len(sys.argv)==1:
        open('v/l.txt','w').write(''.join(f"file 's{i:02}.mp4'\n" for i in range(len(L))))
        subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i','v/l.txt','-i','a.wav','-c:v','copy','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart','ep2.mp4'],check=True)
        for l,(s,n) in zip(L,T): print(f'{s/30:6.1f} {n/30:4.1f} {l[0]} {l[1]} {l[3]}')
    print('total',t/30)
