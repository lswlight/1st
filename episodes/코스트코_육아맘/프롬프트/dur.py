import json,re,glob,subprocess,difflib,sys,numpy as np
N=lambda s:re.sub(r'[^0-9A-Za-z가-힣]','',s)
T={int(m[1]):m[3] for m in re.finditer(r'^(\d+)\\\. \[(그림|그래픽)\] (.*?)\s*$',open('../v5/doc.md').read(),re.M)}
assert len(T)==290
from faster_whisper import WhisperModel
M=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=4)
s,_=M.transcribe(np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','../nar/232-262.wav','-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768,language='ko',beam_size=5,word_timestamps=True,condition_on_previous_text=False)
W={'232-262':[[w.word,w.start,w.end] for x in s for w in x.words]}
D={}
for f in sorted(glob.glob('../nar/???-???.json')):
    k=f[-12:-5];a,b=map(int,k.split('-'));w=W.get(k) or json.load(open(f))
    end=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f[:-4]+'wav'],capture_output=True,text=True).stdout)
    h='';own=[]
    for i,x in enumerate(w):q=N(x[0]);h+=q;own+=[i]*len(q)
    r='';st={}
    for n in range(a,b+1):st[n]=len(r);r+=N(T[n])
    mp={}
    for i,j,l in difflib.SequenceMatcher(None,r,h,autojunk=False).get_matching_blocks():
        for z in range(l):mp[i+z]=j+z
    S={}
    for n in range(a,b+1):
        c=next((c for c in range(st[n],st[n]+12) if c in mp),None)
        j=max(0,mp[c]-(c-st[n])) if c is not None else None
        S[n]=w[own[j]][1] if j is not None else None
    for n in range(a,b+1):
        e=S[n+1] if n<b else end
        D[n]=round(e-S[n],1) if e is not None and S[n] is not None else None
json.dump(D,open('dur.json','w'));print({n:d for n,d in D.items() if d is None or d>7.5 or d<1.8});print(sum(d or 0 for d in D.values())/60)
