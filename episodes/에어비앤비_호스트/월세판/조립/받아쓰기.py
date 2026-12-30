import json,sys,subprocess,numpy as np
from faster_whisper import WhisperModel
A=__import__('os').environ.get('AIR','./작업/')
f,o=sys.argv[1:]
M=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=2)
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)
s,_=M.transcribe(x,language='ko',beam_size=2,word_timestamps=True,condition_on_previous_text=False)
R=[[w.word,round(float(w.start),2),round(float(w.end),2)] for y in s for w in y.words]
json.dump(R,open(o,'w'),ensure_ascii=False);print(o,''.join(w[0] for w in R))
