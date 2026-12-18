#!/usr/bin/env bash
# claude.ai 업로드용 AI 협의 스킬 zip 생성 (키 없음)
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p dist
rm -f dist/ai-council.zip
(cd skill && zip -rq ../dist/ai-council.zip ai-council -x '*.DS_Store')
echo "built ai-council/dist/ai-council.zip"
