"""새 인트로 여섯 문장의 긴 쉼을 줄이고 음량을 맞춰 이어 붙인다. 작업 폴더에서 실행(in6/1~6.wav, op2/00.wav 필요, 녹음은 커밋하지 않음)"""
import wave,numpy as np
S=24000; rd=lambda n:np.frombuffer(wave.open(n).readframes(10**8),np.int16)/32768.
def tr(a,p=.06):
    r=np.array([np.sqrt((a[i:i+240]**2).mean()) for i in range(0,len(a)-240,240)]); v=np.where(r>.012)[0]; return a[max(0,int(v[0]*240-p*S)):int(v[-1]*240+240+p*S)]
def pause(a,mx):      # 말 사이 쉼이 mx초보다 길면 mx초로
    r=np.array([np.sqrt((a[i:i+240]**2).mean()) for i in range(0,len(a)-240,240)])<.008; o=[];i=0;last=0
    while i<len(r):
        if r[i]:
            j=i
            while j<len(r) and r[j]: j+=1
            if (j-i)*.01>mx: c=int((i+mx*50)*240); d=int((j-mx*50)*240); o.append(a[last:c]); last=d
            i=j
        else: i+=1
    return np.concatenate(o+[a[last:]])
rms=lambda a:np.sqrt((a[abs(a)>.01]**2).mean())
ref=rms(rd('op2/00.wav')); P=[]; t=0; T=[]
for i,(mx,gap) in enumerate(((.5,.45),(.4,.45),(.5,.4),(.5,.6),(.5,.5),(.5,0)),1):
    a=pause(tr(rd(f'in6/{i}.wav')),mx); a=a*ref/rms(a); a=np.tanh(a*1.0) if abs(a).max()>.98 else a
    if i==1: o=wave.open('in6/n1.wav','wb'); o.setparams((1,2,S,0,'NONE','')); o.writeframes((a*32767).astype(np.int16).tobytes()); o.close()
    T.append((round(t,2),round(t+len(a)/S,2))); P+= [a,np.zeros(int(gap*S))]; t+=len(a)/S+gap
x=np.concatenate(P); o=wave.open('in6/00.wav','wb'); o.setparams((1,2,S,0,'NONE','')); o.writeframes((x.clip(-1,1)*32767).astype(np.int16).tobytes()); o.close(); print(T,len(x)/S)
