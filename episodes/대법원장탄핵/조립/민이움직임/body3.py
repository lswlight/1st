"""태블릿 든 민이: 몸통·고개·눈이 말에 맞춰 조금씩 움직인다. 입은 o<번호>/ 의 그림을 쓴다"""
import cv2,numpy as np,wave,os,sys
W,H=1920,1080; YY,XX=np.mgrid[0:H,0:W].astype(np.float32); B=cv2.imread('face.png'); S=cv2.imread('bgsrc.png').astype(np.float32); V=np.load('lm.npz')['P'][:,:2]
ss=lambda x,a,b:(lambda p:p*p*(3-2*p))(np.clip((x-a)/(b-a),0,1))
M=np.load('matte.npy').astype(np.float32); hole=np.zeros((H,W),np.float32); cv2.fillPoly(hole,[np.array([[150,760],[235,690],[300,735],[500,700],[500,1060],[170,1060]])],1); M=np.maximum(M,cv2.GaussianBlur(hole,(0,0),3)); M=np.clip((M-.15)/.78,0,1)
LX=(1-ss(XX,112,126))*(1-np.clip(M*1.5,0,1)); LX=LX[...,None]      # 왼쪽 조명만 원래 사진 것
cx,cy=V[1]; neck=(V[152,0]+6,V[152,1]+55); HEAD=(1-ss(YY,V[152,1]-10,V[152,1]+190))*(1-ss(np.abs(XX-cx),150,240)); DEP=np.exp(-(((XX-cx)/95)**2+((YY-cy)/125)**2)*.9)
EY=([33,246,161,160,159,158,157,173,133],[33,7,163,144,145,153,154,155,133]),([362,398,384,385,386,387,388,466,263],[362,382,381,380,374,373,390,249,263])
g1=lambda v,s:cv2.GaussianBlur(np.pad(np.asarray(v,np.float32),90,mode='edge').reshape(1,-1),(0,0),s)[0,90:-90]
def closed(base,c):
    """윗눈꺼풀을 c 만큼 내린다"""
    im=base.astype(np.float32).copy(); b0=im.copy()
    for up,lo in EY:
        U,L=V[up],V[lo]; x0,x1=int(U[0,0])-6,int(U[-1,0])+7; X=np.arange(x0,x1); h=(L[:,1]-U[:,1]).max(); u=g1(np.interp(X,U[:,0],U[:,1]),1.5)-1.5; l=np.maximum(g1(np.interp(X,L[:,0],L[:,1]),1.5)-.5,u); t=u-h*.85; v=u+c*(l-u)
        y0,y1=int(t.min())-2,int(l.max())+6; Y=np.arange(y0,y1)[:,None].astype(np.float32); s=np.where(Y<v,t+(Y-t)*(u-t)/np.maximum(v-t,.1),Y); s=np.where(Y<t,Y,s).astype(np.float32)
        q=cv2.remap(b0,np.broadcast_to(X.astype(np.float32),s.shape).copy(),s,cv2.INTER_LINEAR); w=np.exp(-((Y-v-.4)/1.25)**2)*np.clip((v-u)/3,0,1)*np.clip(np.minimum(X-x0-4,x1-X-5)/6,0,1)*.8; im[y0:y1,x0:x1]=q*(1-w[...,None])+np.array([34,36,58])*w[...,None]
    return im
def env(wav):
    w=wave.open(wav); a=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.; r=w.getframerate()//25; N=len(a)//r; e=np.sqrt((a[:N*r].reshape(N,r)**2).mean(1)); e=e/np.percentile(e,95); return g1(e,3)-g1(e,16)
def minnie(face,i,blink):
    """고개와 몸은 움직이지 않는다. 입(face), 눈 깜빡임, 숨 쉬는 정도(1~2점)만"""
    f=(closed(face,blink) if blink else face.astype(np.float32)); f=f*(1-LX)+S*LX; y=YY+1.3*np.sin(i/25*1.5)*(1-ss(YY,560,900))*ss(YY,0,90)*(1-ss(XX,560,700))
    return np.clip(cv2.remap(f,XX,y.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),0,255).astype(np.uint8)
BL={0:.35,1:1,2:1,3:.75,4:.35}
def blink(i,ats): return max([BL.get(i-int(a*25),0) for a in ats])
def crop(f,cx,cy,z):
    w,h=W/z,H/z; x0=min(max(cx-w/2,0),W-w); y0=min(max(cy-h/2,0),H-h); return cv2.warpAffine(f,np.float32([[z,0,-x0*z],[0,z,-y0*z]]),(W,H),flags=cv2.INTER_CUBIC)
if __name__=='__main__': cv2.imwrite('see.png',np.hstack([np.clip(minnie(cv2.imread('o17/020.png'),i,k)[:,:800]*1.25,0,255).astype(np.uint8) for i,k in ((26,0),(78,1))]))
