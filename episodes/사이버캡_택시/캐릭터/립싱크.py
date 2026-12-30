# 사용: lip.py <16k wav> <그림> <출력 npy> [프레임 번호들,쉼표]   얼굴 상자는 BOX
import sys,math,time,wave,numpy as np,torch
M='/tmp/claude-0/s/614884691261/scratchpad/mt/'; sys.path.insert(0,M+'dfs')
from diffusers import UNet2DConditionModel,AutoencoderKL
from transformers import WhisperModel,WhisperFeatureExtractor
from PIL import Image
import json
torch.set_num_threads(4); torch.set_grad_enabled(False)
FPS=25; BOX=(1230,114,1392,328)
f=wave.open(sys.argv[1]); a=np.frombuffer(f.readframes(f.getnframes()),np.int16)/32768.; N=int(len(a)/16000*FPS)
wm=WhisperModel.from_pretrained(M+'wh').encoder.eval(); x=WhisperFeatureExtractor.from_pretrained(M+'wh')(a,sampling_rate=16000,return_tensors='pt').input_features
h=torch.stack(wm(x,output_hidden_states=True).hidden_states,2)[:,:int(len(a)/16000*50)]
z=torch.zeros_like; h=torch.cat([z(h[:,:4]),h,torch.zeros(1,12,*h.shape[2:])],1)
aud=torch.stack([h[0,(k:=int(i*2)):k+10].reshape(50,384) for i in range(N)])

if len(sys.argv)>5:   # 동그란 소리 자리에는 '오' 소리(5번째 인자: 프레임 번호)를 섞는다
    from rnd import R
    D=aud[int(sys.argv[5])].clone(); C0=aud[int(sys.argv[6])].clone() if len(sys.argv)>6 else None
    for i in range(N): r=.85*R(i/FPS); aud[i]=aud[i]*(1-r)+D*r
    # 쉬는 자리에는 다문 입(6번째 인자: 프레임 번호) 소리를 섞는다. 웃는 원래 그림으로 돌아가지 않는다
    if len(sys.argv)>6:
        Q=np.load('rest.npy'); C=C0
        for i in range(N): aud[i]=aud[i]*(1-float(Q[i]))+C*float(Q[i])
pe=torch.zeros(50,384); p=torch.arange(50.)[:,None]; dv=torch.exp(torch.arange(0,384,2.)*(-math.log(10000.)/384)); pe[:,0::2]=torch.sin(p*dv); pe[:,1::2]=torch.cos(p*dv); aud=aud+pe
u=UNet2DConditionModel(**{k:v for k,v in json.load(open(M+'musetalk.json')).items() if k[0]!='_'}); print(u.load_state_dict(torch.load(M+'unet.pth',map_location='cpu',mmap=True))); u.eval()
vae=AutoencoderKL.from_pretrained(M+'vae').eval()
im=Image.open(sys.argv[2]).convert('RGB').crop(BOX).resize((256,256),Image.LANCZOS); t=torch.from_numpy(np.asarray(im).copy()).permute(2,0,1)[None]/255.; m=t.clone(); m[:,:,128:]=0
enc=lambda q:vae.encode(q*2-1).latent_dist.mode()*vae.config.scaling_factor
L=torch.cat([enc(m),enc(t)],1)
idx=[int(s) for s in sys.argv[4].split(',')] if len(sys.argv)>4 else list(range(N)); out=[]; t0=time.time()
for s in range(0,len(idx),4):
    b=idx[s:s+4]; o=u(L.expand(len(b),-1,-1,-1),torch.tensor([0]),encoder_hidden_states=aud[b]).sample
    o=vae.decode(o/vae.config.scaling_factor).sample; out.append(((o/2+.5).clamp(0,1)*255).round().byte().permute(0,2,3,1).numpy()); print(s,round(time.time()-t0,1),flush=True)
np.save(sys.argv[3],np.concatenate(out))
