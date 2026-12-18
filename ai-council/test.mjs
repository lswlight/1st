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


// 6) 협의방: KV 저장, 3라운드 + 정리, 기록 전달, 잠금
{
  const store = new Map();
  const kv = {
    async get(k, type) { const v = store.get(k); return v ? (type === "json" ? JSON.parse(v.value) : v.value) : null; },
    async put(k, value, opt = {}) { store.set(k, { value, metadata: opt.metadata }); },
    async delete(k) { store.delete(k); },
    async list({ prefix }) { return { keys: [...store].filter(([k]) => k.startsWith(prefix)).map(([name, v]) => ({ name, metadata: v.metadata })), list_complete: true }; },
  };
  const api = async (env, method, path, body) => {
    const res = await worker.fetch(new Request(`https://x.workers.dev/api/${TOKEN}${path}`, { method, body: body ? JSON.stringify(body) : undefined }), env);
    return { status: res.status, body: await res.json() };
  };
  // 저장소 없으면 안내
  const noKv = await api({ ACCESS_TOKEN: TOKEN }, "GET", "/discussions");
  assert.equal(noKv.status, 503);

  // 연습 모드로 끝까지
  const env = { ACCESS_TOKEN: TOKEN, COUNCIL: kv };
  const st = await api(env, "GET", "/status");
  assert.deepEqual(st.body.members.map((m) => [m.label, m.live]), [["Claude", false], ["ChatGPT", false], ["Gemini", false], ["뮤즈", false]]);
  const created = await api(env, "POST", "/discussions", { topic: "가계부 앱 이름" });
  assert.equal(created.status, 201);
  const id = created.body.id;
  await api(env, "POST", `/discussions/${id}/next`);
  await api(env, "POST", `/discussions/${id}/note`, { text: "짧은 이름이 좋아요" });
  await api(env, "POST", `/discussions/${id}/next`);
  await api(env, "POST", `/discussions/${id}/next`);
  const done = await api(env, "POST", `/discussions/${id}/next`);
  assert.equal(done.body.step, 4);
  assert.equal(done.body.entries.filter((e) => e.round === 1 && !e.note).length, 4);
  assert.ok(done.body.entries.some((e) => e.summary && e.practice));
  assert.equal(done.body.lockedAt, undefined);
  const again = await api(env, "POST", `/discussions/${id}/next`);
  assert.equal(again.status, 409);
  const list = await api(env, "GET", "/discussions");
  assert.equal(list.body[0].topic, "가계부 앱 이름");
  assert.equal(list.body[0].step, 4);

  // 실제 키가 있을 때: Claude 요청 모양, 2라운드에 사용자 의견 전달
  const seen = [];
  globalThis.fetch = async (url, init) => {
    const body = JSON.parse(init.body);
    seen.push({ url: String(url), headers: init.headers, body });
    if (String(url).includes("anthropic")) return new Response(JSON.stringify({ content: [{ type: "thinking", thinking: "" }, { type: "text", text: "Claude 의견" }], stop_reason: "end_turn", usage: { input_tokens: 2000, output_tokens: 300 } }));
    if (String(url).includes("generativelanguage")) return new Response(JSON.stringify({ candidates: [{ content: { parts: [{ text: "Gemini 의견" }] } }] }));
    return new Response(JSON.stringify({ choices: [{ message: { content: "GPT/뮤즈 의견" } }], usage: { prompt_tokens: 100, completion_tokens: 50 } }));
  };
  const live = { ACCESS_TOKEN: TOKEN, COUNCIL: kv, ANTHROPIC_API_KEY: "a", OPENAI_API_KEY: "o", GEMINI_API_KEY: "g", MUSE_API_KEY: "m", MUSE_API_URL: "https://muse.example/v1/chat/completions", MUSE_MODEL: "meta/muse-spark-open" };
  const d2 = (await api(live, "POST", "/discussions", { topic: "제목 고르기" })).body;
  const r1 = await api(live, "POST", `/discussions/${d2.id}/next`);
  assert.equal(r1.body.entries.filter((e) => !e.practice && !e.error).length, 4);
  const cl = seen.find((s) => s.url.includes("anthropic"));
  assert.equal(cl.headers["x-api-key"], "a");
  assert.equal(cl.headers["anthropic-version"], "2026-10-21");
  assert.equal(cl.body.model, "claude-opus-5-5");
  assert.equal(cl.body.fallbacks, "default");
  assert.equal(cl.body.output_config.effort, "low");
  assert.ok(!("thinking" in cl.body));
  assert.equal(r1.body.entries.find((e) => e.who === "claude").text, "Claude 의견");
  await api(live, "POST", `/discussions/${d2.id}/note`, { text: "두 번째 제목이 끌려요" });
  seen.length = 0;
  await api(live, "POST", `/discussions/${d2.id}/next`);
  assert.ok(seen.every((s) => JSON.stringify(s.body).includes("[사용자 의견] 두 번째 제목이 끌려요")));
  assert.ok(seen.every((s) => JSON.stringify(s.body).includes("[1라운드] Claude: Claude 의견")));

  // 거절(refusal)은 그 AI 오류로만 남는다
  globalThis.fetch = async (url) => String(url).includes("anthropic")
    ? new Response(JSON.stringify({ content: [], stop_reason: "refusal", usage: {} }))
    : new Response(JSON.stringify({ choices: [{ message: { content: "ok" } }], candidates: [{ content: { parts: [{ text: "ok" }] } }] }));
  const d3 = (await api(live, "POST", "/discussions", { topic: "t" })).body;
  const r3 = await api(live, "POST", `/discussions/${d3.id}/next`);
  assert.match(r3.body.entries.find((e) => e.who === "claude").error, /답하지 않았습니다/);

  // 화면·앱 파일
  const page = await worker.fetch(new Request(`https://x.workers.dev/app/${TOKEN}/`), env);
  const htmlText = await page.text();
  assert.match(htmlText, new RegExp(`/app/${TOKEN}/manifest.webmanifest`));
  assert.ok(!htmlText.includes("__BASE__"));
  const redirect = await worker.fetch(new Request(`https://x.workers.dev/app/${TOKEN}`), env);
  assert.equal(redirect.status, 301);
  const man = await (await worker.fetch(new Request(`https://x.workers.dev/app/${TOKEN}/manifest.webmanifest`), env)).json();
  assert.equal(man.display, "standalone");
  assert.equal((await worker.fetch(new Request(`https://x.workers.dev/app/wrong/`), env)).status, 404);
  assert.equal((await worker.fetch(new Request(`https://x.workers.dev/api/wrong/status`), env)).status, 404);
}

console.log("모든 시험 통과");
