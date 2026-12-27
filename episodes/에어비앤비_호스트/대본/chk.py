import re,subprocess
ch=[];n=0;tot=0;out=[];acc=[]
for l in open('src.txt'):
    l=l.strip()
    if l.startswith('=='): ch.append([l.strip('= '),0,0]);out.append(l);continue
    if l[:2] in('P|','G|'):
        n+=1;t=l.split('|')[1];c=len(re.sub(r'\s','',t));ch[-1][1]+=c;ch[-1][2]+=1;tot+=c;out.append(f'{n} {t}')
        if '값' in l or (len(t)>52): print('?',n,len(t),t)
a=0
for x in ch: print(x[0],x[2],x[1],f'{a/tot:.0%}~{(a+x[1])/tot:.0%}');a+=x[1]
print(n,tot,tot/6.354/60,'분')
open('plain.txt','w').write('\n'.join(out))
