"""앉은 사진(설명·계산기)은 배경을 지울 때 책상도 지워져 몸이 떠 보인다. 원래 사진의 책상을 오려낸 그림에 되살린다."""
import os,shutil,cv2,numpy as np
os.chdir('/tmp/claude-0/s/630899010996/scratchpad')
for p in('설명','계산기'):
    f=f'host/a_{p}.npy';o=f'host/old/a_{p}.npy'
    if not os.path.exists(o):shutil.copy(f,o)
    a=np.load(o);im=cv2.imread(f'host/{p}.png').astype(np.float32);d=cv2.GaussianBlur(im[...,2]-im[...,0],(0,0),1);m=(d>-6).astype(np.uint8);m[:822]=0
    m=np.maximum(m,(a>.5).astype(np.uint8)*(np.arange(len(a))[:,None]>=822));m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8));n,l,s,_=cv2.connectedComponentsWithStats(m);m=(l==1+s[1:,4].argmax()).astype(np.float32)
    # 책상 윗선보다 위는 원래 사람 모양만 쓴다
    top=np.where((m[:,1000:1660].mean(1)>.97))[0].min();print(p,'책상 윗선',top);m[:top]=0
    np.save(f,np.maximum(a,cv2.GaussianBlur(m,(0,0),.9)).astype(a.dtype))
