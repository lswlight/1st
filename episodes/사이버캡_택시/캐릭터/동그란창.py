import sys; sys.path.insert(0,'/home/user/1st/episodes/직업티어표/조립')
from 공통 import *
V=Image.open('talk/v4.png').convert('RGB'); T=lambda im,s,x,y,z,c=WHITE:txt(im,s,x,y,z,c,'Black',an='m'); E='/home/user/1st/episodes/직업티어표/완성그림/'
def cir(im,cx=1700,cy=720,r=165):
    k=4; S=2*(r+10); m=Image.new('L',(S*k,S*k),0); ImageDraw.Draw(m).ellipse((0,0,S*k-1,S*k-1),fill=255); m=m.resize((S,S),Image.LANCZOS)
    im.paste(Image.new('RGB',(S,S),(250,204,60)),(cx-r-10,cy-r-10),m); c=V.crop((1115,10,1505,400)).resize((2*r,2*r),Image.LANCZOS); im.paste(c,(cx-r,cy-r),m.resize((2*r,2*r),Image.LANCZOS))
def cap(im,tag,s):
    d=ImageDraw.Draw(im); d.rectangle((0,930,1920,1080),fill=(24,26,40)); d.rounded_rectangle((40,960,270,1050),16,fill=(250,204,60)); txt(im,tag,155,1005,50,(30,32,48),'Black',an='m'); T(im,s,1080,1005,58)
def pic(n):
    p=Image.open(E+n).convert('RGB'); print(n,p.size); r=max(1920/p.width,1080/p.height); p=p.resize((round(p.width*r),round(p.height*r)),Image.LANCZOS); return p.crop(((p.width-1920)//2,(p.height-1080)//2,(p.width-1920)//2+1920,(p.height-1080)//2+1080))
O=[]
for n in ('090.jpg','086.jpg','085.jpg'):
    a=pic(n); cap(a,'셋째 날','이 승부, 만수 씨가 이길 수 있을까요?'); cir(a); O.append(a)
b=Image.new('RGB',(1920,1080),(43,46,68)); T(b,'3년 뒤 남는 돈',800,130,84); d=ImageDraw.Draw(b)
d.rounded_rectangle((200,240,1400,380),24,fill=(60,140,100)); T(b,'번 돈  7,668만',800,310,78); d.rounded_rectangle((200,420,1298,560),24,fill=(170,60,66)); T(b,'잃는 돈  7,015만',750,490,78); T(b,'653만 원',800,740,190,YEL)
cap(b,'여섯째 날','3년을 꼬박 일하고 남는 돈이에요.'); cir(b); O.append(b)
M=Image.new('RGB',(1930,1090),(255,255,255))
for i,x in enumerate(O): x.save(f'gu/c{i}.png'); M.paste(x.resize((960,540),Image.LANCZOS),((i%2)*970,(i//2)*550))
M.save('gu/동그란창.png')
