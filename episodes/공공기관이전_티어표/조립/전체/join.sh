#!/bin/bash
# join.sh 이름 : 장 8개를 잇고 소리를 넣어 1080p와 보내기용 720p를 만든다
cd /tmp/claude-0/s/630899010996/scratchpad/full; for p in 0 1 2 3 4 5 6 7; do echo "file '$(ls r$p.*.mp4)'"; done > list.txt
ffmpeg -y -v error -f concat -safe 0 -i list.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart ../out/$1.mp4
ffmpeg -y -v error -i ../out/$1.mp4 -vf scale=1280:-2 -c:v libx264 -preset veryfast -crf 26 -c:a aac -b:a 128k -movflags +faststart ../out/$1_720p.mp4
for f in ../out/$1.mp4 ../out/$1_720p.mp4; do ls -la $f | awk '{print $5}'; ffprobe -v error -show_entries stream=codec_type,duration,nb_frames -of csv=p=0 $f; done
