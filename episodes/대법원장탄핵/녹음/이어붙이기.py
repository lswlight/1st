"""민이 녹음을 문장마다 잘라 1.1배로 바꾸고, 컷 길이에 맞춰 이어 붙인다.
python3 이어붙이기.py 녹음폴더 결과.wav [A|B]   (녹음폴더: 00A.wav 00B.wav 01.wav ... 08.wav 09B.wav, 24kHz 모노)
문장 자리는 자를자리.json(원래 속도, 초). 컷 = 말 + 0.5초를 0.5초 단위로 올림. 녹음 파일은 커밋하지 않는다."""
import json,math,re,subprocess,sys
from pathlib import Path
import numpy as np
H=Path(__file__).resolve().parent;V=Path(sys.argv[1]);AB=sys.argv[3] if len(sys.argv)>3 else 'A'
A=json.loads((H/'자를자리.json').read_text());L=[l[4:] for l in (H.parent/'대본/녹음용_3판.txt').read_text(encoding='utf-8').splitlines()]
R=24000;LUFS=-16;PRE,POST=.08,.16
mm=lambda t:f"{int(t//60)}:{t%60:04.1f}"
out=[];rows=[];t=0;n=0
for f in ['00'+AB,'01','02','03','04','05','06','07','08','09B']:
    w=V/f'{f}.wav'
    I=float(re.findall(r'I:\s+(-[\d.]+) LUFS',subprocess.run(['ffmpeg','-i',w,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
    for s,e in A[f]:
        s=max(0,s-PRE);e+=POST
        raw=subprocess.run(['ffmpeg','-v','error','-i',w,'-af',f'atrim={s}:{e},asetpts=PTS-STARTPTS,aformat=flt,atempo=1.1,volume={LUFS-I}dB:precision=float,aresample=96000,alimiter=limit=0.8:attack=2:release=40:level=0,aresample={R}','-ar',str(R),'-ac','1','-f','s16le','-'],capture_output=True,check=True).stdout
        x=np.frombuffer(raw,np.int16).astype(np.float32);k=int(.012*R);x[:k]*=np.linspace(0,1,k);x[-k:]*=np.linspace(1,0,k)
        d=len(x)/R;c=max(2.5,math.ceil((d+.4)*2)/2);b=np.zeros(int(c*R),np.float32);b[:len(x)]=x;out.append(b)
        rows.append(f"| {n+1} | {mm(t)} | {d:.1f}초 | {c:g}초 | {c-d:.1f}초 | {L[n]} |");t+=c;n+=1
y=np.concatenate(out).astype(np.int16)
subprocess.run(['ffmpeg','-v','error','-y','-f','s16le','-ar',str(R),'-ac','1','-i','-',sys.argv[2]],input=y.tobytes(),check=True)
(H/'실제길이.md').write_text(f"# 녹음으로 잰 실제 길이 (1.1배, 전체 {mm(t)}, 오프닝 {AB})\n\n| 번호 | 시작 | 말 | 컷 | 남는 시간 | 대사 |\n|---|---|---|---|---|---|\n"+"\n".join(rows)+"\n",encoding='utf-8')
print(n,'문장',mm(t),'가장 긴 컷',max(len(b)/R for b in out))
