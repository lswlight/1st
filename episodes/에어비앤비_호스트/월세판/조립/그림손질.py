# 자르기·테두리·소품 정리 → fin/*.png (2304x1296). 좌표는 2576x1449 기준
import glob,os,numpy as np,cv2
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
A=os.environ.get('AIR','./작업/')
B={'S005','S029','S034','S039','S052','S054','S066','S067','S076'}
C={'S020':(300,0,2230),'S041':(270,322,2002),'S042':(400,120,2362),'S075':(120,0,2290)}  # x0,y0,x1 (높이는 16:9)
def one(f):
    n=os.path.basename(f)[:-4];im=cv2.imread(f);H,W=im.shape[:2];k=W/2576;cx,cy=round(2335*k),round(1207*k);R=80
    if n!='S055':
        a=np.load(A+f'work/alpha_{W}.npy');e=cv2.dilate(((a>.01)&(a<.27)).astype(np.uint8),np.ones((5,5)))
        p=im[cy-R:cy+R,cx-R:cx+R];m=cv2.medianBlur(p,21);flat=(np.abs(p.astype(int)-m).max(2)<9)
        w=cv2.GaussianBlur((e&flat).astype(np.float32),(0,0),1.2)[...,None];im[cy-R:cy+R,cx-R:cx+R]=(p*(1-w)+m*w+.5).astype(np.uint8)
    c=lambda x0,y0,x1,y1:im[round(y0*k):round(y1*k),round(x0*k):round(x1*k)]
    rs=lambda x,s:cv2.resize(x,s,interpolation=cv2.INTER_LANCZOS4 if x.shape[1]<s[0] else cv2.INTER_AREA)
    if n=='S036':
        o=np.full((1296,2304,3),255,np.uint8);o[:,:1146]=rs(c(434,272,1250,1192),(1146,1296));o[:,1158:]=rs(c(1327,51,2521,1400),(1146,1296))
    elif n in B:
        y0,y1=53,1397;w=(y1-y0)*16/9;x0=(2576-w)/2;o=rs(c(x0,y0,x0+w,y1),(2304,1296))
    elif n in C:
        x0,y0,x1=C[n];o=rs(c(x0,y0,x1,y0+(x1-x0)*9/16),(2304,1296))
    else:
        if n=='S026':
            for x0,y0,x1,y1 in((315,562,400,610),(292,762,380,816),(1138,1110,1236,1170),(470,615,520,650),(470,900,560,950),(1290,1200,1380,1250),(1960,970,2030,1010)):
                q=c(x0,y0,x1,y1);q[:]=cv2.medianBlur(q,31)
        o=rs(im,(2304,1296))
    cv2.imwrite(A+f'fin/{n}.png',o,[cv2.IMWRITE_PNG_COMPRESSION,1])
if __name__=='__main__':
    with ProcessPoolExecutor(4) as x:list(x.map(one,glob.glob(A+'clean0/*.png')))
    print(len(os.listdir(A+'fin')))
