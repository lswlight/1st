"""돈 요약 화면(멈춘 그림). 만수 그림 + 크게 나온 민이 + 큰 숫자 하나.
사용: python3 돈화면.py <민이 사진(남색 배경)> <나올 폴더>"""
import sys; sys.path.insert(0,'/home/user/1st/episodes/직업티어표/조립')
from 공통 import *
from PIL import ImageFilter
import numpy as np
V=Image.open(sys.argv[1]).convert('RGB')
a=np.asarray(V.filter(ImageFilter.GaussianBlur(1.2))).astype(float); m=np.clip((a[...,0]-a[...,2]+17)/11,0,1)
V.putalpha(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.8))); V=V.crop((740,0,1672,700))
def page(name,src,k,dx,dy,top,num,col,cap,fx=1590,z=1.5):
    p=Image.open(src).convert('RGB'); p=p.resize((int(1920*k),int(1080*k)),Image.LANCZOS).crop((dx,dy,dx+1920,dy+1080))
    g=np.linspace(0,1,1080)[:,None]; w=np.clip(1-(g-.30)/.12,0,1)*.80      # 위쪽만 어둡게: 숫자 자리
    im=Image.fromarray((np.asarray(p)*(1-w[...,None])+np.array([18,20,34])*w[...,None]).astype('uint8'))
    q=V.resize((int(932*z),int(700*z)),Image.LANCZOS); x=int(fx-570*z); y=int(930-620*z)
    sh=Image.new('L',im.size,0); sh.paste(q.getchannel('A'),(x,y)); im.paste((10,12,22),(0,0),sh.filter(ImageFilter.GaussianBlur(22)).point(lambda v:int(v*.5)))
    im.paste(q,(x,y),q)
    txt(im,top,80,72,92,WHITE,'Black',an='l'); txt(im,num,72,210,188,col,'Black',an='l')
    ImageDraw.Draw(im).rectangle((0,930,1920,1080),fill=(20,21,32)); txt(im,cap,960,1005,78,WHITE,'Black',an='m'); im.save(f'{sys.argv[2]}/{name}.jpg',quality=94)
P='/home/user/1st/episodes/직업티어표/완성그림/'
page('돈화면_1',P+'084.jpg',1.35,672,0,'택시에 넣은 돈','1억 4,500만 원',(255,208,60),'택시에 넣은 돈은 1억 4,500만 원이에요')
