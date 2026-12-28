set -e
F=out/12탄_코스트코육아맘_본편_최종.mp4
V="-c:v libx264 -preset medium -b:v 2700k -maxrate 6000k -bufsize 12000k -g 60 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -passlogfile tmp/fin"
ffmpeg -y -v error -i out/mid.mp4 $V -pass 1 -an -f null /dev/null
ffmpeg -y -v error -i out/mid.mp4 -i out/narr.wav -map 0:v -map 1:a $V -pass 2 -c:a aac -b:a 192k -movflags +faststart $F
ls -l $F; ffprobe -v error -count_packets -show_entries stream=codec_name,width,height,nb_read_packets,duration -of csv $F
(ffmpeg -nostats -i $F -vn -af ebur128=peak=true -f null - 2>&1 | grep -E 'I:|Peak:' | tail -2) &
(ffmpeg -v info -i $F -an -vf "scale=320:-1,blackdetect=d=0.8:pix_th=0.05,freezedetect=n=-60dB:d=4" -f null - 2>&1 | grep -E 'black_start|freeze_(start|dur)' || echo '검은·멈춤 없음') &
wait
python3 - <<'P'
import cv2,json
from PIL import Image,ImageDraw
T=json.load(open('timeline.json'));v=cv2.VideoCapture('out/12탄_코스트코육아맘_본편_최종.mp4');want={int((s['end']-.7)*30):i+1 for i,s in enumerate(T['screens'])};im={}
for k in range(max(want)+1):
    v.grab()
    if k in want:im[want[k]]=Image.fromarray(cv2.resize(v.retrieve()[1],(300,169),interpolation=cv2.INTER_AREA)[...,::-1])
for q in range(3):
    O=Image.new('RGB',(3000,1700))
    for i in range(100):
        a=q*100+i+1
        if a in im:ImageDraw.Draw(im[a]).text((3,3),str(a),fill=(255,60,60));O.paste(im[a],(i%10*300,i//10*170))
    O.save(f'e{q}.png')
P
echo DONE
