import mediapipe as mp, numpy as np, cv2, glob
S=mp.solutions.face_mesh
def run(ims,crop,static):
    o=[]
    with S.FaceMesh(static_image_mode=static,refine_landmarks=True,min_detection_confidence=.3) as m:
        for f in ims:
            im=cv2.imread(f)[:,:,::-1]; x0,y0,x1,y1=crop; c=np.ascontiguousarray(im[y0:y1,x0:x1]); r=m.process(c)
            o.append(np.array([(p.x*(x1-x0)+x0,p.y*(y1-y0)+y0,p.z*(x1-x0)) for p in r.multi_face_landmarks[0].landmark]) if r.multi_face_landmarks else np.full((478,3),np.nan))
    return np.array(o)
P=run(['p2.png'],(700,300,1250,850),True)[0]; V=run(sorted(glob.glob('hf/f/*.png')),(650,250,1350,900),True)
np.savez('hf/lm.npz',P=P,V=V); print(P[[33,263,1,152]][:,:2].round())
yaw=(V[:,1,0]-(V[:,234,0]+V[:,454,0])/2)/(V[:,454,0]-V[:,234,0]); w=V[:,454,0]-V[:,234,0]
print('photo yaw',(P[1,0]-(P[234,0]+P[454,0])/2)/(P[454,0]-P[234,0]))
for i in range(0,len(V),4): print(i,w[i].round(),yaw[i].round(2),end=' | ')
