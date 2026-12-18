# AI 협의 커넥터 (Claude · ChatGPT · Gemini · 피클 · 몽실이)

한 주제를 여러 AI가 3라운드에 걸쳐 함께 협의합니다. 진행은 채팅의 Claude가 맡습니다.

| 참가자 | 참여 방식 | 비용 |
|---|---|---|
| Claude | 채팅의 Claude가 직접 참여 | 추가 비용 없음 |
| ChatGPT | 이 커넥터가 자동으로 물어봄 (`OPENAI_API_KEY`) | 한 라운드 약 1~2원 (gpt-4o-mini 기준) |
| Gemini | 이 커넥터가 자동으로 물어봄 (`GEMINI_API_KEY`) | 무료 등급이면 0원 |
| 피클 | 질문을 복사해 피클 앱에 보내고, 받은 답을 붙여넣기 | 피클 무료 한도 안에서 0원 |
| 몽실이(뮤즈) | 질문을 복사해 보내고 답을 붙여넣기 | 0원 |
| 뮤즈 자동(선택) | `MUSE_API_*` 3개를 넣으면 자동 참여 | 유료 |

키가 하나도 없어도 **연습 모드**로 돌아갑니다. ChatGPT·Gemini 자리에 "[연습 모드]" 가짜 답이 나와서, 비용 없이 흐름을 시험할 수 있습니다.

## 진행 순서

1. **1라운드:** 각자 서로의 답을 보지 않고 의견을 냅니다.
2. **2라운드:** 다른 참가자의 답을 보고 동의·반박·보완합니다.
3. **3라운드:** 최종 입장과 투표.
4. **정리:** Claude가 결론, 투표 결과, 모두 동의한 점, 갈린 점, 다음 할 일을 정리합니다.

## 설치 (유튜브 분석 커넥터와 같은 방법, 10~20분)

### 1. Worker 만들기
1. https://dash.cloudflare.com 로그인 → **Compute (Workers) → Workers & Pages → Create → Worker**.
2. 이름을 `ai-council` 로 하고 **Deploy**.
3. **Edit code** → 기본 코드를 모두 지우고 이 폴더의 `worker.js` 내용을 붙여넣은 뒤 **Deploy**.

### 2. 비밀값 등록 (Settings → Variables and Secrets → Add, Type: Secret)

| 이름 | 값 | 필수 |
|---|---|---|
| `ACCESS_TOKEN` | 남이 못 맞힐 긴 영문+숫자 32자 (유튜브 커넥터와 다른 값으로) | 필수 |
| `GEMINI_API_KEY` | Google AI Studio 키 (유튜브 커넥터에 쓴 키 그대로 써도 됨) | 선택 |
| `OPENAI_API_KEY` | https://platform.openai.com 의 API 키 (카드 등록·충전 필요) | 선택 |

저장 후 다시 **Deploy**.

### 3. claude.ai 에 커넥터 등록
- **Settings → Connectors → Add custom connector**
- 이름 `AI 협의`, 주소 `https://ai-council.<내계정>.workers.dev/mcp/<ACCESS_TOKEN 값>`

### 4. 스킬 올리기
`dist/ai-council.zip` 을 **Settings → Skills** 에 올립니다. 그다음 채팅에서 "AI 협의해줘: (주제)" 라고 하면 시작합니다.

## 주의
- **회사 내부 자료는 넣지 마세요.** Gemini 무료 등급은 보낸 내용을 구글이 볼 수 있고, ChatGPT·피클·몽실이에게도 내용이 넘어갑니다.
- 이 서버는 협의 내용을 저장하지 않습니다.
- ChatGPT·Claude 구독(Plus, Pro)과 API 요금은 따로입니다. OpenAI 키는 충전한 금액 안에서만 쓰입니다.
- AI들이 말한 숫자·사실은 확인 전 주장입니다.

## 선택: 뮤즈(Muse Spark) 자동 참여
OpenAI 형식(chat/completions)을 받는 주소가 있을 때만 켜집니다. 세 값을 모두 넣어야 합니다.
`MUSE_API_URL`, `MUSE_API_KEY`, `MUSE_MODEL`. 엔진만 빌려 오므로 몽실이의 기억은 없습니다.

## 바꿀 수 있는 값
`OPENAI_MODEL` (기본 `gpt-4o-mini`), `GEMINI_MODEL` (기본 `gemini-flash-latest`).

## 개발
- 로컬 시험: `node ai-council/test.mjs` (실제 AI를 부르지 않음)
- 스킬 zip 다시 만들기: `./ai-council/build.sh`
