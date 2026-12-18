# AI 협의방 (Claude · ChatGPT · Gemini · 뮤즈)

주제 하나를 Claude·ChatGPT·Gemini·뮤즈 넷이 3라운드 동안 자동으로 협의하고, 마지막에 Claude가 정리합니다.
휴대폰에서는 홈 화면 앱처럼, PC에서는 웹으로 같은 주소를 엽니다. 기록은 Cloudflare에 저장되어 **어디서 열어도 똑같이 보입니다.**

열쇠(API 키)가 없는 AI는 **연습 모드**로 "[연습 모드]" 가짜 답을 냅니다. 열쇠 없이도 화면과 흐름을 먼저 시험할 수 있습니다.

> **추천 사용법 (무료): Claude·Gemini 토론 → 몽실이 메일 검토**
> claude.ai(또는 Claude 듀엣) 채팅에서 "협의해줘: (주제)"라고 하면, 채팅의 Claude와 Gemini가 3라운드를 실시간으로 토론하고,
> Claude가 정리해 몽실이에게 `[Claude→몽실이][AI협의]` 메일로 검토를 요청한 뒤, 몽실이 답을 반영해 최종안을 냅니다.
> 필요한 것: 아래 설치 1~3단계(Cloudflare, 무료) + `GEMINI_API_KEY`(무료) + 커넥터 등록 + 스킬(`dist/ai-council.zip`) 올리기. 비용 0원.
> 휴대폰만 있으면 Cloudflare 설치 버튼으로 올릴 수 있습니다:
> https://deploy.workers.cloudflare.com/?url=https://github.com/lswlight/1st/tree/ai-council/ai-council

## 진행 순서

1. **1라운드:** 넷이 서로의 답을 보지 않고 각자 의견을 냅니다.
2. **2라운드:** 다른 AI들의 답을 보고 동의·반박·보완합니다.
3. **3라운드:** 최종 입장과 투표.
4. **정리:** Claude가 결론, 투표 결과, 모두 동의한 점, 갈린 점, 다음 할 일을 정리합니다.

라운드 사이에 **내 의견**을 넣으면 다음 라운드에서 AI들이 함께 봅니다. 한 라운드에 10초~1분 걸립니다.

## 설치 (유튜브 분석 커넥터와 같은 Cloudflare 계정, 15~25분)

### 1. Worker 만들기
1. https://dash.cloudflare.com 로그인 → **Compute (Workers) → Workers & Pages → Create → Worker**.
2. 이름을 `ai-council` 로 하고 **Deploy**.
3. **Edit code** → 기본 코드를 모두 지우고 이 폴더의 `worker.js` 내용을 붙여넣은 뒤 **Deploy**.

### 2. 비밀번호 등록 (Settings → Variables and Secrets → Add, Type: Secret)
| 이름 | 값 |
|---|---|
| `ACCESS_TOKEN` | 남이 못 맞힐 긴 영문+숫자 32자. 유튜브 커넥터와 **다른 값**으로. |

### 3. 기록 저장소 연결 (앱·웹 동기화에 필요)
1. 대시보드 왼쪽 **Storage & Databases → KV → Create** 에서 이름 `ai-council` 로 만듭니다.
2. Worker 화면 → **Settings → Bindings → Add → KV namespace**, 변수 이름 `COUNCIL`, 방금 만든 `ai-council` 선택 → 저장 후 **Deploy**.

### 4. 열어 보기 (여기까지 비용 0원, 연습 모드)
- 주소: `https://ai-council.<내계정>.workers.dev/app/<ACCESS_TOKEN 값>/`
- **휴대폰:** 크롬에서 열고 메뉴(⋮) → **홈 화면에 추가** 또는 **앱 설치**.
- **PC:** 같은 주소를 즐겨찾기.
- 이 주소는 비밀번호와 같습니다. 남에게 보내지 마세요.

### 5. 열쇠 넣기 (원하는 것만, 2번과 같은 곳에 Secret으로)
| 이름 | 어디서 받나 | 협의 한 번 비용(추정) |
|---|---|---|
| `GEMINI_API_KEY` | https://aistudio.google.com (유튜브 커넥터에 쓴 키 그대로 가능) | 무료 등급이면 0원 |
| `OPENAI_API_KEY` | https://platform.openai.com (카드 등록·충전 필요) | 약 3원 (gpt-4o-mini) |
| `ANTHROPIC_API_KEY` | https://console.anthropic.com (claude.ai 구독과 별도, 충전 필요) | 약 100~200원 (claude-opus-5-5) |
| `MUSE_API_URL`, `MUSE_API_KEY`, `MUSE_MODEL` | 아래 "뮤즈 연결" | 약 30원 |

넣은 뒤 **Deploy**를 다시 누르면 화면 위쪽 표시가 "연결됨"으로 바뀝니다.

### 뮤즈 연결
뮤즈의 엔진(Muse Spark)은 OpenAI 형식 주소로 부릅니다. 세 값을 모두 넣어야 켜집니다. 엔진만 빌려 오므로 **몽실이의 기억은 없습니다.**
- **Meta Model API:** 2026년 7월 미국 개발자 대상 미리보기로 열렸고, 새 계정에 20달러 무료 크레딧이 있다고 보도됐습니다. 한국에서 가입되는지, OpenAI 형식 주소를 주는지는 아직 확인하지 못했습니다.
- **OpenRouter 경유(대안):** `MUSE_API_URL` = `https://openrouter.ai/api/v1/chat/completions`, `MUSE_MODEL` = `meta/muse-spark-open`, `MUSE_API_KEY` = OpenRouter 키. 별도 가입·충전이 필요합니다. 모델 이름은 OpenRouter 화면에서 한 번 더 확인하세요.

## 바꿀 수 있는 값 (Text 변수로)
- `CLAUDE_MODEL` (기본 `claude-opus-5-5`). `claude-haiku-5-5` 로 바꾸면 Claude 몫이 약 40분의 1로 줄어듭니다.
- `CLAUDE_EFFORT` (기본 `low`. 더 깊게 생각시키려면 `medium`/`high`, 비용 증가)
- `OPENAI_MODEL` (기본 `gpt-4o-mini`), `GEMINI_MODEL` (기본 `gemini-flash-latest`)

## 주의
- **회사 내부 자료는 넣지 마세요.** Gemini 무료 등급은 보낸 내용을 구글이 볼 수 있고, 다른 회사 AI들에게도 내용이 넘어갑니다.
- ChatGPT·Claude 구독(Plus, Pro)과 API 요금은 따로입니다. 열쇠는 충전한 금액 안에서만 쓰입니다.
- AI들이 말한 숫자·사실은 확인 전 주장입니다.
- 기록은 내 Cloudflare 저장소에만 남습니다. 화면에서 협의를 지우면 저장소에서도 지워집니다.

## (선택) claude.ai 채팅에서 쓰기
같은 Worker 가 claude.ai 커넥터도 됩니다. 이때는 채팅의 Claude가 직접 참여하므로 `ANTHROPIC_API_KEY` 가 필요 없고,
피클·몽실이처럼 통로가 없는 AI도 답을 붙여넣어 함께할 수 있습니다.
- 커넥터 주소: `https://ai-council.<내계정>.workers.dev/mcp/<ACCESS_TOKEN 값>` (Settings → Connectors → Add custom connector)
- 진행 규칙 스킬: `dist/ai-council.zip` 을 Settings → Skills 에 올립니다.

## 개발
- 로컬 시험: `node ai-council/test.mjs` (실제 AI를 부르지 않음)
- 스킬 zip 다시 만들기: `./ai-council/build.sh`
- Claude는 공식 SDK 대신 HTTP로 부릅니다. 대시보드 편집기에 파일 하나만 붙여넣는 방식이라 패키지를 쓸 수 없기 때문입니다.
