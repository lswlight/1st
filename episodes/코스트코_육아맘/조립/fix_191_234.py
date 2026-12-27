import cv2,numpy as np
a=cv2.imread('191.png').astype(np.float32)
z=np.zeros(a.shape[:2],np.uint8);z[130:275,800:925]=1;z[130:275,1795:1920]=1
b,g,r=a[...,0],a[...,1],a[...,2]
m=((r>b+20)&(r>g+20)&(z>0)).astype(np.uint8)
m=cv2.dilate(m,np.ones((5,5),np.uint8))*z*(a.min(2)<190)
G=np.clip(cv2.cvtColor(a.astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(np.float32)*1.25,0,215)
w=m.astype(np.float32)[...,None]
o=a*(1-w)+np.stack([G*1.02,G,G],2)*w
cv2.imwrite('191_fix.png',o.clip(0,255).astype(np.uint8));print('191',int(m.sum()))
a=cv2.imread('234.png');f=a.astype(np.float32)
q=((f.max(2)-f.min(2)<32)&(f.mean(2)>195)).astype(np.uint8);q[:,:300]=0;q[:,1150:]=0
q=cv2.morphologyEx(q,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))
n,lab,st,_=cv2.connectedComponentsWithStats(q);out=a.copy();c=[]
for i in range(1,n):
    x,y,w,h,ar=st[i]
    if 10<h<60 and 8<w<70 and ar/(w*h)>.5:
        k=(lab==i).astype(np.uint8)
        k=cv2.erode(cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)),np.ones((3,3),np.uint8))>0
        if k.sum()<30: continue
        v=a[k];l=v.mean(1);out[k]=np.median(v[l>=np.percentile(l,60)],0);c.append((x,y,w,h))
for x0,y0,x1,y1 in((326,602,370,628),(323,912,370,940)):
    R=out[y0:y1,x0:x1];g=R.astype(np.float32).mean(2);bg=cv2.medianBlur(g.astype(np.uint8),21).astype(np.float32)
    k=cv2.dilate((g<bg-4).astype(np.uint8),np.ones((3,3),np.uint8));out[y0:y1,x0:x1]=cv2.inpaint(R,k,4,cv2.INPAINT_TELEA)
cv2.imwrite('234_fix.png',out);print('stickers',len(c),c)
W=np.full((1500,1900,3),128,np.uint8)
for j,p in enumerate(['191.png','191_fix.png']):W[j*190:j*190+180,:1160]=cv2.imread(p)[120:300,780:1940]
for j,p in enumerate(['234.png','234_fix.png']):W[390:1493,j*690:j*690+670]=cv2.resize(cv2.imread(p)[60:1460,300:1150],(670,1103),interpolation=cv2.INTER_AREA)
cv2.imwrite('fixcheck.png',W)

A=[cv2.resize(cv2.imread(p)[120:290,780:960],None,fx=4,fy=4) for p in('191.png','191_fix.png')]
B=[cv2.resize(cv2.imread(p)[570:960,300:500],None,fx=3,fy=3) for p in('234.png','234_fix.png')]
W=np.full((1200,2700,3),128,np.uint8);x=0
for i in A+B:W[:i.shape[0],x:x+i.shape[1]]=i;x+=i.shape[1]+8
cv2.imwrite('fixzoom.png',W)
