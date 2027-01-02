"""본인 말: 구간을 잘라 이어 붙이고, 말 사이 긴 빈틈은 0.35초로 줄인다 → u이름.wav (48k). 바람 소리도 줄인다."""
import subprocess,numpy as np,wave
SR=48000
U={'l':('063025',[(20.7,25.75)]),'m':('070247',[(13.9,17.35)]),'n':('070708',[(139.1,144.1)]),'o':('070708',[(195.9,199),(202.3,206.3)]),'p':('070708',[(215.4,218.4),(220.0,221.95),(223.3,225)]),'q':('070708',[(233.8,235.9)]),'r':('070708',[(151.7,158.35)])}
for n,(f,P) in U.items():
    y=[]
    for s,e in P:
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(s),'-t',str(round(e-s,3)),'-i',f'../raw2/{f}.mp4','-vn','-ac','1','-ar',str(SR),'-af','highpass=f=110:p=2,afftdn=nr=12:nf=-38','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
        y.append(x)
    x=np.concatenate([np.r_[p,np.zeros(0)] for p in y]);h=SR//50;m=len(x)//h;r=np.sqrt((x[:m*h].reshape(-1,h)**2).mean(1));r=np.convolve(r,np.ones(5)/5,'same');t=np.percentile(r,92)*.2;v=r>t
    keep=np.ones(m,bool);i=0
    while i<m:
        if not v[i]:
            j=i
            while j<m and not v[j]: j+=1
            if j-i>22: keep[i+(3 if i==0 else 9):j-(3 if j==m else 9)]=False
            i=j
        else:i+=1
    out=[];i=0;k=SR//60
    while i<m:
        if keep[i]:
            j=i
            while j<m and keep[j]: j+=1
            g=x[i*h:j*h].copy();g[:k]*=np.linspace(0,1,k);g[-k:]*=np.linspace(1,0,k);out.append(g);i=j
        else:i+=1
    z=np.concatenate(out);w=wave.open(f'u{n}.wav','wb');w.setparams((1,2,SR,0,'NONE',''));w.writeframes((z/max(abs(z).max(),1e-6)*.9*32767).astype('<i2').tobytes());w.close();print(n,round(len(x)/SR,2),'→',round(len(z)/SR,2))
