"""손에 든 휴대폰(원본 12번) 화면에 '아버지 통화' 화면을 입힌다. → call.mp4. 사용: python call.py"""
import cv2,numpy as np,subprocess,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
B='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc';F=lambda s:ImageFont.truetype(B,s,index=1)
I=[cv2.imread(f'ph/{i:03}.png') for i in range(1,181)]
Q=np.float32([[583,68.5],[855,92],[807.5,689],[538,671]])      # 첫 장면의 휴대폰 화면 네 귀퉁이
W,H=540,1166
sift=cv2.SIFT_create(4000);m0=np.zeros(I[0].shape[:2],np.uint8);cv2.fillConvexPoly(m0,Q.astype(int),255)
g=lambda x:cv2.cvtColor(x,cv2.COLOR_BGR2GRAY);k0,d0=sift.detectAndCompute(g(I[0]),m0);bf=cv2.BFMatcher();Hs=[];inl=[]
def track(im):
    sf=cv2.SIFT_create(4000);k,d=sf.detectAndCompute(g(im),None);M=[a for a,b in cv2.BFMatcher().knnMatch(d0,d,k=2) if a.distance<.75*b.distance]
    h,ms=cv2.findHomography(np.float32([k0[a.queryIdx].pt for a in M]),np.float32([k[a.trainIdx].pt for a in M]),cv2.RANSAC,2.5)
    return cv2.perspectiveTransform(Q[None],h)[0],int(ms.sum())
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(4) as ex: R=list(ex.map(track,I))
Hs=[r[0] for r in R];inl=[r[1] for r in R]
C=np.array(Hs);P=np.pad(C,((2,2),(0,0),(0,0)),'edge');C=(P[:-4]+2*P[1:-3]+4*P[2:-2]+2*P[3:-1]+P[4:])/10
print('inliers min',min(inl),'max step px',np.abs(np.diff(C,axis=0)).max().round(1))
wp=cv2.warpPerspective(I[0],cv2.getPerspectiveTransform(Q,np.float32([[0,0],[W,0],[W,H],[0,H]])),(W,H))
bg=Image.fromarray(wp[:,:,::-1]).filter(ImageFilter.GaussianBlur(60));bg=Image.blend(bg,Image.new('RGB',bg.size,(52,44,110)),.5)
def ui(s):
    im=bg.copy();d=ImageDraw.Draw(im);c=W//2
    d.ellipse((c-11,24,c+11,46),fill=(8,8,14));d.text((38,26),'7:06',font=F(24),fill='white')
    d.text((c,175),'전화 거는 중' if s is None else f'{s//60:02}:{s%60:02}',font=F(38),fill=(222,220,255),anchor='mm')
    d.text((c,268),'아버지',font=F(98),fill='white',anchor='mm')
    d.ellipse((c-115,390,c+115,620),fill=(236,234,255));d.ellipse((c-43,425,c+43,511),fill=(120,112,190))
    a=Image.new('L',im.size,0);ImageDraw.Draw(a).ellipse((c-82,530,c+82,700),fill=255);b=Image.new('L',im.size,0);ImageDraw.Draw(b).ellipse((c-115,390,c+115,620),fill=255)
    im.paste((120,112,190),mask=Image.fromarray(np.minimum(np.array(a),np.array(b))));d=ImageDraw.Draw(im)
    for x,t in ((110,'스피커'),(c,'내 소리 차단'),(W-110,'키패드')):
        d.ellipse((x-50,745,x+50,845),fill=(104,97,168));d.text((x,878),t,font=F(24),fill='white',anchor='mm')
    w=(255,255,255);x=110;d.polygon([(x-22,787),(x-8,787),(x+8,772),(x+8,818),(x-8,803),(x-22,803)],fill=w);d.arc((x-2,777,x+26,813),-60,60,fill=w,width=5)
    d.rounded_rectangle((c-10,768,c+10,800),10,fill=w);d.arc((c-20,776,c+20,812),0,180,fill=w,width=4);d.line((c,812,c,824),fill=w,width=4);d.line((c-24,768,c+24,824),fill=w,width=5)
    for i in range(9): px,py=W-110+(i%3-1)*18,795+(i//3-1)*18;d.ellipse((px-5,py-5,px+5,py+5),fill=w)
    d.ellipse((c-58,955,c+58,1071),fill=(235,64,64));d.arc((c-36,992,c+36,1064),205,335,fill=w,width=15)
    return cv2.cvtColor(np.array(im),cv2.COLOR_RGB2BGR)
m=Image.new('L',(W,H),0);ImageDraw.Draw(m).rounded_rectangle((0,0,W-1,H-1),56,fill=255);mk=np.array(m.filter(ImageFilter.GaussianBlur(1.5)))
n=[int(x) for x in sys.argv[1:]]; tot=sum(n); cache={}
# 구간마다 크게/작게: (시작 장, 확대)
close=[(n[0]+105,n[0]+n[1]),(n[0]+n[1]+n[2]+88,n[0]+n[1]+n[2]+134)]
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','call.mp4'],stdin=subprocess.PIPE)
N=len(I)
for f in range(tot):
    j=f%(2*N-2);j=j if j<N else 2*N-2-j
    s=None if f<n[0] else (f-n[0])//30+4
    if s not in cache: cache[s]=ui(s)
    T=cv2.getPerspectiveTransform(np.float32([[0,0],[W,0],[W,H],[0,H]]),C[j].astype(np.float32)*1.5)
    im=cv2.resize(I[j],(1920,1080),interpolation=cv2.INTER_LANCZOS4)
    u=cv2.warpPerspective(cache[s],T,(1920,1080),flags=cv2.INTER_AREA).astype(np.float32);a=cv2.warpPerspective(mk,T,(1920,1080)).astype(np.float32)[...,None]/255
    o=(im*(1-a)+cv2.GaussianBlur(u,(0,0),.8)*a).clip(0,255).astype(np.uint8)
    if any(x<=f<y for x,y in close):
        cx,cy=C[j].mean(0)*1.5;z=1.55;w,h=int(1920/z),int(1080/z);x=int(np.clip(C[j][:,0].mean()*1.5-w/2,0,1920-w));y=0 if C[j][0,1]*1.5<1080-h else 0
        o=cv2.resize(o[y:y+h,x:x+w],(1920,1080),interpolation=cv2.INTER_CUBIC)
    p.stdin.write(o.tobytes())
p.stdin.close();p.wait();print(tot,p.returncode)
