import cv2,numpy as np,sys
S=2688/2576
def L(n): return cv2.imread(f'src/{n}.png')
def W(n,im): cv2.imwrite(f'fix/{n}.png',im)
def box(im,b): 
    s=im.shape[1]/2576; return [int(round(v*s)) for v in b]  # x0,x1,y0,y1
def dark(n,g=.62,tint=(1.10,.97,.88)):
    im=L(n).astype(np.float32)/255; o=im**1.12*g*np.array(tint,np.float32)
    W(n,np.clip(o*255,0,255).astype(np.uint8))
def desat(n,boxes,lo=.25):
    im=L(n); h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); m=np.zeros(im.shape[:2],bool)
    for b in boxes:
        x0,x1,y0,y1=box(im,b); m[y0:y1,x0:x1]=1
    red=((h[...,0]<9)|(h[...,0]>170))&(h[...,1]>95)&m
    red=cv2.dilate(red.astype(np.uint8),np.ones((3,3)))>0
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32)
    g=np.clip(g*1.15,0,255)
    out=im.copy(); 
    for c,k in enumerate((1.03,1.0,.98)): out[...,c][red]=np.clip(g[red]*k,0,255)
    W(n,out); print(n,red.sum())
if __name__=='__main__':
    for n in ('002b','007'): dark(n,.6)
    for n in ('111','112','113','114','116'): dark(n,.58)
    dark('140',.62)
    desat('044',[(0,2576,0,1449)]) if 0 else None
    for n in ('189','191','265'): desat(n,[(0,2576,0,1449)] if n!='191' else [(0,2576,0,1449)])
