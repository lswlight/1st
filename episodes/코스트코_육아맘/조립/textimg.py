"""그림에 글 써 넣기(크레딧 0) → build/img/번호.png. 항상 fin.best 원본에서 다시 만든다. ep12에서 실행: python3 build/textimg.py [번호…]"""
import cv2,numpy as np,os,sys,math
sys.path.insert(0,'.')
from PIL import Image,ImageDraw,ImageFont
from fin import best
FD=os.path.expanduser('~/.cache/slide-video/fonts')
KR=lambda w,s:ImageFont.truetype(f'{FD}/NotoSansKR-{w}.ttf',int(s))
GA=lambda s:ImageFont.truetype(f'{FD}/Gaegu.ttf',int(s))
INK=(48,52,62);PENC=(44,52,92);RED=(200,55,50);SUB=(112,118,130)
K=2
def put(im,quad,size,draw,op=.94,mask=False):
    w,h=size;c=Image.new('RGBA',(int(w*K),int(h*K)),INK+(0,));draw(ImageDraw.Draw(c))
    a=np.array(c).astype(np.float32);a[...,:3]*=a[...,3:]/255
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[w*K,0],[w*K,h*K],[0,h*K]]),np.float32(quad))
    o=cv2.warpPerspective(a,M,(im.shape[1],im.shape[0]),flags=cv2.INTER_AREA);al=o[...,3:]/255*op;rgb=o[...,:3]*op
    if mask:
        m=((im.min(2)>178)&(im.max(2)-im.min(2)<48)).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9)));m=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3))).astype(np.float32),(3,3),0)[...,None];al=al*m;rgb=rgb*m
    return im*(1-al)+rgb
def L(k):return np.array(Image.open(best(k)).convert('RGB')).astype(np.float32)
def S(k,im):Image.fromarray(np.clip(im,0,255).astype(np.uint8)).save(f'build/img/{k}.png')
def T(d,x,y,s,f,c=INK,a='mm'):d.text((x*K,y*K),s,font=f,fill=c+(255,),anchor=a)
def one(im,quad,size,s,fs,c=INK,w=700,hand=False,**kw):
    f=(GA(fs*K) if hand else KR(w,fs*K));n=s.split('\n')
    def g(d):
        for i,t in enumerate(n):T(d,size[0]/2,size[1]/2+(i-(len(n)-1)/2)*fs*1.22,t,f,c)
    return put(im,quad,size,g,**kw)
def ln(im,p0,p1,h,down,s,al='l',c=PENC,fs=None,**kw):
    """p0→p1 밑줄 위에 높이 h로 손글씨. down=(가로,세로1) 종이 아래 방향"""
    W=math.hypot(p1[0]-p0[0],p1[1]-p0[1]);H=h;up=(down*h,h)
    q=[(p0[0]-up[0],p0[1]-up[1]),(p1[0]-up[0],p1[1]-up[1]),p1,p0]
    x={'l':0,'r':W,'c':W/2}[al];f=GA((fs or h*1.05)*K)
    return put(im,q,(W,H),lambda d:d.text((x*K,H*K*.97),s,font=f,fill=c+(255,),anchor={'l':'ls','r':'rs','c':'ms'}[al],stroke_width=1,stroke_fill=c+(255,)),mask=True,**kw)
def bil(q,u,v):
    a,b,c,d=[np.array(p,float) for p in q];return (a*(1-u)+b*u)*(1-v)+(d*(1-u)+c*u)*v
def cell(im,q,xs,ys,i,j,s,fx,fy,fs,c=INK,hand=False,w=700):
    """격자 칸(i열 j행) 안 (fx,fy) 자리에 글"""
    Q=[bil(q,xs[i+a],ys[j+b]) for a,b in((0,0),(1,0),(1,1),(0,1))];W=np.hypot(*(Q[1]-Q[0]));H=np.hypot(*(Q[3]-Q[0]))
    f=(GA if hand else lambda z:KR(w,z))(fs*K)
    def g(d):
        for n,t in enumerate(s.split('\n')):d.text((W*fx*K,(H*fy+n*fs*1.0)*K),t,font=f,fill=c+(255,),anchor='mm',stroke_width=1 if hand else 0,stroke_fill=c+(255,))
    return put(im,Q,(W,H),g,mask=True)
F={}
def R(f):F[f.__name__[1:]]=f;return f
@R
def p007():return one(L('007'),[(1192,1052),(1578,982),(1592,1058),(1212,1130)],(388,78),'폐업 신고',46,(255,255,255))
@R
def p096():
    im=one(L('096'),[(1176,570),(1512,570),(1512,693),(1176,693)],(336,123),'13,900원',66,INK,900)
    return one(im,[(1137,1012),(1405,1012),(1405,1100),(1137,1100)],(268,88),'가격 저장',44,(255,255,255))
@R
def p032():
    im=L('032')
    def g(d):
        T(d,150,115,'새 주문',KR(900,40*K));T(d,150,190,'과자 한 상자',KR(500,34*K));T(d,150,265,'18,900원',KR(900,54*K),(30,90,170));d.line([(16*K,335*K),(284*K,335*K)],fill=(200,205,214,255),width=2*K)
    im=put(im,[(1012,494),(1303,436),(1500,1072),(1222,1142)],(300,680),g)
    return one(im,[(1198,1072),(1457,1008),(1475,1063),(1222,1133)],(266,64),'판매 수수료 · 배송비',26,(84,92,108))
@R
def p087():return one(L('087'),[(1112,1142),(1575,1142),(1575,1242),(1112,1242)],(463,100),'죄송합니다.',50)
@R
def p056():
    im=L('056')
    for q,s in(([(1668,494),(1860,522),(1833,618),(1640,588)],'이거 유통기한\n언제까지예요?'),([(1685,626),(1880,655),(1850,750),(1660,712)],'확인해서\n알려 드릴게요'),([(1588,732),(1782,765),(1752,862),(1560,825)],'유통기한이\n언제까지인가요?'),([(1610,868),(1795,905),(1770,980),(1583,935)],'확인해 볼게요')):im=one(im,q,(196,98),s,26)
    return im
@R
def p083():
    im=L('083');a=np.array([(712,425),(1040,370),(1045,400),(718,457)],float);b=np.array([(900,1128),(1212,1047),(1222,1080),(905,1157)],float)
    for i in range(17):im=one(im,a+(b-a)*i/16,(330,32),'출고 지연',23,(150,30,30))
    return im
@R
def p140():return one(L('140'),[(695,1190),(878,1145),(905,1228),(722,1275)],(189,86),'수강 신청',40,(255,255,255),900)
@R
def p165():
    im=L('165')
    for q,s in(([(1090,660),(1265,642),(1285,728),(1112,750)],'과자'),([(1115,765),(1290,745),(1312,832),(1140,857)],'소스'),([(1142,870),(1318,847),(1340,935),(1165,962)],'생활용품')):
        im=put(im,q,(176,90),lambda d:(T(d,88,29,'새 주문',KR(900,30*K),(30,90,170)),T(d,88,65,s,KR(500,24*K))))
    return im
@R
def p223():return one(L('223'),[(1437,570),(1620,585),(1555,918),(1382,900)],(184,334),'아기가 아파서\n며칠째 장을\n못 봤어요.\n꼼꼼하게\n싸 주셔서\n감사합니다.',28)
@R
def p077():return put(L('077'),[(1285,598),(1415,570),(1458,742),(1340,772)],(128,176),lambda d:(T(d,64,80,'39.0',KR(900,54*K),(70,40,20)),T(d,64,132,'℃',KR(700,32*K),(70,40,20))))
@R
def p086():return one(L('086'),[(1265,580),(1712,742),(1505,922),(1040,738)],(475,270),'선물이라\n급하다고 했는데\n연락도 없네요.',52)
@R
def p104():return one(L('104'),[(975,910),(1252,778),(1358,845),(1077,982)],(306,126),'카드 결제 안내',38)
@R
def p017():
    def g(d):
        T(d,145,45,'사업자등록 신청',KR(900,31*K))
        for i,(a,b) in enumerate([('이름','한서연'),('업종','소매업'),('파는 곳','온라인')]):
            y=105+i*50;T(d,22,y,a,KR(500,24*K),SUB,'lm');T(d,268,y,b,KR(700,24*K),INK,'rm');d.line([(18*K,(y+24)*K),(272*K,(y+24)*K)],fill=(200,205,214,255),width=2*K)
    return put(L('017'),[(1168,742),(1430,714),(1474,945),(1210,988)],(290,250),g)
def year(k,q,title,fs,f100,c100,fx=.5,fy=.24,special={}):
    im=L(k);xs=[0,.25,.5,.75,1];ys=[0,1/3,2/3,1]
    im=one(im,title,(np.hypot(*np.subtract(title[1],title[0])),np.hypot(*np.subtract(title[3],title[0]))),'2026년',fs*1.35,INK,900,mask=True)
    for n in range(12):
        if n+1 in special and not special[n+1]:continue
        u,v=special.get(n+1,(fx,fy));im=cell(im,q,xs,ys,n%4,n//4,f'{n+1}월',u,v,fs)
    W=f100*2.4;H=f100*1.2;x,y=c100
    return put(im,[(x-W/2,y-H/2),(x+W/2,y-H/2),(x+W/2,y+H/2),(x-W/2,y+H/2)],(W,H),lambda d:d.text((W*K/2,H*K/2),'100',font=GA(f100*K),fill=RED+(255,),anchor='mm',stroke_width=int(f100/28),stroke_fill=RED+(255,)),mask=True)
@R
def p072():return year('072',[(562,348),(1632,378),(1643,1065),(582,1140)],[(840,190),(1400,212),(1400,342),(840,320)],58,130,(722,768),special={9:(.3,.3),10:None,11:(.68,.28)})
@R
def p120():return year('120',[(1496,506),(1935,493),(1934,748),(1494,749)],[(1600,440),(1830,433),(1830,486),(1600,493)],24,44,(1549,640),fy=.27)
@R
def p230():return year('230',[(1594,561),(2120,548),(2115,880),(1591,874)],[(1730,482),(1990,474),(1990,532),(1730,540)],28,66,(1660,734),fy=.25,special={9:(.5,.42),10:(.5,.42),11:(.5,.42),12:(.5,.42)})
@R
def p231():return year('231',[(760,471),(1930,470),(1930,1138),(760,1138)],[(1050,330),(1640,330),(1640,450),(1050,450)],56,96,(905,822),special={12:(.225,.13)})
def month(k,q,xs,title,ttl,off,days,fs,red,notes,nf,ny=.62):
    im=L(k);ys=[i/5 for i in range(6)];h=np.hypot(*np.subtract(title[3],title[0]));w=np.hypot(*np.subtract(title[1],title[0]))
    im=one(im,title,(w,h),ttl,h*.62,INK,900,mask=True)
    for i,s in enumerate('월화수목금토일'):
        c=bil(q,(xs[i]+xs[i+1])/2,0);z=fs*.88;up=z*.72;s0=bil(q,0,0);s1=bil(q,1,0);sl=(s1[1]-s0[1])/(s1[0]-s0[0]);W=z*1.6;H=z*1.4
        im=one(im,[(c[0]+a*W/2,c[1]-up+a*W/2*sl+b*H/2) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))],(W,H),s,z,RED if i==6 else SUB,mask=True)
    for n in range(1,days+1):
        i,j=(off+n-1)%7,(off+n-1)//7;im=cell(im,q,xs,ys,i,j,str(n),.24,.24,fs,RED if i==6 or n in red else INK)
        if n in notes:im=cell(im,q,xs,ys,i,j,notes[n],.52,ny,nf,PENC,True)
    return im
X7=[0,.136,.274,.413,.557,.701,.848,1];U7=[i/7 for i in range(8)]
@R
def p157():
    n={d:'장보기' for d in(4,11,18,25)};n.update({d:'택배' for d in(5,12,19,26)})
    return month('157',[(1160,498),(2130,480),(2115,1150),(1143,1122)],X7,[(1420,335),(1870,325),(1870,440),(1420,450)],'2026년 7월',2,31,28,{17},n,46,.66)
@R
def p182():return month('182',[(1550,536),(2155,494),(2142,1050),(1542,1006)],[0,.128,.259,.393,.528,.664,.838,1] if 0 else [0,.127,.258,.392,.535,.682,.838,1],[(1650,440),(2060,406),(2060,474),(1650,508)],'2026년 9월',1,30,22,{24,25,26},{21:'택배\n마감',25:'추석'},30,.5)
@R
def p196():return month('196',[(1422,528),(2084,503),(2074,960),(1413,937)],[0,.132,.268,.407,.549,.695,.846,1],[(1540,432),(1990,411),(1990,469),(1540,490)],'2026년 10월',3,31,22,{3,5,9},{14:'카드'},36,.66)
@R
def p286():return month('286',[(747,440),(1942,438),(1945,1230),(750,1234)],[0,.143,.286,.429,.57,.714,.857,1],[(1050,265),(1640,265),(1640,385),(1050,385)],'2027년 1월',4,31,36,{1},{d:'소풍' for d in(2,9,16,23,30)},74,.64)
IT=['과자','소스','세제','견과','휴지','커피']
@R
def p205():
    im=L('205');P=['13,900','16,500','24,900','22,900','19,900','26,900'];M=['1,090','1,900','3,100','2,700','2,100','3,400']
    im=ln(im,(660,516),(870,460),50,.28,'물건',c=INK);im=ln(im,(930,440),(1160,418),50,.28,'판매 가격',c=INK)
    im=ln(im,(1420,404),(1760,372),50,.4,'끝까지 남은 돈',c=INK)
    for r in range(1,7):
        x,y=20*r,70*r;im=ln(im,(660+x,516+y),(870+x,460+y),50,.28,IT[r-1]);im=ln(im,(930+x,440+y),(1130+x,416+y),50,.33,P[r-1],'r')
        k=6-r;im=ln(im,(1560-26*k,795-64*k),(1893-26*k,748-62*k),50,.4,M[r-1],'r',c=RED if 0 else PENC)
    return im
@R
def p215():
    im=L('215');P=['12,900','15,500','21,900','23,900','18,900','25,900','14,500','29,900','16,900']
    for r,s in enumerate(['과자','소스','견과','세제','휴지','커피','물티슈','올리브유','시리얼']):
        im=ln(im,(670+17*r,482+69*r),(900+17*r,428+69*r),52,.25,s);im=ln(im,(1440+21.5*r,350+67*r),(1690+20*r,322+66*r),52,.32,P[r]+'원','r')
    return im
@R
def p221():
    q=[(962,755),(1470,590),(1715,832),(1188,1048)]
    def g(d):T(d,40,62,'소비기한',GA(64*K),PENC,'lm');T(d,484,150,'2027년 6월 30일까지',GA(50*K),PENC,'rm')
    return put(L('221'),q,(560,370),g,mask=True)
@R
def p235():return one(L('235'),[(1665,1405),(1023,1405),(1057,1340),(1632,1340)],(610,66),'1억 1,000만 원',58,PENC,hand=True)
@R
def p237():
    im=L('237')
    for r,(a,b) in enumerate([('물건 매입','7,360만'),('판매 수수료','1,264만'),('서버 이용료','66만'),('택배, 포장','920만'),('반품, 파손','240만'),('회원권, 기름','150만'),('세금 몫','200만')]):
        y=582 if r==0 else 648+94.5*(r-1)
        im=ln(im,(965-5*r,y),(1345-5*r,y),46 if r==0 else 62,0,a);im=ln(im,(1420+2*r,y),(1675+(0 if r==0 else 40+2*r),y),46 if r==0 else 62,0,b,'r')
    return im
@R
def p249():return one(L('249'),[(1835,1398),(1500,1376),(1640,1262),(1945,1256)],(340,130),'7,360만',84,PENC,hand=True,mask=True)
@R
def p258():return one(L('258'),[(1052,728),(1445,610),(1597,806),(1190,950)],(415,250),'800만 원',110,PENC,hand=True)
@R
def p261():
    im=L('261');E=[(m,'찾은 돈' if m=='5월' else '넣은 돈',v) for m,v in (('1월','100,000'),('2월','100,000'),('3월','100,000'),('5월','2,500,000'),('6월','300,000'),('6월','400,000'),('7월','400,000'),('7월','500,000'),('8월','400,000'),('8월','500,000'))]  # 6~8월 합 250만(대본 123: 여름이 끝날 무렵까지)
    def row(im,A,B,cA,cC,down,t,h,k):
        sl=(B[1]-A[1])/(B[0]-A[0]);y=lambda x:A[1]+(x-A[0])*sl-10
        seg=lambda x0,x1:((x0,y(x0)),(x1,y(x1)))
        im=ln(im,*seg(A[0]+8,cA-6),h,down,t[0],'c',c=INK);im=ln(im,*seg(cC+14,cC+122),h,down,t[1],c=INK);return ln(im,*seg(cC+122,B[0]-24),h,down,t[2],'r',c=RED if k==3 else INK)
    im=row(im,(492,563),(988,494),598,656,.29,('날짜','내용','금액'),30,9)
    for r in range(7):
        A=(508+16*r,618+56*r) if r<6 else (601,955);B=(1000+15.6*r,544+51.5*r);cA=598+16*(r+1);im=row(im,A,B,cA,cA+58,.29,E[r],34,r)
    for r,(A,B,a,c) in enumerate([((643,993),(1133,890),748,815),((675,1031),(1172,924),788,858),((714,1070),(1210,960),830,900)]):im=row(im,A,B,a,c,1.0,E[7+r],25,8)
    return im
@R
def p279():
    im=L('279').astype(np.uint8);m=np.zeros(im.shape[:2],np.uint8)
    for x0,y0,x1,y1 in((1512,500,1690,540),(1436,732,1590,772)):m[y0:y1,x0:x1]=(im[y0:y1,x0:x1].max(2)<215)
    im=cv2.inpaint(im,cv2.dilate(m,np.ones((9,9))),7,cv2.INPAINT_TELEA).astype(np.float32)
    im=one(im,[(1500,458),(2005,533),(1940,735),(1433,650)],(510,205),'1. 상자 하나에\n남는 돈',62,PENC,hand=True,mask=True)
    return one(im,[(1422,683),(1928,770),(1860,980),(1350,873)],(510,205),'2. 결제일을\n버틸 여윳돈',62,PENC,hand=True,mask=True)
def run(k):S(k,F[k]());return k
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as ex:print(*ex.map(run,sys.argv[1:] or F))
