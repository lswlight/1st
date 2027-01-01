#!/bin/bash
# 고친 판: 브리핑 첫 문장의 입 모양을 기다렸다가 8개 장을 다시 뽑고 잇는다
cd /tmp/claude-0/s/630899010996/scratchpad
bash full/render.sh 0 1 2 3 4 5 6
while pgrep -f ls/lip.py >/dev/null; do sleep 10; done
ls/env/bin/python full/host.py b1; python3 full/build.py; bash full/render.sh 7; bash full/join.sh 티어표_최종2; echo 모두끝 $(date +%T)
