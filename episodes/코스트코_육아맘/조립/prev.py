import gfx,subprocess,json,wave,numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
D={c['no']:c for c in json.load(open('clips.json'))}
def one(i):
    n=gfx.ALL[i];b=gfx.B[n];N=round(b[-1]*30);v=np.zeros(N*1600,np.int16)
    for k,l in enumerate(gfx.ST.get(n,[n])):
        x=np.frombuffer(wave.open(D[l]['file']).readframes(10**9),np.int16);o=int((b[k]+.2)*48000);x=x[:len(v)-o];v[o:o+len(x)]=x
    w=wave.open(f'pv/{n}.wav','wb');w.setparams((1,2,48000,0,'NONE',''));w.writeframes(v.tobytes());w.close();f=f'gfx/G{i+1:02d}_{n:03d}.mp4'
    subprocess.run(['ffmpeg','-y','-v','error','-i',f,'-i',f'pv/{n}.wav','-frames:v',str(N),'-vf','scale=1280:720','-c:v','libx264','-threads','1','-crf','22','-c:a','aac','-b:a','128k',f'pv/{n}.mp4'],check=True)
    for q,u in enumerate((.3,.55,.8)):subprocess.run(['ffmpeg','-y','-v','error','-ss',str(b[-1]*u),'-i',f,'-frames:v','1','-vf','scale=640:360',f'pv/{n}_{q}.png'],check=True)
with ThreadPoolExecutor(4) as e:list(e.map(one,range(28)))
open('pv/l.txt','w').write(''.join(f"file '{n}.mp4'\n" for n in gfx.ALL))
subprocess.run('ffmpeg -y -v error -f concat -i pv/l.txt -c copy -movflags +faststart out/코스트코_모션그래픽_미리보기.mp4',shell=True,check=True)
for p in range(4):
    O=Image.new('RGB',(1930,7*366))
    for r,n in enumerate(gfx.ALL[p*7:p*7+7]):
        for q in range(3):O.paste(Image.open(f'pv/{n}_{q}.png'),(q*645,r*366))
    O.save(f'm{p}.png')
