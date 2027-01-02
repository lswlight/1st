"""멈춘 민이 사진에 입 모양 만들기(LatentSync 1.5, 그래픽카드 없이, 크레딧 0).
사용: python lip.py <걸음 수> <말 강도> 이름:사진[:묶음,묶음] ...   이름.wav(16k)를 읽어 out/이름_묶음.npy(16x256x256x3)로 쓴다. 25fps."""
import sys,types,os,time,json,wave,numpy as np,torch
R=os.path.abspath('repo');sys.path[:0]=[R];sys.path.insert(1,os.path.abspath('pk'))
k=types.ModuleType('latentsync.utils.util');k.zero_rank_log=lambda *a,**b:None
import latentsync,latentsync.utils;sys.modules['latentsync.utils.util']=k
from diffusers import AutoencoderKL,DDIMScheduler
from latentsync.models.unet import UNet3DConditionModel
from omegaconf import OmegaConf
from transformers import WhisperModel,WhisperFeatureExtractor
from PIL import Image
torch.set_num_threads(4);torch.set_grad_enabled(False);BF=torch.bfloat16
ST=int(sys.argv[1]);GS=float(sys.argv[2]);os.makedirs('out',exist_ok=True)
# 눈썹 둘, 코 (1920 폭으로 키운 사진의 좌표)
FACE={'n6':[(1454,194),(1538,187),(1497,269)],'m1':[(1455,199),(1541,192),(1501,269)],'m2':[(1454,198),(1540,191),(1501,269)],'m3':[(1424,187),(1499,192),(1449,267)],'m4':[(1454,200),(1541,190),(1501,271)]}
T=np.array([[17,20],[58,20],[37.5,40]])*2.8
def mat(p):
    a,b=T-T.mean(0),p-p.mean(0);d=(a*a).sum();c=(a*b).sum()/d;s=(a[:,0]*b[:,1]-a[:,1]*b[:,0]).sum()/d;Q=np.array([[c,-s],[s,c]]);return Q@np.diag([210/256,280/256]),p.mean(0)-Q@T.mean(0)
def crop(ph):
    if os.path.exists(f'{ph}closed.png'): return Image.open(f'{ph}closed.png').convert('RGB')   # 입 다문 얼굴이 있으면 그것을 바탕으로: 쉬는 동안 입이 닫힌다
    M,o=mat(np.array(FACE[ph],float));return Image.open(f'../ep1/{ph}.png').convert('RGB').resize((1920,1081),Image.LANCZOS).transform((256,256),Image.AFFINE,(M[0,0],M[0,1],o[0],M[1,0],M[1,1],o[1]),Image.BICUBIC)
if __name__=='__main__':
    wm=WhisperModel.from_pretrained('wh').encoder.eval();fe=WhisperFeatureExtractor.from_pretrained('wh');last=[];wm.layers[-1].register_forward_hook(lambda m,i,o:last.append(o[0] if isinstance(o,tuple) else o))
    def audio(p):
        w=wave.open(p);a=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.;N=int(np.ceil(len(a)/640));L=int(len(a)/320);last.clear()
        hs=list(wm(fe(a,sampling_rate=16000,return_tensors='pt').input_features,output_hidden_states=True).hidden_states);hs[-1]=last[0].reshape(hs[0].shape);h=torch.stack(hs,2)[0,:L]
        return N,torch.stack([h[[min(L-1,max(0,i*2+j)) for j in range(-4,6)]].reshape(50,384) for i in range(N)])
    mk=torch.from_numpy(np.asarray(Image.open(R+'/latentsync/utils/mask.png').convert('L').resize((256,256),Image.LANCZOS)).copy()/255.).float()[None]
    c=OmegaConf.load(R+'/configs/unet/stage2.yaml');u=UNet3DConditionModel(**OmegaConf.to_container(c.model)).eval();sd=torch.load('unet15.pt',map_location='cpu',mmap=True,weights_only=False);print(u.load_state_dict(sd.get('state_dict',sd),strict=False));del sd;u=u.to(BF)
    vae=AutoencoderKL.from_pretrained('vae').eval().to(BF);sc=DDIMScheduler.from_config(json.load(open(R+'/configs/scheduler_config.json')));z0=torch.randn(1,4,1,32,32,generator=torch.Generator().manual_seed(1247))
    enc=lambda q:vae.encode(q.to(BF)).latent_dist.mode().float().mul(.18215)[:,:,None].expand(1,4,16,32,32)
    for job in sys.argv[3:]:
        n,ph,*q=job.split(':');N,au=audio(n+'.wav');p=torch.from_numpy(np.asarray(crop(ph)).copy()).permute(2,0,1)[None].float()/127.5-1
        m=torch.nn.functional.interpolate(mk[None],size=(32,32))[:,:,None].expand(1,1,16,32,32);K=torch.cat([m,enc(p*mk),enc(p)],1).expand(2,-1,-1,-1,-1).to(BF)
        for b in ([int(v) for v in q[0].split(',')] if q else range((N+15)//16)):
            f=f'out/{n}_{b:02}.npy'
            if os.path.exists(f) and not q: continue
            t0=time.time();A=au[[min(N-1,b*16+i) for i in range(16)]];A2=torch.cat([torch.zeros_like(A),A]).to(BF);z=z0.expand(1,4,16,32,32).clone();sc.set_timesteps(ST)
            for t in sc.timesteps:
                x=u(torch.cat([torch.cat([z,z]).to(BF),K],1),t,encoder_hidden_states=A2).sample.float();x0,x1=x.chunk(2);z=sc.step(x0+GS*(x1-x0),t,z).prev_sample
            y=torch.cat([vae.decode((z[0].permute(1,0,2,3)[i:i+4]/.18215).to(BF)).sample.float() for i in range(0,16,4)]);np.save(f,((y/2+.5).clamp(0,1)*255).byte().permute(0,2,3,1).numpy());print(n,b,N,round(time.time()-t0),flush=True)
