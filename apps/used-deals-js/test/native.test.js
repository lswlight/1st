// 폰 앱용 네이티브 HTTP 접속 함수(capacitorFetchText)와 동시 접속 제한 확인
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { capacitorFetchText, pickFetchText, defaultFetchText, limitConcurrency, createSites, HTTPError, UA } from '../src/sites.js';

function fakeHttp(respond) {
  const calls = [];
  return { calls, get: async (opts) => { calls.push(opts); return respond(opts); } };
}

test('네이티브 접속: 주소·머리글·시간 제한을 넘기고 글자를 돌려준다', async () => {
  const http = fakeHttp(() => ({ status: 200, data: '<html>ok</html>', headers: {} }));
  const f = capacitorFetchText(http);
  assert.equal(await f('https://example.com/a', { Referer: 'x' }), '<html>ok</html>');
  const o = http.calls[0];
  assert.equal(o.url, 'https://example.com/a');
  assert.equal(o.headers['User-Agent'], UA);
  assert.equal(o.headers.Referer, 'x');
  assert.equal(o.responseType, 'text');
  assert.ok(o.connectTimeout > 0 && o.readTimeout > 0);
});

test('네이티브 접속: JSON 을 객체로 받아도 글자로 되돌린다', async () => {
  const f = capacitorFetchText(fakeHttp(() => ({ status: 200, data: { a: [1, '가'] } })));
  assert.deepEqual(JSON.parse(await f('u')), { a: [1, '가'] });
});

test('네이티브 접속: 200번대가 아니면 HTTPError', async () => {
  const f = capacitorFetchText(fakeHttp(() => ({ status: 403, data: 'no' })));
  await assert.rejects(f('u'), (e) => e instanceof HTTPError && e.status === 403);
});

test('네이티브 접속: 플러그인이 없으면 바로 알려 준다', () => {
  assert.throws(() => capacitorFetchText(null));
});

test('앱 밖에서는 fetch, 앱 안에서는 네이티브 HTTP 를 고른다', async () => {
  assert.equal(pickFetchText(), defaultFetchText);
  const http = fakeHttp(() => ({ status: 200, data: 'native' }));
  globalThis.Capacitor = { isNativePlatform: () => true, Plugins: { CapacitorHttp: http } };
  try {
    const f = pickFetchText();
    assert.notEqual(f, defaultFetchText);
    assert.equal(await f('u'), 'native');
  } finally { delete globalThis.Capacitor; }
});

test('동시 접속은 정한 수를 넘지 않는다', async () => {
  let now = 0; let peak = 0;
  const slow = async (x) => { now += 1; peak = Math.max(peak, now); await new Promise((r) => setTimeout(r, 5)); now -= 1; return x * 2; };
  const lim = limitConcurrency(slow, 3);
  const out = await Promise.all([1, 2, 3, 4, 5, 6, 7, 8].map((x) => lim(x)));
  assert.deepEqual(out, [2, 4, 6, 8, 10, 12, 14, 16]);
  assert.equal(peak, 3);
});

test('createSites 에 네이티브 접속을 넣으면 번개장터 검색이 그 길로 간다', async () => {
  const body = { data: { responses: { mainGrid: { searchResponse: { data: [
    { type: 'PRODUCT', pid: 7, name: '아이폰 15', price: '700000', status: 'SELLING', productImage: 'i_{res}.jpg' },
  ], nextCursor: null } } } } };
  const http = fakeHttp(() => ({ status: 200, data: body }));
  const s = createSites(capacitorFetchText(http));
  const items = await s.searchBunjang('아이폰 15');
  assert.equal(items.length, 1);
  assert.equal(items[0].price, 700000);
  assert.match(http.calls[0].url, /^https:\/\/api\.bunjang\.co\.kr\/api\/search\/v8\/web\/search\?/);
});
