from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageEnhance
import os
FD=os.path.expanduser('~/.cache/slide-video/fonts');F=lambda s:ImageFont.truetype(f'{FD}/NotoSansKR-900.ttf',s)
W,H=1920,1080;Y=(255,214,0);WH=(255,255,255);R=(214,30,30)
def mk(src,box,flip,side,band,lines,out,y=70):
    im=Image.open(f'img/{src}.png').convert('RGB')
    if flip:im=ImageOps.mirror(im)
    x0,y0,w=box;im=im.crop((x0,y0,x0+w,y0+w*9//16)).resize((W,H),Image.LANCZOS)
    im=ImageEnhance.Color(ImageEnhance.Brightness(ImageEnhance.Contrast(im).enhance(1.1)).enhance(1.15)).enhance(1.15)
    g=Image.new('L',(W,1))
    for x in range(W):
        u=x if side=='L' else W-1-x;g.putpixel((x,0),int(215*max(0,1-u/(W*.62))**.8))
    im=Image.composite(Image.new('RGB',(W,H),(6,12,28)),im,g.resize((W,H)));d=ImageDraw.Draw(im)
    f=F(92);tw=d.textlength(band,font=f);bx=60 if side=='L' else W-60-tw-64
    d.rounded_rectangle((bx,y,bx+tw+64,y+140),18,fill=R);d.text((bx+32,y+70),band,font=f,fill=WH,anchor='lm')
    y+=175
    for t,c,s in lines:
        f=F(s);l,tp,r,b=d.textbbox((0,0),t,font=f);x=60-l if side=='L' else W-60-r
        d.text((x+8,y-tp+10),t,font=f,fill=(0,0,0),stroke_width=18,stroke_fill=(0,0,0));d.text((x,y-tp),t,font=f,fill=c,stroke_width=16,stroke_fill=(0,0,0));y+=b-tp+58
    im.save(f'thumb/{out}.jpg',quality=93)
L=[('월 700',Y,330),('번다고?',WH,270)]
mk('001',(270,250,1500),0,'L','쿠팡 새벽배송 1년',L,'A')
mk('155',(500,290,1750),0,'R','쿠팡 새벽배송 1년',L,'B')
mk('133',(560,60,1700),1,'L','쿠팡 새벽배송 1년',L,'C')
S=Image.new('RGB',(1920,1080))
for i,n in enumerate('ABC'):S.paste(Image.open(f'thumb/{n}.jpg').resize((960,540)),(i%2*960,i//2*540))
S.paste(Image.open('thumb/A.jpg').resize((320,180)),(1000,600));S.paste(Image.open('thumb/B.jpg').resize((320,180)),(1360,600));S.save('thumb/s.png')
