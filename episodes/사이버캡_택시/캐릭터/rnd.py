# 동그란 입: ㅗ·ㅜ·ㅛ·ㅝ·ㅘ 자리에서 만들어진 입을 가운데로 모은다(256 얼굴 좌표)
import numpy as np
KEY=[(.36,0),(.46,1),(.55,.75),(.65,.15),(.70,.3),(.78,.85),(.90,.1),(1.0,0),(1.58,0),(1.68,.9),(1.80,1),(1.88,0),(2.05,0),(2.14,1),(2.23,.75),(2.33,.1),(2.45,0),(2.70,.1),(2.80,1),(2.92,1),(3.02,0),(4.02,0),(4.28,.35),(4.36,1),(4.43,.85),(4.52,0),(4.64,0),(4.72,1),(4.83,1),(4.95,.2),(5.05,0)]
R=lambda t:float(np.interp(t,*zip(*KEY)))
yy,xx=np.mgrid[0:256,0:256].astype(np.float32); CX,CY=133.,199.
def bil(A,x,y):
    x=np.clip(x,0,254.9);y=np.clip(y,0,254.9);i=x.astype(int);j=y.astype(int);f=(x-i)[...,None];g=(y-j)[...,None]
    return (A[j,i]*(1-f)+A[j,i+1]*f)*(1-g)+(A[j+1,i]*(1-f)+A[j+1,i+1]*f)*g
def rounded(G,r):
    if r<.02: return G
    A=G.astype(np.float32); dx=xx-CX; dy=yy-CY
    # 가로: 가운데는 r*.42 만큼 좁히고 볼(±78)에서 원래대로. 세로: 입술을 조금 도톰하게
    a=np.abs(dx); s=.62-0*r; k=.27*r
    fy=np.where(dy<0,np.clip(1-(dy/34)**2,0,1),np.clip(1-(dy/40)**2,0,1))**1.3; fx=np.clip(1-(a/64)**2,0,1)
    sx=CX+dx*(1+k/(1-k*.6)*fy*fx**1.0)
    vy=np.clip(1-(a/42)**2,0,1); sy=CY+dy*(1-.14*r*vy*np.clip(1-(dy/38)**2,0,1))
    return np.clip(bil(A,sx,sy),0,255).astype(np.uint8)
