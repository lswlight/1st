from fix_review_1 import *
import sys
def dk(n,g,keep=None):
    im=L(n).astype(np.float32)/255; o=im**1.12*g*np.array((1.10,.97,.88),np.float32)
    if keep is not None:
        s=im.shape[1]/2576; m=np.zeros(im.shape[:2],np.float32); cv2.fillPoly(m,[(np.array(keep)*s).astype(np.int32)],1.)
        # 손가락은 어둡게: 피부색 제외
        h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); skin=(h[...,0]<40)&(h[...,1]>.13)&(im[...,2]>.35)
        if n=='007': m[skin]=0
        if n=='140':
            yy,xx=np.mgrid[:m.shape[0],:m.shape[1]]; m[(yy>1160*s)&(im[...,2]-im[...,0]>.1)&(im[...,2]-im[...,0]<.42)]=0
        m=cv2.GaussianBlur(m,(5,5),0)[...,None]; o=o*(1-m)+im*.94*m
    W(n,np.clip(o*255,0,255).astype(np.uint8))
def cart(n,bs):
    im=L(n); h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); m=np.zeros(im.shape[:2],bool)
    for b in bs: x0,x1,y0,y1=box(im,b); m[y0:y1,x0:x1]=1
    r=((h[...,0]<=8)|(h[...,0]>=(178 if n!='265' and n!='044' else 172)))&(h[...,1]>90)&m
    r=cv2.dilate(r.astype(np.uint8),np.ones((3,3)))>0
    if n in('189','191'): r&=~((h[...,0]>=168)&(h[...,0]<178)&(h[...,1]>90))
    g=np.clip(im.max(2).astype(np.float32)*.72,0,255)
    for c,k in enumerate((1.03,1,.98)): im[...,c][r]=np.clip(g[r]*k,0,255)
    W(n,im)
sc=lambda x0,pts:[((x-x0)*3.505,(y)*3.505) for x,y in pts]
for n in ('002b','111','112','113','114','116'): dk(n,.6)
dk('007',.6,sc(737,[(1013,68),(1035,58),(1130,47),(1143,55),(1182,305),(1172,318),(1062,330),(1050,320)]))
y0=1242
dk('140',.66,[((x-737)*3.505,(y-y0)*3.505) for x,y in [(896,1466),(953,1453),(995,1592),(925,1606),(921,1580)]])
cart('044',[(1450,1830,830,1070)]); cart('189',[(1170,1780,630,870)]); cart('265',[(1190,1770,800,1000)])
cart('191',[(700,960,60,300),(1660,1880,60,300)])
