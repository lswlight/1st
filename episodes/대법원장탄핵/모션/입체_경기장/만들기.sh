#!/usr/bin/env bash
# 전교생이 모두 앉는 경기장 장면. 지금은 정지 화면용이다(draw(0)~draw(12)가 장면 번호).
set -e
S="$(cd "$(dirname "$0")" && pwd)"; T="$HOME/.cache/hyperframes_점수판/tool"; P="$HOME/.cache/hyperframes_점수판/proj3d_std"; O="$(realpath -m "${1:?결과 파일 이름}")"
mkdir -p "$T" "$P/a"; cd "$T"; [ -f package.json ] || echo '{"private":true}' > package.json
[ -d node_modules/pretendard ] && [ -d node_modules/three ] && [ -d node_modules/hyperframes ] || npm i --silent hyperframes@0.10.84 gsap@3 three@0.170 esbuild pretendard
cp node_modules/gsap/dist/gsap.min.js node_modules/pretendard/dist/web/static/woff2/Pretendard-{Black,Bold}.woff2 "$P/a/"
cp "$S/화면.html" "$P/index.html"
NODE_PATH="$T/node_modules" node_modules/.bin/esbuild "$S/장면.js" --bundle --minify --outfile="$P/a/scene.js" --log-level=error
DO_NOT_TRACK=1 HYPERFRAMES_NO_TELEMETRY=1 npx --no-install hyperframes render "$P" -o "$O" -w 4 -q looks
