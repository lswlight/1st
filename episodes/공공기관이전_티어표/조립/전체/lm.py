import mediapipe as mp,numpy as np,glob,os,cv2
from mediapipe.tasks import python as P
from mediapipe.tasks.python import vision as V
L=V.FaceLandmarker.create_from_options(V.FaceLandmarkerOptions(base_options=P.BaseOptions(model_asset_path='ls/fl.task'),num_faces=2,min_face_detection_confidence=.3))
for f in sorted(glob.glob('host/*.png')):
    n=os.path.basename(f)[:-4]
    if n in('윙크','첫화면'):continue
    im=cv2.imread(f)[:,:,::-1];h,w=im.shape[:2];X=[(0,0,w,h),(w//2,0,w,int(h*.75)),(0,0,w//2,int(h*.75)),(int(w*.6),0,w,int(h*.5))]
    for x0,y0,x1,y1 in X:
        r=L.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=np.ascontiguousarray(im[y0:y1,x0:x1])))
        if n=='둘' and x0:continue
        if r.face_landmarks:
            p=min(r.face_landmarks,key=lambda q:q[1].x);v=np.array([(a.x*(x1-x0)+x0,a.y*(y1-y0)+y0,a.z*(x1-x0)) for a in p]);np.save(f'host/{n}.npy',v);print(n,w,h,v[[33,263,1,152],:2].round().tolist());break
    else:print(n,'못 찾음')
