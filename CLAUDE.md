# CLAUDE.md

유튜브 영상 분석 스킬(`youtube-analyzer`)의 원본 저장소. 전체 구조와 사용법은 README.md 참고.

## 구조

- `skills/youtube-analyzer/` — 스킬 원본. `.claude/skills/youtube-analyzer` 는 이 폴더를 가리키는 심볼릭 링크이므로 원본만 수정한다.
- `connector/worker.js` — Cloudflare Workers MCP 커넥터 (단일 파일, 외부 의존성 없음).
- `dist/youtube-analyzer.zip` — claude.ai 업로드용 패키지. 직접 수정하지 말고 `./build.sh` 로 다시 만든다.

## 작업 규칙

- 스킬 파일을 바꾸면 `./build.sh` 를 실행해 `dist/youtube-analyzer.zip` 도 함께 커밋한다.
- `scripts/gemini_analyze.py` 는 파이썬 표준 라이브러리만 쓴다. 외부 패키지를 추가하지 않는다.
- Gemini API 키는 커밋하지 않는다. `config/gemini_api_key.txt` 와 `dist-private/` 는 `.gitignore` 대상이며, 클라우드 세션에서는 환경 변수 `GEMINI_API_KEY` 를 쓴다.
- Higgsfield 등 크레딧이 드는 도구는 사용자가 요청할 때만 실행한다.
- 문서와 스킬 결과물은 한국어로 작성한다.

## 그림 규칙 (Lee 지시, 2026-12-28)

- **차 안 그림은 한국 차에 맞춘다.** 핸들과 운전석은 차의 왼쪽, 조수석은 오른쪽, 변속기는 운전자의 오른쪽, 도로는 우측통행(노란 중앙선은 운전자의 왼쪽). 계기판은 핸들 바로 뒤에 있고, 실내는 한국에서 흔한 차(승용·SUV·1톤 트럭) 모양으로 그린다.
- 프롬프트에 "left-hand drive"만 쓰면 뒤집혀 나온다. 카메라 자리와 앞쪽 방향까지 같이 쓴다.
  - 조수석에서 운전자를 볼 때: `camera at the front passenger seat looking left at the driver; the front of the car and the windshield are on the RIGHT side of the picture; the driver's own window is behind the driver`
  - 운전석 창 밖에서 볼 때: `camera outside the driver's left window; the front of the car is on the LEFT side of the picture; the empty passenger seat is behind the driver`
  - 앞 유리 밖에서 볼 때: `the driver is on the RIGHT side of the picture, the passenger on the LEFT`
- 손만 나오는 컷도 그 사람이 운전석에 앉아 있어야 한다. 운전석이 비어 보이면 다시 그린다.
- 검수 방법: 그림에서 차 앞쪽이 어느 쪽인지 먼저 정하고, 운전자가 차의 왼쪽에 있는지 한 장씩 확인한다.
