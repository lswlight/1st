"""숫자 화면(멈춘 그림, 자막 없음). 만수 그림 + 큰 숫자 하나. 민이는 돈 요약(079·080)에만 나온다.
사용: python3 돈화면.py <민이 사진(남색 배경)> <나올 폴더>"""
import sys; sys.path.insert(0,'/home/user/1st/episodes/직업티어표/조립')
from 공통 import *
from PIL import ImageFilter
import numpy as np
V=Image.open(sys.argv[1]).convert('RGB')
a=np.asarray(V.filter(ImageFilter.GaussianBlur(1.2))).astype(float); m=np.clip((a[...,0]-a[...,2]+17)/11,0,1)
V.putalpha(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.8))); V=V.crop((740,0,1672,700))
def page(name,src,k,dx,dy,top,num,col,mini=False,fx=1620,z=1.6,wide=1290):
    if not os.path.exists(src): print('그림 기다림',name,src); return
    p=Image.open(src).convert('RGB'); a=np.asarray(p.resize((int(1920*k),int(1080*k)),Image.LANCZOS))
    mir=lambda v,n:np.where(v<0,-v,np.where(v>=n,2*n-2-v,v)); a=a[np.clip(np.arange(1080)+dy,0,None) if dy<0 else mir(np.arange(1080)+dy,a.shape[0])][:,mir(np.arange(1920)+dx,a.shape[1])]   # 옆이 모자라면 거울처럼, 위가 모자라면 맨 윗줄로 채움
    g=np.linspace(0,1,1080)[:,None]; w=np.clip(1-(g-.29)/.12,0,1)*.80      # 위쪽만 어둡게: 숫자 자리
    im=Image.fromarray((a*(1-w[...,None])+np.array([18,20,34])*w[...,None]).astype('uint8'))
    if mini:
        q=V.resize((int(932*z),int(700*z)),Image.LANCZOS); x=int(fx-570*z); y=int(1080-620*z)
        sh=Image.new('L',im.size,0); sh.paste(q.getchannel('A'),(x,y)); im.paste((10,12,22),(0,0),sh.filter(ImageFilter.GaussianBlur(22)).point(lambda v:int(v*.5)))
        im.paste(q,(x,y),q)
    n=188
    while F(n,'Black').getlength(num)>wide: n-=2
    txt(im,top,80,72,92,WHITE,'Black',an='l'); txt(im,num,72,210,n,col,'Black',an='l'); im.save(f'{sys.argv[2]}/{name}.jpg',quality=93)
O='/home/user/1st/episodes/직업티어표/완성그림/'; N='/home/user/1st/episodes/사이버캡_택시/완성그림/'
Y=(255,208,60); R=(255,140,130); G=(120,240,170)
CAR=(N+'001.jpg',1.7,1000,560); BOTH=(N+'001.jpg',1.35,60,300); TAXI=(N+'023.jpg',1.3,200,-60); DAY=(N+'035.jpg',1.1,60,-150); NIGHT=(O+'090.jpg',1.05,60,-150)
P=lambda n:N+n+'.jpg'
page('018',P('017'),1.12,190,-330,'한국에서 팔 계획','없음',R)
page('019',P('003'),1.0,0,-250,'미국에서도','정해진 구역만',Y)
page('025',P('024'),1.0,0,-330,'상암 무인택시','아직 시험 중',Y)
page('027',P('026'),1.0,0,-330,'돈 받는 무인택시','2028년 광주',Y)
page('038',P('037'),1.0,0,-330,'면허를 팔려면','산 지 5년 뒤',R)
page('039',P('036'),1.15,0,-330,'나이 예외는','61세부터',Y)
page('041',P('037'),1.35,420,-250,'이 규칙이 없어지는 날','아직 모름',Y)
page('045',P('044'),1.0,0,-330,'어떤 지역 택시 하루 수입','11% 줄어',R)
page('050',P('049'),1.0,0,-330,'한때 뉴욕 택시 면허','약 13억 원',Y)
page('053',P('052'),1.0,0,-330,'지금 뉴욕 면허값은','90% 사라져',R)
page('058',P('079'),1.15,120,-330,'무인택시도','면허가 필요할까?',Y)
page('059',P('064'),1.0,0,-330,'꼭 사야 한다면','값이 버틸 수도',G)
page('060',P('052'),1.3,330,-240,'안 사도 된다면','뉴욕처럼 뚝',R)
page('061',P('064'),1.4,330,-150,'나라가 사들이면','택시가 줄어든다',Y)
page('062',P('057'),1.0,0,-330,'한국은행이 계산해 보니','39%만 받는다',R)
page('067',P('065'),1.0,0,-330,'면허값에서 잃는 돈','7,015만 원',R)
page('068',P('069'),1.2,200,-200,'3년 일하고 남는 돈','653만 원',R)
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
page('063',*NIGHT,'만수 씨 면허라면','4,485만 원',R)
page('066',*DAY,'3년 일해서 남는 돈','7,668만 원',G)
page('079',*TAXI,'택시에 넣은 돈','1억 4,500만 원',Y,mini=True)
page('080_1',*DAY,'3년 일해서 남는 돈','7,668만 원',G,mini=True)
page('080_2',N+'069.jpg',1.2,200,0,'면허값이 39%가 되면','653만 원',R,mini=True)
page('079n',*TAXI,'택시에 넣은 돈','1억 4,500만 원',Y,wide=1110)
page('080_1n',*DAY,'3년 일해서 남는 돈','7,668만 원',G)
page('080_2n',P('069'),1.2,200,0,'면허값이 39%가 되면','653만 원',R)
page('082',P('054'),1.1,0,-120,'면허값을 정하는 건','새로 나올 법',Y)
page('070',P('069'),1.2,200,-200,'면허값은','마음대로 안 돼',R)
def board(name,back,src=None,box=(0,0,1,1),top='',num='',col=Y):
    """민이 옆 숫자 패널(Lee 2026-12-30): 뒤는 흐린 이야기 그림, 왼쪽에 그림+큰 숫자 하나가 든 판. src가 없으면 판 없는 바탕"""
    b=Image.open(back).convert('RGB').resize((1920,1080),Image.LANCZOS).filter(ImageFilter.GaussianBlur(16)); im=Image.blend(b,Image.new('RGB',b.size,(22,26,46)),.5)
    if src:
        x,y,w,h,ph=56,120,1000,840,470; S=4; m=Image.new('L',(w//2*S//2,h//2*S//2),0); ImageDraw.Draw(m).rounded_rectangle((0,0,m.width-1,m.height-1),36,fill=255); m=m.resize((w,h),Image.LANCZOS)
        sh=Image.new('L',im.size,0); sh.paste(m,(x,y+14)); im.paste((6,8,16),(0,0),sh.filter(ImageFilter.GaussianBlur(26)).point(lambda v:int(v*.7)))
        e=m.resize((w+16,h+16)); im.paste(col,(x-8,y-8),e); c=Image.new('RGB',(w,h),(20,24,44)); p=Image.open(src).convert('RGB'); W,H=p.size
        l,t=box[0]*W,box[1]*H; cw=box[2]*W; c.paste(p.crop((int(l),int(t),int(l+cw),int(t+cw*ph/w))).resize((w,ph),Image.LANCZOS),(0,0)); im.paste(c,(x,y),m)
        n=210
        while F(n,'Black').getlength(num)>w-120: n-=2
        txt(im,top,x+w/2,y+ph+72,84,WHITE,'Black',an='m'); txt(im,num,x+w/2,y+ph+232,n,col,'Black',an='m')
    im.save(f'{sys.argv[2]}/{name}.jpg',quality=93)
A_=P('035'); B_=P('001'); T_=P('023')
board('b007_0',T_); board('b007',T_,P('004'),(0,.05,1),'첫째 날부터 일곱째 날까지','만수 씨의 일주일',Y)
board('b03_0',B_); board('b029',B_,B_,(.02,.18,.96),'만수 씨와 무인택시','누가 더 나을까?',Y); board('b034',B_,B_,(.02,.18,.96),'만수 씨와 무인택시','2 : 2',Y)
board('b08_0',A_); board('b079',A_,T_,(.03,.2,.94),'택시에 넣은 돈','1억 4,500만 원',Y); board('b080_1',A_,A_,(.03,.08,.94),'3년 일해서 남는 돈','7,668만 원',G); board('b080_2',A_,P('069'),(.1,.1,.8),'면허값이 떨어지면','653만 원',R)
board('b041_1',P('037'),P('037'),(.12,.1,.88),'이 규칙이 없어지는 날','아직 모름',Y); board('b041_2',P('037'),P('040'),(0,.02,.8),'만수 씨가 팔 수 있는 때','3년 뒤',R); board('b058',P('001'),P('079'),(.02,.04,.96),'무인택시도 면허가','필요할까?',Y)
board('b083_0',P('079')); board('b083_1',P('079'),P('079'),(0,.14,1),'여러분이 만수 씨라면','판다?',R); board('b083_2',P('079'),P('079'),(0,.14,1),'여러분이 만수 씨라면','달린다?',G)
board('b084',P('079'),P('071'),(0,.14,1),'판다? 달린다?','댓글로!',Y)
