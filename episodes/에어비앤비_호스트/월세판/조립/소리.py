"""목소리 배치 + 직접 만든 배경 음악 + 빗소리 → 완성 영상. 크레딧 0.
준비: apt-get install fluidsynth fluid-soundfont-gm, pip install mido"""
import json,os,random,re,subprocess,wave,numpy as np,mido
A=os.environ.get('AIR','./작업/');SR=48000;J=json.load(open(A+'work/tl.json'));T=J['T'];TOT=J['total'];SG={o['cut']:o for o in json.load(open(A+'work/seg.json'))}
P=A+'aud/airbnb_rent_short_';run=lambda *a:subprocess.run(['ffmpeg','-y','-v','error',*a],check=True)
def rd(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ar','48000','-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
W={i:rd(f'{P}99_aoede_1.2x_part{i}.wav') for i in(1,2,3)};RT=rd(P+'092_aoede_1.2x_retake.wav')
ref=np.sqrt(np.mean(W[3][W[3]**2>1e-5]**2));RT=RT*ref/np.sqrt(np.mean(RT[RT**2>1e-5]**2))
v=np.zeros(int(TOT*SR)+SR,np.float32)
for x in T:
    if x['kind']!='p':continue
    if x['k']=='S093':w=RT.copy();i=int((x['v'])*SR)
    else:
        o=SG[x['k']];a=max(0,o['a']-.06);w=W[o['part']][int(a*SR):int((o['b']+.14)*SR)].copy();i=int((x['v']-(o['a']-a))*SR)
    n=int(.02*SR);w[:n]*=np.linspace(0,1,n);w[-n:]*=np.linspace(1,0,n);v[i:i+len(w)]+=w
def wr(p,z):
    with wave.open(p,'wb') as h:h.setnchannels(1);h.setsampwidth(2);h.setframerate(SR);h.writeframes((np.clip(z,-1,1)*32767).astype('<i2').tobytes())
wr(A+'work/voice0.wav',v[:int(TOT*SR)]*.7)
run('-i',A+'work/voice0.wav','-af','highpass=f=70,acompressor=threshold=-24dB:ratio=3:attack=8:release=200:makeup=2',A+'work/voice.wav')
# ---- 음악
BPM,TPB=72,480;B=60/BPM;BAR=4*B
C={'Am7':(45,[57,60,64,67]),'Fmaj7':(41,[57,60,64,65]),'Cmaj7':(48,[55,59,60,64]),'G6':(43,[55,59,62,64]),'Dm7':(50,[57,60,62,65]),'Em7':(40,[55,59,62,64]),'F':(41,[57,60,65,69]),'C':(48,[55,60,64,67]),'G':(43,[55,59,62,67]),'Am':(45,[57,60,64,69]),'Dm':(38,[53,57,62,65]),'E':(40,[56,59,64,68])}
at=lambda k:next(x['s'] for x in T if x['k']==k)
SEC=[(0,'Am7 Fmaj7 Dm7 Em7',4,1),(at('S001'),'Cmaj7 Am7 Fmaj7 G6',0,0),(at('S013'),'Fmaj7 G6 Em7 Am7',24,1),(at('S026'),'Am7 Fmaj7 Cmaj7 G6',24,1),(at('S042'),'C G Am7 Fmaj7',4,1),(at('S057'),'Am7 Em7 Fmaj7 G6',4,1),(at('S065'),'Am Dm Am E',0,-1),(at('S079'),'Dm7 Am7 Fmaj7 G6',0,0),(at('S087'),'Am7 Fmaj7 Dm7 Em7',4,1),(at('S097'),'C G Am7 F',0,0),(TOT,)]
R=random.Random(5);E=[]
def note(t,c,n,vel,d):E.append((t,1,c,n,max(1,min(127,int(vel+R.uniform(-4,4))))));E.append((t+d,0,c,n,0))
for q,(a,cs,ins,md) in enumerate(SEC[:-1]):
    b=SEC[q+1][0];cs=cs.split();E.append((a,2,0,ins,0));n=0;last=74
    while a+n*BAR<b-.6:
        t=a+n*BAR;root,ch=C[cs[n%4]];e=min(BAR,b-t)
        for x in ch:note(t,1,x,40 if md>=0 else 48,e-.05)
        if md>=0:note(t,2,root-12 if root>45 else root,56,min(e,B*2.6))
        for j,x in enumerate((0,2,1,3,2,1,3,2) if n%2 else (0,1,2,3,1,2,3,1)):
            u=t+j*B/2
            if u<b-.5 and (md>=0 or j in(0,3)) and not(j in(3,6) and R.random()<.35 and md>=0):note(u,0,ch[x],48 if j%4==0 else 40,B*1.5)
        if n%4 in(1,3) and md>=0:
            for u in R.sample([0,1,2,3],2):
                if t+u*B<b-1.5:last=min((x+12*o for x in ch for o in(1,2)),key=lambda z:abs(z-last-R.choice([-3,2,4]))+(z==last)*3);note(t+u*B,3,last,42,B*1.8)
        if md==1 and n:
            for j in range(8):
                u=t+j*B/2
                if u<b-.8:
                    note(u,9,42,22,.1)
                    if j in(0,5):note(u,9,36,44,.1)
                    if j in(2,6):note(u,9,37,30,.1)
        n+=1
m=mido.MidiFile(ticks_per_beat=TPB);tr=mido.MidiTrack();m.tracks.append(tr);tr.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(BPM)))
for c,p in((1,89),(2,32),(3,11)):tr.append(mido.Message('program_change',channel=c,program=p))
for c,vol in((0,92),(1,58),(2,92),(3,64),(9,56)):tr.append(mido.Message('control_change',channel=c,control=7,value=vol));tr.append(mido.Message('control_change',channel=c,control=91,value=60))
now=0
for t,k,c,n,x in sorted(E,key=lambda e:(e[0],{0:0,2:1,1:2}[e[1]])):
    tk=round(t*BPM/60*TPB);d=max(0,tk-now);now+=d;tr.append(mido.Message('program_change',channel=c,program=n,time=d) if k==2 else mido.Message('note_on' if k else 'note_off',channel=c,note=n,velocity=x,time=d))
m.save(A+'work/m.mid');subprocess.run(['fluidsynth','-ni','-g','0.6','-r','48000','-F',A+'work/m0.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',A+'work/m.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
# ---- 빗소리(S065~S068, S074~S076)
g=np.random.default_rng(2);z=np.zeros(int(TOT*SR),np.float32)
for a,b in((at('S065'),at('S069')),(at('S074'),at('S077'))):
    n=int((b-a)*SR);w=g.standard_normal(n).astype(np.float32)*.12;f=int(.8*SR);w[:f]*=np.linspace(0,1,f);w[-f:]*=np.linspace(1,0,f);z[int(a*SR):int(a*SR)+n]=w
wr(A+'work/rain0.wav',z);run('-i',A+'work/rain0.wav','-af','highpass=f=500,lowpass=f=5000,volume=-13dB',A+'work/rain.wav')
run('-i',A+'work/voice.wav','-i',A+'work/m0.wav','-i',A+'work/rain.wav','-filter_complex',f"[1]lowpass=f=6500,equalizer=f=1800:t=q:w=1.2:g=-4,loudnorm=I=-35:TP=-9:LRA=5,aresample=48000,atrim=0:{TOT},afade=t=in:d=1,afade=t=out:st={TOT-3}:d=3[m];[0]aformat=channel_layouts=stereo,asplit[v][k];[m][k]sidechaincompress=threshold=0.03:ratio=3:attack=40:release=500[d];[2]aformat=channel_layouts=stereo[r];[v][d][r]amix=3:normalize=0[o]",'-map','[o]','-ar','48000','-c:a','pcm_f32le',A+'work/mix.wav')
def M(p):
    o=subprocess.run(['ffmpeg','-nostats','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',o)[-1])
G=0;I=M(A+'work/mix.wav')[0]
for _ in range(3):G+=-14-I;run('-i',A+'work/mix.wav','-af',f'volume={G:.2f}dB,aresample=192000,alimiter=limit=0.80:attack=2:release=50:level=false','-ar','48000',A+'out/소리.wav');I,tp=M(A+'out/소리.wav');print(I,tp)
