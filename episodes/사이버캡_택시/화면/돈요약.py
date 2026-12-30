"""마무리 79·80번 '돈 요약' 화면. 사용: python3 돈요약.py <민이 사진 v4.png> <나올 파일.png>"""
import sys; sys.path.insert(0,'/home/user/1st/episodes/직업티어표/조립')
from 공통 import *
im=Image.new('RGB',(1920,1080),(43,46,68)); d=ImageDraw.Draw(im)
G=(150,156,185); GR=(110,220,160)
txt(im,'만수 씨의 돈, 한눈에 보기',90,95,84,WHITE,'Black',an='l')
R=[(190,(66,71,100),'택시에 넣은 돈','면허 1억 1,500만 + 차 3,000만','1억 4,500만 원',WHITE),
(365,(38,84,70),'3년 일해서 남는 돈','한 달 213만 × 36개월','+ 7,668만 원',GR),
(540,(104,46,56),'면허값이 떨어지면 잃는 돈','지금 값의 39%가 된다고 가정','− 7,015만 원',(255,130,130))]
for y,c,a,b,v,vc in R:
    d.rounded_rectangle((90,y,1480,y+155),24,fill=c); txt(im,a,130,y+55,52,WHITE,'Black',an='l'); txt(im,b,130,y+115,36,(200,204,224),'Bold',an='l'); txt(im,v,1440,y+78,74,vc,'Black',an='r')
d.rounded_rectangle((90,715,1480,895),24,fill=(250,204,60)); txt(im,'3년 동안 결국 번 돈',130,775,56,(30,32,48),'Black',an='l'); txt(im,'생활비 빼기 전',130,840,36,(80,70,30),'Bold',an='l'); txt(im,'653만 원',1440,805,120,(30,32,48),'Black',an='r')
f=Image.open(sys.argv[1]).convert('RGB').crop((1115,10,1505,400)).resize((660,660),Image.LANCZOS); m=Image.new('L',(660,660),0); ImageDraw.Draw(m).ellipse((0,0,659,659),fill=255)
f=f.resize((330,330),Image.LANCZOS); m=m.resize((330,330),Image.LANCZOS); d.ellipse((1525,545,1875,895),fill=(250,204,60)); im.paste(f,(1535,555),m)
d.rectangle((0,930,1920,1080),fill=(20,21,32)); txt(im,'면허값이 떨어지면 653만 원뿐이에요',960,1005,60,WHITE,'Bold',an='m')
im.save(sys.argv[2])
