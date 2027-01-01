"""대사_1편_평일.txt 에서 민이가 읽을 문장만 뽑아 읽는 소리로 적는다. python3 녹음원고.py → 녹음원고_1편.txt"""
import pathlib
H=pathlib.Path(__file__).resolve().parent
N=['00_오프닝','01_수요일새벽','02_천원어묵','03_전화한통','04_1편마무리']
R=[('5만 원','오만 원'),('100개','백 개'),('20년','이십 년'),('1,000원','천 원'),('120만 원','백이십만 원'),('8시 반','여덟 시 반'),('200곳','이백 곳')]
o=[];k=-1;b=[]
for l in (H/'대사_1편_평일.txt').read_text('utf-8').splitlines()+['## 끝']:
    if l.startswith('## '):
        if b: o.append(f'===== {N[k]}.wav =====\n'+'\n'.join(b))
        k+=1;b=[]
        if k>=len(N): break
    elif l.startswith(('민이|','목소리|')):
        d=l.split('|')[1]
        for a,c in R: d=d.replace(a,c)
        assert not any(c.isdigit() for c in d),d
        b.append(d)
t='\n\n'.join(o)+'\n';(H/'녹음원고_1편.txt').write_text(t,'utf-8');print(t)
