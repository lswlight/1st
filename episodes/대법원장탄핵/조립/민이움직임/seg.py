import mediapipe as mp,numpy as np,cv2
from mediapipe.tasks.python import vision,BaseOptions
B=cv2.imread('face.png'); s=vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(base_options=BaseOptions(model_asset_path='seg.tflite'),output_confidence_masks=True))
M=np.zeros(B.shape[:2],np.float32); W=M.copy()
for x0,y0,z in ((0,0,1080),(0,40,560),(0,300,640),(0,440,640),(300,400,600)):
    c=np.ascontiguousarray(B[y0:y0+z,x0:x0+z,::-1]); m=1-np.squeeze(s.segment(mp.Image(image_format=mp.ImageFormat.SRGB,data=c)).confidence_masks[0].numpy_view()); k=.3 if z==1080 else 1
    M[y0:y0+z,x0:x0+z]+=k*m[:c.shape[0],:c.shape[1]]; W[y0:y0+z,x0:x0+z]+=k
M=np.where(W>0,M/np.maximum(W,1e-6),0); g=cv2.ximgproc.guidedFilter(B,M,8,40) if hasattr(cv2,'ximgproc') else M
np.save('matte.npy',g); G=np.full_like(B,(60,200,60)); o=B*g[...,None]+G*(1-g[...,None]); cv2.imwrite('mt.png',cv2.resize(o[:,:960].astype(np.uint8),None,fx=.9,fy=.9))
