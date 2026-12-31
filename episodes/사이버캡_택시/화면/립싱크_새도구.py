"""LatentSync 1.5를 그래픽카드 없이 돌리기. 사용(2026-12-31, 움직이는 민이 인트로에 씀, 크레딧 0, 7.4초에 30분): 립싱크_새도구.py <16k 음성.wav> <프레임 폴더> <얼굴점 lm.npz> <시작 프레임> <출력 폴더> [묶음 번호,...] [걸음 수] [말 강도]"""
import sys,types,os,time,json,wave,numpy as np,torch
R='/home/user/bytedance/latentsync'; S='/tmp/claude-0/s/614884691261/scratchpad/'; sys.path[:0]=[R]; sys.path.append(S+'ls/pk')
k=types.ModuleType('latentsync.utils.util'); k.zero_rank_log=lambda *a,**b:None; import latentsync,latentsync.utils; sys.modules['latentsync.utils.util']=k
from diffusers import AutoencoderKL,DDIMScheduler
from latentsync.models.unet import UNet3DConditionModel
from omegaconf import OmegaConf
from transformers import WhisperModel,WhisperFeatureExtractor
from PIL import Image,ImageFilter
from scipy.ndimage import gaussian_filter1d
torch.set_num_threads(4); torch.set_grad_enabled(False)
wv,fd,lmf,s0,od=sys.argv[1:6]; s0=int(s0); os.makedirs(od,exist_ok=True); ch=[int(v) for v in sys.argv[6].split(',')] if len(sys.argv)>6 and sys.argv[6]!='all' else None; ST=int(sys.argv[7]) if len(sys.argv)>7 else 20; GS=float(sys.argv[8]) if len(sys.argv)>8 else 1.5
# 음성
w=wave.open(wv); a=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.; N=int(np.ceil(len(a)/16000*25)); L=int(len(a)/16000*50)
wm=WhisperModel.from_pretrained(S+'mt/wh').encoder.eval(); fe=WhisperFeatureExtractor.from_pretrained(S+'mt/wh'); last=[]; wm.layers[-1].register_forward_hook(lambda m,i,o:last.append(o[0] if isinstance(o,tuple) else o))
hs=list(wm(fe(a,sampling_rate=16000,return_tensors='pt').input_features,output_hidden_states=True).hidden_states); hs[-1]=last[0].reshape(hs[0].shape); h=torch.stack(hs,2)[0,:L]
au=torch.stack([h[[min(L-1,max(0,i*2+j)) for j in range(-4,6)]].reshape(50,384) for i in range(N)])
# 얼굴 자르는 자리(눈썹 둘, 코)
V=np.load(lmf)['V'][:,:,:2]; x=np.arange(len(V)); ok=~np.isnan(V[:,0,0]); V=np.stack([[np.interp(x,x[ok],V[ok,j,k]) for k in (0,1)] for j in range(478)]).transpose(2,0,1)
P=np.stack([V[:,[70,63,105,66,107,46,53,52,65,55]].mean(1),V[:,[300,293,334,296,336,276,283,282,295,285]].mean(1),V[:,[4,5,129,358]].mean(1)],1); P=gaussian_filter1d(P,1.2,axis=0)
T=np.array([[17,20],[58,20],[37.5,40]])*2.8
def mat(p):      # 자른 칸(210x280) 좌표 → 화면 좌표
    a,b=T-T.mean(0),p-p.mean(0); d=(a*a).sum(); c=(a*b).sum()/d; s=(a[:,0]*b[:,1]-a[:,1]*b[:,0]).sum()/d; Q=np.array([[c,-s],[s,c]]); return Q@np.diag([210/256,280/256]),p.mean(0)-Q@T.mean(0)
mk=torch.from_numpy(np.asarray(Image.open(R+'/latentsync/utils/mask.png').convert('L').resize((256,256),Image.LANCZOS)).copy()/255.).float()[None]
soft=np.asarray(Image.fromarray(((1-mk[0].numpy())*255).astype('uint8')).filter(ImageFilter.MinFilter(9)).filter(ImageFilter.GaussianBlur(6))).copy()
if ch==[-1]:
    M,o=mat(P[s0]); Image.open(f'{fd}/{s0+1:03d}.png').convert('RGB').transform((256,256),Image.AFFINE,(M[0,0],M[0,1],o[0],M[1,0],M[1,1],o[1]),Image.BICUBIC).save(od+'/crop.png'); print(N,len(V),np.hypot(*M[:,0])*256); sys.exit()
c=OmegaConf.load(R+'/configs/unet/stage2.yaml'); u=UNet3DConditionModel(**OmegaConf.to_container(c.model)).eval(); sd=torch.load(S+'ls/unet15.pt',map_location='cpu',mmap=True,weights_only=False); print(u.load_state_dict(sd.get('state_dict',sd),strict=False)); del sd; BF=torch.bfloat16; u=u.to(BF)
vae=AutoencoderKL.from_pretrained(S+'mt/vae').eval().to(BF); sc=DDIMScheduler.from_config(json.load(open(R+'/configs/scheduler_config.json'))); g=torch.Generator().manual_seed(1247); z0=torch.randn(1,4,1,32,32,generator=g)
enc=lambda q:torch.cat([vae.encode(q[i:i+4].to(BF)).latent_dist.mode().float() for i in range(0,len(q),4)]).mul(.18215).permute(1,0,2,3)[None]
for n in (ch if ch is not None else range((N+15)//16)):
    ix=list(range(n*16,n*16+16)); t0=time.time()      # 마지막 묶음은 뒤쪽을 이어 채움
    if all(os.path.exists(f'{od}/{i:03d}.png') for i in ix if i<N): continue
    F=[]; MM=[]; IM=[]
    for i in ix:
        f=min(len(V)-1,s0+i); im=Image.open(f'{fd}/{f+1:03d}.png').convert('RGB'); M,o=mat(P[f]); F.append(np.asarray(im.transform((256,256),Image.AFFINE,(M[0,0],M[0,1],o[0],M[1,0],M[1,1],o[1]),Image.BICUBIC))); MM.append((M,o)); IM.append(im)
    p=torch.from_numpy(np.stack(F)).permute(0,3,1,2).float()/127.5-1; ref=enc(p); mi=enc(p*mk); m=torch.nn.functional.interpolate(mk[None],size=(32,32))[:,:,None].expand(1,1,16,32,32)
    A=au[[min(N-1,i) for i in ix]]; A2=torch.cat([torch.zeros_like(A),A]); z=z0.expand(1,4,16,32,32).clone(); sc.set_timesteps(ST); K=torch.cat([m,mi,ref],1).expand(2,-1,-1,-1,-1)
    for t in sc.timesteps:
        q=u(torch.cat([torch.cat([z,z]),K],1).to(BF),t,encoder_hidden_states=A2.to(BF)).sample.float(); q0,q1=q.chunk(2); z=sc.step(q0+GS*(q1-q0),t,z).prev_sample
        if t==sc.timesteps[0]: print('한 걸음',round(time.time()-t0,1),flush=True)
    y=torch.cat([vae.decode((z[0].permute(1,0,2,3)[i:i+4]/.18215).to(BF)).sample.float() for i in range(0,16,4)]); y=((y/2+.5).clamp(0,1)*255).byte().permute(0,2,3,1).numpy()
    for j,i in enumerate(ix):
        if i>=N: break
        M,o=MM[j]; I=np.linalg.inv(M); oo=-I@o; af=(I[0,0],I[0,1],oo[0],I[1,0],I[1,1],oo[1]); im=IM[j]; im.paste(Image.fromarray(y[j]).transform(im.size,Image.AFFINE,af,Image.BICUBIC),(0,0),Image.fromarray(soft).transform(im.size,Image.AFFINE,af,Image.BICUBIC)); im.save(f'{od}/{i:03d}.png')
    print('묶음',n,round(time.time()-t0),flush=True)
