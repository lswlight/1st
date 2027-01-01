"""1편 썸네일 세 안(1920x1080 → 1280x720 JPG). 배경은 직접 찍은 영상, 민이는 오려 둔 사진. 크레딧 0. ../raw, ../ep1 옆 폴더에서 실행."""
import subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
V='setparams=color_trc=bt709,zscale=min=2020_ncl:pin=2020:tin=709:rin=limited:m=709:p=709:t=709:r=limited,format=yuv420p,hqdn3d=3:2:0:0,scale=1920:1080:flags=lanczos,unsharp=5:5:0.6'
F=lambda z:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',z,index=1)
def frame(c,t):
    r=subprocess.run(['ffmpeg','-v','error',*(['-noautorotate'] if c=='10' else []),'-ss',str(t),'-i',f'../raw/{c}.mp4','-frames:v','1','-vf',V+',format=rgb24','-f','rawvideo','-'],capture_output=True)
    return Image.frombytes('RGB',(1920,1080),r.stdout)
def grade(im,c=1.15,s=1.15,b=1.0): return ImageEnhance.Color(ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(b)).enhance(c)).enhance(s).convert('RGBA')
def top(im,h=620,a=215):   # 글자 자리 위쪽을 어둡게
    y=np.arange(1080);al=np.clip(1-(y/h)**2,0,1)*a;m=np.zeros((1080,1920,4),np.uint8);m[...,3]=al[:,None];im.alpha_composite(Image.fromarray(m))
def mini(im,ph,sc,x,y):    # x,y: 키운 그림을 놓을 자리
    p=Image.open(f'../ep1/{ph}c.png');p=p.resize((int(1920*sc),int(1080*sc)),Image.LANCZOS);a=p.getchannel('A')
    sh=Image.new('RGBA',im.size,(0,0,0,0));k=Image.new('RGBA',p.size,(0,0,0,210));k.putalpha(a.point(lambda v:v*210//255));sh.paste(k,(x-14,y+6),k);im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(26)))
    t=Image.new('RGBA',im.size,(0,0,0,0));t.paste(p,(x,y),p);im.alpha_composite(t)
def text(im,x,y,s,w,col,mx=330):   # 폭 w에 맞춰 크게
    z=mx
    while F(z).getlength(s)>w: z-=2
    sh=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(sh).text((x+8,y+12),s,font=F(z),fill=(0,0,0,230),anchor='lt',stroke_width=20,stroke_fill=(0,0,0,230));im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    ImageDraw.Draw(im).text((x,y),s,font=F(z),fill=col,anchor='lt',stroke_width=19,stroke_fill='#0B0B10');ImageDraw.Draw(im).text((x,y),s,font=F(z),fill=col,anchor='lt',stroke_width=1,stroke_fill=col);return z
W,Y='#FFFFFF','#FFD92E'
def A():
    im=grade(frame('10',7.3),b=1.1);top(im);mini(im,'m2',1.32,-545,-10)
    text(im,60,64,'유명한 새벽시장',1040,W);text(im,60,262,'왜 텅 비었을까?',1120,Y);return im
def B():
    im=grade(frame('10',6.3),b=1.1);top(im);mini(im,'m3',1.18,-290,-4)
    text(im,60,64,'이게',560,W,250);text(im,60,330,'시장이라고?',980,Y);return im
def C():
    f=frame('09',13)   # 덮어 둔 좌판과 불 켜진 천막 하나
    im=Image.new('RGB',(1920,1080),(6,7,13));p=f.resize((2304,1296),Image.LANCZOS);im.paste(p,(-345,290))
    im=grade(im,b=1.08);m=np.zeros((1080,1920,4),np.uint8);y=np.arange(1080);m[...,:3]=(6,7,13);m[...,3]=(np.clip(1-(y-290)/130,0,1)*255)[:,None];k=Image.fromarray(m);im.alpha_composite(k)
    text(im,70,60,'상인들은',900,W,210);text(im,70,275,'다 어디로 갔을까?',1500,Y,250);return im
def D():   # Lee 문구(2027-01-01)
    im=grade(frame('10',7.3),b=1.1);top(im);mini(im,'m2',1.32,-545,-10)
    text(im,60,64,'달성공원 새벽시장',1130,W);text(im,60,278,'백만 원은 벌까?',1130,Y);return im
O=[]
for n,f in zip('ABCD',(A,B,C,D)): im=f().convert('RGB').resize((1280,720),Image.LANCZOS);im.save(f'1편_썸네일_{n}.jpg',quality=93);O.append(im)
s=Image.new('RGB',(1940,760),(24,24,24))
for i,im in enumerate(O):
    s.paste(im.resize((640,360)),(i*650,0));t=im.resize((320,180),Image.LANCZOS);ImageDraw.Draw(t).rectangle((270,155,314,174),fill=(0,0,0));s.paste(t,(i*650,380));h=im.resize((320,180));h.paste((60,60,60),(0,90,320,180));s.paste(h,(i*650+322,380))
s.save('sheet.jpg',quality=92)
