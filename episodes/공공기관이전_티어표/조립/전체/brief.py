"""종합 요약 브리핑 녹음(brief/gemini-3.8-flash-tts.wav)을 문장으로 잘라 cut/b1~b6.wav, full/lines_b.json, full/w2.json 을 만든다"""
import sys,json,wave,glob,numpy as np
sys.path.insert(0,'/home/user/1st/episodes/공공기관이전_티어표/조립');from 숨소리지우기 import clean
T=json.load(open('brief/t.json'))[1:];w=wave.open('brief/gemini-3.8-flash-tts.wav');x,_=clean(np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768)
R=[(13.0,19.26),(19.92,26.4),(26.6,33.14),(33.58,37.96),(38.7,44.84),(45.64,53.5)]
H=240;n=len(x)//H;d=20*np.log10(np.sqrt((x[:n*H].reshape(n,H)**2).mean(1))+1e-7)<-42;L={};W={}
from faster_whisper import WhisperModel
m=WhisperModel(glob.glob('/root/.cache/huggingface/hub/models--mobiuslabsgmbh--faster-whisper-large-v3-turbo/snapshots/*')[0],device='cpu',compute_type='int8',cpu_threads=4)
for k,(a,b) in enumerate(R):
    # 가장 가까운 조용한 틈에서 자른다
    lo=int(((R[k-1][1] if k else 12.3)+a)/2*100);A=lo
    while not d[A]:A+=1
    while d[A]:A+=1
    hi=int((b+(R[k+1][0] if k<5 else len(x)/24000))/2*100);B=min(hi,n-1)
    while not d[B]:B-=1
    while d[B]:B-=1
    y=x[max(0,A*H-1200):(B+1)*H+2400].copy();y[:240]*=np.linspace(0,1,240);y[-960:]*=np.linspace(1,0,960)
    F=y[:len(y)//H*H].reshape(-1,H);r=np.sqrt((F**2).mean(1));y*=.1/np.sqrt((r[r>.02]**2).mean())
    id=f'b{k+1}';o=wave.open(f'cut/{id}.wav','wb');o.setparams((1,2,24000,0,'NONE',''));o.writeframes((np.clip(y,-1,1)*32767).astype(np.int16).tobytes());o.close();L[id]=dict(text=T[k],dur=len(y)/24000,peak=float(abs(y).max()))
    q=int(len(y)*2/3);z=np.interp(np.arange(q)*1.5,np.arange(len(y)),y).astype(np.float32);W[id]=[(round(float(v.start),2),round(float(v.end),2),v.word) for s in m.transcribe(z,language='ko',beam_size=1,word_timestamps=True)[0] for v in s.words]
    print(id,round(L[id]['dur'],2),W[id])
json.dump(L,open('full/lines_b.json','w'),ensure_ascii=False,indent=0);json.dump(W,open('full/w2.json','w'),ensure_ascii=False)
