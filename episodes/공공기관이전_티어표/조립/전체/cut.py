import re,wave,json,numpy as np,sys
sys.path.insert(0,'/home/user/1st/episodes/사이버캡_택시/대본')
B='/home/user/1st/episodes/공공기관이전_티어표/대본/'
def rd(f):
    w=wave.open(f);assert w.getframerate()==24000;return np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
L={}
for l in open(B+'녹음원고3_읽기.txt'):
    m=re.match(r'0(\d\d) (.+)',l)
    if m:L[int(m[1])]=m[2].strip()
F=[('00_오프닝_001-007',[str(i) if i not in(4,6,7) else 'x%d'%i for i in range(1,8)],[L[i] for i in range(1,8)])]
for n,a,b in[('01_맵과스탯_008-015',8,15),('02_D등급_016-029',16,29),('03_C등급_030-042',30,42),('04_B등급_043-049',43,49),('05_A등급_050-059',50,59),('06_S등급_060-067',60,67),('07_결론_068-072',68,72)]:
    F.append((n,[('x%d'%i if i in(12,32,39) else str(i)) for i in range(a,b+1)],[L[i] for i in range(a,b+1)]))
N={}
for l in open(B+'녹음원고5_새문장.txt'):
    m=re.match(r'([\d-]+)\. (.+)',l)
    if m:N[m[1]]=m[2].strip()
sp=lambda s:s.replace('1억 3천만','일억 삼천만')
F.append(('08A',['x1','6','7','12','32','39','58-1','58-2','x59'],[L[1]]+[sp(N[k]) for k in('6','7','12','32','39','58-1','58-2')]+[L[59]]))
F.append(('06b_인터뷰_민이_B',['x66','66-1','66-2','66-5','x67'],[L[66],'그래서 이런 상황에 놓인 직원을, 가상 인터뷰로 만나 봤어요.','연봉이 이렇게 높은데, 왜 고민하세요?','그럼 혼자 내려가시는 건요?',L[67]]))
F.append(('06c_인터뷰_남자_Iapetus',['66-3','66-4','66-6'],['연봉은 좋죠. 그런데 저만 가면 되는 게 아니잖아요.','아내 직장도, 아이 학교도 다 여기 있거든요.','그럼 아이는 주말에만 보겠죠. 그게 제일 걸려요.']))
H=240;inf=1e9;out={}
for f,ids,tx in F:
    x=rd(f'clean/{f}.wav');n=len(x)//H;d=20*np.log10(np.sqrt((x[:n*H].reshape(n,H)**2).mean(1))+1e-7);q=d<-40;g=[];i=0
    while i<n:
        j=i
        while j<n and q[j]:j+=1
        if j-i>=12:g.append((i,j))
        i=max(j,i+1)
    s0=g[0][1] if g and g[0][0]==0 else 0; e0=g[-1][0] if g and g[-1][1]==n else n
    g=[a for a in g if a[0]>0 and a[1]<n]
    # 말한 시간만(0.12초 넘는 쉼 제외) 글자 수에 맞춘다
    voiced=np.cumsum(np.r_[0,~np.array([any(a<=k<b for a,b in g) for k in range(n)])]);c=np.array([len(re.sub(r'[^가-힣]','',t)) for t in tx],float);tot=voiced[e0]-voiced[s0];ex=c/c.sum()*tot
    P=[(s0,s0)]+g+[(e0,e0)];K=len(tx);D=np.full((K+1,len(P)),inf);BK={};D[0,0]=0
    for k in range(1,K+1):
        for j in range(k,len(P)):
            if (k==K)!=(j==len(P)-1):continue
            for i in range(k-1,j):
                if D[k-1,i]>=inf:continue
                v=voiced[P[j][0]]-voiced[P[i][1]];co=D[k-1,i]+((v-ex[k-1])/(.10*ex[k-1]+8))**2-(0 if k==K else 9*min(1,(P[j][1]-P[j][0])/70))
                if co<D[k,j]:D[k,j]=co;BK[k,j]=i
    j=len(P)-1;S=[]
    for k in range(K,0,-1):i=BK[k,j];S.append((P[i][1],P[j][0]));j=i
    for id,t,(a,b) in zip(ids,tx,S[::-1]):
        if id[0]=='x':continue
        y=x[max(0,a*H-1200):b*H+2400].copy();y[:240]*=np.linspace(0,1,240);y[-960:]*=np.linspace(1,0,960)
        F0=y[:len(y)//H*H].reshape(-1,H);r=np.sqrt((F0**2).mean(1));y*=.1/np.sqrt((r[r>.02]**2).mean())
        w=wave.open(f'cut/{id}.wav','wb');w.setparams((1,2,24000,0,'NONE',''));w.writeframes((np.clip(y,-1,1)*32767).astype(np.int16).tobytes());out[id]=dict(text=t,dur=len(y)/24000,peak=float(abs(y).max()));
json.dump(out,open('full/lines.json','w'),ensure_ascii=False,indent=0);print(len(out),sum(v['dur'] for v in out.values()),max(v['peak'] for v in out.values()))
