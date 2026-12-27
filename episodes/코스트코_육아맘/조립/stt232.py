import subprocess,numpy as np,json,sys
from faster_whisper import WhisperModel
from concurrent.futures import ProcessPoolExecutor
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','../nar/232-262.wav','-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)
r=np.sqrt((x[:len(x)//160*160].reshape(-1,160)**2).mean(1))
def cutat(t):
    a=int((t-6)*100);q=r[a:a+1200]<.006;best=(0,0);k=0
    while k<len(q):
        if q[k]:
            j=k
            while j<len(q) and q[j]:j+=1
            best=max(best,(j-k,(j+k)/2));k=j
        else:k+=1
    return (a+best[1])/100
L=len(x)/16000;C=[0,cutat(L/2),L]
def f(i):
    M=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=2);s,_=M.transcribe(np.ascontiguousarray(x[int(C[i]*16000):int(C[i+1]*16000)]),language='ko',beam_size=5,word_timestamps=True,condition_on_previous_text=False)
    return [[w.word,w.start+C[i],w.end+C[i]] for y in s for w in y.words]
if __name__=='__main__':
    with ProcessPoolExecutor(2) as e:W=sum(e.map(f,[0,1]),[])
    json.dump(W,open('w232.json','w'),ensure_ascii=False);print(L,C,''.join(w[0] for w in W))
