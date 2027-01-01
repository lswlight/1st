"""민이 장면 여섯 개의 소리를 화면 길이 그대로 16k로 자른다. 편집본과 같은 자리(앞 0.12초)."""
import re,subprocess,numpy as np,wave
J={'s0':('00B',0,5.12),'s7':('01',0,6.35),'s23':('02',36.2,40.58),'s31':('03',15.6,24.3),'s35':('04',6.76,13.82),'s36':('04',14.95,20.45)}
for n,(f,s,e) in J.items():
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(s),'-t',str(round(e-s,3)),'-i',f'../ep1/{f}.wav','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True,check=True).stdout,np.int16)
    L=round(round((e-s+.42)*30)/30*16000);y=np.zeros(L,np.int16);y[1920:1920+len(x)]=x[:L-1920];w=wave.open(n+'.wav','wb');w.setparams((1,2,16000,0,'NONE',''));w.writeframes(y.tobytes());w.close();print(n,L/16000)
