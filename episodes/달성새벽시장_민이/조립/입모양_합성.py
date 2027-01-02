"""입 모양 + 눈 깜빡임 + 아주 작은 움직임 → ../ep1/v/h장면번호.mov(투명, 30fps). 사용: python comp.py s0:m1 ... | python comp.py eyes"""
import sys,os,glob,subprocess,wave,numpy as np
A_=sys.argv[1:];sys.argv=['x','1','1']
import cv2
from PIL import Image
T=np.array([[17,20],[58,20],[37.5,40]])*2.8
FACE={'n6':[(1454,194),(1538,187),(1497,269)],'m1':[(1455,199),(1541,192),(1501,269)],'m2':[(1454,198),(1540,191),(1501,269)],'m3':[(1424,187),(1499,192),(1449,267)],'m4':[(1454,200),(1541,190),(1501,271)]}
# 눈: 왼끝, 위 가운데, 오른끝, 아래 가운데 (1920 폭 좌표)
EYE={'n6':[((1434,225),(1456,212),(1474,228),(1456,230)),((1518,224),(1540,204),(1562,212),(1540,225))],'m1':[((1437,227),(1457,214),(1476,229),(1458,233)),((1521,225),(1541,206),(1564,213),(1542,226))],
'm2':[((1437,227),(1456,214),(1476,229),(1457,233)),((1521,225),(1540,205),(1563,212),(1541,226))],
'm3':[((1408,211),(1421,206),(1439,223),(1422,221)),((1478,225),[(1482,213),(1487,208),(1495,207),(1508,212)],(1523,221),(1496,229))],
'm4':[((1437,221),(1457,215),(1476,229),(1458,232)),((1521,225),(1540,206),(1563,214),(1541,226))]}
def mat(p):
    p=np.array(p,float);a,b=T-T.mean(0),p-p.mean(0);d=(a*a).sum();c=(a*b).sum()/d;s=(a[:,0]*b[:,1]-a[:,1]*b[:,0]).sum()/d;Q=np.array([[c,-s],[s,c]]);return np.c_[Q@np.diag([210/256,280/256]),p.mean(0)-Q@T.mean(0)]
mk=cv2.resize(cv2.imread('repo/latentsync/utils/mask.png',0),(256,256),interpolation=cv2.INTER_AREA)
soft=cv2.GaussianBlur(cv2.erode(255-mk,np.ones((9,9),np.uint8)),(0,0),6).astype(np.float32)/255
def quad(p,q,r,X):   # 세 점을 지나는 부드러운 선
    if isinstance(q,list): z=[p,*q,r];return cv2.GaussianBlur(np.interp(X,[a[0] for a in z],[a[1] for a in z]).reshape(1,-1),(0,0),1.6).ravel()
    c=np.polyfit([p[0],q[0],r[0]],[p[1],q[1],r[1]],2);return np.polyval(c,X)
def lid(base,ph,c):
    im=base.copy();H=base.shape[0]
    for l,u,r,d in EYE[ph]:
        x0,x1=l[0]-5,r[0]+6;X=np.arange(x0,x1);up=quad(l,u,r,X)-1;lo=np.maximum(quad(l,d,r,X)-1,up);h=(lo-up).max();t=up-h*.5;v=up+c*(lo-up)
        y0,y1=int(t.min())-2,int(lo.max())+6;Y=np.arange(y0,y1)[:,None].astype(float)
        s=np.where(Y<v,t+(Y-t)*(up-t)/np.maximum(v-t,.1),Y);s=np.where(Y<t,Y,s)
        im[y0:y1,x0:x1]=cv2.remap(base,np.broadcast_to(X,s.shape).astype(np.float32),s.astype(np.float32),cv2.INTER_LINEAR)
        w=np.exp(-((Y-v-.4)/1.3)**2)*np.clip((v-up)/3,0,1)*np.clip(np.minimum(X-x0-4,x1-X-5)/6,0,1)*.8;im[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-w[...,None])+np.array([58,36,34],np.float32)*w[...,None]
    return im
def photo(ph): x=np.asarray(Image.open(f'../ep1/{ph}c.png'));return x[...,:3].astype(np.float32),x[...,3]
BL={'h5':[2.6],'h19':[1.05,3.35],'t5':[1.5],'t19':[1.3,3.4],'s0':[1.7,4.0],'s7':[1.1,3.9,6.1],'s23':[2.0,4.2],'s31':[1.3,4.0,6.9],'s35':[1.9,4.3,6.6],'s36':[1.5,4.7]}
if A_==['eyes']:
    o=[]
    for ph in EYE:
        b,_=photo(ph);o.append(np.vstack([lid(b,ph,c)[170:250,1390:1590] for c in (0,.5,1)]))
    im=np.hstack(o).clip(0,255).astype('uint8');Image.fromarray(im).resize((im.shape[1]*3,im.shape[0]*3),Image.LANCZOS).save('eyes.png');sys.exit()
for job in A_:
    n,ph=job.split(':');base,al=photo(ph);w=wave.open(n+'.wav');D=w.getnframes()/16000;N=int(np.ceil(D*25));G=np.concatenate([np.load(f) for f in sorted(glob.glob(f'out/{n}_*.npy'))])[:N].astype(np.float32);assert len(G)==N,(len(G),N)
    M=mat(FACE[ph]);sm=cv2.warpAffine(soft,M,(1920,1080))[...,None];st={}
    for b in BL[n]:
        for j,c in enumerate((.35,1,1,1,.7,.3)): st[int(b*30)+j]=c      # 30fps로 깜빡임 0.2초
    lids={c:lid(base,ph,c) for c in set(st.values())};K=round(D*30)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','1920x1080','-r','30','-i','-','-c:v','qtrle',f'../ep1/v/{n}.mov'],stdin=subprocess.PIPE)
    for f in range(K):
        x=f/30*25;i=min(N-1,int(x));g=G[i] if x-i<.5 or i+1>=N else G[i+1]
        b=lids.get(st.get(f),base);m=cv2.warpAffine(g,M,(1920,1080),flags=cv2.INTER_CUBIC);fr=b*(1-sm)+m*sm
        if f in st:   # 눈 둘레는 깜빡임 그림에서
            for l,u,r,d in EYE[ph]: a,c_,e,h=l[0]-8,r[0]+8,min((min(v_[1] for v_ in u) if isinstance(u,list) else u[1]),l[1])-22,max(d[1],r[1],l[1])+5;fr[e:h,a:c_]=b[e:h,a:c_]
        t=f/30;q=np.dstack([fr,al.astype(np.float32)]).clip(0,255)
        # 숨 쉬듯 아주 작게: 발쪽 기준 0.4% 확대, 1.5px 흔들림
        z=1+.004*(1-np.cos(t*1.5))/2;A=np.float32([[z,0,1500*(1-z)+1.5*np.sin(t*.9)],[0,z,1080*(1-z)]]);p.stdin.write(cv2.warpAffine(q,A,(1920,1080),flags=cv2.INTER_LINEAR).round().astype('uint8').tobytes())
    p.stdin.close();p.wait();print(n,K,p.returncode,flush=True)
