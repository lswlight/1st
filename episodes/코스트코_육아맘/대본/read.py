import re
from collections import Counter
D='영일이삼사오육칠팔구'
def s4(n):
    r=''
    for u,k in((1000,'천'),(100,'백'),(10,'십'),(1,'')):
        d=n//u;n%=u
        if d: r+=('' if d==1 and k else D[d])+k
    return r
def sino(n):
    o,m,r=n//10**8,n//10**4%10**4,n%10**4;p=[]
    if o:p.append(s4(o)+'억')
    if m:p.append(('' if m==1 and not o else s4(m))+'만')
    if r:p.append(s4(r))
    return ' '.join(p)
def conv(t):
    t=re.sub(r'(?<!\d)6월','유월',t);t=re.sub(r'(?<!\d)10월','시월',t)
    t=t.replace('1억 1,000만','일억 천만').replace('2%','이 퍼센트')
    def f(m):
        n=int(m[1].replace(',',''));w=m[2]
        if w=='만': return sino(n*10000)
        if w=='만 원': return sino(n*10000)+' 원'
        r=sino(n)
        if w in('원','년','분','도','주','개월','개'):return r+' '+w
        return r+w
    t=t.replace('2026년','이천이십육년')
    return re.sub(r'(\d[\d,]*)(만 원|만|원|년|분|도|주|개월|개|월|)',f,t)
ch=None;out=[];n=0;num=[]
for l in open('src.txt'):
    l=l.strip();m=re.match(r'== (.*) ==',l)
    if m: ch=m[1].split()[0];continue
    if l[:2] in('P|','G|'):
        n+=1;o=l[2:].split('|')[0];t=conv(o)
        assert not re.search(r'[\dA-Za-z%]',t),(n,t)
        if t!=o:num.append((n,t))
        out.append(f"{n:03d}\t{ch}\t{t}")
open('코스트코_육아맘_나레이션_읽기.txt','w').write('\n'.join(out)+'\n')
print(n,sum(len(x.split('\t')[2]) for x in out))
for x in num:print(*x)
c=Counter(x.split('\t')[1] for x in out);print(c)
