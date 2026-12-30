import sys; sys.path.insert(0,'/home/user/1st/episodes/직업티어표/조립')
import importlib; s=importlib.import_module('썸네일')
from PIL import Image,ImageDraw,ImageFilter
import numpy as np
W,H=1920,1080; im=Image.new('RGB',(W,H)); d=ImageDraw.Draw(im)
for y in range(H):
    k=y/H; d.line((0,y,960,y),fill=(int(16+30*k),int(30+60*k),int(70+95*k))); d.line((960,y,W,y),fill=(int(75+75*k),int(16+26*k),int(24+24*k)))
d.rectangle((0,900,W,H),fill=(28,30,40))
# 임시 무인차(옆모습 도형)
L=Image.new('RGBA',(W*2,H*2)); e=ImageDraw.Draw(L); P=lambda q:[(int(x*2),int(y*2)) for x,y in q]
G=(224,200,130,255); e.polygon(P([(40,850),(45,770),(110,725),(230,690),(330,610),(430,585),(530,600),(620,690),(665,735),(675,850)]),fill=G)
e.polygon(P([(250,695),(340,625),(430,602),(515,615),(585,690)]),fill=(28,34,46,255)); e.line(P([(425,690),(425,845)]),fill=(170,148,90,255),width=6); e.rectangle((86,1520,250,1534),fill=(255,250,225,255))
for x in (165,555): e.ellipse(P([(x-72,778),(x+72,922)]),fill=(20,20,24,255)); e.ellipse(P([(x-48,802),(x+48,898)]),fill=(205,184,125,255))
L=L.resize((W,H),Image.LANCZOS); im.paste(L,(0,0),L)
# 흰 택시(지난 사진)
t=Image.open('thumb/A.png').convert('RGB').resize((W,H)).crop((585,670,1075,1050)); m=Image.new('L',t.size); ImageDraw.Draw(m).rounded_rectangle((14,14,476,366),60,fill=255); t=t.resize((640,496)); m=m.resize((640,496)).filter(ImageFilter.GaussianBlur(9)); im.paste(t,(1270,480),m)
V=Image.open('talk/v4.png').convert('RGB'); a=np.asarray(V.filter(ImageFilter.GaussianBlur(1.2))).astype(float)
AL=Image.fromarray((np.clip((a[...,0]-a[...,2]+13)/11,0,1)*255).astype('uint8')).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(.8))
b=(1060,8,1560,460); w=940; h=int(w*(b[3]-b[1])/(b[2]-b[0])); im.paste(V.crop(b).resize((w,h),Image.LANCZOS),(485,235),AL.crop(b).resize((w,h),Image.LANCZOS))
d=ImageDraw.Draw(im); r=s.t(d,'사이버캡',95,40,170,s.Y); print(r); s.t(d,'VS',960,62,130,s.HOT,'m'); print(s.t(d,'택시',1430,40,170,s.WH))
print(s.t(d,'4,000만 원',50,270,112,s.WH)); print(s.t(d,'1억 4,500만',1270,270,112,s.WH)); s.band(d,'누가 살아남을까?',960,905,104,'m')
im.save('th2/비교_시안.png')
