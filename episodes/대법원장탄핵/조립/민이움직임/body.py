"""사진 그대로, 몸통·어깨·고개·팔이 함께 움직인다. 얼굴은 다시 그리지 않는다"""
import cv2,numpy as np,wave
from pose import B,A,EL,WR,AX,XX,YY,RR,H,W,ss,rot,key,P as PL
M=np.load('matte.npy').astype(np.float32); hole=np.zeros((H,W),np.float32)
cv2.fillPoly(hole,[np.array([[165,745],[235,690],[272,735],[272,835],[190,790]])],1); cv2.fillPoly(hole,[np.array([[285,935],[375,935],[375,1020],[285,1020]])],1)
M=np.maximum(M,cv2.GaussianBlur(hole,(0,0),3)); M=np.clip((M-.12)/.8,0,1); M=np.where((XX>455)&(YY>440)&(YY<800)&(RR<400)&(XX>560),np.maximum(M*0,A),M)
# 사람 뒤 배경: 왼쪽은 위아래로 이어진 줄무늬라 세로로, 오른쪽은 화면 색으로 메운다
dil=cv2.dilate((M>.03).astype(np.uint8),np.ones((15,15))); BG=B.astype(np.float32).copy(); dil[:,560:]=np.maximum(dil[:,560:],0)
for x_ in range(W):
    bad=dil[:,x_]>0
    if not bad.any(): continue
    lim=892 if x_>=405 else H; yy=np.arange(lim); ok=~bad[:lim]
    if x_>=405: ok&=yy<170 if x_<560 else ok
    if ok.sum()<8: continue
    col=cv2.blur(B[:lim,x_:x_+1].astype(np.float32),(1,1)).reshape(lim,3); u=yy[ok]
    for c_ in range(3): BG[:lim,x_,c_]=np.where(bad[:lim],np.interp(yy,u,cv2.blur(col[ok][:,c_:c_+1],(1,9)).ravel()),col[:,c_])
ref=B[892:,585:640].astype(np.float32).mean(1,keepdims=True); m_=dil[892:,405:600,None]>0; BG[892:,405:600]=np.where(m_,ref,BG[892:,405:600])
BG+=np.random.default_rng(1).normal(0,1.2,(H,W,1)).astype(np.float32)*(dil[...,None]>0)
d=cv2.GaussianBlur(dil.astype(np.float32),(0,0),2)[...,None]; BG=B*(1-d)+BG*d
Y0=1080.
def sheet(face):
    """팔을 뺀 몸(미리 곱한 색+투명도)"""
    b=PL if face is None else np.where((YY<480)[...,None]&(XX<560)[...,None],face,PL); far=cv2.dilate((A>.02).astype(np.uint8),np.ones((9,9)))*ss(RR,62,92); a=M*(1-np.where(XX>515,far,0)); return np.dstack([b*a[...,None],a*255]).astype(np.float32)
ARM=np.dstack([B.astype(np.float32)*A[...,None],A*255]); BODY=sheet(None)
hw=1-ss(YY,300,500); hx=1-ss(np.abs(XX-285),150,230); HEAD=hw*hx*(1-ss(YY-np.abs(XX-285)*.0,420,520))
fx,fy=(XX-283)/95,(YY-262)/125; DEP=np.exp(-(fx**2+fy**2)*.9)               # 얼굴 가운데(코)일수록 앞
SH=ss(XX,330,470)*(1-ss(np.hypot(XX-470,YY-470),60,330))                     # 팔 쪽 어깨
def frame(face=None,arm=0,wrist=0,lean=0,sway=0,tilt=0,yaw=0,nod=0,lift=0,breath=0,zoom=1,fill=True):
    body=BODY if face is None else sheet(face)
    a,w=np.radians(arm),np.radians(wrist); x,y=rot(XX,YY,EL,a*ss(RR,45,165)); q=(x-WR[0])*AX[0]+(y-WR[1])*AX[1]; x,y=rot(x,y,WR,w*ss(q,-25,55))
    k=cv2.remap(ARM,x.astype(np.float32),y.astype(np.float32),cv2.INTER_CUBIC,borderValue=0); k=np.clip(k,0,255); al=k[...,3:]/255; f=k+body*(1-al)
    x,y=rot(XX,YY,(300,1250),np.radians(lean)); x=x-sway*(1-YY/Y0*.55)                                # 허리 아래를 축으로 기울고 옮겨짐
    y=y-breath*ss(YY,760,420)*.9 if False else y+breath*(1-ss(y,520,900)); y=y+lift*SH
    hx_,hy_=rot(x,y,(288,425),np.radians(tilt)*HEAD); x,y=hx_,hy_-nod*HEAD; x=x-yaw*(DEP*1.0-.25)*HEAD; y=y-nod*.8*DEP*HEAD
    g=cv2.remap(f,x.astype(np.float32),y.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); g=np.clip(g,0,255); o=BG*(1-g[...,3:]/255)+g[...,:3]
    return np.clip(o,0,255).astype(np.uint8)
def env(wav,N):
    w=wave.open(wav); a=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.; r=w.getframerate()//25; e=np.array([np.sqrt((a[i*r:(i+1)*r]**2).mean()+1e-9) if (i+1)*r<=len(a) else 0 for i in range(N)]); e=e/np.percentile(e,95)
    g=lambda v,s_: cv2.GaussianBlur(np.pad(v,90,mode='edge').astype(np.float32).reshape(1,-1),(0,0),s_)[0,90:-90]
    return g(e,3)-g(e,16), np.clip(g(e,8),0,1)
def motion(t,i,K,E):
    """K: 팔 각도(0=가리킴, 클수록 내림). 몸·고개는 팔보다 조금 먼저, 팔은 뒤따라 움직인다"""
    a=key(t,K); p=1-min(1,max(0,key(t+.15,K))/26); acc,talk=E[0][i],E[1][i]
    return dict(arm=a-5*acc+1.2*np.sin(t*1.7),wrist=key(max(0,t-.14),K)*.35-7*acc+1.5*np.sin(t*2.3),lean=.5*p+.35*np.sin(t*.9)+.25*np.sin(t*1.7+1),sway=6*p+4*np.sin(t*.8+.4),
        tilt=-1.3+2.2*p*(1-.5*float(ss(t%6.5,2.6,3.6)))+.9*np.sin(t*1.05)+.5*np.sin(t*2.2+1),yaw=7*p*(1-float(ss(t%6.5,2.4,3.4))*.9)+2.5*np.sin(t*.75),nod=9*acc+1.5*np.sin(t*1.9),lift=7*p+3*acc,breath=1.6*np.sin(t*1.5))
if __name__=='__main__':
    o=[frame(arm=24,wrist=8,lean=-.6,sway=-5,tilt=-2.2,yaw=-3),frame(),frame(lean=.9,sway=10,tilt=1.8,yaw=7,nod=5,lift=7),]
    cv2.imwrite('b.png',np.hstack([v[40:,:900] for v in o])); cv2.imwrite('bg.png',cv2.resize(BG.astype(np.uint8),(960,540)))
