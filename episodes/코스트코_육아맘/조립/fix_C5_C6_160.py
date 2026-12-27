import cv2,numpy as np
S=4
def draw(im,box,fn):
    x0,y0,x1,y1=box;r=cv2.resize(im[y0:y1,x0:x1],None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC);fn(r,lambda x,y:(int(round((x-x0)*S)),int(round((y-y0)*S))));im[y0:y1,x0:x1]=cv2.resize(r,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA)
# C5: 달력 두 장을 머리글 없는 3x4, 5x7 칸으로
a=cv2.imread('C5_v2.png');G=(120,116,116)
def grid(q,R,Cn,box):
    tl,tr,br,bl=map(np.array,q)
    def f(r,p):
        cv2.fillPoly(r,[np.array([p(*(tl+[-5,-5])),p(*(tr+[5,-5])),p(*(br+[5,5])),p(*(bl+[-5,5]))])],(254,254,254),cv2.LINE_AA)
        for i in range(R+1):u=i/R;cv2.line(r,p(*(tl+(bl-tl)*u)),p(*(tr+(br-tr)*u)),G,8,cv2.LINE_AA)
        for i in range(Cn+1):u=i/Cn;cv2.line(r,p(*(tl+(tr-tl)*u)),p(*(bl+(br-bl)*u)),G,8,cv2.LINE_AA)
    draw(a,box,f)
grid([(2167,649),(2469,649),(2473,964),(2169,966)],5,7,(2150,630,2490,985))
grid([(1557,630),(1908,630),(1906,836),(1555,837)],3,4,(1540,612,1925,850))
cv2.imwrite('C5_v3.png',a)
# C6: 상자 도장 지우기, 먼 건물 차양·풀 색 빼기
b=cv2.imread('C6_v2.png');m=np.zeros(b.shape[:2],np.uint8)
g=cv2.cvtColor(b,cv2.COLOR_BGR2GRAY);bh=cv2.morphologyEx(g,cv2.MORPH_BLACKHAT,np.ones((23,23),np.uint8))
kx,ky=960/1.0,0
st=[(1130+0,0)]
wins=[]
def Z(x,y,w,h):m[y:y+h,x:x+w]=1;wins.append((x,y,w,h))
# 왼쪽 묶음(확대 2.4*.8836=2.121, 시작 0,960), 오른쪽 묶음(3*.8836=2.651, 시작 1200,1010)
for X,Y in((1120,290),(1250,240),(1358,200),(1120,493),(1252,425),(1360,375),(1122,697),(1252,615),(1357,547)):x=int((X-1078)/2.121);y=960+int(Y/2.121);Z(max(0,x-11),y-12,23,25)
for X,Y in((1813,235),(1927,288),(1819,420),(1939,490),(1812,597),(1924,685)):x=1200+int((X-1732)/2.651);y=1010+int(Y/2.651);Z(x-10,y-11,21 if x<1318 else 1324-x+10,23)
t=((bh>7)&(g>78)&(m>0)).astype(np.uint8);far=1-cv2.dilate(((g<78)).astype(np.uint8),np.ones((3,3),np.uint8));t=cv2.dilate(t*far,np.ones((3,3),np.uint8))*far;
for x,y,w,h in wins:
    r=b[y:y+h,x:x+w];q=t[y:y+h,x:x+w]>0;gg=g[y:y+h,x:x+w];ok=(~q)&(gg>np.percentile(gg,45));r[q]=np.median(r[ok],0)

R=b[740:920,2490:2720];h=cv2.cvtColor(R,cv2.COLOR_BGR2HSV);k=(((h[...,0]>33)&(h[...,0]<92)&(h[...,1]>14))|(((h[...,0]<11)|(h[...,0]>165))&(h[...,1]>18))).astype(np.float32);k=cv2.GaussianBlur(cv2.dilate(k,np.ones((3,3))),(0,0),1.5)[...,None];l=R.mean(2,keepdims=True)*np.array([1.0,1.0,.99]);b[740:920,2490:2720]=(R*(1-k*.9)+l*k*.9).clip(0,255).astype(np.uint8)
cv2.imwrite('C6_v3.png',b)
# 160: 의자 다리·식탁 모서리 번짐 다시 그리기
c=cv2.imread('160_v2.png');D=(38,62,92)
P=lambda X,Y:(2220+X/2.121,1130+Y/2.121)
def f(r,p):
    q=lambda *L:np.array([p(*P(x,y)) for x,y in L])
    wall=(208,216,220);leg1=(118,160,200);leg2=(150,192,226);top=(160,204,234);edge=(120,164,206)
    def fill(L,col,al):
        M=np.zeros(r.shape[:2],np.uint8);cv2.fillPoly(M,[q(*L)],255,cv2.LINE_AA);M=cv2.GaussianBlur(M,(0,0),14).astype(np.float32)[...,None]/255*al
        hard=np.zeros(r.shape[:2],np.uint8);cv2.fillPoly(hard,[q(*L)],255);M*=(hard[...,None]>0);r[:]=(r*(1-M)+np.array(col)*M).astype(np.uint8)
    fill(((372,240),(400,125),(583,268),(552,492),(356,302)),(214,222,227),.9)
    fill(((400,350),(552,490),(545,474),(400,474)),top,.6);fill(((335,478),(552,490),(545,546),(335,546)),(132,172,212),.6)
    fill(((583,268),(638,335),(604,440),(566,560),(541,560),(556,450)),(110,152,194),.85);fill(((648,290),(735,290),(712,400),(688,520),(570,545),(604,440)),(150,194,228),.6)
    for w,*L in((13,(356,304),(552,492)),(13,(583,268),(574,340),(557,450),(543,556)),(9,(648,300),(638,335),(604,440),(564,562)),(14,(733,300),(712,400),(692,505)),(7,(340,475),(548,486)),(12,(330,550),(543,550)),(12,(492,192),(583,268))):cv2.polylines(r,[q(*L)],False,D,w,cv2.LINE_AA)
draw(c,(2365,1170,2580,1405),f)
cv2.imwrite('160_v3.png',c)
W=np.full((1900,2400,3),128,np.uint8);X=0
for i,(x,y,w,h,k) in ((c,(2220,1130,500,400,2.4)),(b,(0,960,300,400,2.2)),(b,(1200,1010,125,300,3))):
    q=cv2.resize(i[y:y+h,x:x+w],None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC);q=q[:,:2400-X];W[:q.shape[0],X:X+q.shape[1]]=q;X+=q.shape[1]+6
q=cv2.resize(a[540:1020,1500:2560],None,fx=1.6,fy=1.6);W[980:980+q.shape[0],:q.shape[1]]=q
q=cv2.resize(b[740:910,2480:2720],None,fx=2.5,fy=2.5);W[980:980+q.shape[0],1750:1750+q.shape[1]]=q
cv2.imwrite('z_v3.png',W)
