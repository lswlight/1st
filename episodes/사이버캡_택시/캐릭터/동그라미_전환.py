"""동그란 창 -> 정산 화면 -> 동그란 창 전환. 민이의 자리와 크기를 끊기지 않게 잇는다."""
import sys,subprocess,math; sys.path.insert(0,'/home/user/1st/episodes/직업티어표/조립')
from 공통 import *
from PIL import ImageFilter
import numpy as np
E='/home/user/1st/episodes/직업티어표/완성그림/'; BG=(43,46,68); V=Image.open('talk/v4.png').convert('RGB')
a=np.asarray(V.filter(ImageFilter.GaussianBlur(1.2))).astype(float); AL=Image.fromarray((np.clip((a[...,0]-a[...,2]+17)/11,0,1)*255).astype('uint8')).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(.8)); VA=V.copy(); VA.putalpha(AL)
S0=330/390; ST=(S0,1535-1115*S0,555-10*S0,1700,720,165); S1=960/560; EN=(S1,420-740*S1,120,960,540,1130)
sm=lambda x:(lambda x:x*x*x*(x*(6*x-15)+10))(min(1,max(0,x)))
def cap(im,tag,s):
    d=ImageDraw.Draw(im); d.rectangle((0,930,1920,1080),fill=(24,26,40)); d.rounded_rectangle((40,960,290,1050),16,fill=YEL); txt(im,tag,165,1005,50,(30,32,48),'Black',an='m'); txt(im,s,1090,1005,56,WHITE,'Black',an='m')
P1=Image.open(E+'090.jpg').convert('RGB'); P2=Image.open(E+'086.jpg').convert('RGB'); cap(P1,'셋째 날','만수 씨는 이길 수 있을까요?'); cap(P2,'넷째 날','다음 날 아침이 밝았어요.')
def pop(t,t0,d=.3): x=min(1,max(0,(t-t0)/d)); return x
def panel(u,t,out):
    im=Image.new('RGB',(1920,1080),BG); s=math.exp(math.log(ST[0])*(1-u)+math.log(EN[0])*u)
    k=(s-ST[0])/(EN[0]-ST[0]); ox=ST[1]+(EN[1]-ST[1])*k; oy=ST[2]+(EN[2]-ST[2])*k
    L=VA.transform((1920,1080),Image.AFFINE,(1/s,0,-ox/s,0,1/s,-oy/s),Image.BICUBIC); im.paste(L,(0,0),L); f=1-out
    if t>0:
        ov=im.copy()
        for i in range(7):
            x=90+i*250; q=pop(t,.05*i,.2)*f
            if q<=0: continue
            c=YEL if i<3 else (66,71,100); y=40-int(30*(1-q)); ImageDraw.Draw(ov).rounded_rectangle((x,y,x+230,y+110),24,fill=c); txt(ov,f'{i+1}일째',x+115,y+55,52,(30,32,48) if i<3 else (150,156,185),'Black',an='m')
        txt(ov,'셋째 날 정산',400,330,90,YEL,'Black',an='m',a=pop(t,.35)*f); txt(ov,'2 : 2',400,500,170,WHITE,'Black',an='m',a=pop(t,.6)*f); txt(ov,'무승부',400,650,84,WHITE,'Black',an='m',a=pop(t,.9)*f)
        im=Image.blend(im,ov,min(1,f*pop(t,0,.15)))
    return im
def comp(bg,u,t=-1,out=0):
    pn=panel(u,t,out)
    if u>=1: return pn
    k=min(1,max(0,u)); cx=ST[3]+(EN[3]-ST[3])*k; cy=ST[4]+(EN[4]-ST[4])*k; r=ST[5]+(EN[5]-ST[5])*k**1.15; w=10*(1-u)
    yy,xx=np.mgrid[0:1080,0:1920]; d=np.hypot(xx+.5-cx,yy+.5-cy); m=lambda R:Image.fromarray((np.clip(R-d+.5,0,1)*255).astype('uint8'))
    im=bg.copy(); im.paste(Image.new('RGB',im.size,YEL),(0,0),m(r+w)); im.paste(pn,(0,0),m(r)); return im
FP=30; A,D,H=1.4,.7,2.6; N=int((A+D+H+D+1.4)*FP)
def fr(i):
    t=i/FP
    if t<A: return comp(P1,0)
    if t<A+D: return comp(P1,sm((t-A)/D))
    t2=t-A-D
    if t2<H: return comp(P1,1,t2,pop(t2,H-.25,.25))
    return comp(P2,1-sm((t2-H)/D))
def fr_b(i): return fr(i).tobytes()
if __name__=='__main__':
    # 바람 소리: 크기가 변할 때만 작게
    sr=48000; n=int(N/FP*sr); g=np.random.default_rng(1).normal(size=n); F=np.fft.rfft(g); f=np.fft.rfftfreq(n,1/sr); g=np.fft.irfft(F*np.exp(-((np.log(np.maximum(f,1)/900))/.7)**2),n); g/=np.abs(g).max(); t=np.arange(n)/sr; e=sum(np.exp(-((t-c)/.17)**2) for c in (A+D*.5,A+D+H+D*.5)); import wave
    o=wave.open('gu/w.wav','wb'); o.setparams((1,2,sr,n,'NONE','')); o.writeframes((g*e*.35*32767).astype('<i2').tobytes()); o.close()
    from multiprocessing import Pool
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r',str(FP),'-i','-','-i','gu/w.wav','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-shortest','-movflags','+faststart','gu/동그라미_전환.mp4'],stdin=subprocess.PIPE)
    with Pool(4) as q:
        for b in q.imap(fr_b,range(N),4): p.stdin.write(b)
    p.stdin.close(); print(p.wait(),N)
