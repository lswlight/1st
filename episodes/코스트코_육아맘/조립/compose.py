"""장별 화면 합성(그림 움직임+그래픽+겹치는 글+자막). python3 compose.py 장번호[:시작,끝] … | --still 문장번호…"""
import sys,json,subprocess,os,numpy as np,cv2,gfx
from PIL import Image,ImageDraw,ImageFont,ImageFilter
cv2.setNumThreads(1);TL=json.load(open('timeline.json'));SUBS=json.load(open('subs.json'));FPS=30;P=json.load(open('paths.json'));W,H=1920,1080;XF=.4
FD=gfx.FD;KR=lambda w,s:ImageFont.truetype(f'{FD}/NotoSansKR-{w}.ttf',s);SC=TL['screens'];LN={c['no']:c for c in TL['lines']}
_i={}
def src(s):
    k=s['img']
    if k not in _i:
        if len(_i)>3:_i.pop(next(iter(_i)))
        p=f'img/{k}.png' if os.path.exists(f'img/{k}.png') else P[k]
        im=Image.open(p).convert('RGB')
        if abs(im.width/im.height-16/9)>.003:
            h=im.width*9/16;im=im.crop((0,int((im.height-h)/2),im.width,int((im.height+h)/2)))
        _i[k]=np.asarray(im.resize((2160,1215),Image.LANCZOS))
    return _i[k]
def pic(s,t):
    L=s['end']-s['start']+XF;u=min(1,t/L);n=s['no']+2*s.get('no2',0);m=n%4;z0,z1=(1.0,1.075) if m in(0,2) else (1.075,1.0)
    z=z0+(z1-z0)*u;cx=1080+(z-1)*[ -300,260,300,-260][m];cy=607.5+(z-1)*(-120);k=W/2160*z
    return cv2.warpAffine(src(s),np.float32([[k,0,W/2-k*cx],[0,k,H/2-k*cy]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def scr(s,t):return np.asarray(gfx.frame(s['img'],t+s['off'])) if s['kind']=='그래픽' else pic(s,t)
def over(txt_im):
    b=txt_im.getbbox();a=np.asarray(txt_im.crop(b)).astype(np.float32);return b,a[...,:3],a[...,3:]/255
def blend(f,o,al):
    b,c,a=o;r=f[b[1]:b[3],b[0]:b[2]];q=a*al;f[b[1]:b[3],b[0]:b[2]]=(r*(1-q)+c*q+.5).astype(np.uint8)
def sub(t):
    im=Image.new('RGBA',(W*2,H*2),(0,0,0,0));d=ImageDraw.Draw(im);d.text((W,1990),t,font=KR(900,112),fill=(255,255,255,255),anchor='ms',stroke_width=8,stroke_fill=(0,0,0,235));return over(im.resize((W,H),Image.LANCZOS))
def box(lines,y0=None,y1=None,z=40,head=None):
    im=Image.new('RGBA',(W*2,H*2),(0,0,0,0));d=ImageDraw.Draw(im);f,g=KR(700,z*2),KR(900,z*2);hw=d.textlength(head,font=g)+50 if head else 0;lh=int(z*1.42)
    w=max(d.textlength(l,font=f) for l in lines)/2+hw/2;h=lh*len(lines)+24;y0=y0 if y0 is not None else y1-h;x0=W/2-w/2-30
    d.rounded_rectangle((x0*2,y0*2,(W-x0)*2,(y0+h)*2),32,fill=(14,20,34,222),outline=(255,255,255,70),width=3)
    if head:d.text(((x0+30)*2,(y0+h/2)*2),head,font=g,fill=(242,196,90,255),anchor='lm')
    for i,l in enumerate(lines):
        yy=(y0+12+lh*(i+.5))*2
        if head:d.text(((x0+30)*2+hw,yy),l,font=f,fill=(244,244,246,255),anchor='lm')
        else:d.text((W,yy),l,font=f,fill=(236,238,243,255),anchor='mm')
    return over(im.resize((W,H),Image.LANCZOS))
def btn():
    im=Image.new('RGBA',(W*2,H*2),(0,0,0,0));d=ImageDraw.Draw(im);f=KR(900,96)
    for x,t,c in((W/2-330,'구독',(214,48,44,255)),(W/2+30,'좋아요',(48,92,168,255))):
        d.rounded_rectangle((x*2,56,(x+300)*2,276),110,fill=c,outline=(255,255,255,230),width=6);d.text(((x+150)*2,162),t,font=f,fill=(255,255,255,255),anchor='mm')
    return over(im.resize((W,H),Image.LANCZOS))
OV={18:lambda:box(['비즈니스 회원 연회비 3만 8천 원'],y0=32,z=44),52:lambda:box(['영양제(건강기능식품) 판매 = 위생 교육 + 영업 신고'],y0=32,z=44),240:lambda:box(['− 반품·파손·폐기 240만 / 가정'],y0=32,z=48),
241:lambda:box(['− 연회비·주유·주차 150만','− 세금 몫 200만  →  800만 원 / 가정'],y0=32,z=46),251:lambda:box(['1년 매입 7,360만 원에서 부가세·할인·제외 상품을 뺀 금액의 2% / 가정'],y0=32,z=40),
255:lambda:box(['2027년 7월: 매출 1억 400만 원을 넘어 일반과세자로 바뀜'],y0=32,z=42),279:lambda:box(['③ 아이가 아픈 날 대신할 사람'],y0=32,z=48),289:btn}
def card(si):
    s=TL['sections'][si];q=next(x for x in SC if x['sec']==si and x['kind']=='그림');im=Image.fromarray(src(q)).resize((W,H)).filter(ImageFilter.GaussianBlur(26));im=Image.blend(im,Image.new('RGB',(W,H),(12,20,38)),.72);d=ImageDraw.Draw(im)
    d.text((W/2,420),s['name'],font=KR(900,64),fill=(242,196,90),anchor='mm');d.text((W/2,540),s['title'],font=KR(900,120),fill=(248,248,250),anchor='mm');d.line([(W/2-90,650),(W/2+90,650)],fill=(242,196,90),width=5)
    if si==1:d.text((W/2,960),'이 이야기는 전체가 가상의 내용입니다',font=KR(500,42),fill=(214,220,230),anchor='mm')
    return np.asarray(im)
ss=lambda x:(lambda v:v*v*(3-2*v))(max(0,min(1,x)))
NOSUB={235,249}  # 종이 글씨가 자막 자리와 겹침: 화면에서만 뺌(SRT에는 있음)
class R:
    def __init__(s):s.sc={};s.o={};s.c={}
    def f(s,k):
        t=(k+.0)/FPS
        for si,x in enumerate(TL['sections']):
            if 'card' in x and round(x['card'][0]*30)<=k<round(x['start']*30):
                if si not in s.c:s.c[si]=card(si)
                a=min(ss((t-x['card'][0])/.35),ss((x['start']-t)/.35));return (s.c[si]*a).astype(np.uint8)
        i=max(j for j,x in enumerate(SC) if round(x['start']*30)<=k);x=SC[i];g=np.array(scr(x,t-x['start']))
        first=i==0 or SC[i-1]['sec']!=x['sec']
        if not first and t-x['start']<XF and not(x['kind']=='그래픽' and x['off']>0):
            p=SC[i-1];g=cv2.addWeighted(g,ss((t-x['start'])/XF),scr(p,t-p['start']),1-ss((t-x['start'])/XF),0)
        E=TL['sections'][x['sec']]['end']
        for n in(x['no'],):
            if n in OV:
                if n not in s.o:s.o[n]=OV[n]()
                blend(g,s.o[n],min(ss((t-x['start']-.4)/.3),ss((x['end']-t)/.2)))
        a=1.0
        if first and i>0:a=ss((t-x['start'])/.35)
        a=min(a,ss((E-t)/.35)) if E<TL['total']-1 else min(a,ss((E-t)/.8))
        for j,(q0,q1,txt,_) in enumerate(SUBS):
            if q0<=t<q1 and _ not in NOSUB:
                if j not in s.sc:s.sc={j:sub(txt)}
                blend(g,s.sc[j],1);break
        return g if a>=1 else (g*a).astype(np.uint8)
if __name__=='__main__':
    A=sys.argv[1:];r=R()
    if A[0]=='--frames':
        for k in A[1:]:Image.fromarray(r.f(int(k))).save(f'tmp/f{int(k):05d}.png')
        sys.exit()
    k0,k1=map(int,A[:2]);out=A[2]
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-threads','1','-preset','veryfast','-crf','13','-g','60','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out],stdin=subprocess.PIPE)
    for k in range(k0,k1):p.stdin.write(r.f(k).tobytes())
    p.stdin.close();sys.exit(p.wait())
