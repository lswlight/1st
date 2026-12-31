"""전체 소리: 목소리(문장마다 크기 맞춤) + 유세 원음 + 직접 만든 음악 + 효과음 → full/voice.wav, full/mix.wav, full/목소리만.mp3"""
import json,sys,os,wave,subprocess,numpy as np
os.chdir('/tmp/claude-0/s/630899010996/scratchpad');R=48000
S=json.load(open('full/scenes.json'));T=S[-1]['start']+S[-1]['dur'];n=int(T*R)+R;v=np.zeros(n)
def rd(f):
    w=wave.open(f);x=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768;k=len(x)*2;X=np.fft.rfft(x);Y=np.zeros(k//2+1,complex);Y[:len(X)]=X*2;return np.fft.irfft(Y,k)
for s in S:
    if s['wav']:x=rd(f'cut/{s["wav"]}.wav');i=int((s['start']+s['lead'])*R);v[i:i+len(x)]+=x
    if s['kind']=='speech':
        x=np.frombuffer(subprocess.run('ffmpeg -v error -i out/인트로_유세발언_국제신문.mp4 -ac 1 -ar 48000 -f f32le -'.split(),capture_output=True).stdout,np.float32).copy()
        F=x[:len(x)//480*480].reshape(-1,480);r=np.sqrt((F**2).mean(1));x*=.1/np.sqrt((r[r>.02]**2).mean());x[:480]*=np.linspace(0,1,480);x[-4800:]*=np.linspace(1,0,4800);i=int(s['start']*R);v[i:i+len(x)]+=x
v=v[:int(T*R)];w=wave.open('full/voice.wav','wb');w.setparams((1,2,R,0,'NONE',''));w.writeframes((np.clip(v,-1,1)*32767).astype(np.int16).tobytes());w.close()
# 음악: 장이 바뀔 때 곡이 바뀐다
sys.path.insert(0,'/home/user/1st/episodes/직업티어표/조립');import 음악 as M
P=json.load(open('full/parts.json'));st=[p[0] for p in P]+[T];by={s['id']:s for s in S};q=lambda a,b:(by[a]['start'],by[b]['start']+by[b]['dur'])
M.SONG=(M.SONG*2)[:len(P)];Q=[q('1-1','1-2'),q('3-1','3-1'),q('66-1','67'),q('70','70')];M.plan=lambda:(st,Q);M.hits=lambda S_,path,sr=48000:wave.open(path,'wb').__class__ and (lambda h:(h.setparams((1,2,sr,0,'NONE','')),h.writeframes(np.zeros(int((S_[-1]+4)*sr),np.int16).tobytes()),h.close()))(wave.open(path,'wb'))
M.main('full/voice.wav','full/vm.wav')
g=np.random.default_rng(5);z=np.zeros(n+R)
def add(t,y):i=max(0,int(t*R));z[i:i+len(y)]+=y
def noise(d,lo,hi):m=int(d*R);X=np.fft.rfft(g.standard_normal(m));f=np.fft.rfftfreq(m,1/R);X*=(f>lo)*(f<hi);y=np.fft.irfft(X,m);return y/abs(y).max()
def whoosh():d=.30;y=noise(d,500,3500)*np.sin(np.linspace(0,np.pi,int(d*R)))**2;return y*.05
def tok():u=np.arange(int(.09*R))/R;return .10*np.sin(2*np.pi*820*u)*np.exp(-u*60)*np.minimum(1,u*900)
def thump(a=.24):u=np.arange(int(.35*R))/R;y=a*np.sin(2*np.pi*(62*u+28*(1-np.exp(-u*30))/30*2))*np.exp(-u*13)*np.minimum(1,u*500);k=noise(.05,900,4000)*np.exp(-np.arange(int(.05*R))/R*70)*.05;y[:len(k)]+=k;return y
last=-1
for t,k in json.load(open('full/sfx.json')):
    if k=='whoosh':add(t-.15,whoosh())
    elif k=='tok':add(t,tok())
    elif k=='thump':add(t,thump())
    else:add(t,thump(.42))
w=wave.open('full/sfx.wav','wb');w.setparams((1,2,R,0,'NONE',''));w.writeframes((np.clip(z[:int(T*R)],-1,1)*32767).astype(np.int16).tobytes());w.close()
def I(f):
    e=subprocess.run(['ffmpeg','-i',f,'-af','loudnorm=print_format=json','-f','null','-'],capture_output=True,text=True).stderr;j=json.loads(e[e.rindex('{'):]);return float(j['input_i']),float(j['input_tp'])
subprocess.run('ffmpeg -y -v error -i full/vm.wav -i full/sfx.wav -filter_complex [1]aformat=channel_layouts=stereo[s];[0][s]amix=inputs=2:duration=first:normalize=0[o] -map [o] -c:a pcm_f32le full/m0.wav'.split(),check=True)
i,_=I('full/m0.wav');subprocess.run(['ffmpeg','-y','-v','error','-i','full/m0.wav','-af',f'volume={-14.8-i}dB,alimiter=limit=0.85:level=0:attack=3:release=60','-ar','48000','full/mix.wav'],check=True);print('전체',T,'크기',I('full/mix.wav'))
i,_=I('full/voice.wav');subprocess.run(['ffmpeg','-y','-v','error','-i','full/voice.wav','-af',f'volume={-15-i}dB,alimiter=limit=0.85:level=0','-ar','48000','-b:a','192k','full/목소리만.mp3'],check=True)
