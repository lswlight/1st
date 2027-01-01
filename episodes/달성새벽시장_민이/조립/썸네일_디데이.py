# 썸네일 왼쪽 아래에 D-day를 얹는다: python3 dday.py 원본.jpg D-23 결과.jpg
import sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
src,t,out=sys.argv[1:];im=Image.open(src).convert('RGB');W,H=im.size;k=W/1280
f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',round(120*k),index=1)
x0,y1=round(44*k),H-round(44*k);b=f.getbbox(t);w,h=b[2]-b[0],b[3]-b[1];px,py=round(34*k),round(24*k)
box=(x0,y1-h-2*py,x0+w+2*px,y1)
sh=Image.new('L',im.size,0);ImageDraw.Draw(sh).rounded_rectangle([v+round(6*k) for v in box],round(22*k),fill=190)
im.paste((0,0,0),mask=sh.filter(ImageFilter.GaussianBlur(10*k)))
d=ImageDraw.Draw(im);d.rounded_rectangle(box,round(22*k),fill=(214,32,40));d.text((x0+px-b[0],box[1]+py-b[1]),t,font=f,fill='white')
im.save(out,quality=93);print(im.size,box)
