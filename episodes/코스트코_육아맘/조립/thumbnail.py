"""12탄 썸네일. 로고는 원본 색·비율 그대로 흰 판 위에. ep12에서 실행"""
from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageEnhance
import os,json
FD=os.path.expanduser('~/.cache/slide-video/fonts');F=lambda s:ImageFont.truetype(f'{FD}/NotoSansKR-900.ttf',s)
W,H=1920,1080;Y=(255,214,0);WH=(255,255,255);R=(214,30,30);P=json.load(open('build/paths.json'))
LG=Image.open('/root/.claude/uploads/d8967ce4-d677-592d-aada-961f6ded7125/69c70af6-image.png').convert('RGB')
LG=LG.crop(ImageOps.invert(LG.convert('L')).point(lambda v:255*(v>12)).getbbox())
def mk(k,box,shift,band,lines,out,plate=True,strip=0):
    p=f'build/img/{k}.png' if os.path.exists(f'build/img/{k}.png') else 'build/'+P.get(k,'')
    if k=='real':p='thumb/real.png'
    im=Image.open(p).convert('RGB')
    if shift:   # 왼쪽 빈 벽을 이어(strip: 늘리기, 아니면 거울) 글자 자리를 만든다
        s=int(im.width*shift);o=Image.new('RGB',(im.width+s,im.height));o.paste(im,(s,0));o.paste(im.crop((0,0,strip,im.height)).resize((s+strip,im.height),Image.LANCZOS) if strip else ImageOps.mirror(im.crop((0,0,s,im.height))),(0,0))
        im=o
    x0,y0,w=box;assert x0+w<=im.width and y0+w*9/16<=im.height,(im.size,box)
    im=im.crop((x0,y0,x0+w,y0+w*9//16)).resize((W,H),Image.LANCZOS)
    im=ImageEnhance.Color(ImageEnhance.Brightness(ImageEnhance.Contrast(im).enhance(1.1)).enhance(1.06)).enhance(1.15)
    g=Image.new('L',(W,1));[g.putpixel((x,0),int(225*max(0,1-x/(W*.66))**.7)) for x in range(W)]
    im=Image.composite(Image.new('RGB',(W,H),(6,12,28)),im,g.resize((W,H)));d=ImageDraw.Draw(im)
    x,y,h=60,60,190;f=F(98)
    if plate:
        lw=round(130*LG.width/LG.height);d.rounded_rectangle((x,y,x+lw+60,y+h),20,fill=WH);im.paste(LG.resize((lw,130),Image.LANCZOS),(x+30,y+30));x+=lw+60+24
    tw=d.textlength(band,font=f);d.rounded_rectangle((x,y,x+tw+64,y+h),20,fill=R);d.text((x+32,y+h/2),band,font=f,fill=WH,anchor='lm')
    y+=h+62
    for t,c,s in lines:
        f=F(s);l,tp,r,b=d.textbbox((0,0),t,font=f);x=62-l
        d.text((x+8,y-tp+10),t,font=f,fill=(0,0,0),stroke_width=18,stroke_fill=(0,0,0));d.text((x,y-tp),t,font=f,fill=c,stroke_width=16,stroke_fill=(0,0,0));print(out,t,round(x+r));y+=b-tp+62
    im.save(f'thumb/{out}.jpg',quality=93)
L=[('월 1000만',Y,234),('번다고?',WH,270)]
mk('097',(385,40,2600),.38,'되팔기 1년',L,'A',strip=330)
mk('022',(0,130,2020),0,'되팔기 1년',L,'B')
mk('109',(560,40,2560),.42,'되팔기 1년',L,'C')
for b,o in (('리셀','실사_리셀'),('리셀 1년','실사_리셀1년')):mk('real',(0,0,2688),0,b,[('월 1000만',Y,226),('번다고?',WH,252)],o)
S=Image.new('RGB',(1920,1080))
for i,n in enumerate('ABC'):S.paste(Image.open(f'thumb/{n}.jpg').resize((960,540)),(i%2*960,i//2*540))
for i,n in enumerate('ABC'):S.paste(Image.open(f'thumb/{n}.jpg').resize((300,169)),(980+i*310,640))
S.save('thumb/s.png')
