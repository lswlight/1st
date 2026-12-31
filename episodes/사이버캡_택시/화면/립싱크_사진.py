# 사용: lip3.py 나올이름:사진:문장:x0,y0,x1,y1 ...  (자세 사진마다 얼굴 상자가 다름)
import sys,math,time,wave,numpy as np,torch
M='/tmp/claude-0/s/614884691261/scratchpad/mt/'; sys.path.insert(0,M+'dfs')
from diffusers import UNet2DConditionModel,AutoencoderKL
from transformers import WhisperModel,WhisperFeatureExtractor
from PIL import Image
import json
torch.set_num_threads(4); torch.set_grad_enabled(False)
FPS=25; BOX=(1230,114,1392,328)
import os
wm=WhisperModel.from_pretrained(M+'wh').encoder.eval(); fe=WhisperFeatureExtractor.from_pretrained(M+'wh')
def feat(p):
    f=wave.open(p); a=np.frombuffer(f.readframes(f.getnframes()),np.int16)/32768.; N=int(len(a)/16000*FPS); x=fe(a,sampling_rate=16000,return_tensors='pt').input_features
    h=torch.stack(wm(x,output_hidden_states=True).hidden_states,2)[:,:int(len(a)/16000*50)]; h=torch.cat([torch.zeros_like(h[:,:4]),h,torch.zeros(1,12,*h.shape[2:])],1)
    return torch.stack([h[0,(k:=int(i*2)):k+10].reshape(50,384) for i in range(N)])
B=feat('b16.wav'); D=B[79].clone(); C=B[65].clone()
pe=torch.zeros(50,384); p=torch.arange(50.)[:,None]; dv=torch.exp(torch.arange(0,384,2.)*(-math.log(10000.)/384)); pe[:,0::2]=torch.sin(p*dv); pe[:,1::2]=torch.cos(p*dv)
u=UNet2DConditionModel(**{k:v for k,v in json.load(open(M+'musetalk.json')).items() if k[0]!='_'}); print(u.load_state_dict(torch.load(M+'unet.pth',map_location='cpu',mmap=True))); u.eval()
vae=AutoencoderKL.from_pretrained(M+'vae').eval()
enc=lambda q:vae.encode(q*2-1).latent_dist.mode()*vae.config.scaling_factor
for job in sys.argv[1:]:
    n,pic,wv,bx=job.split(':'); BOX=tuple(int(v) for v in bx.split(','))      # 나올이름:사진:문장:얼굴상자
    if os.path.exists('g_'+n+'.npy'): continue
    aud=feat(wv+'16.wav'); Z=np.load(wv+'.npz'); N=len(aud)
    for i in range(N):
        r=.6*float(Z['r'][i]); aud[i]=aud[i]*(1-r)+D*r; k=float(Z['q'][i]); aud[i]=aud[i]*(1-k)+C*k
    aud=aud+pe
    im=Image.open(pic).convert('RGB').crop(BOX).resize((256,256),Image.LANCZOS); t=torch.from_numpy(np.asarray(im).copy()).permute(2,0,1)[None]/255.; m=t.clone(); m[:,:,128:]=0
    L=torch.cat([enc(m),enc(t)],1); out=[]; t0=time.time()
    for s in range(0,N,4):
        b=list(range(s,min(N,s+4))); o=u(L.expand(len(b),-1,-1,-1),torch.tensor([0]),encoder_hidden_states=aud[b]).sample
        o=vae.decode(o/vae.config.scaling_factor).sample; out.append(((o/2+.5).clamp(0,1)*255).round().byte().permute(0,2,3,1).numpy())
    np.save('g_'+n+'.npy',np.concatenate(out)); print(n,N,round(time.time()-t0),flush=True)
