"""subs.json → 자막 SRT(화면과 같은 나눔, 235·249도 넣음)"""
import json,re
S=json.load(open('subs.json'));T=json.load(open('timeline.json'))['total']
def f(t):m=round(t*1000);return f'{m//3600000:02d}:{m//60000%60:02d}:{m//1000%60:02d},{m%1000:03d}'
o='\n'.join(f'{i}\n{f(a)} --> {f(b)}\n{x}\n' for i,(a,b,x,_) in enumerate(S,1));p='out/12탄_코스트코육아맘_자막.srt';open(p,'w',encoding='utf-8').write(o)
R=re.findall(r'(\d+)\n(\S+) --> (\S+)\n(.+)\n',open(p,encoding='utf-8').read())
s=lambda x:sum(float(v)*k for v,k in zip(x.replace(',','.').split(':'),(3600,60,1)))
print(len(R),'개','순번 누락',sum(int(r[0])!=i for i,r in enumerate(R,1)),'겹침',sum(s(R[i][2])>s(R[i+1][1]) for i in range(len(R)-1)),'거꾸로',sum(s(r[2])<=s(r[1]) for r in R),'첫',R[0][1],'끝',R[-1][2],'전체',T,'가장 긴 줄',max(len(r[3]) for r in R),'짧은(0.7초 미만)',sum(s(r[2])-s(r[1])<.69 for r in R))
