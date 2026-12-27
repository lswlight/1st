"""코스트코 육아맘 모션그래픽 28개(문장 36개). python3 gfx.py [--last] [번호…]"""
import json,math,os,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
from concurrent.futures import ProcessPoolExecutor
K=2;W,H,FPS=1920,1080,30;FD=os.path.expanduser('~/.cache/slide-video/fonts')
WHITE,SUB,DIM=(244,244,246),(196,204,218),(92,106,130)
GOLD,ORANGE,RED,GREEN,BLUE,GREY=(242,196,90),(232,150,95),(238,118,100),(140,205,150),(120,170,230),(120,130,146)
_f={}
def F(w,s):
    k=(w,int(s*K))
    if k not in _f:_f[k]=ImageFont.truetype(f'{FD}/NotoSansKR-{w}.ttf',k[1])
    return _f[k]
def e(x):x=max(0,min(1,x));return 1-(1-x)**3
def P(t,a,d=.5):return e((t-a)/d)
_bg=None
class C:
    def __init__(s):
        global _bg
        if _bg is None:
            _bg=Image.new('RGB',(1,H*K));p=_bg.load()
            for y in range(H*K):q=y/(H*K);p[0,y]=tuple(int(a*(1-q)+b*q) for a,b in zip((17,27,48),(24,38,64)))
            _bg=_bg.resize((W*K,H*K))
        s.im=_bg.copy();s.d=ImageDraw.Draw(s.im,'RGBA')
    def T(s,x,y,t,w=700,z=40,c=WHITE,a=1,m='mm'):
        if a<=0:return
        f=F(w,z)
        if a>=1:s.d.text((x*K,y*K),t,font=f,fill=c,anchor=m);return
        b=[int(v) for v in s.d.textbbox((x*K,y*K),t,font=f,anchor=m)];b=[b[0]-2,b[1]-2,b[2]+2,b[3]+2]
        q=Image.new('L',(b[2]-b[0],b[3]-b[1]));ImageDraw.Draw(q).text((x*K-b[0],y*K-b[1]),t,font=f,fill=int(255*a),anchor=m);s.im.paste(Image.new('RGB',q.size,c),b[:2],q)
    def wd(s,t,w,z):return s.d.textlength(t,font=F(w,z))/K
    def R(s,x0,y0,x1,y1,c=None,a=1,r=0,o=None,oa=1,w=2):
        if x1-x0<.5 or y1-y0<.5 or(a<=0 and oa<=0):return
        r=min(r,(x1-x0)/2,(y1-y0)/2)
        s.d.rounded_rectangle((x0*K,y0*K,x1*K,y1*K),r*K,fill=c and tuple(c)+(int(255*a),),outline=o and tuple(o)+(int(255*oa),),width=int(w*K))
    def L(s,p,c=WHITE,a=1,w=3):
        if a>0:s.d.line([(x*K,y*K) for x,y in p],fill=tuple(c)+(int(255*a),),width=int(w*K),joint='curve')
    def G(s,p,c,a=1):
        if a>0:s.d.polygon([(x*K,y*K) for x,y in p],fill=tuple(c)+(int(255*a),))
    def E(s,x,y,r,c=None,a=1,o=None,w=3):
        if r>0:s.d.ellipse(((x-r)*K,(y-r)*K,(x+r)*K,(y+r)*K),fill=c and tuple(c)+(int(255*a),),outline=o and tuple(o)+(int(255*a),),width=int(w*K))
    def A(s,x,y,r,a0,a1,c,w,a=1):
        if a1>a0:s.d.arc(((x-r)*K,(y-r)*K,(x+r)*K,(y+r)*K),a0,a1,fill=tuple(c)+(int(255*a),),width=int(w*K))
    def head(s,t,title,small=None,at=0):
        a=P(t,at,.4)
        if small:s.T(W/2,196,small,500,42,SUB,a)
        s.T(W/2,262 if small else 235,title,900,62,WHITE,a)
def card(c,x0,y0,x1,y1,a=1,col=WHITE,fa=.07,oa=.35):c.R(x0,y0,x1,y1,col,fa*a,24,col,oa*a,2)
def carton(c,x,y,s,a=1):
    """상자: x,y = 앞면 왼쪽 위"""
    w,h,q=s,s*.72,s*.28
    c.G([(x,y),(x+q,y-q*.7),(x+w+q,y-q*.7),(x+w,y)],(222,178,122),a);c.G([(x+w,y),(x+w+q,y-q*.7),(x+w+q,y+h-q*.7),(x+w,y+h)],(160,118,72),a)
    c.R(x,y,x+w,y+h,(196,150,96),a);c.G([(x+w*.42,y),(x+w*.42+q,y-q*.7),(x+w*.58+q,y-q*.7),(x+w*.58,y)],(240,214,170),a);c.R(x+w*.42,y,x+w*.58,y+h*.3,(236,206,158),a)
    c.R(x+w*.08,y+h*.55,x+w*.4,y+h*.88,(244,240,232),a)

INK=(38,44,60);PAPER=(247,245,238);MUT=(96,102,116)
def small(c,t,s,y=196):c.T(W/2,y,s,500,42,SUB,P(t,0,.4))
def pop(c,x,y,s,z,col,t,at,m='mm'):b=P(t,at,.4);c.T(x,y,s,900,z*(.8+.2*b),col,b,m)
def house(c,x,y,s,a=1,col=(150,176,210)):
    """x,y=바닥 가운데"""
    c.R(x-s*.42,y-s*.55,x+s*.42,y,col,a);c.G([(x-s*.56,y-s*.52),(x,y-s),(x+s*.56,y-s*.52)],tuple(int(v*.72) for v in col),a);c.R(x-s*.1,y-s*.3,x+s*.1,y,(70,88,120),a);c.R(x+s*.17,y-s*.4,x+s*.33,y-s*.24,(250,226,160),a)
def store(c,x,y,s,a=1):
    c.R(x-s*.8,y-s*.7,x+s*.8,y,(176,186,200),a);c.R(x-s*.86,y-s*.82,x+s*.86,y-s*.66,(118,130,150),a);c.R(x-s*.26,y-s*.42,x+s*.26,y,(66,80,108),a);c.L([(x,y-s*.42),(x,y)],(176,186,200),a,3)
    for q in(-.58,.58):c.R(x+s*q-s*.14,y-s*.44,x+s*q+s*.14,y-s*.2,(250,226,160),a)
def cart(c,x,y,s,a=1,box=True):
    """x,y=바퀴 바닥 가운데"""
    g=(186,194,206)
    if box:carton(c,x-s*.3,y-s*.98,s*.5,a)
    c.G([(x-s*.48,y-s*.72),(x+s*.5,y-s*.62),(x+s*.4,y-s*.26),(x-s*.36,y-s*.26)],(92,106,130),.92*a)
    for q in(-.3,-.1,.1,.3):c.L([(x+s*q*1.08,y-s*.68),(x+s*q,y-s*.26)],g,.7*a,3)
    c.L([(x-s*.7,y-s*.86),(x-s*.52,y-s*.86),(x-s*.36,y-s*.26),(x+s*.4,y-s*.26),(x+s*.5,y-s*.62),(x-s*.48,y-s*.72)],g,a,6);c.L([(x-s*.36,y-s*.26),(x-s*.3,y-s*.13),(x+s*.4,y-s*.13)],g,a,6)
    for q in(-.24,.32):c.E(x+s*q,y-s*.06,s*.06,g,a)
def person(c,x,y,s,col,a=1):
    c.E(x,y-s*.62,s*.24,col,a);c.G([(x+s*.42*math.cos(math.radians(q)),y+s*.05-s*.4*math.sin(math.radians(q))) for q in range(0,181,6)],col,a)
def dash(c,p,q,col,a=1,w=4,n=18,k=1):
    for i in range(int(n*k)):
        u,v=i/n,(i+.55)/n;c.L([(p[0]+(q[0]-p[0])*u,p[1]+(q[1]-p[1])*u),(p[0]+(q[0]-p[0])*v,p[1]+(q[1]-p[1])*v)],col,a,w)
def arrow(c,x0,x1,y,col,a,k=1,w=8):
    x=x0+(x1-x0)*k
    if a>0 and k>.05:c.L([(x0,y),(x-14,y)],col,a,w);c.G([(x-26,y-20),(x,y),(x-26,y+20)],col,a)
def g21(c,t,b):
    c.head(t,'같은 과자 한 상자','가정');a=P(t,.2);carton(c,800,520+(1-a)*30,250,a)
    for x,l,v,at,col in((150,'매장','7,990원',2.4,GREEN),(1180,'온라인','18,900원',4.9,GOLD)):
        q=P(t,at);card(c,x,390,x+590,760,q,col,.12,.7);c.T(x+295,480,l,900,60,SUB,q);pop(c,x+295,625,v,112,col,t,at)
HS=[(1180,400),(1420,340),(1650,430),(1110,650),(1350,630),(1590,660),(1240,820),(1480,840),(1690,830)]
def g23(c,t,b):
    if t<b[1]:
        a=P(t,.1);c.R(150,190,1770,860,(44,66,92),.55*a,30);c.L([(150,690),(620,710),(1040,490),(1770,484)],(96,116,146),.5*a,16)
        store(c,400,560,190,P(t,.3));c.T(400,625,'매장',900,56,WHITE,P(t,.3))
        for i,(x,y) in enumerate(HS):house(c,x,y,104,P(t,.9+i*.13))
        q=P(t,2.4,.9);dash(c,(570,455),(1050,455),GOLD,q,6,16,q);c.T(810,392,'먼 거리',900,56,GOLD,P(t,2.9))
    elif t<b[2]:
        t-=b[1];a=P(t,.1);c.R(230,210,1010,850,(150,162,180),a,16);c.R(290,290,950,850,(60,74,102),a);k=P(t,4.0,.8)*150
        c.R(290,290,618-k,850,(196,206,218),a);c.R(622+k,290,950,850,(196,206,218),a)
        for x in(590-k,650+k):
            if 290<x<950:c.R(x-7,540,x+7,640,(104,116,138),a,6)
        q=P(t,3.4);x=1130+(1-q)*60;c.R(x,330,x+560,650,(226,206,160),q,30);c.R(x+44,392,x+184,560,(176,152,106),q,14);person(c,x+114,540,130,(226,206,160),q);c.R(x+224,410,x+510,436,(176,152,106),q,8);c.R(x+224,470,x+430,496,(176,152,106),q,8);c.T(x+280,606,'회원 카드',900,50,(86,68,36),q)
        pop(c,1410,765,'회원만 입장',96,GOLD,t,4.1)
    else:
        t-=b[2];a=P(t,.1);c.R(150,680,1770,860,(44,66,92),.7*a,20);c.L([(150,682),(1770,682)],(120,140,168),a,5);store(c,400,680,250,a);house(c,1480,680,360,a)
        q=P(t,1.6,2.6);x=640+(1130-640)*q;y=590-90*math.sin(math.pi*q);dash(c,(640,650),(1240,650),SUB,.6*P(t,1.0),5,16)
        if t>1.2:carton(c,x-10,y,120,P(t,1.2))
        c.T(400,770,'매장',900,56,WHITE,a);c.T(1480,770,'집 앞',900,56,WHITE,a);c.T(W/2,262,'집 앞에서 받는 쪽',900,76,GOLD,P(t,4.0))
def g33(c,t,b):
    k=1620/18900;c.T(W/2,196,'무료배송으로 팔 때 / 가정',500,42,SUB,P(t,0,.4));x,w,y0,y1=380,410,245,855;h=(y1-y0)/18900
    L=[('매장에서 산 돈','− 7,990원',7990,GREY,.9),('수수료 (부가세 포함)','− 약 2,200원',2200,ORANGE,1.8),('택배·포장','− 3,200원',3200,BLUE,3.0)]
    s=P(t,b[1]+.4);c.R(x,y0,x+w,y0+(y1-y0)*P(t,.1,.6),GOLD,.95,10);c.T(x-24,y0+30,'판매',700,44,SUB,P(t,.3),'rm');c.T(x-24,y0+86,'18,900원',900,46,WHITE,P(t,.3),'rm');y=y0
    for n,v,m,col,at in L:
        a=P(t,at);z=y+m*h;c.R(x,y,x+w,z-3,tuple(int(q*(1-.45*s)) for q in col),a);c.T(860,(y+z)/2,n,700,48,WHITE,a*(1-.55*s),'lm');c.T(1770,(y+z)/2,v,900,60,WHITE,a*(1-.55*s),'rm');y=z
    if s>0:
        c.R(x-6,y-3,x+w+6,y1+6,None,0,12,WHITE,s,5);c.T(860,(y+y1)/2,'남은 몫',900,60,GOLD,s,'lm');pop(c,1770,(y+y1)/2,'약 5,510원',116,GOLD,t,b[1]+1.7,'rm')
def two(c,t,ttl,sm,A,B,ata,atb):
    c.head(t,ttl,sm)
    for x,(l,v),at,col in((150,A,ata,WHITE),(1010,B,atb,GOLD)):
        a=P(t,at);dy=(1-a)*30;card(c,x,380+dy,x+760,760+dy,a,col,.09,.6);c.T(x+380,475+dy,l,900,58,SUB,a);pop(c,x+380,620,v,132,col,t,at)
    arrow(c,922,998,570,WHITE,P(t,atb))
def g37(c,t,b):two(c,t,'첫 달 결과','세금 몫과 비용을 뺀 뒤 / 가정',('1월 매출','350만 원'),('남은 돈','40만 원'),1.0,4.0)
def g49(c,t,b):
    c.head(9,'매장에서 살펴볼 것','식품을 나눠 담아 팔려면 따로 영업 신고')
    for i,s in enumerate(['온라인 가격','무게와 부피','소비기한','뜯지 않고 그대로 팔 수 있는지']):
        a=P(t,.05+i*.14,.35);y=345+i*130;hot=i==3;h=P(t,1.0) if hot else 0;col=GOLD if hot else WHITE;dim=1 if hot else 1-.45*P(t,1.0)
        c.R(260,y,1660,y+112,col,(.06+.16*h)*a,20,col,(.3+.7*h)*a*dim,2+3*h);c.E(340,y+56,38,col,a*dim);c.T(340,y+54,str(i+1),900,48,INK,a*dim);c.T(420,y+55,s,900,58,col,a*dim,'lm')
def g53(c,t,b):
    c.head(t,'같은 크기 상자, 같은 택배비','가정')
    for i,(p,r,q,at) in enumerate([('18,900원 상자','약 17%',3200/18900,.4),('36,000원 상자','약 9%',3200/36000,1.7)]):
        a=P(t,at);y=345+i*265;carton(c,150,y+48,185,a);c.T(440,y+38,p,900,56,WHITE,a,'lm');c.T(1770,y+38,'택배·포장 3,200원',700,46,SUB,a,'rm')
        c.R(440,y+85,1770,y+195,WHITE,.1*a,10,WHITE,.4*a,2);w=1330*q*P(t,at+.5,.7);c.R(440,y+85,440+w,y+195,ORANGE,1,10);c.T(440+1330*q+28,y+138,r,900,84,ORANGE,P(t,at+1.0),'lm')
def g70(c,t,b):
    c.head(t,'두 달 비교','가정')
    for x,m,v,r,at,col in((150,'3월','620만','85만',.2,WHITE),(1010,'4월','680만','95만',.4,GOLD)):
        a=P(t,at);dy=(1-a)*30;card(c,x,350+dy,x+760,840+dy,a,col,.09,.6);c.T(x+380,425+dy,m,900,72,col,a);c.L([(x+60,490),(x+700,490)],WHITE,.25*a,2)
        c.T(x+70,585,'매출',700,52,SUB,a,'lm');c.T(x+690,585,v,900,92,WHITE,P(t,at+.5),'rm');c.T(x+70,735,'남은 돈',700,52,SUB,a,'lm');c.T(x+690,735,r,900,116,col,P(t,at+(.8 if x<900 else 2.4)),'rm')
    arrow(c,922,998,600,WHITE,P(t,.6))
def g74(c,t,b):
    small(c,t,'가정');a=P(t,.1);x0,x1=560,1360;dy=(1-a)*40
    p=[(x0,235+dy),(x1,235+dy)]+[(x1-i*(x1-x0)/20,(850 if i%2==0 else 830)+dy) for i in range(21)];c.G(p,PAPER,a);c.T(W/2,300+dy,'카드 결제',900,58,INK,a);c.L([(x0+50,350),(x1-50,350)],MUT,.5*a,3)
    for i,(s,at) in enumerate([('과자',.8),('소스',1.4),('생활용품',2.0)]):q=P(t,at);y=415+i*86;c.E(x0+90,y,11,ORANGE,q);c.T(x0+130,y,s,900,56,INK,q,'lm')
    q=P(t,3.6);c.L([(x0+50,655),(x1-50,655)],INK,.7*a,4);c.T(x0+60,745,'합계',900,60,INK,q,'lm');pop(c,x1-60,745,'380만 원',118,(176,84,30),t,3.6,'rm')
def g88(c,t,b):
    c.head(t,'늦게 보내는 일이 쌓이면')
    for i,(l,at) in enumerate([(['출고 지연·','판매자 취소'],.2),(['판매자 점수','하락'],1.5),(['판매 제한','가능'],4.0)]):
        a=P(t,at);x=150+i*550;y=330+i*120;col=[BLUE,ORANGE,RED][i];dy=(1-a)*30;c.R(x,y+dy,x+520,855,col,.18*a,20,col,.85*a,3)
        for j,s in enumerate(l):c.T(x+260,(y+855)/2-38+j*76+dy,s,900,64,WHITE,a)
        if i:c.L([(x-28,y-70),(x+40,y-70),(x+40,y-34)],WHITE,a,7);c.G([(x+18,y-38),(x+62,y-38),(x+40,y-8)],WHITE,a)
def g92(c,t,b):
    c.head(t,'같은 상품, 여러 판매자');q=P(t,1.2,1.3);a=P(t,.1);c.R(460,320,1460,730,WHITE,.07*q,30,WHITE,.7*q,4);s=P(t,2.9,.6)
    F0=[(190,400),(330,800),(200,620),(1700,390),(1590,800),(1740,620),(620,820)]
    T0=[(560+i*(800/6),690) for i in range(7)]
    for i in range(7):
        if i==3:continue
        x=F0[i][0]+(T0[i][0]-F0[i][0])*q;y=F0[i][1]+(T0[i][1]-F0[i][1])*q;person(c,x,y,120,BLUE,a*(1-.55*s))
    x=1300+(960-1300)*q;y=300+(690-300)*q;y=y+(600-y)*s if q>=1 else y;person(c,x if q<1 else 960,y,120+130*s,tuple(int(BLUE[k]*(1-s)+GOLD[k]*s) for k in range(3)),a)
    c.T(W/2,805,'가격·배송 조건이 가장 좋은 한 사람',900,66,GOLD,P(t,2.9))
def g95(c,t,b):
    c.head(t,'같은 과자, 온라인 가격','가정');f=max(0,min(1,(t-1.5)/.35));g=P(t,1.85,.4);card(c,410,350,1510,740,P(t,.1));cy=545
    def fold(s,col,k):
        if k<=.02:return
        z=Image.new('L',(1100*K,340*K));ImageDraw.Draw(z).text((550*K,170*K),s,font=F(900,220),fill=255,anchor='mm');hh=max(1,int(340*K*k));z=z.resize((1100*K,hh));c.im.paste(Image.new('RGB',z.size,col),(410*K,int(cy*K)-hh//2),z)
    if t<1.85:fold('18,900원',WHITE,1-f) if f>0 else c.T(W/2,cy,'18,900원',900,220,WHITE,P(t,.1,.4))
    else:fold('13,900원',ORANGE,g) if g<1 else c.T(W/2,cy,'13,900원',900,220,ORANGE)
def g101(c,t,b):
    small(c,t,'같은 과자를 13,900원에 팔 때 / 가정')
    for x,h,v,r,at,col in((150,'할인 때 산 과자','7,990','약 1,090원',.1,GREEN),(980,'할인 끝난 뒤 산 과자','9,990','약 −910원',.6,RED)):
        a=P(t,at);card(c,x,240,x+790,855,a,col,.08,.6);c.T(x+395,300,h,900,56,col,a)
        for i,(l,n) in enumerate([('판매','13,900'),('매장에서 산 돈','− '+v),('수수료','− 약 1,620'),('택배·포장','− 3,200')]):y=385+i*78;c.T(x+60,y,l,700,46,SUB,a,'lm');c.T(x+730,y,n,900,54,WHITE,a,'rm')
        c.L([(x+50,672),(x+740,672)],WHITE,.5*a,3);pop(c,x+395,765,r,112,col,t,1.2 if x<900 else 2.0)
def g105(c,t,b):
    a=P(t,.1);dy=(1-a)*-60;c.R(310,250+dy,1610,715+dy,PAPER,a,44);c.E(420,350+dy,46,ORANGE,a);c.R(392,332+dy,448,370+dy,PAPER,a,6);c.R(392,341+dy,448,350+dy,ORANGE,a);c.T(490,350+dy,'카드 결제 알림',900,50,MUT,a,'lm')
    c.T(W/2,455+dy,'내일 결제',900,72,INK,P(t,.6));pop(c,W/2,588,'460만 원',150,(186,60,46),t,1.9);c.T(W/2,790,'4월에 매장에서 산 물건 대금, 결제일 매달 14일 / 가정',500,42,SUB,P(t,.8))
def g107(c,t,b):
    c.head(t,'나가는 날과 들어오는 날','한 주씩 정산받는 방식 / 가정')
    def band(y,col,pts,at,ln):
        q=P(t,at,ln);c.R(200,y-9,1700,y+9,col,.2*P(t,at),9);c.R(200,y-9,200+1500*pts[-1][0]*q,y+9,col,1,9)
        for u,l1,l2,z in pts:
            a=P(t,z);x=200+1500*u;c.E(x,y,24*a,col);m='lm' if u==0 else('rm' if u==1 else 'mm');X=x-24 if u==0 else(x+24 if u==1 else x);c.T(X,y-68,l1,900,56,WHITE,a,m)
            if l2:c.T(X,y+64,l2,700,42,SUB,a,m)
    band(460,ORANGE,[(0,'산 날','카드로 결제',.3),(.5,'결제일 14일','한 번에 빠져나감',1.4)],.4,1.2)
    band(720,GREEN,[(0,'판 날','구매 확정',2.0),(.5,'70%','영업일 15일 뒤',3.0),(1,'30%','다음다음 달 초',3.9)],2.1,1.8)
def bx(c,x,yb,w,h,col,l,v,a,vc=INK):
    c.R(x,yb-h*a,x+w,yb,col,.92,6);c.T(x+w/2,yb+40,l,700,44,SUB,min(1,a*2));c.T(x+w/2,yb-h-38,v,900,60,vc,1 if a>=.995 else 0)
def g133(c,t,b):
    c.head(t,'월 수입','단위 만 원 / 가정');k=390/95;s=P(t,b[1]+.2,.8);sh=-0
    w,g=(200,130);x0=(W-4*w-3*g)/2;x0=x0+(150-x0)*s;w=200-50*s;g=130-80*s;c.L([(x0-20,795),(x0+4*w+3*g+20,795)],WHITE,.6,3)
    for i,(m,v,at) in enumerate([('4월',95,.1),('5월',70,.5),('6월',60,1.8),('7월',55,2.9)]):bx(c,x0+i*(w+g),793,w,v*k,GOLD if i>1 else BLUE,m,str(v),P(t,at,.6),GOLD if i>1 else WHITE)
    if s>0:
        a=P(t,b[1]+.6);q=P(t,b[1]+2.8,1.6);X0,X1=1130,1690;c.T(1410,372,'상자 하나',900,56,WHITE,a);c.R(X0,420,X1,760,(196,150,96),a,10);c.R(X0,420,X1,440,(222,178,122),a);h=130-85*q
        c.R(X0+20,740-h,X1-20,740,GOLD,a,8);c.T(1410,(440+740-h)/2,'가격에서 빠지는 돈',900,50,INK,a);c.T(1410,820,'남는 몫',900,56,GOLD,a)
def g137(c,t,b):
    a=P(t,.05);c.R(150,190,1770,470,(66,82,112),.8*a,16);c.R(150,452,1770,476,(120,134,160),a)
    for i in range(9):carton(c,190+i*174,300,128,a)
    c.R(800,490,1120,610,(248,240,214),a,10);c.L([(860,476),(860,492)],SUB,a,4);c.L([(1060,476),(1060,492)],SUB,a,4);c.T(960,548,'같은 가격',900,60,INK,a)
    for i,j in enumerate([3,1,5,2,4,0,6]):q=P(t,.35+i*.42,.45);cart(c,282+j*230+(1-q)*160,850,180,q)
def g150(c,t,b):
    c.head(t,'상자 하나가 깨지면','상자 하나에 2,700원 남을 때 열 상자 몫 / 가정');a=P(t,.3);carton(c,210,450,300,a);q=P(t,.9,.25)
    c.L([(250,450),(300,520),(270,560),(350,640),(320,666)],(74,44,20),q,9);c.L([(300,520),(370,500),(420,560)],(74,44,20),q,7);c.G([(470,560),(510,530),(510,640),(480,666),(440,640)],(74,44,20),q)
    c.T(690,540,'=',900,130,WHITE,P(t,1.4))
    for i in range(10):z=P(t,1.6+i*.13,.3);carton(c,800+(i%5)*195,400+(i//5)*160,125,z*(1-.55*P(t,3.4,.6)))
    c.T(W/2,738,'물건 약 21,000 + 왕복 택배비 약 6,000',700,48,SUB,P(t,2.9));pop(c,W/2,826,'약 27,000원 손실',86,RED,t,3.5)
def g171(c,t,b):
    small(c,t,'가정')
    for i,(n,at) in enumerate([('통조림',.2),('기름',.9),('견과',1.8)]):
        a=P(t,at);x=150+i*550;card(c,x,240,x+520,590,a);X=x+260
        if i==0:
            for q in(-95,95):c.R(X+q-78,310,X+q+78,470,(176,188,204),a,14);c.R(X+q-78,345,X+q+78,435,ORANGE,a);c.E(X+q,390,24,PAPER,a);c.L([(X+q-70,322),(X+q+70,322)],(120,134,156),a,4)
        if i==1:
            for q in(-75,75):c.R(X+q-20,280,X+q+20,325,(196,150,96),a,6);c.R(X+q-52,322,X+q+52,475,(232,196,84),a,24);c.R(X+q-52,372,X+q+52,432,PAPER,a)
        if i==2:
            c.R(X-120,300,X+120,475,(150,112,74),a,16);c.R(X-94,325,X+94,450,(96,68,42),a,10)
            for r in range(3):
                for k in range(5):c.E(X-72+k*36,350+r*37,14,[(222,178,122),(196,140,84),(236,206,158)][(r+k)%3],a)
        c.T(X,540,n,900,56,WHITE,a)
    pop(c,W/2,735,'200만 원어치',160,GOLD,t,2.8)
def g181(c,t,b):
    small(c,t,'가정');c.T(W/2,320,'9월 매출',900,84,WHITE,P(t,.1));pop(c,W/2,510,'1,400만 원',210,GOLD,t,1.0);q=P(t,3.1);c.R(W/2-300,670,W/2+300,800,GOLD,.18*q,30,GOLD,q,4);c.T(W/2,733,'1년 중 최고',900,76,GOLD,q)
def g197(c,t,b):
    c.head(t,'월 수입','단위 만 원 / 가정');z=640;k=5.2;V=[('8월',45,.1),('9월',35,.4),('10월',-20,1.3)];X=[380,890,1400];c.L([(200,z),(1720,z)],WHITE,.65,4);c.T(180,z,'0',900,48,SUB,1,'rm')
    q=P(t,.4,.5);p=[(X[i],z-v*k) for i,(_,v,_) in enumerate(V)];c.L([p[0],(p[0][0]+510*q,p[0][1]+(p[1][1]-p[0][1])*q)],BLUE,1,9);q=P(t,1.2,.7)
    if q>0:c.L([p[1],(p[1][0]+510*q,p[1][1]+(p[2][1]-p[1][1])*q)],RED,1,9)
    for i,(m,v,at) in enumerate(V):
        a=P(t,at if i<2 else 1.9);r=i==2;c.E(*p[i],(34 if r else 20)*a,RED if r else BLUE);c.T(X[i],z+190,m,700,46,SUB,P(t,.1));c.T(p[i][0]+(70 if r else 0),p[i][1]+(8 if r else -70),'−20' if r else str(v),900,130 if r else 76,RED if r else WHITE,a,'lm' if r else 'mm')
def g206(c,t,b):
    small(c,t,'가정');c.T(W/2,280,'올린 물건 93가지',900,76,WHITE,P(t,.05));ON=[3,11,20,27,36,46,55,70,84];w=1620/31;s=P(t,1.1,.6)
    for i in range(93):
        x=150+(i%31)*w;y=390+(i//31)*84;on=i in ON;a=P(t,.05+(i%31)*.015,.3);c.R(x,y,x+w-8,y+72,BLUE,a*(1-s*.9),7,BLUE,.35*a,2)
        if on:c.R(x,y,x+w-8,y+72,GOLD,s,7)
    pop(c,W/2,755,'꾸준히 남긴 물건 9가지',100,GOLD,t,1.7)
def g228(c,t,b):
    small(c,t,'두 달 매출 2,400만 원 / 가정');a=P(t,.1);c.R(360,240,1560,590,PAPER,a,20);c.R(360,240,1560,262,(108,140,120),a,8);c.L([(400,428),(1520,428)],MUT,.35*a,3)
    for i,(m,v,at) in enumerate([('11월','130만 원',.4),('12월','155만 원',1.2)]):q=P(t,at);y=348+i*158;c.T(440,y,m,900,68,MUT,q,'lm');c.T(1480,y,v,900,92,INK,q,'rm')
    q=P(t,2.9);c.G([(W/2-36,612),(W/2+36,612),(W/2,646)],WHITE,q);pop(c,W/2,755,'285만 원',180,GOLD,t,3.0)
MV=[350,350,620,680,1000,1000,1000,1100,1400,1100,1100,1300]
def g233(c,t,b):
    c.head(t,'월별 매출','단위 만 원 / 가정');b0=800;k=350/1400;c.L([(150,b0),(1770,b0)],WHITE,.6,3);c.L([(150,b0-1000*k),(1770,b0-1000*k)],WHITE,.13,2)
    for i,v in enumerate(MV):
        a=P(t,.1+i*.12,.5);x=163+i*135;c.R(x,b0-v*k*a,x+108,b0,GOLD if v==1400 else BLUE,.92,6);c.T(x+54,b0-v*k-28,f'{v:,}',900,42,WHITE,1 if a>=.99 else 0);c.T(x+54,b0+36,f'{i+1}월',700,38,SUB,P(t,.05))
    q=P(t,2.4);c.R(160,345,670,520,(30,44,72),q,20,GOLD,q,4);c.T(415,385,'모두',700,44,SUB,q);pop(c,415,456,'1억 1,000만 원',66,GOLD,t,2.4)
def g238(c,t,b):
    c.head(t,'1년 매출에서 빠지는 돈','가정');k=1620/11000;w=7360*k;s=P(t,1.2,.7);z=P(t,b[1]+.1,.6);y=460-90*z;h=170-70*z;x=150;R0=x+1620
    c.T(x,y-44,'1년 매출 1억 1,000만',900,50,WHITE,P(t,.2)*(1-z),'lm');c.R(x,y,x+1620*P(t,.1,.6),y+h,GOLD,.95,8)
    if s>0:
        dy=26*s;c.R(x,y-2,x+w,y+h+2,(20,32,55),1);c.R(x,y+dy*(1-z),x+w,y+dy*(1-z)+h,GREY,.6,8);c.T(x+w/2,y+dy*(1-z)+h/2,'물건 매입  − 7,360만',900,76-20*z,WHITE,s);c.T((x+w+R0)/2,y+h/2,'3,640만',900,72-18*z,INK,s)
    if z>0:
        Y,H2=555,150;k2=1620/3640;c.G([(x+w,y+h+4),(R0,y+h+4),(R0,Y-4),(x,Y-4)],GOLD,.13*z);c.R(x,Y,R0,Y+H2,GOLD,.95*z,8);X=x
        for n,v,l,col,at in(('판매 수수료',1264,'− 1,264만',ORANGE,.5),('서버',66,'',GREY,.8),('택배·포장',920,'− 920만',BLUE,1.1)):
            a=P(t,b[1]+at);W2=v*k2;c.R(X,Y,X+W2,Y+H2,col,a)
            if l:c.T(X+W2/2,Y+48,n,900,44,INK,a);c.T(X+W2/2,Y+106,l,900,48,INK,a)
            else:c.L([(X+W2/2,Y+H2+6),(X+W2/2,Y+H2+40)],SUB,a,4);c.T(X+W2/2,Y+H2+74,'쿠팡 서버 이용료 − 66만 (월 5만 5천 원)',700,42,SUB,a)
            X+=W2
        q=P(t,b[1]+2.4);c.T((X+R0)/2,Y+48,'남은 부분',900,44,INK,q);c.T((X+R0)/2,Y+106,'1,390만',900,56,INK,q)
def g242(c,t,b):
    small(c,t,'세금 몫을 뺀 뒤 / 가정');s=P(t,b[1]+.1,.6);c.T(W/2,330-20*s,'서연 씨의 연 수입',900,72,WHITE,P(t,.1)*(1-s));y=520-215*s;q=P(t,1.5,.4);c.T(W/2,y,'800만 원' if s<=0 else '연 수입 800만 원',900,(230-130*s)*(.8+.2*q),GOLD,q)
    for i in range(12):a=P(t,b[1]+.5+i*.07,.3);x=150+i*136;c.R(x,420,x+124,550,GOLD,.22*a,12,GOLD,.9*a,3);c.T(x+62,484,f'{i+1}월',900,46,WHITE,a)
    a=P(t,b[1]+1.8);c.T(W/2-60,720,'800만 ÷ 12  =',900,80,SUB,a,'rm');pop(c,W/2-20,715,'약 67만 원',150,GOLD,t,b[1]+2.3,'lm')
def g250(c,t,b):
    c.head(t,'이그제큐티브 회원','부가세·할인·일부 상품 제외, 현금이 아닌 매장 사용')
    for x,x1,l,v,z,at,col in((150,690,'연회비','8만 6천 원',92,.4,WHITE),(790,1770,'돌려받는 적립','구매액의 2%',150,3.6,GOLD)):
        a=P(t,at);dy=(1-a)*30;card(c,x,380+dy,x1,800+dy,a,col,.09,.6);m=(x+x1)/2;c.T(m,460+dy,l,900,56,SUB,a);pop(c,m,585 if x==790 else 620,v,z,col,t,at+.1)
        if x==790:c.T(m,732,'한 해 최대 120만 원',900,60,WHITE,P(t,5.0))
    arrow(c,702,780,590,WHITE,P(t,3.6))
def g253(c,t,b):
    c.head(t,'2027년에 바뀌는 것');y=400;c.R(150,y-7,150+1620*P(t,.1,.7),y+7,(92,112,146),1,7);l3=P(t,2.8);l1=P(t,b[1]+1.4)
    for i,(d,L,lit) in enumerate([('2027년 초',['남편의 2026년분','연말정산에서','배우자 공제 150만 원','빠짐'],l1),('2027년 7월',['일반과세자로','바뀜'],0),('2027년 하반기',['건강보험','피부양자에서 빠져','보험료 따로'],l3)]):
        a=P(t,.2+i*.25);x=150+i*550;m=x+260;v=a*(.38+.62*lit);col=tuple(int(SUB[k]*(1-lit)+GOLD[k]*lit) for k in range(3));c.E(m,y,22+8*lit,(30,46,76));c.E(m,y,18+8*lit,col,v);c.T(m,y-62,f'{"①②③"[i]} {d}',900,54,col,v)
        c.R(x,455,x+520,850,col,(.04+.12*lit)*a,22,col,(.25+.7*lit)*a,2+2*lit);n=len(L)
        for j,s in enumerate(L):c.T(m,652+(j-(n-1)/2)*76,s,900,48,WHITE,v)
def chk(c,y,n,a1,b1,a):
    x=150-(1-a)*40;c.R(x,y,x+1620,y+230,WHITE,.08*a,24,WHITE,.35*a,2);c.E(x+130,y+115,58,GOLD,a);c.T(x+130,y+112,str(n),900,72,(24,34,56),a);c.T(x+240,y+80,a1,900,66,WHITE,a,'lm');c.T(x+240,y+165,b1,700,46,SUB,a,'lm')
def g277(c,t,b):c.head(t,'시작 전에 적어 볼 것');chk(c,330,1,'상자 하나에 끝까지 남는 돈','수수료·택배비·세금까지 뺀 뒤',P(t,.9));chk(c,590,2,'결제일을 버틸 여윳돈','판 돈이 늦게 들어와도 넘길 수 있는지',P(t,b[1]+.4))
ST={21:[21],23:[23,24,25],33:[33,34],133:[133,134],238:[238,239],242:[242,243],253:[253,254],277:[277,278]}
ALL=[21,23,33,37,49,53,70,74,88,92,95,101,105,107,133,137,150,171,181,197,206,228,233,238,242,250,253,277]
if os.path.exists('timeline.json'):_t={c['no']:c['end']-c['start'] for c in json.load(open('timeline.json'))['lines']}
else:_t={c['no']:c['dur']+.5 for c in json.load(open('clips.json'))}
def steps(n):
    b=[0];[b.append(b[-1]+_t[x]) for x in ST.get(n,[n])];return b
B={n:steps(n) for n in ALL}
def frame(n,t):c=C();globals()[f'g{n}'](c,t,B[n]);return c.im.resize((W,H),Image.BOX)
def mk(n):
    N=round((B[n][-1]+.5)*FPS);p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv',f'gfx/G{ALL.index(n)+1:02d}_{n:03d}.mp4'],stdin=subprocess.PIPE)
    for k in range(N):p.stdin.write(frame(n,k/FPS).tobytes())
    p.stdin.close();return n,N,p.wait()
def last(x):
    n,i=x;frame(n,B[n][i+1]-.05).save(f'gfx/{n:03d}_{i+1}.png')
if __name__=='__main__':
    a=sys.argv[1:];L='--last' in a;ns=[int(x) for x in a if x.isdigit()] or ALL
    J=[(n,i) for n in ns for i in range(len(B[n])-1)] if L else ns
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(last if L else mk,J):r and print(r,flush=True)
    if L:
        for q in range(0,len(J),6):
            O=Image.new('RGB',(1930,1640))
            for i,(n,s) in enumerate(J[q:q+6]):O.paste(Image.open(f'gfx/{n:03d}_{s+1}.png').resize((960,540),3),(i%2*970,i//2*550))
            O.save(f'z{q//6}.png')
