import json,wave,numpy as np,subprocess,re
T=json.load(open('timeline.json'));SR=48000;b=np.zeros(int(T['total']*SR)+10,np.float32)
for c in T['lines']:
    x=np.frombuffer(wave.open(c['file']).readframes(10**9),'<i2')/32768.;i=int(c['t0']*SR);b[i:i+len(x)]+=x
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','tmp/raw.wav'],input=b.tobytes(),check=True)
def m(p):
    o=subprocess.run(['ffmpeg','-nostats','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',o)[-1])
r=lambda i,f,o:subprocess.run(['ffmpeg','-y','-v','error','-i',i,'-af',f,'-ar','48000','-ac','2',o],check=True)
I=m('tmp/raw.wav')[0];r('tmp/raw.wav',f'volume={-20-I:.2f}dB,highpass=f=70,acompressor=threshold=-24dB:ratio=3:attack=8:release=200:makeup=2,aresample=192000,alimiter=limit=0.8:attack=3:release=60:level=false','tmp/n1.wav')
g=0
for _ in range(3):
    g+=-14-m('tmp/n1.wav')[0] if g==0 else -14-I;r('tmp/n1.wav',f'volume={g:.2f}dB,aresample=192000,alimiter=limit=0.80:attack=2:release=50:level=false','out/narr.wav');I,tp=m('out/narr.wav');print(I,tp)
