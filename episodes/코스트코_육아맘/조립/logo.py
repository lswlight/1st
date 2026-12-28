# 코스트코 로고를 벽 기울기에 맞춰 붙이기. 원본은 그대로 두고 logo/ 에 따로 저장
import cv2,numpy as np,sys
from PIL import Image
from fin import base as best
L=np.array(Image.open('logo_src.png').convert('RGB'))
m=L.min(2)<200;ys,xs=np.where(m);L=L[ys.min()-2:ys.max()+3,xs.min()-2:xs.max()+3]
L=cv2.resize(L,None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC).astype(np.float32)
A=np.clip((255-L.min(2))/225,0,1);C=np.where(A[...,None]>.05,(L-255*(1-A[...,None]))/np.maximum(A[...,None],.05),0).clip(0,255)
H,W=A.shape;print('logo ratio',W/H)
# 번호:(위쪽 선 두 점, 아래쪽 선 두 점, 왼쪽 x, 오른쪽 x, 위 비율, 아래 비율)
Q={'006':((1003,229),(2388,0),(1431,522),(2413,448),1640,2340,.27,.75),
'026':((1664,252),(2366,350),(1841,515),(2266,538),1810,2180,.28,.72),
'044':((579,171),(2051,427),(778,477),(1464,546),850,1420,.2,.8),
'194':((306,152),(816,224),(624,466),(900,481),345,745,.3,.68),
'214':((733,121),(1500,217),(742,411),(1178,428),770,1150,.22,.6),
'267':((1076,314),(2203,454),(1433,659),(2026,683),1420,1930,.23,.74),
'018':((1996,209),(2720,85),(2205,676),(2720,683),2240,2640,.3,.53),
'189':((1200,44),(1825,176),(0,740),(2400,710),1310,1750,.37,.58),
'190':((0,0),(100,0),(0,1000),(100,1000),130,780,.18,.358),
'192':((0,0),(100,0),(0,1000),(100,1000),1960,2560,.24,.404),
'193':((0,0),(100,0),(0,1000),(100,1000),1960,2560,.24,.404)}
def y(a,b,x):return a[1]+(b[1]-a[1])*(x-a[0])/(b[0]-a[0])
for k in sys.argv[1:] or Q:
    a,b,c,d,x0,x1,t0,t1=Q[k];im=cv2.imread(best(k)).astype(np.float32)
    h=[y(c,d,x)-y(a,b,x) for x in(x0,x1)];tm=(t0+t1)/2;q=(x1-x0)/(W/H)/(sum(h)/2)/2;t0,t1=tm-q,tm+q   # 로고 비율 그대로
    p=[(x,y(a,b,x)+(y(c,d,x)-y(a,b,x))*t) for x,t in((x0,t0),(x1,t0),(x1,t1),(x0,t1))]
    P=np.float32(p);X0,Y0=np.floor(P.min(0)).astype(int)-4;X1,Y1=np.ceil(P.max(0)).astype(int)+4;s=3
    M=cv2.getPerspectiveTransform(np.float32([(0,0),(W,0),(W,H),(0,H)]),(P-[X0,Y0]).astype(np.float32)*s)
    sz=((X1-X0)*s,(Y1-Y0)*s);f=lambda v:cv2.resize(cv2.warpPerspective(v,M,sz),(X1-X0,Y1-Y0),interpolation=cv2.INTER_AREA)
    al=f(A)[...,None];co=f(C*A[...,None])[...,::-1]          # 알파를 곱한 색
    r=im[Y0:Y1,X0:X1]       # 로고 색은 원본 그대로
    im[Y0:Y1,X0:X1]=r*(1-al)+co
    cv2.imwrite(f'logo/{k}.png',im.round().clip(0,255).astype(np.uint8));print(k,[tuple(map(round,q)) for q in p])
