"""2편(토요일) 썸네일 세 안. 배경은 직접 찍은 영상, 민이는 오려 둔 사진. 크레딧 0. 손님 얼굴과 가게 이름은 넣지 않는다."""
src=open('thumb.py').read();exec(src[:src.index("def A():")])
import cv2
def fr(c,t):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',f'../raw2/{c}.mp4','-frames:v','1','-vf',V+',format=rgb24','-f','rawvideo','-'],capture_output=True)
    return Image.frombytes('RGB',(1920,1080),r.stdout)
def put(im,ph,sc,cx,y):   # 사람 가운데를 cx에
    b=Image.open(f'../ep1/{ph}c.png').getchannel('A').getbbox();mini(im,ph,sc,int(cx-(b[0]+b[2])/2*1920/Image.open(f'../ep1/{ph}c.png').width*sc),y)
def pot(z=1.0,dx=0,dy=0,b=.95):
    f=fr('072545',.3);p=f.resize((int(1920*z),int(1080*z)),Image.LANCZOS);im=Image.new('RGB',(1920,1080));im.paste(p,(dx,dy));return grade(im,c=1.2,s=1.25,b=b)
def sign(w):   # 현수막만 반듯하게 펴서 오려 낸다
    f=np.array(fr('072650',.2));q=np.float32([[583,298],[1622,306],[1506,716],[590,716]]);h=int(w*.43)
    M=cv2.getPerspectiveTransform(q,np.float32([[0,0],[w,0],[w,h],[0,h]]));o=cv2.warpPerspective(f,M,(w,h),flags=cv2.INTER_LANCZOS4)
    y=np.float32(o[int(h*.25):int(h*.32),int(w*.8):int(w*.97)].reshape(-1,3)).mean(0)
    m=np.zeros((h,w),np.float32);m[int(h*.02):int(h*.25),int(w*.77):]=1;m[int(h*.84):,int(w*.87):]=1;m[:,int(w*.975):]=1   # 가게 이름, 모자, 말린 끝을 천 색으로
    m=cv2.GaussianBlur(m,(0,0),7)[...,None];o=(o*(1-m)+y*m).astype(np.uint8);o=o[int(h*.035):int(h*.965),int(w*.015):int(w*.985)]
    return grade(Image.fromarray(o),c=1.15,s=1.2)
def A():
    im=pot();top(im,640,200);put(im,'m1',1.3,1500,-5)
    text(im,60,64,'오뎅 2개 천 원',1060,W);text(im,60,290,'이래도 남을까?',1100,Y);return im
def B():
    im=pot(1.15,-60,-60,.6);s=sign(1010).rotate(2,expand=True,resample=Image.BICUBIC)
    sh=Image.new('RGBA',im.size,(0,0,0,0));k=Image.new('RGBA',s.size,(0,0,0,220));k.putalpha(s.getchannel('A').point(lambda v:v*220//255));sh.paste(k,(64,62),k);im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(22)));im.alpha_composite(s,(44,34))
    put(im,'m3',1.2,1530,-4);text(im,60,610,'이래도 남을까?',930,W);return im
def C():
    im=pot();top(im,640,200);put(im,'m4',1.3,1530,20)
    text(im,60,64,'달성공원 새벽시장',1060,W);text(im,60,270,'토요일은 벌까?',960,Y);return im
def low(im,y0,y1,a):   # 아래쪽을 어둡게
    y=np.arange(1080);al=np.clip((y-y0)/(y1-y0),0,1)*a;m=np.zeros((1080,1920,4),np.uint8);m[...,3]=al[:,None];im.alpha_composite(Image.fromarray(m))
def D():   # 현장 그대로: 현수막과 손님(얼굴은 뭉갬)
    f=np.array(fr('072650',.2)).astype(np.float32)
    def soft(box,col=None,r=8):
        nonlocal f
        m=np.zeros((1080,1920),np.float32);x0,y0,x1,y1=box;m[y0:y1,x0:x1]=1;m=cv2.GaussianBlur(m,(0,0),r)[...,None];f=f*(1-m)+(np.float32(col) if col is not None else cv2.GaussianBlur(f,(0,0),34))*m
    c=f[385:405,1460:1560].reshape(-1,3).mean(0);soft((1436,326,1606,386),c,4)
    for b in ((400,610,620,800),(300,740,540,960),(640,720,830,920),(510,710,600,800),(1470,735,1700,960)): soft(b,None,14)
    im=Image.fromarray(f.clip(0,255).astype(np.uint8)).crop((330,210,1786,1029)).resize((1920,1080),Image.LANCZOS)
    im=grade(im,c=1.15,s=1.3,b=1.03);low(im,620,900,235)
    text(im,70,800,'이렇게 팔면 남을까?',1500,W);return im
def E():   # 생선 팬
    f=fr('071508',2);im=grade(f.crop((330,90,1770,900)).resize((1920,1080),Image.LANCZOS),c=1.15,s=1.3,b=1.05);top(im,520,235)
    text(im,60,56,'이 새벽에 누가 먹을까?',1500,Y);return im
def G():   # 수요일과 토요일
    a=grade(frame('10',7.3),b=1.15).crop((300,150,1260,1080+150-150)).resize((960,930));im=Image.new('RGBA',(1920,1080),(8,8,12,255));im.paste(a,(0,150))
    b=grade(fr('072545',.3),c=1.15,s=1.3,b=1.08).crop((0,0,1115,1080)).resize((960,930));im.paste(b,(960,150));top(im,560,235)
    d=ImageDraw.Draw(im);d.rectangle((952,0,968,1080),fill='white')
    text(im,60,60,'수요일',560,W,230);text(im,1030,60,'토요일',560,Y,230);return im
def scene(x,y,w):   # 현장 그대로: 현수막과 손님(얼굴은 뭉갬)
    f=np.array(fr('072650',.2)).astype(np.float32)
    def soft(box,col=None,r=8):
        nonlocal f
        m=np.zeros((1080,1920),np.float32);x0,y0,x1,y1=box;m[y0:y1,x0:x1]=1;m=cv2.GaussianBlur(m,(0,0),r)[...,None];f=f*(1-m)+(np.float32(col) if col is not None else cv2.GaussianBlur(f,(0,0),34))*m
    c=f[385:405,1460:1560].reshape(-1,3).mean(0);soft((1436,326,1606,386),c,4)
    for b in ((400,610,620,800),(300,740,540,960),(640,720,830,920),(510,710,600,800),(1470,735,1700,960)): soft(b,None,14)
    im=Image.fromarray(f.clip(0,255).astype(np.uint8)).crop((x,y,x+w,y+int(w*.5625))).resize((1920,1080),Image.LANCZOS)
    return grade(im,c=1.12,s=1.25,b=1.0)
import glob
_f='blackhan.ttf'   # Black Han Sans, OFL 무료 글꼴(npm @expo-google-fonts/black-han-sans)
B=lambda z:ImageFont.truetype(_f,z)
def big(parts,w,rot=-2.5,sh=.14,st=.085):   # 두껍고 기울어진 글씨 한 줄. parts=[(글,색)]
    z=500;full=''.join(p for p,_ in parts)
    while B(z).getlength(full)>w*.93: z-=3
    f=B(z);o=int(z*st);b=f.getbbox(full);W0,H0=int(b[2]+o*4),int(b[3]-b[1]+o*4);L=Image.new('RGBA',(W0,H0),(0,0,0,0));d=ImageDraw.Draw(L)
    d.text((o*2,o*2-b[1]),full,font=f,fill='#08080C',stroke_width=o,stroke_fill='#08080C');x=o*2
    for p,c in parts: d.text((x,o*2-b[1]),p,font=f,fill=c);x+=f.getlength(p)
    e=int(H0*sh);L=L.transform((W0+e,H0),Image.AFFINE,(1,sh,-e,0,1,0),Image.BICUBIC);return L.rotate(-rot,expand=True,resample=Image.BICUBIC)
def lay(im,L,x,y):
    k=Image.new('RGBA',im.size,(0,0,0,0));q=Image.new('RGBA',L.size,(0,0,0,0));q.putalpha(L.getchannel('A').point(lambda v:v*200//255));k.paste(q,(x+10,y+14),q);im.alpha_composite(k.filter(ImageFilter.GaussianBlur(10)));t=Image.new('RGBA',im.size,(0,0,0,0));t.paste(L,(x,y),L);im.alpha_composite(t)
def tail(im,ph,sc,cx,y):
    low(im,760,1000,150);put(im,ph,sc,cx,y)
    lay(im,big([('달성공원 ',W),('새벽시장',Y)],1985),-22,-22)
    lay(im,big([('2탄 ',W),('(토요일)',Y)],940),0,800)
def P():
    im=scene(0,0,1920);f=np.array(im.convert('RGB'));f=np.hstack([f[:,560:1740],cv2.resize(f[:,1740:],(740,1080),interpolation=cv2.INTER_CUBIC)]);im=Image.fromarray(f).convert('RGBA')
    tail(im,'n5',1.25,1420,205);return im
def base(c1,c2):   # 가격 없이. 어묵 솥 + 한입 먹는 민이
    f=fr('072545',.3).crop((60,0,1500,810)).resize((1920,1080),Image.LANCZOS);im=grade(f,c=1.15,s=1.35,b=1.15)
    low(im,760,1000,170);put(im,'n5',1.45,1545,0)
    lay(im,big([('달성공원',W)],1230),-18,-14);lay(im,big([('새벽시장',Y)],1230),-18,352)
    lay(im,big([('2탄 ',c1),('(토요일)',c2)],1130),-8,752);return im
def R1(): return base('#FF3B30','#FF3B30')
def R2(): return base('#FF3B30',W)
def R3(): return base('#4DF08A','#4DF08A')
O=[]
for n,f in zip(('R3',),(R3,)): im=f().convert('RGB').resize((1280,720),Image.LANCZOS);im.save(f'2편_썸네일_{n}.jpg',quality=93);O.append(im)
s=Image.new('RGB',(2400,640),(24,24,24))
for i,im in enumerate(O): s.paste(im.resize((790,444)),(i*800,0));s.paste(im.resize((320,180),Image.LANCZOS),(i*800,455))
s.save('sheet2.jpg',quality=92)
