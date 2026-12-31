import json,sys,wave,numpy as np
from faster_whisper import WhisperModel
i=int(sys.argv[1]);J=json.load(open('full/lines.json'));m=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=2,local_files_only=True);o={}
for k in list(J)[i::2]:
    w=wave.open(f'cut/{k}.wav');x=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768;n=int(len(x)*2/3);x=np.interp(np.arange(n)*1.5,np.arange(len(x)),x).astype(np.float32)
    W=[(round(float(q.start),2),round(float(q.end),2),q.word) for s in m.transcribe(x,language='ko',word_timestamps=True,beam_size=3)[0] for q in s.words];o[k]=W
    print(k,round(J[k]['dur'],2),''.join(q[2] for q in W),'|',J[k]['text'],flush=True);json.dump(o,open(f'full/w{i}.json','w'),ensure_ascii=False)
