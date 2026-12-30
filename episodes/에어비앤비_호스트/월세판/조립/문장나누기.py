import re,json,wave,numpy as np
A=__import__('os').environ.get('AIR','./작업/')
L=[(m[1],m[2]) for m in re.finditer(r'^\| (\S+) \| (.+?) \| \d+ \|',open(A+'doc/script.md').read(),re.M)]
assert len(L)==99
D='영일이삼사오육칠팔구'
def num(n):
    n=int(n);o='';
    if n>=10000:o+=num(n//10000)+'만';n%=10000
    for u,c in((1000,'천'),(100,'백'),(10,'십')):
        q=n//u;n%=u
        if q:o+=('' if q==1 else D[q])+c
    return o+(D[n] if n else '')
def ln(s):
    s=re.sub(r'\d[\d,]*',lambda m:num(m[0].replace(',','')),s);return len(re.findall(r'[가-힣]',s))+ (0.6*s.count('%')*3)
rd=lambda p:np.frombuffer(wave.open(p).readframes(10**9),'<i2')/32768.
SR=24000;hop=240;out=[]
for p in range(3):
    x=rd(A+f'aud/airbnb_rent_short_99_aoede_1.2x_part{p+1}.wav');n=len(x)//hop
    r=np.sqrt((x[:n*hop].reshape(n,hop)**2).mean(1));db=20*np.log10(r+1e-6);v=db>-42
    # 말 구간
    seg=[];i=0
    while i<n:
        if v[i]:
            j=i
            while j<n and v[j]:j+=1
            if seg and i-seg[-1][1]<8:seg[-1][1]=j
            else:seg.append([i,j])
            i=j
        else:i+=1
    seg=[s for s in seg if s[1]-s[0]>=4]
    q0=[0,30,63,99];K=q0[p+1]-q0[p];S=L[q0[p]:q0[p+1]];w=np.array([ln(t) for _,t in S]);m=len(seg)
    voiced=sum(b-a for a,b in seg);rate=voiced/w.sum()
    INF=1e18;dp=np.full((K+1,m+1),INF);bk={};dp[0,0]=0
    for k in range(1,K+1):
        for e in range(k,m+1):
            for s in range(max(k-1,e-9),e):
                if dp[k-1,s]>=INF:continue
                d=sum(b-a for a,b in seg[s:e]);inner=[seg[q+1][0]-seg[q][1] for q in range(s,e-1)]
                c=((d/rate-w[k-1])/4)**2+sum(max(0,(g-20)/12) for g in inner)
                if s>0:c+=max(0,(45-(seg[s][0]-seg[s-1][1]))/12)
                if dp[k-1,s]+c<dp[k,e]:dp[k,e]=dp[k-1,s]+c;bk[k,e]=s
    e=m;R=[]
    for k in range(K,0,-1):s=bk[k,e];R.append((seg[s][0],seg[e-1][1],max([seg[q+1][0]-seg[q][1] for q in range(s,e-1)] or [0])));e=s
    R.reverse()
    for (c,t),(a,b,g),q in zip(S,R,w):out.append(dict(cut=c,text=t,part=p+1,a=a/100,b=b/100,d=(b-a)/100,cps=float(q)/((b-a)/100),inner=g/100))
    gaps=[R[i+1][0]-R[i][1] for i in range(K-1)];print(p+1,'segs',m,'mingap',min(gaps),'median',np.median(gaps),'max inner',max(r[2] for r in R))
c=np.array([o['cps'] for o in out]);print('cps',c.mean(),c.min(),c.max())
for o in out:
    if abs(o['cps']-c.mean())>1.3 or o['inner']>.35:print(o)
json.dump(out,open(A+'work/seg.json','w'),ensure_ascii=False,indent=0)

import difflib
for p in range(3):
    W=json.load(open(A+f'work/s{p+1}.json'));O=[o for o in out if o['part']==p+1]
    for o in O:
        h=''.join(w[0] for w in W if o['a']-.15<=(w[1]+w[2])/2<=o['b']+.15).strip()
        n=lambda s:re.sub(r'[^가-힣0-9]','',s)
        r=difflib.SequenceMatcher(None,n(o['text']),n(h)).ratio()
        if r<.93:print(o['cut'],round(r,2),o['text'],'|',h)
