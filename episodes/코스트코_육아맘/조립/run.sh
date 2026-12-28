set -e
T=$(python3 -c "import json;print(round(json.load(open('timeline.json'))['total']*30))")
seq 0 15 | xargs -P4 -I{} sh -c "python3 compose.py \$(({}*$T/16)) \$((({}+1)*$T/16)) out/p_\$(printf %02d {}).mp4 && echo {}"
for i in $(seq -w 0 15); do echo "file 'p_$i.mp4'"; done > out/list.txt
ffmpeg -y -v error -f concat -safe 0 -i out/list.txt -c copy out/mid.mp4
ffprobe -v error -count_packets -show_entries stream=nb_read_packets -of csv out/mid.mp4; echo DONE $T
