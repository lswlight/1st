"""움직이는 영상에 입 모양 얹기. 사용: vid.py <음성이름> <영상 프레임 폴더> <lm.npz> <시작 프레임> <출력 폴더> [프레임 번호,...]
프레임마다 얼굴을 똑바로 세워 256칸으로 자르고, 입 모양을 만들어 제자리에 되붙인다. 고개를 많이 돌린 프레임은 원본을 쓴다."""
import sys,os; A=sys.argv[1:]
src=open('lip3.py').read().split('for job in sys.argv[1:]:')[0]; exec(src)
from scipy.ndimage import gaussian_filter1d
wv,fd,lmf,s0,od=A[0],A[1],A[2],int(A[3]),A[4]; os.makedirs(od,exist_ok=True)
z=np.load(lmf); P,V=z['P'][:,:2],z['V'][:,:,:2].copy(); x=np.arange(len(V)); ok=~np.isnan(V[:,0,0])
yaw=(V[:,1,0]-(V[:,234,0]+V[:,454,0])/2)/(V[:,454,0]-V[:,234,0]); yaw=np.interp(x,x[ok],yaw[ok])
V=np.stack([[np.interp(x,x[ok],V[ok,j,k]) for k in (0,1)] for j in range(478)]).transpose(2,0,1); V=gaussian_filter1d(V,1.0,axis=0)
ID=[33,133,362,263,168,6,197,195,5,4,1,2,70,107,336,300,98,327]; BX=(891,455,1054,671)
W=gaussian_filter1d(((yaw>-.45)&(yaw<.45)).astype(float),1.2)
def sim(a,b):
    ma,mb=a.mean(0),b.mean(0); a,b=a-ma,b-mb; d=(a*a).sum(); c=(a*b).sum()/d; s=(a[:,0]*b[:,1]-a[:,1]*b[:,0]).sum()/d; R=np.array([[c,-s],[s,c]]); return R,mb-R@ma
H=torch.stack(wm(fe(np.zeros(16000,np.float32),sampling_rate=16000,return_tensors='pt').input_features,output_hidden_states=True).hidden_states,2)[0,20:30].reshape(50,384)      # H=소리가 없을 때 다문 입(q=쉬는 정도), D=입술을 모으는 소리(r=둥근 모음 정도): 자연스럽게 다문 입
aud=feat(wv+'16.wav'); Z=np.load(wv+'.npz'); N=len(aud)
for i in range(N):
    r=.6*float(Z['r'][i]); aud[i]=aud[i]*(1-r)+D*r; k=float(Z['q'][i]); aud[i]=aud[i]*(1-k)+H*k
aud=torch.cat([aud,H.expand(40,-1,-1)]).clone(); N+=40; aud[N-41]=(aud[N-41]+H)/2; aud[N-42]=aud[N-42]*.75+H*.25      # 말이 끝난 뒤 동그라미로 줄어드는 동안은 입을 다문다
aud=aud+pe; todo=[int(v) for v in A[5].split(',')] if len(A)>5 else [i for i in range(N) if not os.path.exists(f'{od}/{i:03d}.png')]
gy,gx=np.mgrid[0:256,0:256]/256.; t0=time.time()
def one(i):
    im=Image.open(f'{fd}/{s0+i+1:03d}.png').convert('RGB'); w=W[s0+i]
    if w<.02: return im
    R,T=sim(P[ID],V[s0+i][ID]); bw,bh=BX[2]-BX[0],BX[3]-BX[1]; M=R@np.diag([bw/256,bh/256]); o=R@np.array(BX[:2])+T
    big=im.transform((512,512),Image.AFFINE,(M[0,0]/2,M[0,1]/2,o[0],M[1,0]/2,M[1,1]/2,o[1]),Image.BICUBIC); c=big.resize((256,256),Image.LANCZOS)
    t=torch.from_numpy(np.asarray(c).copy()).permute(2,0,1)[None]/255.; m=t.clone(); m[:,:,128:]=0
    q=u(torch.cat([enc(m),enc(t)],1),torch.tensor([0]),encoder_hidden_states=aud[i:i+1]).sample; q=((vae.decode(q/vae.config.scaling_factor).sample[0]/2+.5).clamp(0,1)*255).permute(1,2,0).numpy()
    b=np.asarray(c).astype(float); d=np.hypot((gx-.5)/.41,(gy-.745)/.235); ring=(d>.92)&(d<1.05)&(gy<.86); q=q+(b[ring].mean(0)-q[ring].mean(0)); mk=np.clip((1-d)/.24,0,1); mk=mk*mk*(3-2*mk)*w
    I=np.linalg.inv(M); oo=-I@o; af=(I[0,0],I[0,1],oo[0],I[1,0],I[1,1],oo[1]); G=Image.fromarray(q.clip(0,255).astype('uint8')).transform(im.size,Image.AFFINE,af,Image.BICUBIC); K=Image.fromarray((mk*255).astype('uint8')).transform(im.size,Image.AFFINE,af,Image.BICUBIC); im.paste(G,(0,0),K); return im
for n,i in enumerate(todo):
    one(i).save(f'{od}/{i:03d}.png')
    if n%20==0: print(n,round(time.time()-t0),flush=True)
