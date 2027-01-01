"""입과 소리가 맞는 정도(SyncNet). 어긋남 0에 가깝고 맞는 정도가 클수록 좋다."""
import sys;sys.path.insert(0,'repo/eval/syncnet');sys.path.insert(1,'pk')
import glob,numpy as np,torch,python_speech_features as ps,cv2;from scipy.io import wavfile;from syncnet import S
torch.set_grad_enabled(False);m=S(num_layers_in_fc_layers=1024);m.load_state_dict(torch.load('sync.model',map_location='cpu',weights_only=False));m.eval()
for n in sys.argv[1:]:
    sr,a=wavfile.read(n+'.wav');c=torch.from_numpy(ps.mfcc(a,sr).T.copy()).float()[None,None];G=np.concatenate([np.load(f) for f in sorted(glob.glob(f'out/{n}_*.npy'))]);N=min(len(G),c.shape[3]//4)
    I=torch.from_numpy(np.stack([cv2.resize(g,(224,224))[:,:,::-1] for g in G[:N]])).permute(3,0,1,2)[None].float();R=range(0,N-5,20)
    A=torch.cat([m.forward_aud(torch.cat([c[:,:,:,i*4:i*4+20] for i in range(s,min(N-5,s+20))])) for s in R]);F=torch.cat([m.forward_lip(torch.cat([I[:,:,i:i+5] for i in range(s,min(N-5,s+20))])) for s in R])
    v=15;P=torch.nn.functional.pad(A,(0,0,v,v));q=torch.stack([torch.nn.functional.pairwise_distance(F[[i]].repeat(2*v+1,1),P[i:i+2*v+1]) for i in range(len(F))],1).mean(1);k=int(q.argmin());print(n,'어긋남',v-k,'맞는 정도 %.2f'%float(q.median()-q.min()),flush=True)
