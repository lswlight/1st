"""견본: 17번(가까이 말함) → 18번(말하면서 학교 화면이 전체로)"""
import sys,subprocess,os,cv2,numpy as np
sys.path[:0]=['.','/home/user/1st/episodes/대법원장탄핵/조립']; w=int(sys.argv[1]); sys.argv=['x','x','/tmp/claude-0/s/985512971823/scratchpad/film']
import body3 as Q, 만들기 as M
A=Q.env('n17.wav'); CU=[(.1,'끄덕',.05),(1.5,'화면',1.2),(3.6,'끄덕',.1),(4.9,'갸웃',.6)]; BK=(1.3,3.5,5.7); N=int(13*25); n17=int(6.5*25); c=dict(M.C[18]); c.update(t='full')
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','25','-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',f'k{w}.mp4'],stdin=subprocess.PIPE)
last=None
def m17(i):
    q=min(i,n17-1); f=cv2.imread(f'o17/{q:03d}.png'); f=Q.minnie(Q.B if f is None else f,i,A[min(i,len(A)-1)],Q.blink(i,BK),CU); z=1.5+.05*i/n17; return Q.crop(f,560,400,z)
for i in range(N*w//4,N*(w+1)//4):
    t=i/25
    if i<n17+8: f=m17(i); e=M.ez((t-1.2)/.5)*M.ez((6.6-t)/.3); M.put(f,'17h',e,0,34*(1-e)); M.put(f,'17g')
    if i>=n17:
        u=t-6.5; g=M.pick(c,u,6.5,1920,1080).copy(); e=M.ez((u-2.9)/.5); M.put(g,'18h',e,0,34*(1-e)) if e>0 else None; M.put(g,'18g'); k=min(1,(i-n17+1)/8); f=(f*(1-k)+g*k).astype(np.uint8) if k<1 else g
    p.stdin.write(f.tobytes())
p.stdin.close(); p.wait()
