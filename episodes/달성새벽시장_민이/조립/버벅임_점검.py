# 앞 장면과 거의 똑같은 프레임(반복)을 찾는다
import subprocess,numpy as np,sys
a,b=float(sys.argv[2]),float(sys.argv[3]);W,H=320,180
p=subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',str(a),'-t',str(b-a),'-i',sys.argv[1],'-vf',f'scale={W}:{H},format=gray','-f','rawvideo','-'],capture_output=True).stdout
f=np.frombuffer(p,np.uint8).reshape(-1,H,W).astype(np.float32);d=np.abs(np.diff(f,axis=0)).mean((1,2))
for s in range(0,len(d),30):
    q=d[s:s+30];print(f'{a+s/30:6.1f} 반복{(q<.25*np.median(d[max(0,s-15):s+45])).sum():3d} |',' '.join(f'{v:.1f}' for v in q))
