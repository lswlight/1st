set -e
for i in 0 1 2 3; do python3 compose.py $((5150+2575*i/4)) $((5150+2575*(i+1)/4)) out/q_$i.mp4 & done; wait
for i in 0 1 2 3; do echo "file 'q_$i.mp4'"; done > out/ql.txt
ffmpeg -y -v error -f concat -safe 0 -i out/ql.txt -c copy out/p_02.mp4
ffmpeg -y -v error -f concat -safe 0 -i out/list.txt -c copy out/mid.mp4
ffprobe -v error -count_packets -show_entries stream=nb_read_packets -of csv out/mid.mp4
bash fin.sh
