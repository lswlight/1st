import subprocess
from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',64,index=1)
def T(d):
    s=open(f'../{d}/build.py').read();i=s.index('def pcm');g={};exec(s[s.index("L=[('M'"):i],g);t=0;o=[]
    for l in g['L']: o.append(t/30);t+=round((l[1][2]-l[1][1]+(.3 if l[0]=='U' else .42))*30)
    return o+[t/30]
a,b=T('ep1'),T('ep1s');inp=[];fc=[];n=0
for s,e in ((0,2),(21,24)):
    for d,t,lab in (('ep1',a,'원래 속도'),('ep1s',b,'1.1배')):
        im=Image.new('RGBA',(1280,720),(0,0,0,0));x=ImageDraw.Draw(im);w=F.getlength(lab);x.rounded_rectangle((1280-w-70,610,1260,705),18,fill=(200,30,40,235) if d=='ep1s' else (30,30,36,235));x.text((1280-w-45,657),lab,font=F,fill='white',anchor='lm');im.save(f'lab{n}.png')
        inp+=['-ss',f'{t[s]:.3f}','-t',f'{t[e]-t[s]:.3f}','-i',f'../{d}/ep1.mp4','-i',f'lab{n}.png'];fc.append(f'[{2*n}:v]scale=1280:720[v{n}];[v{n}][{2*n+1}:v]overlay[w{n}]');n+=1;print(lab,round(t[e]-t[s],1))
fc.append(''.join(f'[w{i}][{2*i}:a]' for i in range(n))+f'concat=n={n}:v=1:a=1[v][a]')
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(fc),'-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','aac','-b:a','160k','-movflags','+faststart','속도비교.mp4'],check=True)
for k in (0,8,17,21,27,34,38): print(k,'%d:%02d'%divmod(int(b[k]),60))
