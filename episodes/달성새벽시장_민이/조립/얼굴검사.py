"""완성 화면에서 남은 얼굴 찾기: 1.67배 키운 조각 6장으로 나눠 예민하게 찾고, 걸린 곳을 잘라 한 장에 모은다."""
import cv2,sys,numpy as np,glob
from multiprocessing import Pool
cv2.setNumThreads(1)
def go(i):
    d=cv2.FaceDetectorYN.create('yunet.onnx','',(1280,1080),.45,.3,500);c=cv2.VideoCapture(f'v/s{i:02}.mp4');k=0;R=[]
    while 1:
        ok,f=c.read()
        if not ok:break
        if k%8==0:
            for x in (0,576,1152):
                for y in (0,432):
                    t=cv2.resize(f[y:y+648,x:x+768],(1280,1080));r=d.detect(t)[1]
                    for v in (r if r is not None else []):
                        a,b,w,h=v[:4]*.6;a+=x;b+=y
                        if w<14: continue
                        cx,cy,s=a+w/2,b+h/2,max(w,h)*1.5;x0,y0=int(max(cx-s,0)),int(max(cy-s,0));q=f[y0:int(cy+s),x0:int(cx+s)]
                        if q.size:
                            q=cv2.resize(q,(150,150));cv2.putText(q,f'{i} {k/30:.1f} {v[-1]:.2f}',(2,14),0,.42,(0,255,255),1);R.append((i,k,int(cx),int(cy),int(w),q))
        k+=1
    return R
if __name__=='__main__':
    L=[int(x) for x in sys.argv[1].split(',')]
    with Pool(3) as p: R=sum(p.map(go,L,chunksize=1),[])
    print(len(R)); open('leak.txt','w').write('\n'.join(str(r[:5]) for r in R))
    for p in range(0,min(len(R),420),140):
        C=[r[5] for r in R[p:p+140]];C+=[np.zeros((150,150,3),np.uint8)]*(-len(C)%14);cv2.imwrite(f'leak{p//140}.jpg',np.vstack([np.hstack(C[j:j+14]) for j in range(0,len(C),14)]))
