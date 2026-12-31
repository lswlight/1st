#!/bin/bash
# render.sh 출력이름 부분번호... : 장마다 뽑는다(이미 같은 내용이면 건너뜀)
cd /tmp/claude-0/s/630899010996/scratchpad/full; export HYPERFRAMES_NO_TELEMETRY=1 DO_NOT_TRACK=1
for p in "$@"; do k=$(cat p$p/index.html p$p/assets/h*.mp4 2>/dev/null|md5sum|cut -c1-12); [ -f r$p.$k.mp4 ] && continue
 (cd p$p && npx --prefix ../../hf hyperframes render -o ../tmp$p.mp4 -f 30 --quiet >../r$p.log 2>&1) && rm -f r$p.*.mp4 && mv tmp$p.mp4 r$p.$k.mp4 && echo "장 $p 끝 $(date +%T)" || { echo "장 $p 실패"; tail -5 r$p.log; }
done
