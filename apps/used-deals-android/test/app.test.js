// 앱 묶음(www/app.js)이 화면에서 쓰는 검색·검증 길을 제대로 잇는지 확인 (가짜 응답 사용).
// 먼저 npm run build:web 으로 www/ 를 만든다.
import { test, before } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const BUNJANG = (pid, price) => ({ type: 'PRODUCT', pid, name: `아이폰 15 프로 ${pid}`, price: String(price), status: 'SELLING', productImage: '' });
const calls = [];

before(async () => {
  globalThis.fetch = async (url) => {
    calls.push(String(url));
    const u = new URL(url);
    if (u.host === 'api.bunjang.co.kr' && u.pathname.includes('/search/')) {
      const data = [BUNJANG(1, 900000), BUNJANG(2, 950000), BUNJANG(3, 1000000), BUNJANG(4, 980000)];
      const body = { data: { responses: { mainGrid: { searchResponse: { data, nextCursor: null } } } } };
      return new Response(JSON.stringify(body), { status: 200 });
    }
    if (u.host === 'api.bunjang.co.kr' && u.pathname.includes('/detail/')) {
      const body = { data: { product: { description: '직거래 가능합니다' }, shop: { name: 's', joinDate: '2020-01-01', reviewCount: 50, reviewRating: 5, salesCount: 80 }, shopProductCount: 3 } };
      return new Response(JSON.stringify(body), { status: 200 });
    }
    return new Response('blocked', { status: 403, statusText: 'Forbidden' });
  };
  await import('../www/app.js');
});

test('화면용 묶음이 window.UsedDealsApp 을 준비한다', () => {
  assert.equal(typeof globalThis.UsedDealsApp.search, 'function');
  assert.equal(typeof globalThis.UsedDealsApp.check, 'function');
});

test('검색: 화면이 보내는 값 그대로 받아 결과를 돌려주고, 막힌 사이트는 오류로 표시', async () => {
  const r = await globalThis.UsedDealsApp.search({ q: '아이폰 15 프로', sites: 'daangn,bunjang', exclude: '구합니다', min: '', max: '', sold: '0', strict: '1' });
  assert.equal(r.per_site.bunjang, 4);
  assert.ok(r.errors.daangn.includes('403'));
  assert.ok(r.stats.median > 0);
  assert.ok(Array.isArray(r.items) && r.items.every((i) => i.risk));
});

test('검증: 매물 하나 상세 조회', async () => {
  const risk = await globalThis.UsedDealsApp.check({ site: 'bunjang', key: '1', title: '아이폰 15 프로', ratio: '0.95', tag: '', price: '900000', reliable: '1' });
  assert.ok(['양호', '주의', '위험'].includes(risk.level));
  await assert.rejects(globalThis.UsedDealsApp.check({ site: 'nope', key: '1' }), /site\/key/);
});

test('검색: 화면이 보낸 내 동네(regions)로 당근을 동네별로 찾는다', async () => {
  calls.length = 0;
  await globalThis.UsedDealsApp.search({ q: '논슬립 옷걸이', sites: 'daangn', exclude: '', regions: JSON.stringify([{ id: '231', name: '합정동' }]) });
  assert.ok(calls.some((u) => decodeURIComponent(u).includes('in=합정동-231')));
  calls.length = 0;
  await globalThis.UsedDealsApp.search({ q: '논슬립 옷걸이', sites: 'daangn', exclude: '' });
  assert.ok(calls.every((u) => !u.includes('in=')));
});

test('동네 찾기 실패는 알아보기 쉬운 말로', async () => {
  await assert.rejects(globalThis.UsedDealsApp.findRegions('합정동'), /동네 찾기 실패/);
});

test('www/index.html: 앱 묶음을 화면 스크립트보다 먼저 읽고, 서버 대신 앱 처리로 간다', () => {
  const html = readFileSync(new URL('../www/index.html', import.meta.url), 'utf8');
  const a = html.indexOf('<script src="app.js"></script>');
  const b = html.indexOf('<script>');
  assert.ok(a > 0 && a < b);
  assert.ok(html.includes('window.UsedDealsApp.search('));
  assert.ok(!html.includes('rel="manifest"'));
  assert.ok(html.includes('id="regionBox"'));
  assert.ok(html.includes('const DEFAULT_EXCLUDE = "";'));
});
