// test_scam.py 를 node:test 로 옮긴 것. 실행: node --test test/
import { describe, test } from 'node:test';
import assert from 'node:assert/strict';
import * as scam from '../src/scam.js';

const item = ({ title = '아이폰 15 프로 128', desc = '', site = 'bunjang', ratio = 1.0, tag = '', price = 700000 } = {}) =>
  ({ site, title, _desc: desc, ratio, tag, price });
const daysAgo = (n) => new Date(Date.now() - n * 86400000).toISOString();
const GOOD_SELLER = { join_date: daysAgo(900), reviews: 50, rating: 4.9, sales: 60, meet: true };
const hits = (text, site = null) => scam.textFlags(text, site)[3];
function level(text, { ratio = 1.0, site = 'bunjang', seller } = {}) {
  const d = seller !== undefined ? { description: text, seller } : null;
  return scam.assess(item({ desc: text, ratio, site }), d).risk.level;
}

describe('TextRules: 카테고리별로 대표 문구가 걸리는지', () => {
  const CASES = {
    messenger: ['카톡 주세요', '카.톡 아이디 abcd12', '오픈채팅으로 연락', '텔레그램 문의', '인스타 디엠 주세요', '아이디: scam_123'],
    phone: ['010-1234-5678', '공일공 일이삼사', '0l0 1234 5678'],
    sms: ['문자 주세요', '전화 문의 바랍니다'],
    external_link: ['https://bit.ly/x 참고', 'safe-pay.shop 에서 결제'],
    fake_safepay: ['안전결제 링크 보내드릴게요', '네이버페이 안전결제로 진행', '결제창 보내드릴게요'],
    prepay: ['선입금 부탁드립니다', '입금 확인 후 발송', '먼저 입금해 주세요'],
    avoid_safepay: ['계좌이체시 2만원 할인', '수수료 아끼려고 이체로', '번개페이 안됩니다'],
    pay_app: ['토스로 보내주세요', '카카오페이 송금 가능'],
    urgency: ['다른 분이 입금 대기중이라', '선착순 입금순으로 판매'],
    third_party: ['동생 계좌로 입금', '지인 부탁으로 대리판매', '명의가 다를 수 있어요'],
    id_bait: ['신분증 사진 보내드릴게요', '주민등록증 인증해드림'],
    trust_claim: ['사기 아닙니다', '믿고 거래하세요'],
    parcel_only: ['택배거래만 가능', '직거래 불가'],
    distant: ['지금 출장 중이라', '지방이라 직거래 어려워요'],
    counterfeit: ['정품급 퀄리티', '미러급', '레플리카입니다'],
    authenticity_unknown: ['정품 여부는 모릅니다'],
    lookalike: ['jmw 블로우셋 [다이슨에어랩스타일]', '샤넬 st 가방'],
    part_item: ['에어팟 프로2 오른쪽 유닛', '에어팟 프로 2세대 라이트닝 본체', '[정품] 프로 2세대 8핀 본체 에어팟'],
    locked: ['아이클라우드 잠김', '할부 잔여 있음', '분실폰', '아이폰15 프로맥스 1TB 잠금', '잠금폰 판매'],
    disclosed_defect: ['수리이력 있음', '사설 액정 교체'],
    meet_ok: ['직거래 환영합니다'],
    safepay_ok: ['안전결제 가능해요', '번개페이 환영'],
    proof: ['닉네임 인증 사진 첨부', '구매 영수증 있어요'],
  };
  test('each rule', (t) => {
    for (const [rid, texts] of Object.entries(CASES)) {
      for (const tx of texts) assert.ok(hits(tx).has(rid), `${rid}: ${tx}`);
    }
  });
  test('clean text', () => {
    const [s, why, look] = scam.textFlags('깨끗하게 사용했습니다. 배터리 90%, 채팅 주세요.');
    assert.deepEqual([s, why, look], [0, [], []]);
  });
  test('real product names not lookalike', () => {
    for (const tx of ['다이슨 에어랩 멀티 스타일러', '에어랩 스타일러 컴플리트']) assert.ok(!hits(tx).has('lookalike'), tx);
  });
  test('combo needs signal', () => {
    // 조합 규칙은 신호 없이 싼 가격만으로는 '위험'이 되지 않아야 한다
    assert.notEqual(level('상태 좋아요', { ratio: 0.6 }), '위험');
  });
  test('tv is not telegram', () => {
    assert.ok(!hits('삼성 텔레비전 리모컨 포함').has('messenger'));
  });
});

describe("Negation: '카톡 안 해요'처럼 부정한 문장은 걸리지 않아야 한다", () => {
  test('negated', () => {
    for (const tx of ['카톡 안 받아요, 앱 채팅으로만', '선입금 절대 안 받습니다', '카톡 사절', '정품급 아님 ... 가품 아닙니다']) {
      const h = hits(tx);
      assert.ok(!h.has('messenger') && !h.has('prepay'), tx);
    }
  });
  test('not negated', () => {
    assert.ok(hits('카톡 주시면 안내해 드려요').has('messenger'));
  });
});

describe('RealFalsePositives: 실제 매물에서 잘못 걸렸던 문장 (회귀 테스트)', () => {
  test('refund guarantee is not counterfeit', () => {
    for (const tx of ['가품일시 세배보상해 드려요', '가품시 200% 환불', '사설 감정에서 가품으로 판정될 경우 100% 환불',
      '가품·위생·불량 걱정 없는 100% 정품']) {
      const h = hits(tx);
      assert.ok(!h.has('counterfeit'), tx);
      assert.ok(h.has('refund_guarantee'), tx);
    }
  });
  test('bunjang pay safe', () => {
    const h = hits('번개페이 안전결제(택배) 및 직거래 모두 가능합니다');
    assert.ok(!h.has('avoid_safepay'));
    assert.ok(h.has('safepay_ok'));
  });
  test('theft check done', () => {
    assert.ok(!hits('분실·도난 조회도 완료했고 선택약정 조회 완료').has('locked'));
  });
  test('partial item skips price', () => {
    assert.equal(scam.assess(item({ title: '에어팟 프로2 오른쪽 유닛', ratio: 0.4 })).risk.score, 0);
  });
  test('unreliable market price', () => {
    const it = item({ title: '샤넬 클래식 카드홀더', ratio: 0.4 });
    it._reliable = false;
    assert.equal(scam.assess(it).risk.level, '양호');
  });
  test('defect disclosed blocks bait combo', () => {
    assert.notEqual(level('본체 고장, 통교체 필요. 문자 주세요', { ratio: 0.5 }), '위험');
  });
});

describe('NotWholeProduct: 완제품이 아닌 글은 가격 비교·최저가 추천에서 빠져야 한다', () => {
  const flags = (title, desc = '') => scam.textFlags(title + '\n' + desc, null, title)[3];
  test('accessory title', () => {
    assert.ok(flags('아이폰 15프로맥스 틸타 풀셋').has('accessory'));
    assert.ok(flags('아이폰 15 프로 케이스').has('accessory'));
  });
  test('bundle is not accessory', () => {
    for (const tx of ['아이패드 미니6 + 케이스', '아이패드 미니6 케이스 포함', '아이폰 15 프로 256 풀박스']) {
      assert.ok(!flags(tx).has('accessory'), tx);
    }
    assert.ok(!flags('아이폰 15 프로', '케이스 드려요, 필름 부착').has('accessory'));
  });
  test('keyword stuffing', () => {
    assert.ok(flags('아이폰17e 판매합니다 +13,14,15,16,프로시리즈').has('multi_model'));
    assert.ok(!flags('아이폰 15 프로 128/256').has('multi_model'));
  });
  test('not whole has no price score', () => {
    assert.equal(scam.assess(item({ title: '아이폰 15프로맥스 틸타 풀셋', ratio: 0.36 })).risk.score, 0);
  });
});

describe('Extraction', () => {
  test('phone and account', () => {
    const look = scam.textFlags('문자 010-1234-5678 / 국민 123456-01-234567 선입금')[2];
    assert.deepEqual(look.find((x) => x.type === '전화번호'), { type: '전화번호', value: '01012345678' });
    assert.ok(look.some((x) => x.type === '계좌번호' && x.value === '123456-01-234567'));
  });
});

describe('Combos', () => {
  test('fake safepay alone is danger', () => {
    assert.equal(level('네이버페이 안전결제 링크 보내드릴게요'), '위험');
  });
  test('bait plus offplatform', () => {
    assert.equal(level('토스로 보내주세요', { ratio: 0.5 }), '위험');
    assert.notEqual(level('토스로 보내주세요', { ratio: 1.0 }), '위험');
  });
  test('bait plus new account', () => {
    assert.equal(level('상태 좋아요', { ratio: 0.5, seller: { join_date: daysAgo(3), reviews: 5, sales: 5 } }), '위험');
  });
  test('third party scam', () => {
    assert.equal(level('지인 부탁으로 대리판매, 계좌로 입금해 주세요'), '위험');
  });
  test('locked cheap', () => assert.equal(level('아이클라우드 잠김', { ratio: 0.6 }), '위험'));
  test('counterfeit cheap', () => assert.equal(level('정품급 미러 제품', { ratio: 0.6 }), '위험'));
  test('new item cheap bonus', () => {
    const r1 = scam.assess(item({ desc: '미개봉 새상품', ratio: 0.6 })).risk.score;
    const r2 = scam.assess(item({ desc: '사용감 있음', ratio: 0.6 })).risk.score;
    assert.equal(r1 - r2, 15);
  });
  test('daangn parcel only weighs more', () => {
    const b = scam.textFlags('택배거래만 해요', 'bunjang')[0];
    const d = scam.textFlags('택배거래만 해요', 'daangn')[0];
    assert.ok(d > b);
  });
});

describe('Sellers', () => {
  test('normal listing is ok', () => {
    const it = scam.assess(item({ desc: '배터리 89%, 생활기스 있어요', ratio: 0.95 }),
      { description: '배터리 89%, 생활기스 있어요', seller: GOOD_SELLER });
    assert.equal(it.risk.level, '양호');
    assert.ok(it.risk.checked);
    assert.ok(it.risk.good.length > 0);
  });
  test('accessory price not penalized', () => {
    assert.equal(scam.assess(item({ title: '아이폰 15 프로 케이스', ratio: 0.05, tag: '의심' })).risk.score, 0);
  });
  test('bunjang many products no review', () => {
    const h = scam.sellerFlags('bunjang', { join_date: daysAgo(200), reviews: 0, sales: 0, products: 25 })[2];
    assert.ok(h.has('many_products'));
  });
  test('daangn manner', () => {
    const bad = { description: '', seller: { manner: 32.1, articles: 1 } };
    assert.equal(scam.assess(item({ site: 'daangn', ratio: 0.6 }), bad).risk.level, '주의');
    assert.equal(scam.assess(item({ site: 'daangn', ratio: 0.5 }), bad).risk.level, '위험');
    assert.ok(scam.sellerFlags('daangn', { manner: 36.5, articles: 1 })[2].has('new_account'));
  });
  test('joongna no review no safepay', () => {
    const it = scam.assess(item({ site: 'joongna' }), { description: '', seller: { reviews: 0, rating: 0, safe_pay: false } });
    assert.ok(it.risk.reasons.map((x) => x.text).includes('안전결제 미지원'));
  });
  test('short desc expensive', () => {
    assert.ok(scam.sellerFlags('bunjang', GOOD_SELLER, 900000, '팝니다')[2].has('short_desc'));
  });
});
