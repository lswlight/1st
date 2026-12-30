import sys,math,subprocess,wave,numpy as np
sys.path.insert(0,'/home/user/1st/episodes/직업티어표/조립')
from 공통 import *
from PIL import ImageFilter
FP=25; BOX=(1230,114,1392,328); bw,bh=BOX[2]-BOX[0],BOX[3]-BOX[1]; K=3
P=Image.open('v4.png').convert('RGB'); big=P.crop(BOX).resize((bw*K,bh*K),Image.LANCZOS); B0=np.asarray(big).astype(np.float32); HH,WW=B0.shape[:2]
yy,xx=np.mgrid[0:HH,0:WW].astype(np.float32); X=xx/K+BOX[0]; Y=yy/K+BOX[1]
q=np.sqrt(((X-1311)/63)**2+((Y-272)/47)**2); MK=np.clip((1.0-q)/.24,0,1); MK=(MK*MK*(3-2*MK))[...,None]
RING=(q>.9)&(q<1.05)&(Y<300)
cv=lambda p:np.poly1d(np.polyfit(*zip(*p),2))
EY=[(cv([(1252,195),(1268,186),(1285,198)]),cv([(1252,197),(1268,201),(1285,199)]),1252,1285),(cv([(1326,195),(1345,180),(1365,188)]),cv([(1326,197),(1345,197),(1365,190)]),1326,1365)]
def blink(A,b):
    sy=Y.copy(); ln=np.zeros_like(Y)
    for up,lo,x0,x1 in EY:
        k=(X>=x0)&(X<=x1); a=up(X)-1.6; T=a-8; e=a+b*np.maximum(0,lo(X)-a); m=k&(Y>T)&(Y<=e); sy[m]=(T+(Y-T)*(a-T)/np.maximum(e-T,1))[m]; ed=np.clip(np.minimum(X-x0,x1-X)/5,0,1); ln=np.maximum(ln,k*ed*np.exp(-((Y-e)/1.0)**2)*min(1,b*1.6))
        # 접힌 아래쪽: 눈동자를 밀지 않고 덮기만 한다
    r=np.clip((sy-BOX[1])*K,0,HH-1.01); y0=r.astype(int); f=(r-y0)[...,None]; c=xx.astype(int); o=A[y0,c]*(1-f)+A[y0+1,c]*f; return o*(1-.8*ln[...,None])+np.array([48,30,28])*.8*ln[...,None]
def head(g,w,b):
    A=B0
    if g is not None and w>0:
        G=np.asarray(Image.fromarray(g).resize((WW,HH),Image.LANCZOS)).astype(np.float32); G=G+(B0[RING].mean(0)-G[RING].mean(0)); A=B0*(1-MK*w)+G*MK*w
    return blink(A,b) if b>.02 else A
def frame(g,w,b,t,txtok=True):
    im=P.crop((640,0,1672,581)).resize((1032*2,581*2),Image.LANCZOS); h=Image.fromarray(np.clip(head(g,w,b),0,255).astype(np.uint8)).resize((bw*2,bh*2),Image.LANCZOS); im.paste(h,((BOX[0]-640)*2,BOX[1]*2))
    s=1+.02*t/5.5; k=2064/1920/s*1.0; ox=(2064-1920*k)/2+5*math.sin(t*1.25)+20; oy=(1162-1080*k)/2+3*math.sin(t*2.1)
    im=im.transform((1920,1080),Image.AFFINE,(k,.004*math.sin(t*.9),ox,-.004*math.sin(t*.9),k,oy),Image.BICUBIC,fillcolor=(43,46,68))
    if txtok:
        txt(im,'0원',430,190,130,WHITE,'Black',an='m',a=on(t,.35,.2)); txt(im,'VS',430,300,56,GRAY,'Black',an='m',a=on(t,.8,.2)); txt(im,'1억 4,500만 원',430,420,100,YEL,'Black',an='m',a=on(t,1.0,.2)); txt(im,'1등은?',430,620,120,RED,'Black',an='m',a=on(t,2.9,.2))
        s0='0원과 1억 4,500만 원,' if t<2.75 else '운전 직업 1등은 어느 쪽일까요?'; txt(im,s0,960,990,56,an='m',st=8)
    return im
if __name__=='__main__':
    f=wave.open('l16.wav'); a=np.frombuffer(f.readframes(f.getnframes()),np.int16)/32768.; N=int(len(a)/16000*FP); e=np.array([np.sqrt((a[max(0,int((i-1.5)*640)):int((i+2.5)*640)]**2).mean()) for i in range(N)]); w=np.clip(e/np.percentile(e,70)/.18,0,1); w=np.convolve(np.pad(w,2,'edge'),np.ones(5)/5,'valid')
    G=np.load(sys.argv[1]); w[:]=1; G=np.concatenate([G,np.repeat(G[-1:],12,0)]); w=np.ones(len(G)); N=len(G); BL=[1.2,2.55,5.3]; bl=lambda t:max(0,*[1-abs(t-x)/.11 for x in BL])
    if len(sys.argv)>2 and sys.argv[2]=='still':
        ix=[0,20,40,60]; M=Image.new('RGB',(1920,1080))
        for j,(g,b) in enumerate(((G[1],0),(G[4],0),(G[5],.5),(G[6],1))): M.paste(frame(g,1,b,3.5).resize((960,540)),((j%2)*960,(j//2)*540))
        M.save('s.png'); frame(G[6],1,1,3.5,False).crop((1100,150,1700,750)).save('s2.png'); sys.exit()
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','25','-i','-','-i','l1.wav','-af','loudnorm=I=-14:TP=-1.5,apad=pad_dur=1','-ar','48000','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart','정산요원_말하기_3차.mp4'],stdin=subprocess.PIPE)
    for i in range(N): p.stdin.write(frame(G[i],w[i],bl(i/FP),i/FP).tobytes())
    p.stdin.close(); print(p.wait(),N,np.round(w[::8],2))
