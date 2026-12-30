# CLAUDE.md

유튜브 영상 분석 스킬(`youtube-analyzer`)의 원본 저장소. 전체 구조와 사용법은 README.md 참고.

## 구조

- `skills/youtube-analyzer/` — 스킬 원본. `.claude/skills/youtube-analyzer` 는 이 폴더를 가리키는 심볼릭 링크이므로 원본만 수정한다.
- `skills/my-voice/` — 사용자 본인 목소리로 내레이션을 만드는 스킬(Qwen3-TTS 1.7B, 크레딧 0). 순서는 그 안의 SKILL.md 참고. **저장소가 공개라 목소리 녹음(`ref.wav`, `ref.txt`)은 커밋하지 않는다.**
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
- **자동차 실내는 현대 쏘나타 기준으로 하고, 실내와 외부 디자인을 한 편 내내 똑같이 고정한다. 핸들은 왼쪽 고정. 자동차 로고는 써도 된다**(Lee 2026-12-29, 확인함). 예: `episodes/법인택시/프롬프트/build.py` 의 CAR INTERIOR·CAR EXTERIOR 문장을 모든 차 컷에 그대로 넣는다.
- 손만 나오는 컷도 그 사람이 운전석에 앉아 있어야 한다. 운전석이 비어 보이면 다시 그린다.
- 검수 방법: 그림에서 차 앞쪽이 어느 쪽인지 먼저 정하고, 운전자가 차의 왼쪽에 있는지 한 장씩 확인한다.

## 썸네일에서 인트로까지 잇기 (Lee 지시, 2026-12-28, 다음 편부터 모든 롱폼)

- **썸네일 문구를 인트로가 바로 이어받는다.** 썸네일을 누른 사람이 본 숫자와 질문이 첫 5초 안에 목소리와 자막으로 나온다. 오프닝은 45초 안팎.
- 순서: ① 썸네일의 약속(숫자)을 첫마디로 → ② 주인공이 그 말을 믿고 시작함 → ③ 지금의 현실 장면 → ④ 위기 → ⑤ 약속과 부딪치는 현실 숫자 하나 → ⑥ 썸네일 질문을 다시 던지며 끝.
- 최종 답(남은 돈, 1년 정산)은 인트로에서 말하지 않는다. ⑤는 본문 뒤쪽 위기 장면의 숫자를 쓰고, 본문에서 그 사정을 밝힌다.
- **대본 1판을 쓸 때 썸네일 문구와 제목을 먼저 정하고** 인트로를 거기에 맞춰 쓴다. 썸네일 문구를 나중에 바꾸면 인트로도 다시 맞춰 본다.
- 썸네일에 쓴 낱말(예: 리셀, 구매대행)은 제목이나 대본에도 넣는다.
- 비슷한 영상은 약속과 현실을 부딪치는 방식만 배우고, 첫마디·대사·고유한 이야기는 가져오지 않는다.
- 검수: 썸네일과 0초·3초·5초 화면·자막을 나란히 놓고 같은 숫자와 질문인지 확인한다.
- 이미 만든 영상은 새 그림·녹음 없이 문장 순서만 바꿔 고칠 수 있다. 예: `episodes/코스트코_육아맘/조립/intro.py`.

## 썸네일 규칙 (코스트코 편에서 배운 것)

- 롱폼 썸네일은 실사로 만든다. 그림 도구는 아래 순서를 따른다.
- **그림은 챗GPT에 먼저 부탁하고(크레딧 0), 안 되거나 급할 때만 힉스필드를 쓴다**(Lee 2026-12-30). 힉스필드는 `gpt_image_2_6`, 견적을 알리고 Lee가 "진행"이라고 한 뒤에만.
- 그림에는 글자·로고를 넣지 않고, 사람은 오른쪽, 글자 자리는 왼쪽에 비운다. 로고와 문구는 스크립트로 얹는다(로고는 원본 색·비율 그대로).
- 글자가 얼굴·손·휴대폰을 가리지 않는지, 320x180 크기에서도 읽히는지 확인한다.
- 문구는 짧게, 어려운 말보다 많이 쓰는 말로("되팔기"보다 "리셀").

## 나레이션과 컷 길이 (Lee 지시, 2026-12-29)

- Google Flow 한 컷은 최대 8초다. **나레이션을 4·6·8초 컷에 맞춰 쓴다.** 넘쳐도 안 되고, 너무 남아 빈 화면이 생겨도 안 된다. 말이 끝난 뒤 남는 시간은 0.5~1.3초.
- 글자 수 기준(초당 4.94자, 숫자는 읽는 소리로 셈): 4초 14~17자, 6초 24~27자, 8초 34~37자. 계산은 `episodes/법인택시/대본/spoken.py`.
