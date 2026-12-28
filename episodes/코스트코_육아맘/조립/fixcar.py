"""차 안 그림 042·043: 좌우 뒤집어 왼쪽 핸들로. 크레딧 0. 원본 src/는 그대로, img/에 사본 저장"""
import json,numpy as np,cv2
P=json.load(open('paths.json'))
def mir(k):return cv2.imread(P[k])[:,::-1].copy()
# 042: 뒤집힌 속도계 숫자 지움(눈금판 안쪽 밝은 회색만, 빨간 바늘은 남김)
a=mir('042');h=cv2.cvtColor(a,cv2.COLOR_BGR2HSV);m=np.zeros(a.shape[:2],np.uint8)
cv2.ellipse(m,((2532,859),(72,150),14),255,-1)
g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY);bg=cv2.medianBlur(g,31)
d=((g.astype(int)-bg>9)&(m>0)&~((h[...,1]>110)&((h[...,0]<12)|(h[...,0]>168)))).astype(np.uint8)*255
a=cv2.inpaint(a,cv2.dilate(d,np.ones((3,3))),4,cv2.INPAINT_TELEA);cv2.imwrite('img/042.png',a)
# 043: 노란 중앙선 지움, 마주 오는 차 → 같은 방향 차(뒷등)
b=mir('043');s=.85;h=cv2.cvtColor(b,cv2.COLOR_BGR2HSV)
R=np.zeros(b.shape[:2],np.uint8)
cv2.fillPoly(R,[np.int32([(612,470),(700,482),(1085,572),(1085,586),(1020,592),(612,494)])],255)
Y,X=np.mgrid[:b.shape[0],:b.shape[1]];R[Y>630-(X-742)*.158-7]=0
bg=cv2.medianBlur(b,41);y=((np.abs(b.astype(int)-bg).max(2)>7)|(h[...,1]>26))&(R>0)
b=cv2.inpaint(b,cv2.dilate(y.astype(np.uint8)*255,np.ones((5,5))),5,cv2.INPAINT_TELEA)
for x in range(960,1100):
    e=int(630-(x-742)*.158-4);t=548
    if e>t and x<1085:b[t:e,x]=cv2.GaussianBlur(b[t-8:t,900:1000].mean(0,keepdims=True).astype(np.uint8),(31,1),0).mean(1)[0]
b[540:556,955:1088]=cv2.GaussianBlur(b,(0,0),4)[540:556,955:1088]
o=b.copy()
for x in(628,669):cv2.ellipse(o,(x,447),(5,2),0,0,360,(70,70,200),-1,cv2.LINE_AA)
b=cv2.addWeighted(o,.85,b,.15,0)
cv2.imwrite('img/043.png',b);print(y.sum(),d.astype(bool).sum())
za=cv2.resize(a[620:1120,2150:2720],(1140,1000));zb=cv2.resize(b[380:700,480:1120],(1280,640))
O=np.zeros((1650,1290,3),np.uint8);O[:1000,:1140]=za;O[1005:1645,:1280]=zb;cv2.imwrite('tmp/fz.png',O)
