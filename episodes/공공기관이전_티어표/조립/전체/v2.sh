#!/bin/bash
# 입 모양이 끝나면 민이 장면을 다시 굽고 8개 장을 다시 뽑아 최종본을 만든다
cd /tmp/claude-0/s/630899010996/scratchpad
L="ls/env/bin/python ls/lip.py 인사:1,인사:6,인사:7,남말:66-3,민물:66-2,남말:66-4,남말:66-6,태블릿:16,인사:71,인사:72,놀람:30,심판:50,설명:60,설명:65,태블릿:12,계산기:43,심판:54,태블릿:25,놀람:37 10 2.3"
while pgrep -f ls/lip.py >/dev/null; do sleep 20; done
$L > ls/lip2.log 2>&1   # 끝난 것은 건너뛰므로 빠진 것만 채운다
python3 full/build.py
I=$(ls/env/bin/python -c "import json;print(*[s['id'] for s in json.load(open('full/scenes.json')) if s.get('photo')])"); set -- $I
(ls/env/bin/python full/host.py ${@:1:9} & ls/env/bin/python full/host.py ${@:10:9} & ls/env/bin/python full/host.py ${@:19} & wait)
python3 full/build.py; python3 full/audio.py; bash full/render.sh 0 1 2 3 4 5 6 7; bash full/join.sh 티어표_최종; echo 모두끝 $(date +%T)
