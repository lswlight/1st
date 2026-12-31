import onnxruntime as ort,numpy as np,cv2
o=ort.SessionOptions();o.intra_op_num_threads=3;o.enable_cpu_mem_arena=False;o.enable_mem_pattern=False;o.graph_optimization_level=ort.GraphOptimizationLevel.ORT_ENABLE_BASIC;s=ort.InferenceSession('ls/bi/m.onnx',o);n=s.get_inputs()[0].name
import os,sys
for p in('인사','재킷','태블릿','놀람','계산기','심판','설명'):
    if os.path.exists(f'host/a_{p}.npy'):continue
    im=cv2.imread(f'host/{p}.png');x=cv2.resize(im,(1024,1024))[:,:,::-1]/255.;x=((x-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype(np.float32)
    y=s.run(None,{n:x})[-1][0,0];y=1/(1+np.exp(-y)) if y.min()<0 or y.max()>1.001 else y
    a=cv2.resize(y,(im.shape[1],im.shape[0]),interpolation=cv2.INTER_CUBIC).clip(0,1);np.save(f'host/a_{p}.npy',a.astype(np.float32));print(p,a.mean(),flush=True)
