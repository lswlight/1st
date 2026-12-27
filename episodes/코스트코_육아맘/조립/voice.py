"""확정 대본 + 녹음 14파일(+066 재녹음) → clips/NNN.wav(48k), clips.json"""
import json,re,difflib,subprocess,os,wave,glob
import numpy as np
SR=48000;HOP=480;N=lambda s:re.sub(r'[^0-9A-Za-z가-힣]','',s)
T={int(m[1]):m[2].strip() for l in open('../v5/plain.txt') if (m:=re.match(r'(\d+)[ \t.]+(.+)',l))}
assert sorted(T)==list(range(1,291)),len(T)
RD={int(m[1]):m[2].strip() for l in open('../v5/코스트코_육아맘_나레이션_읽기.txt') if (m:=re.match(r'\s*(\d+)[\t .]+(.+)',l))}
print('읽는 글',len(RD),'다른 글',[n for n in T if N(RD.get(n,''))!=N(T[n])][:40])
def pcm(p):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)
def env(x):n=len(x)//HOP;return 20*np.log10(np.sqrt((x[:n*HOP].reshape(n,HOP)**2).mean(1))+1e-9)
def rms(x):e=env(x);m=e>-40;return 10**(e[m].mean()/20)
seg={};files=sorted(f for f in glob.glob('../nar/*.wav') if re.search(r'/\d{3}-\d{3}\.wav$',f))
for f in files:
    a,b=map(int,re.findall(r'(\d{3})-(\d{3})',f)[0]);x=pcm(f);W=json.load(open('w232.json' if '232-262' in f else f[:-3]+'json'));e=env(x);fn=os.path.basename(f)[:-4]
    H='';ow=[]
    for k,(w,s,t) in enumerate(W):h=N(w);H+=h;ow+=[k]*len(h)
    Rr='';own=[]
    for n in range(a,b+1):h=N(RD.get(n,T[n]));Rr+=h;own+=[n]*len(h)
    first,last={},{}
    for u,p,q,s,t in difflib.SequenceMatcher(None,Rr,H,autojunk=False).get_opcodes():
        if u=='equal':
            for k in range(q-p):n=own[p+k];first.setdefault(n,ow[s+k]);last[n]=ow[s+k]
    B=[0.0]
    for n in range(a,b):
        lo=(W[last[n]][1]+W[last[n]][2])/2;hi=W[first[n+1]][2];q=e[int(lo*100):int(hi*100)+5]<-42;best=(0,0);k=0
        while k<len(q):
            if q[k]:
                j=k
                while j<len(q) and q[j]:j+=1
                best=max(best,(j-k,k));k=j
            else:k+=1
        if best[0]<25:print('짧은 쉼',n,best)
        B.append(lo+(best[1]+best[0]/2)/100)
    B.append(len(x)/SR)
    for n in range(a,b+1):s,t=B[n-a],B[n-a+1];seg[n]=[x[int(s*SR):int(t*SR)],[[w[1]-s,w[2]-s,w[0]] for w in W if s<=(w[1]+w[2])/2<t],fn]
ref={f:np.median([rms(v[0]) for v in seg.values() if v[2]==f]) for f in {v[2] for v in seg.values()}}
glob_=np.median(list(ref.values()));print('파일별 dB',{f:round(20*np.log10(v/glob_),1) for f,v in sorted(ref.items())})
if not os.path.exists('w066.json'):
    from faster_whisper import WhisperModel
    M=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=4)
    s,_=M.transcribe(np.ascontiguousarray(pcm('../nar/066_재녹음.wav')[::3]),language='ko',beam_size=5,word_timestamps=True,condition_on_previous_text=False)
    json.dump([[w.start,w.end,w.word] for y in s for w in y.words],open('w066.json','w'),ensure_ascii=False)
y=pcm('../nar/066_재녹음.wav');y=y*(ref[seg[66][2]]/rms(y));seg[66]=[y,json.load(open('w066.json')),seg[66][2]];print('066',''.join(w[2] for w in seg[66][1]),'|',T[66])
out=[]
for n in range(1,291):
    x,ws,f=seg[n];x=x*(glob_/ref[f]);e=env(x);on=np.where(e>-42)[0];a=max(0,on[0]-4);b=min(len(e),on[-1]+10);y=x[a*HOP:b*HOP];q=env(y)<-42;keep=np.ones(len(y),bool);cut=[];k=0
    while k<len(q):
        if q[k]:
            j=k
            while j<len(q) and q[j]:j+=1
            if j-k>90:keep[(k+30)*HOP:(j-30)*HOP]=False;cut.append((k*.01+.3,(j-k-60)*.01));print('줄임',n,(j-k)/100)
            k=j
        else:k+=1
    y=y[keep]
    def rel(t):
        r=t-a*.01;s=r
        for c,d in cut:
            if r>c+d:s-=d
            elif r>c:s-=r-c
        return float(max(0,min(s,len(y)/SR)))
    w=wave.open(f'clips/{n:03d}.wav','wb');w.setparams((1,2,SR,0,'NONE',''));w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes());w.close()
    out.append(dict(no=n,text=T[n],file=f'clips/{n:03d}.wav',dur=len(y)/SR,words=[[rel(s),rel(t),z.strip()] for s,t,z in ws]))
json.dump(out,open('clips.json','w'),ensure_ascii=False)
d=[o['dur'] for o in out];print(len(out),'말 합 %.1f'%sum(d),'최소/최대 %.2f %.2f'%(min(d),max(d)))
import re as _r
bad=[(o['no'],o['text'],' '.join(w[2] for w in o['words'])) for o in out if difflib.SequenceMatcher(None,N(RD.get(o['no'],o['text'])),N(''.join(w[2] for w in o['words']))).ratio()<.75];print('받아쓰기 낮음',bad)
