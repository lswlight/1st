#!/usr/bin/env bash
# Qwen3-TTS 1.7B 와 검수용 받아쓰기 도구 설치. 다시 실행하면 이미 받은 것은 건너뛴다.
set -euo pipefail
H="${MY_VOICE_HOME:-$HOME/.my-voice}"; mkdir -p "$H"
D="$(cd "$(dirname "$0")" && pwd)"
[ -x "$H/tts/bin/python" ] || python3 -m venv "$H/tts"
[ -x "$H/stt/bin/python" ] || python3 -m venv "$H/stt"
"$H/tts/bin/python" -c 'import qwen_tts' >/dev/null 2>&1 || "$H/tts/bin/pip" install -q qwen-tts==0.1.1
"$H/stt/bin/python" -c 'import faster_whisper' >/dev/null 2>&1 || "$H/stt/bin/pip" install -q faster-whisper
python3 "$D/get_model.py" "$H/model"
echo "준비 완료: $H"
