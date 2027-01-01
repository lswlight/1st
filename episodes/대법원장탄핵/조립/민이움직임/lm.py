import mediapipe as mp, numpy as np, cv2, os
im=cv2.imread('face.png')[:,:,::-1]; x0,y0,x1,y1=120,40,460,440; c=np.ascontiguousarray(im[y0:y1,x0:x1])
V=np.zeros((478,3))
try:
    from mediapipe.tasks.python import vision, BaseOptions
    d=vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path='fl.task'))); r=d.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=c)); V=np.array([(p.x*(x1-x0)+x0,p.y*(y1-y0)+y0,p.z*(x1-x0)) for p in r.face_landmarks[0]])
except Exception as e:
    print('손으로 잡음',repr(e)[:200])
    for ix,p in (([70,63,105,66,107,46,53,52,65,55],(243,224)),([300,293,334,296,336,276,283,282,295,285],(319,217)),([4,5,129,358],(282,289))): V[ix,:2]=p
print(V[[33,263,1,13,152],:2].round()); np.savez('lm.npz',P=V,V=np.repeat(V[None],200,0)); os.makedirs('fr',exist_ok=True)
for i in range(1,201):
    if not os.path.exists(f'fr/{i:03d}.png'): os.symlink(os.path.abspath('face.png'),f'fr/{i:03d}.png')
