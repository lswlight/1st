"""민이·인터뷰 장면을 영상으로 굽는다. host.py [문장번호...]  → full/v/h<번호>.mp4 (30장/초). 입 모양이 아직 없으면 다문 입으로 만든다."""
import sys,os,json,subprocess,numpy as np,cv2
from scipy.ndimage import map_coordinates,gaussian_filter,gaussian_filter1d
os.chdir('/tmp/claude-0/s/630899010996/scratchpad');os.makedirs('full/v',exist_ok=True);cv2.setNumThreads(2)
S={x['id']:x for x in json.load(open('full/scenes.json')) if x.get('photo')}
mk=cv2.resize(cv2.imread('ls/src/latentsync/utils/mask.png',0),(256,256),interpolation=cv2.INTER_AREA)
soft=cv2.GaussianBlur(cv2.erode(255-mk,np.ones((9,9))),(0,0),6)/255.
EYES=(([33,246,161,160,159,158,157,173,133],[33,7,163,144,145,153,154,155,133]),([362,398,384,385,386,387,388,466,263],[362,382,381,380,374,373,390,249,263]))
def lids(base,V):
    """눈 감는 정도별 그림(눈깜빡임.py 와 같은 방식)"""
    def closed(c):
        im=base.copy()
        for up,lo in EYES:
            U,L=V[up],V[lo];x0,x1=int(U[0,0])-6,int(U[-1,0])+7;X=np.arange(x0,x1);h=(L[:,1]-U[:,1]).max()
            u=gaussian_filter1d(np.interp(X,U[:,0],U[:,1]),1.5)-1.5;l=gaussian_filter1d(np.interp(X,L[:,0],L[:,1]),1.5)-.5;l=np.maximum(l,u);t=u-h*.85;v=u+c*(l-u)
            y0,y1=int(t.min())-2,int(l.max())+6;Y=np.arange(y0,y1)[:,None].astype(float);s=np.where(Y<v,t+(Y-t)*(u-t)/np.maximum(v-t,.1),Y);s=np.where(Y<t,Y,s)
            for k in range(3):im[y0:y1,x0:x1,k]=map_coordinates(base[...,k],[s,np.broadcast_to(X,s.shape)],order=1)
            w=np.exp(-((Y-v-.4)/1.25)**2)*np.clip((v-u)/3,0,1)*np.clip(np.minimum(X-x0-4,x1-X-5)/6,0,1)*.8;im[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-w[...,None])+np.array([34,36,58])*w[...,None]
        return im
    return {c:closed(c) for c in(.35,.75,1)}
for id in(sys.argv[1:] or S):
    s=S[id];ph=s['photo'];src=cv2.imread(f'host/{ph}.png').astype(np.float32);H,W=src.shape[:2];d=f'lip/{s["lip"]}' if s.get('lip') else None;L=sorted(f for f in(os.listdir(d) if d and os.path.isdir(d) else []) if f[0].isdigit())
    need=int(np.ceil(s['say']*25-.01)) if s.get('lip') else 0
    if len(L)<need-1:L=[]
    key=f'{ph}{len(L)}{s["dur"]:.3f}{s.get("bg")}{s.get("z")}{s["lead"]:.3f}v3';mkf=f'full/v/h{id}.key'
    if os.path.exists(mkf) and open(mkf).read()==key:continue
    V=np.load(f'host/{ph}.npy')[:,:2];bl=lids(src,V) if ph!='남망' else {};M=None
    if L:
        m=np.load(d+'/m.npy');I=np.linalg.inv(m[:,:2]);A=np.c_[m[:,:2],m[:,2]].astype(np.float64)
        wp=lambda im:cv2.warpAffine(im,A,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT);SM=wp(soft.astype(np.float32))[...,None].clip(0,1);ys,xs=np.where(SM[...,0]>.002);box=(slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1))
        ps=[cv2.imread(f'{d}/{f}').astype(np.float32) for f in L]
        # 첫 색이 조금 다르면 원본 볼 색에 맞춘다
        g=cv2.imread(d+'/src.png').astype(np.float32);dif=np.mean([(g-p)[60:110,60:200].mean((0,1)) for p in ps[::5]],0)
        ps=[wp(p+dif)[box] for p in ps]
    al=None
    if s.get('bg'):
        al=np.load(f'host/a_{ph}.npy')[...,None];b=cv2.imread(f'img/{s["bg"]}.png').astype(np.float32);b=cv2.resize(b,(W,H),interpolation=cv2.INTER_AREA);b=cv2.GaussianBlur(b,(0,0),13)
        q=np.linspace(0,1,W)[None,:,None];b=b*(.30+.42*q**1.3)+np.array([46,30,22],np.float32)*(.55-.35*q)
    N=round((s['dur']+.25)*30);tot=N/30;rg=np.random.default_rng(abs(hash(ph))%99+len(id));bt=[];t=1.1+rg.random()*.6
    while t<tot-.3:bt.append(t);t+=2.4+rg.random()*1.6
    pr=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-g','15','-pix_fmt','yuv420p',f'full/v/h{id}.mp4'],stdin=subprocess.PIPE)
    z0,z1,cx,cy=s.get('z') or (1.0,1.045,.80,.30)
    EM=None
    if bl:
        m0=np.zeros((H,W),np.float32);P=V[[33,263,159,386,145,374]];h=P[4:,1].max()-P[2:4,1].min();m0[int(P[2:4,1].min()-h*1.9):int(P[4:,1].max()+h*.75),int(min(P[0,0],P[1,0])-14):int(P[1,0]+14)]=1;EM=gaussian_filter(m0,3)[...,None]
    for i in range(N):
        t=i/30;f=src
        c=0
        for b0 in bt:
            j=int((t-b0)*25);c=(.35,1,1,.75,.35)[j] if 0<=j<5 and t>=b0 else c
        if c and bl:f=f*(1-EM)+bl[c]*EM
        if L:
            u=(t-s['lead'])*25;k=min(max(int(np.floor(u+1e-6)),0),len(ps)-1);wgt=np.clip(u/3+1,0,1)*np.clip((len(ps)+5-u)/5,0,1)
            if wgt>0:
                f=f.copy() if f is src else f;a=SM[box]*wgt;f[box]=f[box]*(1-a)+ps[k]*a
        if al is not None:f=b*(1-al)+f*al
        e=t/tot;z=z0+(z1-z0)*e;kx=1920/W*z;T=np.array([[kx,0,(1920-W*kx)*cx],[0,kx,(1080-H*kx)*cy]]);out=cv2.warpAffine(f,T,(1920,1080),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        pr.stdin.write(out.clip(0,255).astype(np.uint8).tobytes())
    pr.stdin.close();assert pr.wait()==0;open(mkf,'w').write(key);print(id,ph,len(L),round(tot,2),flush=True)
