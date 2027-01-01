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
O=[]
for n,f in zip('ABC',(A,B,C)): im=f().convert('RGB').resize((1280,720),Image.LANCZOS);im.save(f'2편_썸네일_{n}.jpg',quality=93);O.append(im)
s=Image.new('RGB',(1940,760),(24,24,24))
for i,im in enumerate(O):
    s.paste(im.resize((640,360)),(i*650,0));t=im.resize((320,180),Image.LANCZOS);ImageDraw.Draw(t).rectangle((270,155,314,174),fill=(0,0,0));s.paste(t,(i*650,380));h=im.resize((320,180));h.paste((60,60,60),(0,90,320,180));s.paste(h,(i*650+322,380))
s.save('sheet2.jpg',quality=92)
