"""전 장면 정지 화면 → tmp/s_*.jpg. python3 still.py [문장번호…]"""
import sys,json;from concurrent.futures import ProcessPoolExecutor
import compose as c;from PIL import Image,ImageDraw
w=set(map(int,sys.argv[1:]));X=[(i,s) for i,s in enumerate(c.SC) if not w or s['no'] in w]
J=[(f"{s['no']}{'b' if s.get('no2') else ''}",int((s['end']-.55)*30)) for i,s in X]
if not w:J=[(s['name'],int((s['card'][0]+1.5)*30)) for s in c.TL['sections'] if 'card' in s]+J
def f(ch):
    r=c.R();return [(n,Image.fromarray(r.f(k)).resize((640,360),Image.LANCZOS)) for n,k in ch]
if __name__=='__main__':
    n=8;ch=[J[i:i+n] for i in range(0,len(J),n)]
    with ProcessPoolExecutor(4) as e:R=[x for y in e.map(f,ch) for x in y]
    for q in range(0,len(R),15):
        O=Image.new('RGB',(1926,1810))
        for i,(n,im) in enumerate(R[q:q+15]):ImageDraw.Draw(im).text((4,4),n,fill=(255,40,40),font=c.KR(900,22),stroke_width=2,stroke_fill=(255,255,255));O.paste(im,(i%3*643,i//3*362))
        O.save(f'tmp/s_{q//15:02d}.jpg',quality=88)
    print(len(R))
