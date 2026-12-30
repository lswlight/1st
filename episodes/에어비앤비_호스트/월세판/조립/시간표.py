"""문장·그래픽을 시간 순서로 놓고 시간표(work/tl.json)와 자막(srt)을 만든다."""
import json,os
A=os.environ.get('AIR','./작업/');S=json.load(open(A+'work/seg.json'))
GAP=.55
# 나레이션 없는 그래픽: (이 컷 뒤에, 이름, 초)
G={'S006':('G_등록',5.0),'S057':('G_수수료',4.5),'S059':('G_6월',4.5),'S072':('G_취소',5.0),'S087':('G_월별',5.5),'S095':('G_참고',7.0),'S096':('G_2년',5.5)}
G2={'S093':('G_정산',5.5)}     # 이 컷 앞에
CH={'S001':'원룸은 안 됩니다','S013':'아무도 안 들어가던 집','S026':'벽지를 뜯은 두 달','S042':'첫 손님','S057':'수수료가 뛰던 날','S065':'비 오는 8월','S079':'집주인과 마주 앉은 가을','S087':'1년의 정산','S097':'2층에 켜진 불'}
LONG={'S041':.5,'S064':.3,'S076':.4,'S086':.4,'S095':1.3,'S101':3.2,'i06':.5}
t=0;T=[]
def add(k,kind,L,**x):
    global t;T.append(dict(k=k,kind=kind,s=round(t,3),e=round(t+L,3),**x));t+=L
for i,o in enumerate(S):
    c=o['cut']
    if c in G2:add(*[G2[c][0]],'g',G2[c][1])
    d=4.29-.12 if c=='S093' else o['d']
    if c=='S093':d=4.2
    pre=.12 if i else .2
    add(c,'p',round((pre+d+GAP+LONG.get(c,0))*30)/30,v=round(t+pre,3),d=d,text=o['text'],ch=CH.get(c))
    if c in G:add(G[c][0],'g',G[c][1])
json.dump(dict(total=round(t,3),T=T),open(A+'work/tl.json','w'),ensure_ascii=False,indent=0)
f=lambda x:'%02d:%02d:%02d,%03d'%(x//3600,x%3600//60,x%60,round(x%1*1000)%1000)
n=[x for x in T if x['kind']=='p'];open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'에어비앤비_월세판_자막.srt'),'w').write('\n'.join(f"{i+1}\n{f(x['v'])} --> {f(min(x['e'],x['v']+x['d']+.35))}\n{x['text']}\n" for i,x in enumerate(n)))
print('총',t,'초');[print(x['ch'],'%d:%02d'%(x['s']//60,x['s']%60)) for x in T if x.get('ch')]
