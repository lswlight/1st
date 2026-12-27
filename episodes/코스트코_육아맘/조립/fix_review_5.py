from fix_review_4 import *
def mul(im,m,rgb,soft=3):
    m=cv2.GaussianBlur(m.astype(np.float32),(soft,soft),0)[...,None]; k=np.array(rgb[::-1],np.float32)
    return np.clip(im*(1-m)+im*k*m,0,255).astype(np.uint8)
def hsv(im): return cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
im=L('184')
for p in [((741,1071),(754,1073),(754,1095),(741,1092)),((845,1044),(861,1046),(861,1070),(845,1066)),((946,1024),(960,1024),(960,1046),(946,1043)),((1033,1004),(1050,1004),(1050,1025),(1033,1021)),((1114,988),(1133,988),(1133,1007),(1114,1003)),((1193,970),(1206,970),(1206,989),(1193,986)),((1262,958),(1276,958),(1276,975),(1262,972)),((1322,946),(1332,946),(1332,960),(1322,958)),((1378,935),(1390,935),(1390,948),(1378,946))]: im=ip(im,p,5)
W('184',im)
W('245',crop(L('245'),283,2576,0)); W('038',crop(L('038'),250,2374,0))
# 갈색 상자
BR=(.86,.70,.53)
im=L('122'); h=hsv(im); m=pm(im,[(675,385),(980,308),(1167,375),(1170,530),(1390,600),(1400,800),(1500,960),(1500,1210),(1200,1378),(860,1172),(855,1070),(740,1072),(528,940),(503,670),(685,618)])>0
ex=pm(im,[(985,890),(1060,845),(1150,825),(1285,828),(1285,875),(1130,955),(1010,910)])>0
W('122',mul(im,m&~ex&(h[...,1]<42),BR,5))
im=L('098'); h=hsv(im); m=pm(im,[(160,268),(365,266),(803,438),(803,1010),(690,1135),(365,1348),(148,1348),(148,476),(160,476)])>0
ex=pm(im,[(625,1060),(660,1005),(735,985),(860,1000),(860,1220),(715,1210),(640,1110)])>0
gr=(h[...,0]>32)&(h[...,0]<95)&(h[...,1]>22)&pm(im,[(650,780),(860,780),(860,1010),(650,1010)]).astype(bool)
gr=cv2.morphologyEx(gr.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))>0
W('098',mul(im,m&~ex&~gr&(h[...,1]<56),BR,5))
im=L('149'); W('149',mul(im,pm(im,[(2369,0),(2374,70),(2412,260),(2403,340),(2388,400),(2391,453),(2580,492),(2580,0)])>0,(.72,.80,.68)))
im=L('274'); W('274',mul(im,pm(im,[(873,1403),(940,1396),(998,1376),(1010,1400),(1020,1452),(871,1452)])>0,(.45,.58,.80)))
im=L('261'); h=hsv(im); x0,x1,y0,y1=box(im,(2395,2580,0,690)); m=np.zeros(im.shape[:2],bool); m[y0:y1,x0:x1]=1
I=im.astype(int); m&=(I[...,0]-I[...,2]>2)&(I[...,2]>150); m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))>0
W('261',mul(im,m,(.17,.21,.32),3))
# 130
im=L('130'); s=im.shape[1]/2576; I=im.astype(int); R=pm(im,[(522,555),(868,555),(868,690),(862,705),(866,760),(850,820),(840,870),(812,975),(820,1000),(790,1050),(750,1050),(746,1108),(690,1108),(722,698),(522,698)])>0
card=(I[...,2]-I[...,0]>45)&(I[...,2]-I[...,1]>12)&(I[...,2]>90)
m=(R&card).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((11,11),np.uint8)); m=cv2.dilate(m,np.ones((7,7),np.uint8)).astype(bool)&R
xx=np.arange(im.shape[1])[None]; yy=np.arange(im.shape[0])[:,None]; m&=~((im.max(2)<105)&(xx>750*s)&~((yy<610*s)&(xx<852*s))&~((yy>955*s)&(yy<990*s)&(xx<797*s)))&~((I[...,1]>I[...,2])&(xx>760*s))
gp=pm(im,[(400,706),(709,706),(686,1112),(400,1112)])>0; m&=~gp
xc=int(230*s); rows=np.median(im[:,xc-20:xc+20],1)
l=int(505*s); rl=np.median(im[:,l-12:l],1); rl=cv2.GaussianBlur(rl.astype(np.float32),(1,9),0)
fr=int(700*s)
for y in np.where(m.any(1))[0]:
    d=(rl[y] if y<fr else rows[y]+(np.median(rl[fr-60:fr],0)-np.median(rows[fr-60:fr],0))*(1 if y<int(1040*s) else 0)); im[y][m[y]]=np.clip(d,0,255)
m2=cv2.GaussianBlur(m.astype(np.float32),(5,5),0)[...,None]
q=pm(im,[(520,690),(726,690),(722,770),(717,770),(716,712),(711,703.5),(520,703.5)])>0; im[q]=rl[int(685*s)]
z=pm(im,[(742,1044),(806,1044),(806,1098),(742,1098)])>0; h=hsv(a0:=L('130')); z&=(h[...,1]>75)&(h[...,2]>110)&(h[...,0]>8); z=cv2.dilate(z.astype(np.uint8),np.ones((5,5),np.uint8))>0; z&=im.max(2)>95
for y in np.where(z.any(1))[0]: im[y][z[y]]=np.median(im[y,int(728*s):int(740*s)],0)
W('130',im)
# 161
im=L('161'); s=im.shape[1]/2576; a=im.copy(); dx=int(180*s); dy=int(22*s)
top=[(445,560),(1212,560),(1208,622),(1100,627),(1000,632),(900,640),(810,647),(700,658),(575,674)]
m=pm(im,top+[(588,1306),(440,1262),(438,560)])>0
ys,xs=np.where(m); 
for y,x in zip(ys,xs):
    if x<600*s: im[y,x]=a[min(int(y+.25*(x-436*s)),a.shape[0]-1),int(872*s-x)]
    else: im[y,x]=a[y-int(75*s),x]
cv2.polylines(im,[np.round(np.array(top[2:]+[(588,1304)])*s).astype(np.int32)],False,(28,45,70),3,cv2.LINE_AA)
W('161',im)
# 163
im=L('163'); a=im.copy(); s=im.shape[1]/2576; f=lambda v:int(v*s); w0=f(150)
im[f(222):f(300),f(98):f(98)+w0]=a[f(222):f(300),f(250):f(250)+w0]
# 둥근 나무 꼭대기를 이어 그림
rng=np.random.default_rng(3); cols=[(74,98,72),(86,122,88),(92,142,112)]
hh=int(120*s)
for x,y,r in [(92,300,26),(118,296,24),(145,302,24),(170,308,22),(195,315,20),(220,322,16),(105,318,26),(135,322,26),(165,326,24),(190,332,20)]:
    cv2.circle(im,(f(x),f(y)),f(r),(72,96,70),-1,cv2.LINE_AA)
    for _ in range(26):
        t=rng.uniform(0,6.28); q=r*rng.uniform(.55,1.08); cv2.circle(im,(f(x+q*np.cos(t)),f(y+q*np.sin(t))),f(rng.uniform(3,6)),(72,96,70),-1,cv2.LINE_AA)
    for _ in range(16):
        t=rng.uniform(3.3,6.1); q=r*rng.uniform(.1,.8); cv2.ellipse(im,(f(x+q*np.cos(t)),f(y+q*np.sin(t))),(f(rng.uniform(4,8)),f(rng.uniform(2,4))),rng.uniform(-25,25),0,360,(70,142,112) if rng.random()<.6 else (72,120,90),-1,cv2.LINE_AA)
k=f(335); im[k:]=a[k:]
g=np.clip((np.arange(f(318),k)-f(318))/(k-f(318)),0,1)[:,None,None]; im[f(318):k,:f(260)]=(im[f(318):k,:f(260)]*(1-g)+a[f(318):k,:f(260)]*g).astype(np.uint8)
for (x,y,rx,ry),(u,v) in [((911,1343,48,40),(1060,1350)),((1246,1326,34,24),(1120,1350)),((1336,1345,40,34),(1480,1355)),((1655,1342,48,36),(1500,1350)),((840,1420,60,40),(1050,1410)),((1250,1420,70,40),(1100,1410)),((640,1415,70,40),(1030,1410)),((1830,1415,70,40),(1500,1410))]:
    k=np.zeros(im.shape[:2],np.float32); cv2.ellipse(k,(f(x),f(y)),(f(rx),f(ry)),0,0,360,1,-1); k=cv2.GaussianBlur(k,(15,15),0)[...,None]
    hv=hsv(a); k*=(cv2.dilate((((hv[...,2]<150)|(hv[...,1]<38))).astype(np.uint8),np.ones((5,5),np.uint8))==0)[...,None]
    sh=np.roll(a,(f(y)-f(v),f(x)-f(u)),(0,1)); im=(im*(1-k)+sh*k).astype(np.uint8)
W('163',im)
# 235
im=L('235'); s=im.shape[1]/2576; a=im.copy(); I=im.astype(int)
R=pm(im,[(1140,785),(1408,785),(1398,850),(1382,925),(1372,985),(1348,1060),(1350,1100),(1338,1158),(1180,1158),(1183,1100),(1176,1050),(1166,985),(1158,900),(1150,850)])>0
cl=(I[...,0]>I[...,2]+4)|(I[...,1]>I[...,2]+2)|(I.max(2)<105)
cl=cv2.morphologyEx(cl.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
n,lb,st,_=cv2.connectedComponentsWithStats(cl); big=np.isin(lb,np.where(st[:,4]>20000)[0][1:] if st[0,4]>20000 else np.where(st[:,4]>20000)[0])
m=R&~big; m[:f(784)]=0; col=np.median(a[f(830):f(900),f(1180):f(1240)].reshape(-1,3),0); im[m]=col
R2=pm(im,[(2150,828),(2362,828),(2362,1158),(2215,1158),(2236,945),(2225,915),(2180,900)])>0
ref=a[f(812):f(824)].mean(0)
ys,xs=np.where(R2); im[ys,xs]=ref[xs]
W('235',im)
