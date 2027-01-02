"""녹음을 문장별로 자르고 1.1배(atempo)로 바꾼다 → q00.wav …(48k, 대사 순서). 앞쪽 지시문은 버린다. 입 모양용 16k 소리도 만든다."""
import subprocess,numpy as np,wave
Q=[(0,10.66,14.2),(0,15.26,19.18),(0,20.12,23.64),(1,9.8,14.32),(1,15.38,19.98),(2,9.46,12.34),(2,13.44,18.64),(2,19.58,22.7),(2,23.42,27.78),(2,28.58,33.38),(2,34.16,38.8),(2,39.56,44.08),(3,9.78,15.52),(3,16.56,21.4),(3,22.58,28.84),(4,9.96,13.9),(4,15.22,19.18),(4,20.28,24.52),(5,10.28,14.2),(5,15.1,20.16)]
for i,(f,s,e) in enumerate(Q):
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'n{f}.wav','-af',f'atrim={s-.06}:{e+.1},asetpts=PTS-STARTPTS,atempo=1.1,aresample=48000','-ac','1',f'q{i:02}.wav'],check=True)
    w=wave.open(f'q{i:02}.wav');print(i,round(w.getnframes()/48000,2),end=' | ')
for i in (5,19):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'q{i:02}.wav','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16)
    L=round(round((len(x)/16000+.42)*30)/30*16000);y=np.zeros(L,np.int16);y[1920:1920+len(x)]=x[:L-1920]
    w=wave.open(f'../ls/t{i}.wav','wb');w.setparams((1,2,16000,0,'NONE',''));w.writeframes(y.tobytes());w.close();print('\nt',i,L/16000)
