"""중간본에서 그래픽 단계(한 화면 5시점)와 전환 중간 화면을 모아 봄"""
import json,cv2
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageDraw
T=json.load(open('timeline.json'));S=T['screens'];N=round(T['total']*30);w={}
G=[s for s in S if s['kind']=='그래픽']
for i,s in enumerate(G):
    for j,u in enumerate((.12,.3,.5,.7,.9)):w[round((s['start']+(s['end']-s['start'])*u)*30)]=('g',i*5+j,str(s['no']))
X=[s for a,s in zip(S,S[1:]) if a['sec']==s['sec']]
for i,s in enumerate(X):w[round(s['start']*30)+6]=('x',i,str(s['no']))
def f(p):
    k0=p*N//16;k1=(p+1)*N//16;v=cv2.VideoCapture(f'out/p_{p:02d}.mp4');o=[]
    for k in range(k0,k1):
        if not v.grab():print('부족',p,k);break
        if k in w:o.append((w[k],cv2.resize(v.retrieve()[1],(380,214),interpolation=cv2.INTER_AREA)[...,::-1]))
    return o
if __name__=='__main__':
    with ProcessPoolExecutor(4) as e:R=[x for y in e.map(f,range(16)) for x in y]
    for t,c,r in(('g',5,9),('x',9,12)):
        A=[(i,n,im) for (tt,i,n),im in R if tt==t];q=0
        while q*c*r<=max(a[0] for a in A):
            O=Image.new('RGB',(c*382,r*216))
            for i,n,im in A:
                if i//(c*r)==q:
                    im=Image.fromarray(im);ImageDraw.Draw(im).text((3,3),n,fill=(255,40,40),font_size=20,stroke_width=1);O.paste(im,(i%(c*r)%c*382,i%(c*r)//c*216))
            O.save(f'tmp/{t}{q}.jpg',quality=88);q+=1
        print(t,len(A),q)
