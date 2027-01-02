# 느린 장면의 중간 프레임 만들기: 앞뒤 프레임의 움직임(DIS)을 계산해 반반씩 옮겨 섞는다
import cv2,numpy as np
cv2.setNumThreads(2)
G=np.stack(np.meshgrid(np.arange(1920),np.arange(1080)),-1).astype(np.float32)
def fl(d,a,b): f=d.calc(a,b,None);return cv2.resize(cv2.GaussianBlur(f,(0,0),3),(1920,1080))*np.float32([1920/a.shape[1],1080/a.shape[0]])
def slow(src,n,sp):
    """src: 원래 속도 프레임 나오는 것, n: 만들 장수"""
    d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);g=lambda x:cv2.cvtColor(cv2.resize(x,(960,540),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)
    next(src);a=next(src);b=next(src,a);p=0;F=None
    for k in range(n):
        t=k*sp
        while t>=p+1: a=b;b=next(src,a);p+=1;F=None
        t-=p
        if t<.02: yield a;continue
        if F is None: ga,gb=g(a),g(b);F=fl(d,ga,gb),fl(d,gb,ga)
        f,r=F;wa=cv2.remap(a,G-t*f,None,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);wb=cv2.remap(b,G-(1-t)*r,None,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        h=G-t*f;oa=((h[...,0]<0)|(h[...,0]>1919)|(h[...,1]<0)|(h[...,1]>1079));h=G-(1-t)*r;ob=((h[...,0]<0)|(h[...,0]>1919)|(h[...,1]<0)|(h[...,1]>1079))
        w=np.full((1080,1920),t,np.float32);w[oa&~ob]=1;w[ob&~oa]=0;w=cv2.GaussianBlur(w,(0,0),2)[...,None];yield (wa*(1-w)+wb*w).astype(np.uint8)
