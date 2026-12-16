// 당근 동네 검색과 값싼 생활용품 판정 확인 (가짜 응답)
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { createSites } from '../src/sites.js';
import { matches, priceStats, priceFloor, filterItems, analyze } from '../src/core.js';

const art = (id, title, price, extra = {}) => ({ href: `/kr/buy-sell/${id}/`, title, price: String(price), status: 'Ongoing', content: '', region: { name: '합정동' }, ...extra });
const page = (arr, key = 'buySellArticles') => `<script>window.__x={"${key}":${JSON.stringify(arr)},"other":1}</script>`;

function fake(routes) {
  const calls = [];
  const f = async (url) => {
    calls.push(url);
    for (const [re, body] of routes) if (re.test(decodeURIComponent(url))) return typeof body === 'function' ? body(url) : body;
    throw new Error('HTTP Error 404: no route');
  };
  return { f, calls };
}

test('동네를 안 정하면 예전처럼 전국 검색 한 번', async () => {
  const { f, calls } = fake([[/search\/buy-sell\/\?q=/, page([art(1, '논슬립 옷걸이', 9000)])]]);
  const s = createSites(f);
  const items = await s.searchDaangn('논슬립 옷걸이');
  assert.equal(items.length, 1);
  assert.equal(calls.length, 1);
  assert.ok(!calls[0].includes('in='));
});

test('동네를 정하면 동네마다 in=이름-번호 로 검색하고, 겹치는 글은 하나만', async () => {
  const { f, calls } = fake([
    [/in=합정동-231/, page([art(1, '논슬립 옷걸이 20개', 9000), art(2, '옷걸이', 3000)])],
    [/in=서교동-232/, page([art(1, '논슬립 옷걸이 20개', 9000), art(3, '논슬립 옷걸이', 5000)])],
  ]);
  const s = createSites(f);
  assert.equal(s.setDaangnRegions([{ id: 231, name: '합정동' }, { id: '232', name: '서교동' }, { id: 'x', name: '이상한' }]).length, 2);
  const items = await s.searchDaangn('논슬립 옷걸이');
  assert.deepEqual(items.map((i) => i.key).sort(), ['/kr/buy-sell/1/', '/kr/buy-sell/2/', '/kr/buy-sell/3/']);
  assert.equal(calls.length, 2);
  assert.ok(calls.every((u) => u.startsWith('https://www.daangn.com/kr/search/buy-sell/?in=')));
});

test('동네 검색: 한 동네가 실패해도 나머지는 보여준다, 다 실패하면 오류', async () => {
  const { f } = fake([[/in=합정동-231/, page([art(1, '논슬립 옷걸이', 9000)])]]);
  const s = createSites(f);
  s.setDaangnRegions([{ id: 231, name: '합정동' }, { id: 9, name: '없는동' }]);
  assert.equal((await s.searchDaangn('논슬립 옷걸이')).length, 1);
  s.setDaangnRegions([{ id: 9, name: '없는동' }]);
  await assert.rejects(s.searchDaangn('논슬립 옷걸이'));
});

test('동네 검색: 페이지 모양이 다르면 동네 목록 데이터(fleamarketArticles)로 한 번 더 본다', async () => {
  const { f, calls } = fake([
    [/search\/buy-sell/, '<html>no data</html>'],
    [/buy-sell\/all\/\?in=합정동-231&search=/, JSON.stringify({ allPage: { fleamarketArticles: [art(7, '논슬립 옷걸이', 9000, { href: 'https://www.daangn.com/kr/buy-sell/7/' })] } })],
  ]);
  const s = createSites(f);
  s.setDaangnRegions([{ id: 231, name: '합정동' }]);
  const items = await s.searchDaangn('논슬립 옷걸이');
  assert.equal(items.length, 1);
  assert.equal(items[0].url, 'https://www.daangn.com/kr/buy-sell/7/');
  assert.equal(calls.length, 2);
});

test('동네 찾기: 이름으로 전국 후보를 돌려준다', async () => {
  const body = JSON.stringify({ locations: [
    { id: 231, name: '합정동', name1: '서울특별시', name2: '마포구', name3: '합정동', depth: 3 },
    { id: 5001, name: '합정동', name1: '경기도', name2: '평택시', name3: '합정동', depth: 3 },
  ] });
  const { f, calls } = fake([[/regions\/keyword\?keyword=합정/, body]]);
  const s = createSites(f);
  const r = await s.findDaangnRegions(' 합정 ');
  assert.deepEqual(r.map((x) => x.label), ['서울특별시 마포구 합정동', '경기도 평택시 합정동']);
  assert.equal(r[0].id, '231');
  assert.match(calls[0], /^https:\/\/www\.daangn\.com\/kr\/api\/v1\/regions\/keyword\?keyword=/);
  assert.deepEqual(await s.findDaangnRegions('  '), []);
});

test('제목에 없는 단어도 본문에 있으면 인정 (제목에 하나는 있어야 함)', () => {
  assert.equal(matches('논슬립 옷걸이', '옷걸이 20개 팝니다'), false);
  assert.equal(matches('논슬립 옷걸이', '옷걸이 20개 팝니다', '논슬립이라 안 흘러내려요'), true);
  assert.equal(matches('논슬립 옷걸이', '수건 팝니다', '논슬립 옷걸이랑 같이 쓰세요'), false);
  assert.equal(matches('아이폰 15 프로', '아이폰 15 프로맥스', '프로'), false); // 파생 모델은 제목으로 판단
});

test('값싼 생활용품은 묶음 판매 때문에 "부품?"으로 숨겨지지 않는다', () => {
  const mk = (p, i) => ({ site: 'daangn', key: String(i), title: '논슬립 옷걸이', price: p, status: '판매중', _sample: true });
  const kept = [9000, 30000, 30000, 32000, 35000, 40000].map(mk);
  const st = priceStats(kept);
  const cheap = kept.find((i) => i.price === 9000);
  assert.ok(st.median < 50000);
  assert.notEqual(cheap.tag, '의심');
  assert.equal(priceFloor('논슬립 옷걸이', kept, [], null), 0); // 낮은가격순 검색도 0원부터
  // 비싼 물건은 예전대로: 시세 35% 미만은 부품·액세서리 의심
  const phones = [50000, 900000, 950000, 1000000, 1000000].map((p, i) => ({ ...mk(p, i), title: '아이폰 15 프로' }));
  priceStats(phones);
  assert.equal(phones.find((i) => i.price === 50000).tag, '의심');
});

test('사용자 사례: 동네를 정하면 9,000원 옷걸이가 결과에 나온다', async () => {
  const mine = art(42, '논슬립 옷걸이 30개', 9000);
  const others = [1, 2, 3, 4, 5].map((i) => art(100 + i, '논슬립 옷걸이 50개 묶음', 30000 + i * 1000));
  const { f } = fake([
    [/in=합정동-231/, page([mine, ...others])],
    [/search\/buy-sell\/\?q=/, page(others)], // 전국 검색 첫 화면엔 내 글이 없음
  ]);
  const s = createSites(f);
  const before = await analyze('논슬립 옷걸이', { sites: ['daangn'], exclude: [], deep: 0 }, s);
  assert.ok(!before.items.some((i) => i.key === mine.href));
  s.setDaangnRegions([{ id: 231, name: '합정동' }]);
  const after = await analyze('논슬립 옷걸이', { sites: ['daangn'], exclude: [], deep: 0 }, s);
  const hit = after.items.find((i) => i.key === mine.href);
  assert.ok(hit);
  assert.notEqual(hit.tag, '의심');
});

test('제외어를 비우면 아무 글도 빼지 않는다', () => {
  const items = [{ site: 'daangn', title: '논슬립 옷걸이 구합니다', price: 5000, status: '판매중' }];
  assert.equal(filterItems('논슬립 옷걸이', items, { exclude: [''] }).length, 1);
});
