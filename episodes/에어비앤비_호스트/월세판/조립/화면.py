"""그림 움직임 + 숫자판 + 자막 합성. python3 화면.py 시작프레임 끝프레임 나올파일 | --still 컷이름[@초] …"""
import sys,json,os,subprocess,functools,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
cv2.setNumThreads(1);A=os.environ.get('AIR','./작업/');W,H,FPS,XF=1920,1080,30,.35
J=json.load(open(A+'work/tl.json'));T=J['T'];IX={x['k']:i for i,x in enumerate(T)}
@functools.lru_cache(None)
def F(s,w=700):
    f=ImageFont.truetype(A+'fonts/KR.ttf',s);f.set_variation_by_axes([w]);return f
NAVY,GOLD,WHITE,RED,SOFT=(16,24,42),(246,200,92),(250,250,252),(255,122,104),(196,206,222);INK=(34,38,52);BLUE=(120,190,255);GREEN=(128,214,160)
ss=lambda x:(lambda v:v*v*(3-2*v))(max(0.,min(1.,x)))
# ---- 층: (나오는 초, 그림조각). 조각=(x,y,rgb,alpha)
def lay(fn):
    im=Image.new('RGBA',(W,H),(0,0,0,0));fn(ImageDraw.Draw(im));b=im.getbbox();c=np.asarray(im.crop(b)).astype(np.float32);return b,c[...,:3],c[...,3:]/255
def put(f,o,al,dy=0):
    if al<=0:return
    (x0,y0,x1,y1),c,a=o;y0+=dy;y1+=dy;r=f[y0:y1,x0:x1];q=a*al;f[y0:y1,x0:x1]=(r*(1-q)+c*q+.5).astype(np.uint8)
def chip(rows,y=56,z=46,x=None,w0=500):
    """위쪽 정보 상자. rows=[[(글,색),…],…]"""
    def fn(d):
        lw=[sum(d.textlength(t,font=F(z,800)) for t,_ in r) for r in rows];lh=int(z*1.45);w=max(lw)+84;h=lh*len(rows)+34;cx=x or W/2;x0=cx-w/2
        d.rounded_rectangle((x0,y,x0+w,y+h),22,fill=(*NAVY,232),outline=(255,255,255,80),width=2)
        for i,r in enumerate(rows):
            px=cx-lw[i]/2
            for t,c in r:d.text((px,y+17+lh*(i+.5)),t,font=F(z,800),fill=(*c,255),anchor='lm');px+=d.textlength(t,font=F(z,800))
    return lay(fn)
w=lambda t:(t,WHITE);g=lambda t:(t,GOLD);r=lambda t:(t,RED);s_=lambda t:(t,SOFT)
def txt(x,y,t,z,c,a='mm',wt=800,st=0,sc=(0,0,0)):return lay(lambda d:d.text((x,y),t,font=F(z,wt),fill=(*c,255),anchor=a,stroke_width=st,stroke_fill=(*sc,235)))
def many(L):return lay(lambda d:[d.text((x,y),t,font=F(z,wt),fill=(*c,255),anchor=a) for x,y,t,z,c,a,wt in L])
def big(a,b,col=RED,x=W/2):
    def fn(d):
        d.rounded_rectangle((x-500,60,x+500,320),30,fill=(*NAVY,236),outline=(255,255,255,90),width=3)
        d.text((x,122),a,font=F(44,700),fill=(*SOFT,255),anchor='mm');d.text((x,230),b,font=F(124,900),fill=(*col,255),anchor='mm')
    return lay(fn)
def sofar(name,v,tot):return chip([[w(name+' '),g(v)],[s_('지금까지 공사비 '),w(tot)]])
OV={
'i02':lambda:[(.5,chip([[w('리모델링 '),g('1,400만 원')]],z=56))],
'S001':lambda:[(.3,chip([[s_('이 이야기는 가상의 내용이고, 금액은 모두 가정입니다')],[s_('그림과 목소리는 AI로 만들었습니다')]],y=52,z=34,x=1260))],
'S003':lambda:[(1.0,chip([[w('투룸 월세 '),g('80만 원')]]))],
'S005':lambda:[(.2,many([(960,330,'원룸 월세',34,SOFT,'mm',700),(960,390,'70만 원',52,WHITE,'mm',900)])),(1.4,many([(960,520,'하루 요금',34,SOFT,'mm',700),(960,580,'10만 원',52,GOLD,'mm',900)]))],
'S014':lambda:[(.5,chip([[g('① '),w('단독주택  '),g('② '),w('층 분리  '),g('③ '),w('집주인 동의')]]))],
'S017':lambda:[(.5,chip([[w('서울 마포, 30년 넘은 2층 단독주택')]],z=42))],
'S023':lambda:[(.4,chip([[w('보증금 '),g('3,000만 원'),w('  ·  월세 '),g('130만 원')]]))],
'S024':lambda:[(.4,chip([[w('월세 80만 → 130만 원'),s_('  =  '),r('매달 +50만 원')]]))],
'S025':lambda:[(.5,chip([[r('원상회복'),w('  나갈 때 원래대로 돌려놓기')]]))],
'S026':lambda:[(.8,chip([[w('공사 예산 '),g('1,000만 원')]]))],
'S029':lambda:[(.8,sofar('욕실','450만 원','450만 원'))],
'S030':lambda:[(.6,sofar('이중창·단열','350만 원','800만 원'))],
'S031':lambda:[(1.0,sofar('도배·장판·페인트','250만 원','1,050만 원'))],
'S032':lambda:[(.4,chip([[w('방수·철거 '),g('200만'),w('  ·  전기 '),g('150만')]],x=1400)),(2.0,chip([[w('공사비 합계 '),r('1,400만 원'),s_('  (예산보다 400만 원 더)')]],y=182,x=1400,z=40))],
'S033':lambda:[(.6,chip([[w('월세 차액 50만 × 2달 = '),r('100만 원')]]))],
'S036':lambda:[(.8,chip([[w('가구·침구·소방·등록 '),g('약 339만 원')]]))],
'S039':lambda:[(.3,chip([[w('1박 '),g('10만 원')]],z=56))],
'S040':lambda:[(.3,big('공사 1,400 + 준비 339 + 월세 차액 100','−1,839만 원',x=560))],
'S047':lambda:[(.2,chip([[w('1월 '),g('8박'),w('  ·  2월 '),g('10박')]],z=54,x=1330))],
'S049':lambda:[(.2,chip([[w('3월 '),g('17박')]],z=54))],
'S050':lambda:[(.5,chip([[w('4월 '),g('22박'),w('  ·  남은 돈 '),g('144만 원')],[s_('수수료·비용·월세 차액을 뺀 금액')]]))],
'S057':lambda:[(.9,chip([[w('수수료 3% → '),r('15.5%')]],z=58,x=1420))],
'S062':lambda:[(.3,many([(960,395,'1박 요금',36,INK,'mm',700),(960,470,'100,000원',42,(150,156,170),'mm',700)])),(1.4,many([(960,545,'▼',34,(214,84,60),'mm',900),(960,625,'115,000원',52,(214,84,60),'mm',900)]))],
'S063':lambda:[(.8,chip([[w('7월 '),g('15박'),w('  ·  남은 돈 '),g('83만 원')]],x=1330))],
'S072':lambda:[(.2,many([(960,360,'예약 취소',44,INK,'mm',900),(960,440,'손님 예약을',34,INK,'mm',600),(960,488,'취소할까요?',34,INK,'mm',600)])),(.9,lay(lambda d:(d.rounded_rectangle((845,600,1075,680),20,fill=(214,72,58,255)),d.text((960,640),'취소하기',font=F(36,800),fill=(255,255,255,255),anchor='mm'))))],
'S076':lambda:[(.8,chip([[w('이미 들어간 공사비 '),r('1,400만 원')]]))],
'S078':lambda:[(.4,chip([[w('8월 '),g('11박'),w('  ·  남은 돈 '),r('18만 6,000원')],[s_('취소 수수료와 월세 차액까지 뺀 금액')]]))],
'S083':lambda:[(.6,chip([[w('욕실·이중창 공사비 '),r('돌려받지 못함')]]))],
'S084b':lambda:[(.2,chip([[w('9월 '),g('17박'),w('  ·  10월 '),g('22박')]],z=54))],
'S087':lambda:[(.3,chip([[w('1년 '),g('190박'),w('  ·  매출 '),g('2,041만 원')]],z=54))],
'S093':lambda:[(.3,chip([[w('남은 돈 '),('1,007만 원',GREEN)]],y=22,z=60,x=850))],
'S095':lambda:[(.9,big('1,007만 − 처음 들어간 돈 1,839만','−832만 원',x=560))],
'S096':lambda:[(.5,chip([[w('계약은 2년, 남은 기간 '),g('열 달')]],x=1330))],
}
# ---- 그래픽 단독 화면
def head(t):return txt(W/2,130,t,66,WHITE,wt=900)
def row(y,a,b,c=WHITE,z=60):return many([(420,y,a,z-6,SOFT,'lm',700),(1500,y,b,z,c,'rm',900)])
line=lambda y:lay(lambda d:d.line((420,y,1500,y),fill=(255,255,255,120),width=3))
def G_등록():
    f=lambda y,m,c,t:many([(430,y,m,84,c,'mm',900),(520,y,t,62,WHITE,'lm',800)])
    return [(.1,head('손님방 등록 조건')),(.5,f(330,'×',RED,'원룸·오피스텔은 등록할 수 없다')),(1.5,f(500,'○',GREEN,'방이 두 개 이상 있어야 한다')),(2.5,f(670,'○',GREEN,'주인이 그 집에 실제로 살아야 한다')),(3.2,txt(W/2,860,'외국인관광 도시민박업 기준 요약',36,SOFT,wt=600))]
def G_수수료():return [(.1,head('1박 10만 원을 받으면 들어오는 돈')),(.5,many([(620,330,'수수료 3%',50,SOFT,'mm',700),(620,480,'97,000원',104,WHITE,'mm',900)])),(1.5,txt(960,480,'→',90,GOLD)),(1.8,many([(1300,330,'수수료 15.5%',50,SOFT,'mm',700),(1300,480,'84,500원',104,RED,'mm',900)])),(2.6,txt(W/2,720,'하루에 12,500원씩 줄었다',64,GOLD,wt=900))]
def G_6월():
    b=lambda x,h,c,a,v:lay(lambda d:(d.rounded_rectangle((x-120,780-h,x+120,780),14,fill=(*c,255)),d.text((x,780-h-50),v,font=F(60,900),fill=(*WHITE,255),anchor='mm'),d.text((x,830),a,font=F(44,700),fill=(*SOFT,255),anchor='mm')))
    return [(.1,head('월세 차액을 빼기 전에 남은 돈')),(.5,b(640,430,BLUE,'5월 21박','129만 원')),(1.3,b(1280,288,RED,'6월 18박','86만 원')),(2.1,txt(960,500,'−43만',72,GOLD,wt=900)),(2.1,txt(W/2,910,'월세는 그대로 130만 원',46,WHITE,wt=800))]
def G_취소():return [(.1,head('8월 예약 세 건 취소')),(.5,row(310,'2박 한 건 (수수료 50%)','11만 5,000원')),(1.1,row(420,'3박 두 건 (수수료 25%)','17만 2,500원')),(1.7,line(490)),(1.9,row(570,'취소 수수료','28만 7,500원',RED,72)),(2.7,row(690,'못 받은 숙박비 (8박)','92만 원',RED,72)),(3.3,txt(W/2,850,'수수료를 면제받지 못한 경우로 계산',36,SOFT,wt=600))]
def G_월별():
    N=[8,10,17,22,21,18,15,11,17,22,17,12];L=[(.1,head('1년 동안 손님이 묵은 날: 190박'))]
    for i,n in enumerate(N):
        x=300+i*120;c=RED if i==7 else BLUE
        L.append((.4+i*.13,lay(lambda d,x=x,n=n,c=c,i=i:(d.rounded_rectangle((x-40,760-n*22,x+40,760),10,fill=(*c,255)),d.text((x,760-n*22-36),str(n),font=F(44,900),fill=(*WHITE,255),anchor='mm'),d.text((x,800),f'{i+1}월',font=F(34,700),fill=(*SOFT,255),anchor='mm')))))
    return L+[(2.6,txt(W/2,890,'매출 2,041만 원  ·  365일 중 52%',50,GOLD,wt=900))]
def G_정산():return [(.1,head('매출 2,041만 원에서 빼기')),(.5,row(270,'예약 수수료','−225만 원',RED)),(1.1,row(370,'세탁·소모품·전기·이불','−180만 원',RED)),(1.7,row(470,'8월 취소 수수료','−29만 원',RED)),(2.3,row(570,'월세 차액 50만 × 12달','−600만 원',RED)),(2.9,line(645)),(3.2,row(740,'남은 돈','1,007만 원',GREEN,84))]
def G_참고():return [(.1,head('이 계산에 넣지 않은 것')),(.5,many([(W/2,280,'보증금 3,000만 원 (돌려받는 돈)과 그 이자',50,WHITE,'mm',800),(W/2,370,'소득세 · 건강보험료 · 면허세 · 화재보험',50,WHITE,'mm',800),(W/2,460,'나갈 때 드는 원상회복 비용',50,WHITE,'mm',800)])),(2.6,lay(lambda d:d.line((420,560,1500,560),fill=(255,255,255,120),width=3))),(2.8,txt(W/2,650,'월세 130만 원을 모두 비용으로 보면',50,SOFT,wt=700)),(3.3,txt(W/2,770,'약 −1,952만 원',100,RED,wt=900))]
def G_2년():return [(.1,head('같은 예약이 이어진다면')),(.5,row(310,'1년 뒤','−832만 원',RED,70)),(1.2,row(450,'남은 열 달을 채우면','+93만 원',GREEN,70)),(2.1,row(590,'두 달 더 연장하면','+249만 원',GREEN,70)),(2.9,txt(W/2,790,'요금 11만 5,000원, 취소 없음, 세금 빼기 전으로 가정',38,SOFT,wt=600))]
# ---- 달력 표시(8월)
def S064():
    x0,y0,x1,y1=[v*1920/2576 for v in(561,297,2015,1141)];cw,ch=(x1-x0)/7,(y1-y0)/6;L=[]
    def d0(d):
        for n in range(1,32):  # 2026년 8월 1일은 토요일
            q=n+5;d.text((x0+cw*(q%7)+10,y0+ch*(q//7)+6),str(n),font=F(24,700),fill=(90,90,100,255))
    L.append((0,lay(d0)))
    for i,(a,k,c) in enumerate(((1,2,BLUE),(5,2,(255,150,120)),(8,2,BLUE),(10,3,(255,150,120)),(13,3,(255,150,120)),(18,2,BLUE),(21,3,BLUE),(28,2,BLUE))):
        def pill(d,a=a,k=k,c=c):
            for n in range(a,a+k):q=n+5;X=x0+cw*(q%7);Y=y0+ch*(q//7);d.rectangle((X+3,Y+ch*.48,X+cw-3,Y+ch*.86),fill=(*c,235))
        L.append((.3+i*.16,lay(pill)))
    return L
OV['S064']=S064
def S078():
    k=1920/2576;M=cv2.getPerspectiveTransform(np.float32([[0,0],[7,0],[7,5],[0,5]]),np.float32([[296*k,695*k],[1694*k,538*k],[2360*k,855*k],[570*k,1231*k]]));L=[]
    for j,(r0,c0,n) in enumerate(((0,0,3),(0,5,2),(2,2,2),(3,0,2),(3,5,2))):
        q=cv2.perspectiveTransform(np.float32([[[c0+.06,r0+.3],[c0+n-.06,r0+.3],[c0+n-.06,r0+.8],[c0+.06,r0+.8]]]),M)[0];L.append((.1+j*.12,lay(lambda d,q=q:d.polygon([tuple(p) for p in q],fill=(*BLUE,225)))))
    return L+O78()
O78=OV['S078'];OV['S078']=S078
def ctag(t,n):return lay(lambda d:(d.rounded_rectangle((60,52,60+d.textlength(t,font=F(46,900))+150,136),16,fill=(*NAVY,232)),d.rounded_rectangle((60,52,74,136),7,fill=(*GOLD,255)),d.text((98,94),f'{n}',font=F(46,900),fill=(*GOLD,255),anchor='lm'),d.text((146,94),t,font=F(46,900),fill=(*WHITE,255),anchor='lm')))
CHS=[x['k'] for x in T if x.get('ch')]
def end():
    def fn(d):
        for x,t,c in((W/2-330,'구독',(214,48,44)),(W/2+30,'좋아요',(48,92,168))):d.rounded_rectangle((x,60,x+300,170),55,fill=(*c,255),outline=(255,255,255,230),width=4);d.text((x+150,114),t,font=F(50,900),fill=(255,255,255,255),anchor='mm')
    return lay(fn)
OV['S101']=lambda:[(3.0,end())]
@functools.lru_cache(4)
def src(k):return cv2.cvtColor(cv2.imread(A+f'fin/{k}.png'),cv2.COLOR_BGR2RGB)
@functools.lru_cache(3)
def bg(i):
    k=next(T[j]['k'] for j in range(i,-1,-1) if T[j]['kind']=='p');m=cv2.GaussianBlur(cv2.resize(src(k),(W,H),interpolation=cv2.INTER_AREA),(0,0),24).astype(np.float32);return (m*.2+np.array(NAVY)*.8).astype(np.uint8)
@functools.lru_cache(4)
def layers(k):return globals()[k]() if k[0]=='G' else (OV[k]() if k in OV else [])
STILL={'S005','S062','S072','S064','S036','S078'}      # 휴대폰·달력 위에 글자가 붙는 컷은 움직이지 않는다
FACE={'i01':(1500,430)}
def base(i,t):
    x=T[i]
    if x['kind']=='g':return bg(i).copy()
    im=src(x['k'])
    if x['k'] in STILL:return cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA)
    L=x['e']-x['s']+XF;u=min(1,max(0,t/L));m=i%4;z0,z1=(1.0,1.08) if m in(0,2) else (1.08,1.0)
    if x['k']=='i01':z0,z1=1.,1.03
    z=z0+(z1-z0)*u;cx=1152+(z-1)*[-330,280,330,-280][m];cy=648-(z-1)*150;k=W/2304*z
    return cv2.warpAffine(im,np.float32([[k,0,W/2-k*cx],[0,k,H/2-k*cy]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def full(i,t):
    x=T[i];f=base(i,t);L=x['e']-x['s'];top=0
    for a,o in layers(x['k']):
        q=ss((t-a)/.3);put(f,o,q,0 if x['k'] in STILL else int(round(14*(1-q))))
    return f
@functools.lru_cache(2)
def sub(i):return txt(W/2,985,T[i]['text'],56,WHITE,'mm',900,6)
@functools.lru_cache(2)
def tag(k):return ctag(next(x['ch'] for x in T if x['k']==k),CHS.index(k)+1)
def frame(k):
    t=k/FPS;i=max(j for j,x in enumerate(T) if round(x['s']*FPS)<=k);x=T[i];u=t-x['s'];f=full(i,u)
    if i and u<XF:a=ss(u/XF);p=T[i-1];f=cv2.addWeighted(f,a,full(i-1,t-p['s']),1-a,0)
    for c in CHS:
        y=T[IX[c]]
        if y['s']<=t<y['s']+2.6:put(f,tag(c),min(ss((t-y['s'])/.3),ss((y['s']+2.6-t)/.3)))
    if x['kind']=='p' and x['v']-.05<=t<min(x['e']-.02,x['v']+x['d']+.35):put(f,sub(i),1)
    a=ss((J['total']-t)/.9);return f if a>=1 else (f*a).astype(np.uint8)
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0]=='--still':
        o=[]
        for q in a[1:]:
            k,_,s=q.partition('@');x=T[IX[k]];tt=x['s']+(float(s) if s else x['e']-x['s']-.75);o.append(cv2.resize(frame(int(tt*FPS)),(853,480),interpolation=cv2.INTER_AREA))
        while len(o)%3:o.append(o[0]*0)
        Image.fromarray(np.concatenate([np.concatenate(o[i:i+3],1) for i in range(0,len(o),3)],0)).save(A+'work/still.jpg',quality=88);sys.exit()
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-threads','1','-preset','veryfast','-crf','16','-g','60','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',a[2]],stdin=subprocess.PIPE)
    for k in range(int(a[0]),int(a[1])):p.stdin.write(frame(k).tobytes())
    p.stdin.close();sys.exit(p.wait())
