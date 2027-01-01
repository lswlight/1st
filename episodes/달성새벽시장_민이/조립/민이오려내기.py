"""민이 사진에서 배경을 지워 투명 PNG로 만든다. BiRefNet-portrait(onnx-community, MIT). 사용: python cut.py m1 m2 m3 m4"""
import sys,numpy as np,onnxruntime as ort
from PIL import Image
o=ort.SessionOptions();o.log_severity_level=3;o.enable_cpu_mem_arena=False
s=ort.InferenceSession('bi.onnx',o,providers=['CPUExecutionProvider']);i=s.get_inputs()[0]
for n in sys.argv[1:]:
    im=Image.open(n+'.png').convert('RGB');x=np.asarray(im.resize((1024,1024),Image.BICUBIC),np.float32)/255
    x=((x-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype(np.float16 if '16' in i.type else np.float32)
    y=s.run(None,{i.name:x})[0].squeeze().astype(np.float32)
    if y.min()<0 or y.max()>1.01: y=1/(1+np.exp(-y))
    a=np.asarray(Image.fromarray((y*255).clip(0,255).astype('uint8')).resize((1920,1081),Image.LANCZOS),np.float32)/255
    c=np.asarray(im.resize((1920,1081),Image.LANCZOS),np.float32);b=c[40:400,40:900].reshape(-1,3).mean(0)
    f=np.where(a[...,None]>.05,(c-b*(1-a[...,None]))/np.maximum(a[...,None],.05),c).clip(0,255)   # 남색 테두리 빼기
    Image.fromarray(np.dstack([f,a*255]).astype('uint8')).crop((0,0,1920,1080)).save(n+'c.png');print(n,(a>.5).mean().round(3),flush=True)
