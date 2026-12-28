"""시간표: 장 카드 3초 + 문장마다 한 화면. 8초 넘는 화면은 다음 그림을 먼저 보임"""
import json,re,difflib
C=json.load(open('clips.json'));CARD,LEAD,GAP,TAIL=3.0,.5,.5,1.3
ST={21:[21],23:[23,24,25],33:[33,34],133:[133,134],238:[238,239],242:[242,243],253:[253,254],277:[277,278]}
G={n:g for g in [21,23,33,37,49,53,70,74,88,92,95,101,105,107,133,137,150,171,181,197,206,228,233,238,242,250,253,277] for n in ST.get(g,[g])}
CH=[(1,'오프닝',''),(9,'1장','첫 장보기'),(41,'2장','두 번째 출근'),(73,'3장','무너진 일주일'),(121,'4장','팔수록 가벼워지는 통장'),(163,'5장','추석 선물세트'),(208,'6장','연말 대목'),(232,'7장','1년의 정산'),(263,'8장','계산기부터')]
for c in C:x=[h for h in CH if h[0]<=c['no']][-1];c['ch']=(x[1]+' '+x[2]).strip()
N=lambda s:re.sub(r'[^0-9A-Za-z가-힣]','',s)
def ct(c):
    # 대본 글자 → (비율 맞춤)읽는 글 → 받아쓴 낱말 시각
    t=c['text'];wc='';ws=[]
    for a,b,w in c['words']:
        n=N(w)
        for q in range(len(n)):ws.append(a+(b-a)*q/len(n))
        wc+=n
    idx=[k for k,x in enumerate(t) if N(x)];sc=''.join(t[k] for k in idx);m={}
    for src in(sc,):
        for b in difflib.SequenceMatcher(None,src,wc,autojunk=False).get_matching_blocks():
            for k in range(b.size):m[b.a+k]=ws[b.b+k]
    known=sorted(m.items());known=[(-1,0.0)]+known+[(len(sc),c['dur'])];o=[0]*len(sc)
    for (i,a),(j,b) in zip(known,known[1:]):
        for k in range(i+1,j):o[k]=a+(b-a)*(k-i)/(j-i)
        if j<len(sc):o[j]=b
    out=[None]*(len(t)+1)
    for j,k in enumerate(idx):out[k]=o[j]
    last=c['dur'];out[-1]=last
    for k in range(len(t)-1,-1,-1):
        if out[k] is None:out[k]=last
        last=out[k]
    return [c['t0']+x for x in out]
secs=[];t=0
for c in C:
    if not secs or secs[-1]['ch']!=c['ch']:secs.append(dict(ch=c['ch'],lines=[]))
    secs[-1]['lines'].append(c['no'])
D={c['no']:c for c in C}
for s in secs:
    s['name'],s['title']=(s['ch'].split(' ',1)+[''])[:2]
    if s['name']!='오프닝':s['card']=[t,t+CARD];t+=CARD
    s['start']=t;t+=LEAD
    for k,n in enumerate(s['lines']):
        c=D[n];c['t0']=t;c['ct']=ct(c);t+=c['dur']+(GAP if k<len(s['lines'])-1 else TAIL)
    s['end']=t=round(t*30)/30
SC=[]
for si,s in enumerate(secs):
    st=[]
    for k,n in enumerate(s['lines']):st.append(s['start'] if k==0 else D[n]['t0']-.2)
    for k,n in enumerate(s['lines']):
        e=st[k+1] if k+1<len(st) else s['end']
        if e-st[k]>7.95 and k+1<len(st) and n not in G:
            e2=max(st[k]+7.9,D[n]['t0']+D[n]['dur']+.05);st[k+1]=min(e,e2);e=st[k+1]
        D[n]['start'],D[n]['end']=round(st[k]*30)/30,round(e*30)/30;q=dict(no=n,sec=si,kind='그래픽' if n in G else '그림',img=G.get(n,f'{n:03d}'),start=D[n]['start'],end=D[n]['end'])
        if n in G:q['off']=q['start']-D[G[n]]['start']
        if n in(2,7):
            m=(q['start']+q['end'])/2;tx=D[n]['text'];w=[D[n]['ct'][i+1] for i,x in enumerate(tx) if x==' '];m=round((min(w,key=lambda v:abs(v-m))-.1)*30)/30
            SC.append(dict(q,end=m));q.update(img=f'{n:03d}b',start=m,no2=1)
        SC.append(q)
json.dump(dict(total=t,sections=secs,lines=C,screens=SC),open('timeline.json','w'),ensure_ascii=False)
d=[x['end']-x['start'] for x in SC];print('전체 %d:%04.1f'%(t//60,t%60),'화면',len(d),'평균 %.2f 최대 %.2f'%(sum(d)/len(d),max(d)));print('8초 넘음',[(x['no'],x['kind'],round(x['end']-x['start'],2)) for x in SC if x['end']-x['start']>8])
