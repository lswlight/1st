"""숫자 화면(멈춘 그림, 자막 없음). 만수 그림 + 큰 숫자 하나. 민이는 돈 요약(079·080)에만 나온다.
사용: python3 돈화면.py <민이 사진(남색 배경)> <나올 폴더>"""
import sys; sys.path.insert(0,'/home/user/1st/episodes/직업티어표/조립')
from 공통 import *
from PIL import ImageFilter
import numpy as np
V=Image.open(sys.argv[1]).convert('RGB')
a=np.asarray(V.filter(ImageFilter.GaussianBlur(1.2))).astype(float); m=np.clip((a[...,0]-a[...,2]+17)/11,0,1)
V.putalpha(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.8))); V=V.crop((740,0,1672,700))
def page(name,src,k,dx,dy,top,num,col,mini=False,fx=1620,z=1.6):
    if not os.path.exists(src): print('그림 기다림',name,src); return
    p=Image.open(src).convert('RGB'); a=np.asarray(p.resize((int(1920*k),int(1080*k)),Image.LANCZOS))
    mir=lambda v,n:np.where(v<0,-v,np.where(v>=n,2*n-2-v,v)); a=a[mir(np.arange(1080)+dy,a.shape[0])][:,mir(np.arange(1920)+dx,a.shape[1])]   # 모자라면 거울처럼 이어 채움
    g=np.linspace(0,1,1080)[:,None]; w=np.clip(1-(g-.29)/.12,0,1)*.80      # 위쪽만 어둡게: 숫자 자리
    im=Image.fromarray((a*(1-w[...,None])+np.array([18,20,34])*w[...,None]).astype('uint8'))
    if mini:
        q=V.resize((int(932*z),int(700*z)),Image.LANCZOS); x=int(fx-570*z); y=int(1080-620*z)
        sh=Image.new('L',im.size,0); sh.paste(q.getchannel('A'),(x,y)); im.paste((10,12,22),(0,0),sh.filter(ImageFilter.GaussianBlur(22)).point(lambda v:int(v*.5)))
        im.paste(q,(x,y),q)
    n=188
    while F(n,'Black').getlength(num)>1290: n-=2
    txt(im,top,80,72,92,WHITE,'Black',an='l'); txt(im,num,72,210,n,col,'Black',an='l'); im.save(f'{sys.argv[2]}/{name}.jpg',quality=93)
O='/home/user/1st/episodes/직업티어표/완성그림/'; N='/home/user/1st/episodes/사이버캡_택시/완성그림/'
Y=(255,208,60); R=(255,140,130); G=(120,240,170)
CAR=(N+'001.jpg',1.7,1000,560); BOTH=(N+'001.jpg',1.35,60,300); TAXI=(O+'084.jpg',1.35,672,0); DAY=(O+'087.jpg',1.05,0,-90); NIGHT=(O+'090.jpg',1.05,60,-150)
page('002_1',*CAR,'사이버캡','약 4,000만 원',Y)
page('002_2',*TAXI,'택시(면허+차)','1억 4,500만 원',Y)
page('005',*NIGHT,'1억 1,500만 원 면허가','4,500만 원 아래?',R)
page('o5_1',N+'054.jpg',1.1,0,-120,'지금 면허값','1억 1,500만 원',Y)
page('o5_2',*NIGHT,'떨어지면','4,500만 원 아래?',R)
page('011',*CAR,'사이버캡 가격','약 4,000만 원',Y)
page('012',*CAR,'달마다 내는 구독료','약 40만 원',Y)
page('030',*BOTH,'가격','만수 0 : 1 무인',Y)
page('031',*BOTH,'체력','만수 0 : 2 무인',Y)
page('032',*TAXI,'갑자기 생긴 문제','만수 1 : 2 무인',Y)
page('033',N+'071.jpg',1.05,90,-150,'할머니 모시기','만수 2 : 2 무인',Y)
page('046_1',*DAY,'한 달에 남는 돈','213만 원',Y)
page('046_2',*NIGHT,'수입이 11% 줄면','167만 원',R)
page('063',*NIGHT,'39%만 받으면','4,485만 원',R)
page('066',*DAY,'3년 일해서 남는 돈','7,668만 원',G)
page('079',*TAXI,'택시에 넣은 돈','1억 4,500만 원',Y,mini=True)
page('080_1',*DAY,'3년 일해서 남는 돈','7,668만 원',G,mini=True)
page('080_2',N+'069.jpg',1.2,200,0,'면허값이 39%가 되면','653만 원',R,mini=True)
