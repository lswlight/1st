// test_app.py 를 node:test 로 옮긴 것.
import { describe, test } from 'node:test';
import assert from 'node:assert/strict';
import { matches, priceOk, mergeCrossposts } from '../src/core.js';

describe('Matches: 검색어 일치', () => {
  const CASES = [
    ['아이패드 미니 6', '아이패드 미니 5 256GB', false], // 256의 6
    ['아이패드 미니 6', '아이패드미니6 64g', true],
    ['아이패드 미니 6', '아이패드 미니6세대', true],
    ['에어팟 프로 2', '에어팟프로1세대 A2190', false], // A2190의 2
    ['에어팟 프로 2', '에어팟 프로2 c타입', true],
    ['아이폰 15 프로', '아이폰15프로맥스', false],
    ['아이폰 15 프로', '아이폰 15 pro 128', false],
    ['다이슨 에어랩', '다이슨에어랩 컴플리트', true],
    ['아이폰 15 프로', '21.1.15) 12프로 아이폰 공기계', false], // 날짜 속 15
    ['아이폰 15 프로', '아이폰 15 프로 ios 17.15', true],
  ];
  test('cases', () => {
    for (const [q, t, exp] of CASES) assert.equal(matches(q, t), exp, `${q} / ${t}`);
  });
});

describe('PriceFloor: 1,000원 이하는 나눔 글만', () => {
  test('free only if nanum', () => {
    assert.ok(priceOk({ title: '아이폰 박스 나눔', price: 0 }));
    assert.ok(priceOk({ title: '케이스', price: 500, _desc: '필요하신 분 나눔합니다' }));
    assert.ok(!priceOk({ title: '아이폰 15 프로', price: 1000 }));
    assert.ok(!priceOk({ title: '아이폰 15 프로', price: 0 }));
    assert.ok(!priceOk({ title: '아이폰 15 프로 나눔 안해요', price: 100 }));
    assert.ok(!priceOk({ title: '아이폰', price: null }));
    assert.ok(priceOk({ title: '아이폰 15 프로', price: 1001 }));
  });
});

describe('Variants: 파생 모델 제외', () => {
  test('variant models excluded', () => {
    assert.equal(matches('아이폰 15 프로', '아이폰 15 프로맥스 256'), false);
    assert.equal(matches('아이폰 15 프로', 'iPhone 15 Pro Max'), false);
    assert.equal(matches('아이폰 15 프로 맥스', '아이폰 15 프로맥스 256'), true);
    assert.equal(matches('갤럭시 s24', '갤럭시 S24 울트라'), false);
    assert.equal(matches('갤럭시 s24', '갤럭시 s24+ 256'), false);
    assert.equal(matches('갤럭시 s24', '갤럭시 S24 FE'), false);
    assert.equal(matches('갤럭시 s24', '갤럭시 S24 256GB 자급제'), true);
  });
  test('variant false friends', () => {
    assert.equal(matches('에어팟 프로 2', '에어팟 프로 2세대 라이트닝'), true);
    assert.equal(matches('아이폰 15 프로', '아이폰 15 프로 애플케어플러스'), true);
    assert.equal(matches('아이폰 15 프로', '아이폰 15 프로 애플케어+ 남음'), true);
    assert.equal(matches('아이패드 미니 6', '아이패드 미니6 64기가'), true);
    assert.equal(matches('아이폰 15 프로', '아이폰 15프로 라이트블루 케이스'), true);
  });
});

describe('CrossPost: 여러 사이트에 같은 글', () => {
  test('merge same title price other site', () => {
    const a = { site: 'bunjang', title: '아이폰15프로', price: 420000, url: 'b' };
    const b = { site: 'joongna', title: '아이폰 15프로!', price: 420000, url: 'j' };
    const c = { site: 'joongna', title: '아이폰15프로', price: 430000, url: 'j2' };
    const d = { site: 'bunjang', title: '아이폰15프로', price: 420000, url: 'b2' };
    const out = mergeCrossposts([a, b, c, d]);
    assert.equal(out.length, 3); // b만 a에 합쳐짐, 같은 사이트 d는 별개
    assert.deepEqual(a.also, [{ site: 'joongna', url: 'j' }]);
  });
});
