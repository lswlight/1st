// compare.py 가 만든 입력을 자바스크립트 쪽으로 계산해서 JSON 으로 돌려준다.
// 사용: node compare/run_js.mjs 입력.json 출력.json
import { readFileSync, writeFileSync } from 'node:fs';
import * as scam from '../src/scam.js';
import * as core from '../src/core.js';
import { createSites } from '../src/sites.js';

const [, , inPath, outPath] = process.argv;
const C = JSON.parse(readFileSync(inPath, 'utf8'));
const clone = (x) => structuredClone(x);
const sortedHits = (s) => [...s].sort();
const out = {};

out.text = C.text.map(([text, site, title]) => {
  const [s, r, l, h] = scam.textFlags(text, site, title);
  return [s, r, l, sortedHits(h)];
});
out.price = C.price.map(([ratio, tag, reliable, part]) => {
  const [s, r, h] = scam.priceFlags(ratio, tag, reliable, part);
  return [s, r, sortedHits(h)];
});
out.seller = C.seller.map(([site, s, price, desc]) => {
  const [sc, r, h] = scam.sellerFlags(site, s, price, desc);
  return [sc, r, sortedHits(h)];
});
out.assess = C.assess.map(([item, detail]) => scam.assess(clone(item), clone(detail)).risk);
out.matches = C.matches.map(([q, t, d]) => core.matches(q, t, d));
out.price_ok = C.price_ok.map((it) => core.priceOk(it));
out.to_int = C.to_int.map((v) => core.toInt(v));
out.merge = C.merge.map((items) => { const xs = clone(items); return [core.mergeCrossposts(xs), xs]; });

// 전체 흐름(analyze): 가짜 사이트 응답을 넣는다
out.analyze = [];
for (const fx of C.analyze) {
  const mk = (table) => Object.fromEntries(Object.entries(table).map(([site, v]) => [site, async () => {
    if (typeof v === 'string') { const e = new Error(v.split(': ')[1]); e.name = v.split(': ')[0]; throw e; }
    return clone(v);
  }]));
  const deps = {
    SITES: mk(fx.sites),
    CHEAP: mk(fx.cheap),
    getDetail: async (site, key) => {
      const d = fx.details[`${site}|${key}`];
      if (d === undefined) throw new Error('no detail');
      return clone(d);
    },
  };
  const r = await core.analyze(fx.q, fx.opts, deps);
  delete r.fetched_at;
  out.analyze.push(r);
}

// 사이트 파싱: 파이썬이 요청한 주소 → 응답 표를 그대로 쓴다. 다른 주소를 만들면 실패로 드러난다.
out.parse = [];
for (const pc of C.parse) {
  const asked = [];
  const S = createSites(async (url) => {
    asked.push(url);
    if (!(url in pc.responses)) throw new Error('unexpected url ' + url);
    return pc.responses[url];
  });
  let res;
  try {
    res = await S[pc.fn](...pc.args);
    if (pc.fn === 'bunjangPage') res = [res[0], res[1]];
  } catch (e) {
    res = { error: String(e) };
  }
  out.parse.push({ result: res, urls: asked });
}
writeFileSync(outPath, JSON.stringify(out));
