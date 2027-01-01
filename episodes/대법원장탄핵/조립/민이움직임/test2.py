import sys,subprocess,cv2,numpy as np; sys.argv=['x','x','/tmp/claude-0/s/985512971823/scratchpad/film']; sys.path[:0]=['.','/home/user/1st/episodes/대법원장탄핵/조립']
import body as Q, pose as P, 만들기 as M
E=Q.env('n1718.wav',N0:=13*25+1); w=int(sys.stdin.read() or 0); N=13*25
K=[(0,26),(.7,26),(1.7,0),(4.6,2),(5.8,20),(6.9,22),(7.9,-1),(8.6,2),(13,4)]
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','25','-i','-','-an','-c:v','libx264','-threads','1','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',f'u{w}.mp4'],stdin=subprocess.PIPE)
for i in range(N*w//4,N*(w+1)//4):
    t=i/25; a=P.key(t,K)+1.6*np.sin(t*2.1)*(t>1.5); wr=P.key(max(0,t-.12),K)*.35+2*np.sin(t*2.7)
    f=Q.frame(**Q.motion(t,i,K,E)); n,u=(17,t) if t<6.5 else (18,t-6.5); c=M.C[n]; T=6.5
    if n==18:
        q=M.ez((u-1.1)/.5)
        if q>0: k=M.pick(c,u,T,1010,568); y=262+int(24*(1-q)); f[y:y+568,850:1860]=(f[y:y+568,850:1860]*(1-q)+k*q).astype(np.uint8)
    e=M.ez((u-(1.0 if n==17 else 1.3))/.5)*(M.ez((6.5-u)/.3) if n==17 else 1); M.put(f,f'{n}h',e,0,34*(1-e)); M.put(f,f'{n}g'); p.stdin.write(f.tobytes())
p.stdin.close(); p.wait()
