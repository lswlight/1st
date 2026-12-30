import sys; sys.path.insert(0,'/home/user/1st/episodes/직업티어표/조립')
from 공통 import *
import numpy as np
V=Image.open('talk/v4.png').convert('RGB'); BG=(43,46,68); T=lambda im,s,x,y,z,c=WHITE,f='Black':txt(im,s,x,y,z,c,f,an='m')
def base():
    return Image.new('RGB',(1920,1080),BG)
from PIL import ImageFilter
a=np.asarray(V.filter(ImageFilter.GaussianBlur(1.2))).astype(float); AL=np.clip((a[...,0]-a[...,2]+17)/11,0,1); ALI=Image.fromarray((AL*255).astype('uint8')).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(.8))
def put(im,box,x,y,h,fade=0):   # 배경(남색)만 빼고 사람만 얹는다
    c=V.crop(box); w=int(c.width*h/c.height); im.paste(c.resize((w,h),Image.LANCZOS),(x,y),ALI.crop(box).resize((w,h),Image.LANCZOS))
def bar(im,b,c,r=24,o=None): ImageDraw.Draw(im).rounded_rectangle(b,r,fill=c,outline=o,width=5)
def mp(im):
    p=Image.open('/home/user/1st/episodes/직업티어표/완성그림/카드_개인택시_만수.jpg').convert('RGB'); r=min(p.width/480,p.height/400); w,h=int(480*r),int(400*r); x=(p.width-w)//2; y=(p.height-h)//3; im.paste(p.crop((x,y,x+w,y+h)).resize((480,400),Image.LANCZOS),(110,350))
A=base(); put(A,(640,0,1672,581),0,0,1080,2); T(A,'면허값 1억',430,250,140,YEL); T(A,'휴지조각?',430,430,140,RED)
B=base(); put(B,(740,0,1640,560),420,120,960)
for i in range(7):
    x=90+i*250; bar(B,(x,40,x+230,150),(250,204,60) if i<3 else (66,71,100)); T(B,f'{i+1}일째',x+115,95,52,(30,32,48) if i<3 else (150,156,185))
T(B,'셋째 날 정산',400,330,90,YEL); T(B,'2 : 2',400,500,170)
C=base(); bar(C,(60,190,640,900),(36,74,120),30,(90,170,255)); bar(C,(1280,190,1860,900),(120,44,52),30,(255,110,110)); mp(C); put(C,(1060,0,1560,470),575,370,710)
T(C,'정만수',350,280,90); mp(C); T(C,'무인택시',1570,280,90); T(C,'무인택시 그림 자리',1570,560,48,(240,180,180)); T(C,'1라운드 · 시작 비용',960,95,90,YEL); T(C,'1억 4,500만',350,800,76); T(C,'4,000만 승',1570,800,76,YEL)
D=base(); put(D,(1080,0,1560,470),1190,370,710,80); put(D,(1080,0,1560,470),1190,370,710) if 0 else None; T(D,'3년 뒤 남는 돈',620,180,80); 
bar(D,(150,300,1130,430),(60,140,100)); T(D,'번 돈  7,668만',640,365,72); bar(D,(150,470,1047,600),(170,60,66)); T(D,'잃는 돈  7,015만',600,535,72); T(D,'653만 원',620,800,190,YEL)
M=Image.new('RGB',(1920,1240),(20,21,32))
for i,(im,n) in enumerate(((A,'1  오프닝·마지막: 크게 말하기'),(B,'2  하루 끝: 오늘의 정산'),(C,'3  셋째 날: 대결 심판'),(D,'4  숫자 화면: 옆에서 설명'))):
    x=(i%2)*965; y=(i//2)*620; im.save(f'gu/{i+1}.png'); M.paste(im.resize((955,537),Image.LANCZOS),(x,y+74)); txt(M,n,x+20,y+38,44,WHITE,'Black',an='l') if False else T(M,n,x+477,y+38,42)
M.save('gu/민이_구도4개.png')
