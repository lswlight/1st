from fix_review_1 import *
from PIL import Image
def pm(im,pts): 
    s=im.shape[1]/2576; m=np.zeros(im.shape[:2],np.uint8); cv2.fillPoly(m,[np.round(np.array(pts)*s).astype(np.int32)],255); return m
def ip(im,pts,r=3): return cv2.inpaint(im,pm(im,pts),r,cv2.INPAINT_TELEA)
def med(im,pts,lo=200):
    m=pm(im,pts)>0; p=im[m]; im[m]=np.median(p[p.min(1)>lo],0); return im
def crop(im,x0,x1,y0):
    s=im.shape[1]/2576; w=(x1-x0)*s; h=w*9/16; c=im[int(y0*s):int(y0*s+h),int(x0*s):int(x1*s)]
    print('crop',c.shape); return cv2.resize(c,(2720,1530),interpolation=cv2.INTER_LANCZOS4)
if __name__=='__main__':
    W('060',ip(L('060'),[(529,1263),(574,1276),(574,1305),(529,1293)]))
    a=cv2.imread('fix/044.png'); W('044',ip(a,[(2246,828),(2263,828),(2263,835.5),(2246,835.5)]))
    W('012',ip(L('012'),[(1437,1248.5),(1493,1252),(1493,1259),(1437,1256)]))
    W('124',ip(L('124'),[(939,425),(971,421.5),(971,433),(939,436)]))
    W('226',ip(L('226'),[(2054,105),(2078,112),(2078,119),(2054,114.5)]))
    W('251',ip(L('251'),[(857,1042),(876,1031),(899,1041),(881,1052)]))
    W('272',med(med(L('272'),[(754.5,945.5),(790,938),(790,964),(754.5,971.5)]),[(752.5,1062),(794.5,1052.5),(794.5,1081.5),(752.5,1091)]))
    W('190',crop(ip(L('190'),[(864,935),(873,931),(896,950),(892,954),(880,949)]),500,2200,60))
    # 145
    im=L('145'); h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); s=im.shape[1]/2576
    for b in [(1650,1750,935,970),(1692,1750,970,1045),(1915,1975,1100,1172),(1960,2018,1225,1302)]:
        x0,x1,y0,y1=box(im,b); a=((h[y0:y1,x0:x1,1]<45)&(h[y0:y1,x0:x1,2]>185)).astype(np.uint8)
        a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((13,13),np.uint8)); a=cv2.erode(a,np.ones((3,3),np.uint8))
        n,l,st,_=cv2.connectedComponentsWithStats(a); k=1+st[1:,4].argmax(); m=l==k; r=im[y0:y1,x0:x1]; r[m]=np.median(r[m][r[m].min(1)>190],0)
    W('145',im)
    # 215 빨간 표시 하나 더
    im=L('215'); s=im.shape[1]/2576; x0,x1,y0,y1=box(im,(1668,1755,312,368)); dx,dy=int(24*s),int(60*s)
    p=im[y0:y1,x0:x1].astype(np.float32); bg=cv2.medianBlur(im[y0:y1,x0:x1],3).astype(np.float32)
    sat=np.clip((p[...,2]-p[...,0]-55)/70,0,1)[...,None]
    q=im[y0-dy:y1-dy,x0-dx:x1-dx]; q[:]=(q*(1-sat)+p*sat).astype(np.uint8); W('215',im)
    # 120
    im=L('120'); x0,x1,y0,y1=box(im,(1428,1862,721,806)); r=im[y0:y1,x0:x1]
    r[:]=cv2.GaussianBlur(cv2.morphologyEx(im[y0-0:y1,x0:x1],cv2.MORPH_CLOSE,np.ones((41,41),np.uint8)),(15,15),0); W('120',im)
    # 196
    im=L('196'); s=im.shape[1]/2576; X=np.arange(int(1575*s),int(2094*s))
    ln=lambda a,b,x:a+(b-a)*(x/s-1583)/(2088-1583)
    for a,b in((581,570),(660,658),(738,745)):
        for x in X:
            y=int(ln(a,b,x)*s); im[y-6:y+7,x]=im[y-19:y-6,x]
    lay=im.copy()
    for f in(.2,.4,.6,.8):
        L0=502+(814-502)*f; R0=484+(832-484)*f; xl=1585-7*f; xr=2090-7*f
        cv2.line(lay,(int(xl*s),int(L0*s)),(int(xr*s),int(R0*s)),(112,112,112),2,cv2.LINE_AA)
    W('196',crop(lay,500,2576,100))
    # 잘라 쓰기
    W('071',crop(L('071'),180,2430,0)); W('201',crop(L('201'),130,2370,0)); W('225',crop(L('225'),60,2510,0))
    W('123',crop(L('123'),500,2430,345)); W('030',crop(L('030'),170,2370,0)); W('121',crop(L('121'),0,2010,0))
