"""12탄 쇼츠: 본편 그림(자막·전환 없이 다시 뽑음)+본편 나레이션, 세로 1080x1920. ep12/build에서 실행"""
import sys,os,subprocess,itertools,json;sys.path.insert(0,'.')
from concurrent.futures import ThreadPoolExecutor
import compose as c
from PIL import Image,ImageDraw,ImageFont
S='../shorts';FD=os.path.expanduser('~/.cache/slide-video/fonts');W,H,VY=1080,1920,640
DH=lambda s:ImageFont.truetype(f'{FD}/DoHyeon-Regular.ttf',s);NS=lambda s:ImageFont.truetype(f'{FD}/NotoSansKR-900.ttf',s)
HOOK=[('코스트코 되팔기,',150,116,(255,255,255)),('진짜 남을까?',292,112,(255,221,0))]
SEG=[(1,'밤 11시 30분'),(2,'밤 11시 30분'),(3,'시작은 영상 하나'),(5,'영상 속 그 말'),(6,'서른여섯, 육아맘'),(14,'남편 준호'),(59,'아기가 잠든 뒤'),(61,'아기가 잠든 뒤'),(68,'아기 하율이'),(69,'1년 수익은 본편에서')]
IMG={1:'002',2:'002b'}  # 첫 화면부터 일하는 모습
A,B=.15,.3
LN={x['no']:x for x in c.TL['lines']};SC={x['no']:x for x in c.SC}
def wr(s,f,m=860):
    w=s.split();g=lambda x:f.getlength(x)
    for nl in(1,2,3):
        best=None
        for cu in itertools.combinations(range(1,len(w)),nl-1):
            if any(w[k].startswith('씨') or w[k-1] in('아파트','같은') or len(w[k-1])<2 or len(w[k].strip('.,?'))<2 for k in cu):continue
            L=[' '.join(w[i:j]) for i,j in zip((0,)+cu,cu+(len(w),))];z=[g(x) for x in L]
            if max(z)<=m and(best is None or max(z)-min(z)<best[0]):best=(max(z)-min(z),L)
        if best:return best[1]
    raise SystemExit('자막 나눔 실패 '+s)
def base(tag):
    o=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(o)
    for t,y,s,col in HOOK:
        d.text((W/2+6,y+8),t,font=DH(s),fill=(0,0,0,170),anchor='mt',stroke_width=11,stroke_fill=(0,0,0,170));d.text((W/2,y),t,font=DH(s),fill=col,anchor='mt',stroke_width=11,stroke_fill=(0,0,0))
    f=NS(46);w=d.textlength(tag,font=f);d.rounded_rectangle((W/2-w/2-28,VY-104,W/2+w/2+28,VY-26),18,fill=(225,30,60));d.text((W/2,VY-65),tag,font=f,fill=(255,255,255),anchor='mm')
    d.text((W/2,VY+608+38),'이 이야기는 전체가 가상의 내용입니다',font=NS(32),fill=(225,225,225),anchor='mm',stroke_width=3,stroke_fill=(0,0,0));return o
def cap(o,t):
    o=o.copy();d=ImageDraw.Draw(o);f=NS(60);L=wr(t,f);w=max(d.textlength(x,font=f) for x in L);y=1340;h=84
    d.rounded_rectangle((W/2-w/2-34,y,W/2+w/2+34,y+h*len(L)+30),22,fill=(255,255,255))
    for i,x in enumerate(L):d.text((W/2,y+15+h*(i+.5)),x,font=f,fill=(17,24,39),anchor='mm')
    return o,L
def seg(k):
    n,tag=SEG[k];l=LN[n];x=dict(SC[n]);x['img']=IMG.get(n,x['img']);a=l['t0']-A;x['start']=a;x['end']=a+A+l['dur']+B;L=round((A+l['dur']+B)*30)/30;b=base(tag)
    q=[s for s in c.SUBS if s[3]==n];ins=[];fl='';prev='m';rows=[]
    for j,s in enumerate(q):
        im,r=cap(b,s[2]);p=f'{S}/o{k}_{j}.png';im.save(p);ins+=['-loop','1','-framerate','30','-i',p];rows.append(' / '.join(r))
        t0=0 if j==0 else s[0]-a;t1=99 if j==len(q)-1 else q[j+1][0]-a
        fl+=f"[{prev}][{j+2}:v]overlay=0:0:enable='gte(t,{t0:.3f})*lt(t,{t1:.3f})'[m{j}];";prev=f'm{j}'
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-ss',f'{a:.3f}','-t',f'{L:.3f}','-i','out/narr.wav',*ins,'-filter_complex',
      f"[0:v]split[a1][a2];[a1]scale=-2:1920,crop=1080:1920,boxblur=30:4,eq=brightness=-0.28[bg];[a2]scale=1080:-2:flags=lanczos[fg];[bg][fg]overlay=0:{VY}[m];{fl}[{prev}]format=yuv420p[v];[1:a]aresample=48000,apad,afade=t=in:d=0.04,afade=t=out:st={L-.12:.3f}:d=0.12[au]",
      '-map','[v]','-map','[au]','-t',f'{L:.3f}','-c:v','libx264','-preset','fast','-crf','14','-c:a','pcm_s16le',f'{S}/seg{k}.mov'],stdin=subprocess.PIPE)
    base0=max(0,a-x['start'])+(.8 if x['kind']=='그래픽' else 0)
    for i in range(round(L*30)):p.stdin.write(c.np.ascontiguousarray(c.scr(x,min(base0+i/30,x['end']-x['start']))).tobytes())
    p.stdin.close();assert p.wait()==0;return L,rows
ONLY=[int(v) for v in sys.argv[1:]]
def one(k):
    if ONLY and k not in ONLY:return round((A+LN[SEG[k][0]]['dur']+B)*30)/30,['(그대로)']
    return seg(k)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as e:R=list(e.map(one,range(len(SEG))))
    open(f'{S}/parts.txt','w').write(''.join(f"file 'seg{k}.mov'\n" for k in range(len(SEG))))
    o=f'{S}/12탄_코스트코육아맘_쇼츠.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{S}/parts.txt','-af','volume=0.3dB,alimiter=limit=0.8:level=false','-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',o],check=True)
    t=0;B0=[]
    for (L,r),(n,_) in zip(R,SEG):print(n,round(t,2),r);B0.append(t);t+=L
    json.dump(B0+[t],open(f'{S}/b.json','w'));print('길이',round(t,2),os.path.getsize(o))
