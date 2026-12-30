# 반짝이(반투명 흰색) 역산. 평평한 그림에서 알파를 재고, 모든 그림에서 되돌린다
import glob,os,numpy as np,cv2,json
from PIL import Image
A=os.environ.get('AIR','./작업/');R=80
os.makedirs(A+'clean0',exist_ok=True)
G={}
for f in sorted(glob.glob(A+'img/*')):
    im=Image.open(f).convert('RGB');W,H=im.size;cx,cy=round(2335*W/2576),round(1207*H/1449)
    G.setdefault((W,H),[]).append((os.path.basename(f)[:-4],f,np.asarray(im.crop((cx-R,cy-R,cx+R,cy+R))).astype(np.float32),cx,cy))
yy,xx=np.mgrid[-R:R,-R:R]
def mk(r,p):return ((np.abs(xx)/r)**p+(np.abs(yy)/r)**p<1)
AL={}
for k,v in G.items():
    m=mk(62,.75);ring=~m&(abs(xx)<76)&(abs(yy)<76)
    num=np.zeros((160,160));S=[]
    for n,f,c,_,_ in v:
        X=np.stack([np.ones(ring.sum()),xx[ring],yy[ring],xx[ring]**2,yy[ring]**2,xx[ring]*yy[ring]],1)/1.
        co,*_=np.linalg.lstsq(X,c[ring],rcond=None);res=(c[ring]-X@co).std()
        Z=np.stack([np.ones(m.size),xx.ravel(),yy.ravel(),xx.ravel()**2,yy.ravel()**2,(xx*yy).ravel()],1);b=(Z@co).reshape(160,160,3)
        S.append((res,n,b,c))
    S.sort(key=lambda s:s[0]);S=[s for s in S if s[1]!='S055'][:12 if len(v)>30 else 6];print(k,[(s[1],round(float(s[0]),1)) for s in S])
    # 밝은 배경은 신호가 작아 가중
    N=sum(((c-b)*(255-b)).sum(2) for _,_,b,c in S);Dn=sum(((255-b)**2).sum(2) for _,_,b,c in S)
    a=N/Dn;a[~mk(62,.75)]=0;a=np.clip(a,0,.6);AL[k]=a;print('max',a.max(),np.median(a[(a>.05)]))
    Image.fromarray((np.clip(a*3,0,1)*255).astype(np.uint8)).resize((480,480)).save(A+f'work/alpha_{k[0]}.png')
    np.save(A+f'work/alpha_{k[0]}.npy',a)
from PIL import Image as I
for k,v in G.items():
    a=AL[k][...,None];o=[]
    for n,f,c,cx,cy in v:
        # 반짝이 세기: 0(없음)~1 자동 맞춤
        d=np.clip((c-255*a)/(1-a),0,255) if n!='S055' else c
        im=np.array(I.open(f).convert('RGB'));im[cy-R:cy+R,cx-R:cx+R]=(d+.5).astype(np.uint8);I.fromarray(im).save(A+f'clean0/{n}.png',compress_level=1);o.append(d)
    n=8;o+= [np.zeros((160,160,3))]*(-len(o)%n)
    I.fromarray(np.concatenate([np.concatenate(o[i:i+n],1) for i in range(0,len(o),n)],0).astype(np.uint8)).save(A+f'work/un_{k[0]}.png')
