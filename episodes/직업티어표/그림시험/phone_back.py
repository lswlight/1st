import numpy as np, math
from PIL import Image,ImageDraw,ImageFilter,ImageChops
B=(1230,590,1670,1190); im=Image.open('n38.png').convert('RGB'); c=im.crop(B).resize((1320,1800),Image.LANCZOS)
g=np.asarray(c.convert('L')).copy()
# 손가락 영역: 윤곽선 안쪽을 채워 찾음
wall=Image.fromarray(((g<105)*255).astype('uint8'))
F=Image.new('L',c.size,0)
for s in [(800,1110),(500,1310),(400,1520)]:
    w=wall.copy(); ImageDraw.floodfill(w,s,128); m=w.point(lambda v:255 if v==128 else 0); F=ImageChops.lighter(F,m)
F=F.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9)); F.save('F.png')
P=[(597,165),(612,138),(635,122),(665,116),(1155,190),(1185,205),(1197,228),(1194,260),(912,1090),(850,1290),(822,1385),(400,1300),(240,1262)]
P2=[(180,1340),(215,1360),(345,1412),(330,1430),(250,1440),(190,1412)]
M=Image.new('L',c.size,0); d=ImageDraw.Draw(M); d.polygon(P,fill=255); d.polygon(P2,fill=255)
M=M.filter(ImageFilter.MaxFilter(13)); fing=F.filter(ImageFilter.MaxFilter(5)); M=ImageChops.subtract(M,fing)
O=Image.new('RGB',c.size,(40,42,47)); 
# 화면축: 아래로 u, 오른쪽 v
a=math.atan2(-345,1075); dn=(math.sin(a),math.cos(a)); r=(math.cos(math.radians(8.5)),math.sin(math.radians(8.5)))
pt=lambda v,u:(600+r[0]*v+dn[0]*u,130+r[1]*v+dn[1]*u)
S=Image.new('L',c.size,0); s=ImageDraw.Draw(S)
s.polygon([pt(420,-40),pt(640,-40),pt(640,330),pt(-30,900),pt(-30,640)],fill=255)
O=Image.composite(Image.new('RGB',c.size,(54,57,63)),O,S)
o=ImageDraw.Draw(O)
for u in (95,225,355):
    x,y=pt(95,u)
    for R,col in((52,(16,17,19)),(46,(84,88,95)),(37,(20,21,25)),(20,(44,52,68))): o.ellipse((x-R,y-R,x+R,y+R),fill=col)
    o.ellipse((x-22,y-24,x-8,y-10),fill=(190,200,212))
x,y=pt(190,160); o.ellipse((x-19,y-19,x+19,y+19),fill=(16,17,19)); o.ellipse((x-14,y-14,x+14,y+14),fill=(226,220,200))
sz=(440,600); ov=O.resize(sz,Image.LANCZOS); mk=M.filter(ImageFilter.GaussianBlur(1.5)).resize(sz,Image.LANCZOS)
im.paste(ov,B[:2],mk); im.save('/home/user/1st/episodes/직업티어표/그림시험/038_트럭_웹툰풍_휴대폰뒷면.jpg',quality=94)
im.crop(B).resize((880,1200)).save('ph2.png')
