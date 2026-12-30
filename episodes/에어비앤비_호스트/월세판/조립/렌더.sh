#!/bin/bash
# 네 조각씩 나눠 뽑고 잇는다
cd "$(dirname "$0")"; N=$(python3 -c "import json,os;print(round(json.load(open(os.environ['AIR']+'work/tl.json'))['total']*30))"); mkdir -p "$AIR/seg"; rm -f "$AIR"/seg/*
P=12; for i in $(seq 0 $((P-1)));do echo "$((N*i/P)) $((N*(i+1)/P)) $AIR/seg/$(printf %02d $i).mp4";done | xargs -P4 -L1 python3 화면.py || exit 1
for f in "$AIR"/seg/*.mp4;do echo "file '$f'";done > "$AIR/seg/l.txt"; ffmpeg -y -v error -f concat -safe 0 -i "$AIR/seg/l.txt" -c copy "$AIR/out/화면.mp4"; ffprobe -v error -count_packets -show_entries stream=nb_read_packets -of csv=p=0 "$AIR/out/화면.mp4"; echo $N
