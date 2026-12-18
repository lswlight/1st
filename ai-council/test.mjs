// 로컬 시험: node ai-council/test.mjs
// 실제 AI 에 요청하지 않는다. 연습 모드와, 가짜 응답을 돌려주는 fetch 로 흐름만 확인한다.
import assert from "node:assert/strict";
import worker from "./worker.js";

const TOKEN = "test-token";
const call = async (env, body) => {
  const res = await worker.fetch(
    new Request(`https://x.workers.dev/mcp/${TOKEN}`, { method: "POST", body: JSON.stringify(body) }),
    env,
  );
  return res.status === 202 ? null : res.json();
};
const rpc = (id, method, params) => ({ jsonrpc: "2.0", id, method, params });

// 1) 주소가 틀리면 404
{
  const res = await worker.fetch(new Request("https://x.workers.dev/mcp/wrong", { method: "POST" }), { ACCESS_TOKEN: TOKEN });
  assert.equal(res.status, 404);
}

// 2) 초기화와 도구 목록
{
  const env = { ACCESS_TOKEN: TOKEN };
  const init = await call(env, rpc(1, "initialize", { protocolVersion: "2025-06-18" }));
  assert.equal(init.result.serverInfo.name, "ai-council");
  const list = await call(env, rpc(2, "tools/list"));
  assert.deepEqual(list.result.tools.map((t) => t.name), ["council_round", "council_status"]);
  assert.equal(await call(env, { jsonrpc: "2.0", method: "notifications/initialized" }), null);
}

// 3) 키 없이 연습 모드 3라운드
{
  const env = { ACCESS_TOKEN: TOKEN };
  const st = await call(env, rpc(3, "tools/call", { name: "council_status", arguments: {} }));
  assert.match(st.result.content[0].text, /ChatGPT: 연습 모드/);
  assert.match(st.result.content[0].text, /뮤즈: 꺼짐/);
  for (const round of [1, 2, 3]) {
    const r = await call(env, rpc(10 + round, "tools/call", { name: "council_round", arguments: { topic: "점심 메뉴", round, transcript: "[1라운드] Claude: 김밥" } }));
    const t = r.result.content[0].text;
    assert.match(t, new RegExp(`${round}라운드 결과`));
    assert.match(t, /### ChatGPT \[연습 모드\]/);
    assert.match(t, /### Gemini \[연습 모드\]/);
    assert.doesNotMatch(t, /뮤즈/);
  }
}

// 4) 키가 있을 때: 가짜 fetch 로 요청 모양과 비용 계산 확인
{
  const seen = [];
  globalThis.fetch = async (url, init) => {
    const body = JSON.parse(init.body);
    seen.push({ url: String(url), headers: init.headers, body });
    if (String(url).includes("openai") || String(url).includes("muse.example")) {
      return new Response(JSON.stringify({ choices: [{ message: { content: "GPT 의견" } }], usage: { prompt_tokens: 1000, completion_tokens: 500 } }));
    }
    return new Response(JSON.stringify({ candidates: [{ content: { parts: [{ text: "Gemini 의견" }] } }], usageMetadata: { promptTokenCount: 900, candidatesTokenCount: 400 } }));
  };
  const env = { ACCESS_TOKEN: TOKEN, OPENAI_API_KEY: "sk-x", GEMINI_API_KEY: "g-x", MUSE_API_KEY: "m", MUSE_API_URL: "https://muse.example/v1/chat/completions", MUSE_MODEL: "muse-spark" };
  const r = await call(env, rpc(20, "tools/call", { name: "council_round", arguments: { topic: "앱 이름", round: 2, transcript: "[1라운드] 피클(붙여넣기): 이름은 모여라" } }));
  const t = r.result.content[0].text;
  assert.match(t, /### ChatGPT \(gpt-4o-mini\)\nGPT 의견/);
  assert.match(t, /### Gemini \(gemini-flash-latest\)\nGemini 의견/);
  assert.match(t, /### 뮤즈 \(muse-spark\)/);
  assert.match(t, /비용 추정: 일부 모델 가격 미상/); // 뮤즈 가격은 표에 없음
  const gpt = seen.find((s) => s.url.includes("openai"));
  assert.equal(gpt.headers.Authorization, "Bearer sk-x");
  assert.match(gpt.body.messages[1].content, /모여라/); // 2라운드는 기록을 본다
  const gem = seen.find((s) => s.url.includes("googleapis"));
  assert.equal(gem.headers["x-goog-api-key"], "g-x");

  // 1라운드는 기록을 보내지 않는다(독립 답변)
  seen.length = 0;
  const r1 = await call({ ACCESS_TOKEN: TOKEN, OPENAI_API_KEY: "sk-x" }, rpc(21, "tools/call", { name: "council_round", arguments: { topic: "앱 이름", round: 1, transcript: "비밀 기록" } }));
  assert.ok(seen.every((s) => !JSON.stringify(s.body).includes("비밀 기록")));
  assert.match(r1.result.content[0].text, /비용 추정: \$0\.0004/); // 1000*0.15/1e6 + 500*0.6/1e6 = 0.00045
}

// 5) 오류는 다른 AI 답을 막지 않는다
{
  globalThis.fetch = async (url) =>
    String(url).includes("openai") ? new Response("bad key", { status: 401 }) : new Response(JSON.stringify({ candidates: [{ content: { parts: [{ text: "ok" }] } }] }));
  const r = await call({ ACCESS_TOKEN: TOKEN, OPENAI_API_KEY: "bad", GEMINI_API_KEY: "g" }, rpc(30, "tools/call", { name: "council_round", arguments: { topic: "t", round: 1 } }));
  const t = r.result.content[0].text;
  assert.match(t, /ChatGPT — 오류\nERROR 401 \(키가 틀렸거나 권한이 없습니다\)/);
  assert.match(t, /### Gemini \(gemini-flash-latest\)\nok/);
}

console.log("모든 시험 통과");
