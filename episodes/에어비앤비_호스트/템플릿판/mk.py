import re
sec=[];tm=0;out=[];n=0;T=[]
R={'1':'0:00–0:30','2':'0:30–4:00','3':'4:00–6:00','4':'6:00–7:30','5':'7:30–8:30'}
f=lambda s:f'{int(s)//60}:{int(s)%60:02d}'
for l in open('src.txt'):
    l=l.strip()
    if l.startswith('# '):T.append([l[2:],tm,0,R[l[5]]]);out+=['',f'## {l[2:]}','<<%d>>'%(len(T)-1)]
    elif l.startswith('## '):out+=['',f'**{l[3:]}** ({f(tm)})','']
    elif l.startswith('@'):out+=['',f'> {l[2:]}']
    elif l.startswith('['):out+=[f'*{l}*','']
    elif l:
        n+=1;d=len(re.sub(r'\s','',l))/(7398/1453);tm+=d;T[-1][2]+=d;out.append(f'{n}\\. {l}  ')
b='\n'.join(out)
for i,t in enumerate(T):b=b.replace('<<%d>>'%i,f'\n이 대본 {f(t[1])}–{f(t[1]+t[2])} · 템플릿 권장 {t[3]}')
h=open('머리.md').read().replace('{표}','\n'.join(f'| {t[0]} | {t[3]} | {f(t[1])}–{f(t[1]+t[2])} | {int(t[2])}초 |' for t in T)).replace('{n}',str(n)).replace('{t}',f(tm))
open('에어비앤비_템플릿판_대본_1판.md','w').write((h+b+'\n').replace('~','–'));print(n,f(tm),[(t[0],int(t[2])) for t in T])
