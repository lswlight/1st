"""주제(공공기관 지방 이전)가 바로 보이는 세 안. 사용: python3 썸네일_2판.py <Pretendard-Black 글꼴> <사진.png> <나올 폴더>"""
import sys
from PIL import Image, ImageDraw, ImageFont
FP,PH,OUT=sys.argv[1:4];Y='#ffd600';W='#ffffff';K='#05070f';COL=dict(S='#ff5a5f',A='#ff9f43',B='#ffd42e',C='#7bd88f',D='#74b9ff')
def base():return Image.open(PH).convert('RGB').resize((1920,1080),Image.LANCZOS)
def fit(t,mx,w):
    while ImageFont.truetype(FP,mx).getlength(t)>w:mx-=2
    return ImageFont.truetype(FP,mx)
def txt(d,t,x,y,mx,c,w=1130):
    f=fit(t,mx,w);d.text((x+7,y+9),t,font=f,fill=K,stroke_width=20,stroke_fill=K,anchor='lt');d.text((x,y),t,font=f,fill=c,stroke_width=16,stroke_fill=K,anchor='lt');return y+f.size
def tag(d,t,x,y,s,bg=Y,fg='#111111'):
    f=ImageFont.truetype(FP,s);w=f.getlength(t);d.rounded_rectangle((x,y,x+w+70,y+s*1.42),18,fill=bg);d.text((x+35,y+s*.71),t,font=f,fill=fg,anchor='lm')
im=base();d=ImageDraw.Draw(im);tag(d,'공공기관 지방 이전',60,60,112);txt(d,'연봉 1억 3천',60,275,230,Y);txt(d,'그래도 떠난다?',60,545,210,W);im.save(OUT+'/썸네일_2판_1.jpg',quality=94)
im=base();d=ImageDraw.Draw(im);txt(d,'회사가',60,65,250,W);txt(d,'지방으로 간다',60,325,230,W);txt(d,'연봉 1억 3천도 퇴사?',60,620,190,Y,1010);im.save(OUT+'/썸네일_2판_2.jpg',quality=94)
im=base();d=ImageDraw.Draw(im);tag(d,'공공기관 지방 이전',60,60,112);txt(d,'어디가 제일 좋을까?',60,290,240,W)
for i,g in enumerate('SABCD'):
    y=560+i*98;d.rounded_rectangle((60,y,980,y+90),14,fill='#222a45');d.rounded_rectangle((60,y,210,y+90),14,fill=COL[g]);d.text((135,y+45),g,font=ImageFont.truetype(FP,76),fill='#111111',anchor='mm')
    for k in range({'S':1,'A':2,'B':1,'C':3,'D':3}[g]):d.rounded_rectangle((230+k*246,y+9,464+k*246,y+81),10,fill='#f4f1ea');d.text((347+k*246,y+45),'?',font=ImageFont.truetype(FP,60),fill='#7a8297',anchor='mm')
im.save(OUT+'/썸네일_2판_3.jpg',quality=94)
