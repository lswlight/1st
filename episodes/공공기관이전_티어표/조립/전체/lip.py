"""LatentSync 1.5, 멈춘 사진용. lip.py 사진이름 문장번호 걸음수 강도 [묶음만] → lip/<문장>/000.png (256칸 얼굴), lip/<문장>/m.npy(되붙이는 자리)
사진이 한 장이라 얼굴 부호화는 한 번만 한다."""
import sys,types,os,time,json,wave,numpy as np,torch
os.chdir('/tmp/claude-0/s/630899010996/scratchpad');R='ls/src';sys.path[:0]=[R]
k=types.ModuleType('latentsync.utils.util');k.zero_rank_log=lambda *a,**b:None;import latentsync,latentsync.utils;sys.modules['latentsync.utils.util']=k
from diffusers import AutoencoderKL,DDIMScheduler
from latentsync.models.unet import UNet3DConditionModel
from omegaconf import OmegaConf
from transformers import WhisperModel,WhisperFeatureExtractor
from PIL import Image
torch.set_num_threads(4);torch.set_grad_enabled(False)
JOB=[a.split(':') for a in sys.argv[1].split(',')];ST=int(sys.argv[2]);GS=float(sys.argv[3]);ONLY=int(sys.argv[4]) if len(sys.argv)>4 else None
wm=WhisperModel.from_pretrained('ls/wh').encoder.eval();fe=WhisperFeatureExtractor.from_pretrained('ls/wh');last=[];wm.layers[-1].register_forward_hook(lambda m,i,o:last.append(o[0] if isinstance(o,tuple) else o))
T=np.array([[17,20],[58,20],[37.5,40]])*2.8
def mat(p):
    a,b=T-T.mean(0),p-p.mean(0);d=(a*a).sum();c=(a*b).sum()/d;s=(a[:,0]*b[:,1]-a[:,1]*b[:,0]).sum()/d;Q=np.array([[c,-s],[s,c]]);return Q@np.diag([210/256,280/256]),p.mean(0)-Q@T.mean(0)
mk=torch.from_numpy(np.asarray(Image.open(R+'/latentsync/utils/mask.png').convert('L').resize((256,256),Image.LANCZOS)).copy()/255.).float()[None]
c=OmegaConf.load(R+'/configs/unet/stage2.yaml');u=UNet3DConditionModel(**OmegaConf.to_container(c.model)).eval();sd=torch.load('ls/unet15.pt',map_location='cpu',mmap=True,weights_only=False);print(u.load_state_dict(sd.get('state_dict',sd),strict=False));del sd;BF=torch.bfloat16;u=u.to(BF)
vae=AutoencoderKL.from_pretrained('ls/vae').eval().to(BF);sc=DDIMScheduler.from_config(json.load(open(R+'/configs/scheduler_config.json')));z0=torch.randn(1,4,1,32,32,generator=torch.Generator().manual_seed(1247))
enc=lambda q:vae.encode(q.to(BF)).latent_dist.mode().float().mul(.18215).permute(1,0,2,3)[None].expand(-1,-1,16,-1,-1)
for ph,id in JOB:
    od=f'lip/{id}';os.makedirs(od,exist_ok=True)
    w=wave.open(f'cut/{id}.wav');a=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.;n=int(len(a)*2/3);a=np.interp(np.arange(n)*1.5,np.arange(len(a)),a);N=int(np.ceil(n/16000*25));L=int(n/16000*50)
    last.clear();hs=list(wm(fe(a,sampling_rate=16000,return_tensors='pt').input_features,output_hidden_states=True).hidden_states);hs[-1]=last[0].reshape(hs[0].shape);h=torch.stack(hs,2)[0,:L]
    au=torch.stack([h[[min(L-1,max(0,i*2+j)) for j in range(-4,6)]].reshape(50,384) for i in range(N)])
    V=np.load(f'host/{ph}.npy')[:,:2];P=np.stack([V[[70,63,105,66,107,46,53,52,65,55]].mean(0),V[[300,293,334,296,336,276,283,282,295,285]].mean(0),V[[4,5,129,358]].mean(0)])
    M,o=mat(P);np.save(od+'/m.npy',np.c_[M,o]);im=Image.open(f'host/{ph}.png').convert('RGB');F=im.transform((256,256),Image.AFFINE,(M[0,0],M[0,1],o[0],M[1,0],M[1,1],o[1]),Image.BICUBIC);F.save(od+'/src.png')
    p=torch.from_numpy(np.asarray(F).copy()).permute(2,0,1)[None].float()/127.5-1;ref=enc(p);mi=enc(p*mk);m=torch.nn.functional.interpolate(mk[None],size=(32,32))[:,:,None].expand(1,1,16,32,32);K=torch.cat([m,mi,ref],1).expand(2,-1,-1,-1,-1)
    for g in range((N+15)//16):
        if ONLY is not None and g!=ONLY:continue
        ix=range(g*16,g*16+16);t0=time.time()
        if all(os.path.exists(f'{od}/{i:03d}.png') for i in ix if i<N):continue
        A=au[[min(N-1,i) for i in ix]];A2=torch.cat([torch.zeros_like(A),A]).to(BF);z=z0.expand(1,4,16,32,32).clone();sc.set_timesteps(ST)
        for t in sc.timesteps:
            q=u(torch.cat([torch.cat([z,z]),K],1).to(BF),t,encoder_hidden_states=A2).sample.float();q0,q1=q.chunk(2);z=sc.step(q0+GS*(q1-q0),t,z).prev_sample
            if t==sc.timesteps[0]:print('한 걸음',round(time.time()-t0,1),flush=True)
        y=torch.cat([vae.decode((z[0].permute(1,0,2,3)[i:i+4]/.18215).to(BF)).sample.float() for i in range(0,16,4)]);y=((y/2+.5).clamp(0,1)*255).byte().permute(0,2,3,1).numpy()
        for j,i in enumerate(ix):
            if i<N:Image.fromarray(y[j]).save(f'{od}/{i:03d}.png')
        print(id,g,'/',(N+15)//16,round(time.time()-t0),flush=True)
    print('끝',id,N,flush=True)
