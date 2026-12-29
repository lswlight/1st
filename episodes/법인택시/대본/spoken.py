"""대사를 읽는 소리로 바꿔 시간을 잰다. Flow 한 컷은 최대 8초: 말 시간 + 여유 0.5초가 컷 안에 들어가야 한다."""
import re
R=4.94;PAD=0.5;MAX=8
def num(m):
    n=int(m.group().replace(',',''))
    if n==0: return '영'
    o='';s=str(n)
    for i,c in enumerate(s):
        p=(len(s)-1-i)
        if c!='0': o+=('' if c=='1' and p%4 else '일이삼사오육칠팔구'[int(c)-1])+['','십','백','천'][p%4]
        if p==4: o+='만'
    return o
def chars(d): return len(re.sub(r'[\s,.!?"\'「」]','',re.sub(r'\d[\d,]*',num,d).replace('%','퍼센트')))
def talk(d): return chars(d)/R
def clip(d):  # Flow에서 고를 길이. 8초를 넘으면 None
    return next((x for x in (4,6,8) if talk(d)+PAD<=x+1e-9),None)
