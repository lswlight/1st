"""본편 최종3: 오프닝 순서만 바꾸고 나머지는 통째로 옮김. build/timeline.json·subs.json → v3/"""
import json,copy
T=json.load(open('../build/timeline.json'));S=json.load(open('../build/subs.json'))
ORD=[4,5,6,1,2,7,105,8];L={c['no']:c for c in T['lines']};SCR={}
for s in T['screens']:SCR.setdefault(s['no'],[]).append(s)
r=lambda x:round(x*30)/30;old=T['sections'][0]['end'];t=.4;nl=[];ns=[];sub=[];st=[]
for k,n in enumerate(ORD):
    c=copy.deepcopy(L[n]);d=t-c['t0'];c['t0']=t;c['ct']=[x+d for x in c['ct']];c['d']=d;nl.append(c)
    sub+=[[a+d,b+d,x,n] for a,b,x,m in S if m==n];t+=c['dur']+(.5 if k<len(ORD)-1 else 1.3)
end=r(t);D=end-old;st=[0 if k==0 else r(c['t0']-.2) for k,c in enumerate(nl)]+[end]
for k,c in enumerate(nl):
    n=ORD[k];a,b=st[k],st[k+1];d=c.pop('d');c['start'],c['end']=a,b;q=[copy.deepcopy(s) for s in SCR[n]]
    for j,s in enumerate(q):s['sec']=0;s['start']=a if j==0 else r(s['start']+d);s['end']=b if j==len(q)-1 else r(s['end']+d)
    if n==105:
        c['no']=10105;c['ch']='오프닝'
        for s in q:s['no']=10105
    ns+=q
def mv(o):
    for k in('start','end','t0'):
        if k in o:o[k]+=D
    for k in('ct','card'):
        if k in o:o[k]=[x+D for x in o[k]]
    return o
s0=T['sections'][0];s0['end']=end;s0['lines']=[c['no'] for c in nl]
out=dict(total=T['total']+D,sections=[s0]+[mv(s) for s in T['sections'][1:]],lines=nl+[mv(c) for c in T['lines'] if c['no']>8],screens=ns+[mv(s) for s in T['screens'] if s['no']>8])
json.dump(out,open('timeline.json','w'),ensure_ascii=False)
json.dump(sub+[[a+D,b+D,x,n] for a,b,x,n in S if n>8],open('subs.json','w'),ensure_ascii=False)
print('오프닝',old,'→',end,'차이 프레임',D*30,'전체',out['total'])
for s in ns:print(s['no'],s['img'],round(s['start'],2),round(s['end'],2))
for x in sub:print(x)
