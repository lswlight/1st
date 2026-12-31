"""입과 소리가 맞는 정도 재기(SyncNet). 화면 크기를 1920x1080으로 맞춘 프레임만 넣는다. 예전 도구 2.25(2프레임 어긋남), LatentSync 7.05(어긋남 0)."""
import sys,types; sys.path[:0]=['/home/user/bytedance/latentsync/eval/syncnet']; sys.path.append('pk')
import numpy as np,torch,python_speech_features as ps; from scipy.io import wavfile; from PIL import Image; from scipy.ndimage import gaussian_filter1d; from syncnet import S
torch.set_grad_enabled(False); m=S(num_layers_in_fc_layers=1024); m.load_state_dict(torch.load('sync.model',map_location='cpu',weights_only=False)); m.eval()
V=np.load('../op2/hf/lm.npz')['V'][:,:,:2]; x=np.arange(len(V)); ok=~np.isnan(V[:,0,0]); lo,hi=np.nanmin(V,1),np.nanmax(V,1); B=np.concatenate([lo,hi],1); B=np.stack([gaussian_filter1d(np.interp(x,x[ok],B[ok,k]),3) for k in range(4)],1)
sr,a=wavfile.read('../op2/a16.wav'); c=torch.from_numpy(ps.mfcc(a,sr).T.copy()).float()[None,None]; N=182; A=torch.cat([m.forward_aud(torch.cat([c[:,:,:,i*4:i*4+20] for i in range(s,min(N-5,s+20))])) for s in range(0,N-5,20)])
def ev(nm,f,off=0):
    I=[]
    for i in range(N):
        b=B[10+i]; cx,cy=(b[0]+b[2])/2,(b[1]+b[3])/2; r=max(b[2]-b[0],b[3]-b[1])/2*1.05; I.append(np.asarray(Image.open(f(i)).convert('RGB').resize((224,224),Image.BICUBIC,box=(cx-1.4*r,cy-r,cx+1.4*r,cy+1.8*r)))[:,:,::-1].copy())
    I=torch.from_numpy(np.stack(I)).permute(3,0,1,2)[None].float(); F=torch.cat([m.forward_lip(torch.cat([I[:,:,i:i+5] for i in range(s,min(N-5,s+20))])) for s in range(0,N-5,20)])
    v=15; P=torch.nn.functional.pad(A,(0,0,v,v)); D=torch.stack([torch.nn.functional.pairwise_distance(F[[i]].repeat(2*v+1,1),P[i:i+2*v+1]) for i in range(len(F))],1); q=D.mean(1); k=int(q.argmin()); print(nm,'어긋남',v-k,'프레임 | 맞는 정도 %.2f'%float(q.median()-q.min()),'| 제자리 %.2f'%float(q.median()-q[v]),'| 거리 %.2f'%float(q.min()),flush=True)
ev('예전 영상',lambda i:f'old/{i:03d}.png')
