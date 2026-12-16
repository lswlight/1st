// 사기 의심 매물 판별 — scam.py 를 그대로 옮긴 것. 규칙은 ../scam_rules.json 을 그대로 쓴다.
//
// 점수 = 본문 문구(카테고리별) + 가격(시세 대비) + 판매자 이력 + 조합 규칙.
// 판매자 이력은 상세 페이지를 가져온 매물(checked=true)에만 반영된다.
// 각 이유는 {cat: 카테고리, text: 설명, score: 점수} 형태로 돌려준다.
// 파이썬의 set 은 자바스크립트 Set 으로, 튜플 반환은 배열로 옮겼다.
import RULES_JSON from '../scam_rules.json' with { type: 'json' };
import { pyRe, pyRound, pyFixed, pyStrip, cpLen, cpSlice } from './pyre.js';

export const RULES = RULES_JSON;
const _TEXT = RULES.text_rules.map((r) => [r, r.patterns.map((p) => pyRe(p, { ignoreCase: true, global: true }))]);
const _NEG = pyRe(RULES.negation_pattern, { ignoreCase: true });
const _PHONE = pyRe('0\\s*1\\s*[016789][\\s\\-.]*\\d{3,4}[\\s\\-.]*\\d{4}', { global: true });
const _ACCOUNT = pyRe('(?<!\\d)\\d{2,6}-\\d{2,6}-\\d{2,8}(?!\\d)', { global: true });
const _NON_DIGIT = pyRe('\\D', { global: true });
const _LEVEL_RANK = { 양호: 0, 주의: 1, 위험: 2 };
export const NOT_WHOLE = new Set(RULES.not_whole); // 완제품이 아닌 표시 (부분품·액세서리·여러 모델 나열)
const _LABEL = Object.fromEntries(RULES.text_rules.map((r) => [r.id, r.label]));

function _reason(cat, text, score) {
  return { cat, text, score };
}

function intersects(a, b) {
  for (const x of a) if (b.has(x)) return true;
  return false;
}

/** 패턴이 걸린 첫 위치를 찾는다. 부정어가 바로 뒤에 붙은 경우('카톡 안 해요')는 건너뛴다. */
function _find(pats, text, negatable) {
  for (const p of pats) {
    for (const m of text.matchAll(p)) {
      if (negatable) {
        const end = m.index + m[0].length;
        const after = cpSlice(text.slice(end, end + 40), 0, 20); // 파이썬 text[end:end+20]
        if (_NEG.test(after)) continue;
      }
      return m;
    }
  }
  return null;
}

/**
 * 본문/제목 검사. 반환: [점수, 이유 목록, 조회할 번호, 걸린 규칙 id Set]
 * scope='title' 규칙은 title 에만 적용한다 (title 이 없으면 text 전체를 제목으로 본다).
 */
export function textFlags(text, site = null, title = null) {
  text = text || '';
  let score = 0;
  const reasons = [];
  const hits = new Set();
  for (const [rule, pats] of _TEXT) {
    const target = rule.scope === 'title' ? (title !== null && title !== undefined ? title : text) : text;
    const m = _find(pats, target, rule.negatable || false);
    if (!m) continue;
    hits.add(rule.id);
    const ss = rule.site_scores || {};
    const sc = site !== null && site !== undefined && Object.hasOwn(ss, site) ? ss[site] : rule.score;
    if (sc === 0) continue;
    score += sc;
    reasons.push(_reason(rule.category, `${rule.label} ('${cpSlice(pyStrip(m[0]), 0, 20)}')`, sc));
  }
  const lookups = [];
  for (const m of text.matchAll(_PHONE)) {
    lookups.push({ type: '전화번호', value: m[0].replace(_NON_DIGIT, '') });
  }
  for (const m of text.matchAll(_ACCOUNT)) {
    lookups.push({ type: '계좌번호', value: m[0] });
  }
  return [score, reasons, lookups, hits];
}

/**
 * 시세 대비 가격 검사.
 * - 부품·액세서리 초저가(tag='의심'), 나눔 글, 부분품(part)은 가격 비교를 하지 않는다.
 * - 시세 편차가 크면(reliable=false) 점수를 줄이고 '미끼 가격'으로 단정하지 않는다.
 */
export function priceFlags(ratio, tag, reliable = true, part = false) {
  const pr = RULES.price;
  if (tag === '의심' || tag === '나눔' || ratio === null || ratio === undefined || part) {
    return [0, [], new Set()];
  }
  const pct = pyRound((ratio - 1) * 100);
  const note = reliable ? '' : ' · 시세 편차가 커서 참고만';
  const f = reliable ? 1 : pr.unreliable_factor;
  if (ratio < pr.bait_ratio) {
    const sc = pyRound(pr.bait_score * f);
    return [sc, [_reason('가격', `${pr.bait_label} (시세 ${pct}%${note})`, sc)],
      reliable ? new Set(['bait_price']) : new Set(['low_price'])];
  }
  if (ratio < pr.low_ratio) {
    const sc = pyRound(pr.low_score * f);
    return [sc, [_reason('가격', `${pr.low_label} (시세 ${pct}%${note})`, sc)], new Set(['low_price'])];
  }
  return [0, [], new Set()];
}

const ISO_RE = /^(\d{4})-(\d{2})-(\d{2})(?:[T ](\d{2})(?::(\d{2})(?::(\d{2})(?:[.,](\d{1,9}))?)?)?)?\s*(Z|z|[+-]\d{2}(?::?\d{2}(?::?\d{2})?)?)?$/;

/** 파이썬 datetime.fromisoformat 로 읽어서 오늘까지 며칠 지났는지. 읽을 수 없으면 null. */
export function daysSince(iso, now = Date.now()) {
  if (typeof iso !== 'string') return null;
  const m = ISO_RE.exec(iso.replace('Z', '+00:00'));
  if (!m) return null;
  const [, y, mo, d, h = '0', mi = '0', s = '0', frac = '', tz] = m;
  const ms = Number((frac + '000').slice(0, 3));
  let t = Date.UTC(+y, +mo - 1, +d, +h, +mi, +s, ms);
  const dt = new Date(t);
  if (dt.getUTCMonth() !== +mo - 1 || dt.getUTCDate() !== +d || +h > 23 || +mi > 59 || +s > 59) return null;
  if (tz && tz.toUpperCase() !== 'Z') {
    const sign = tz[0] === '-' ? -1 : 1;
    const digits = tz.slice(1).replace(/:/g, '');
    const off = (+digits.slice(0, 2) * 3600 + +(digits.slice(2, 4) || 0) * 60 + +(digits.slice(4, 6) || 0)) * 1000;
    t -= sign * off; // 현지 시각 → UTC
  }
  // 파이썬 timedelta.days 는 내림
  return Math.floor((now - t) / 86400000);
}

/** 판매자 정보 검사. 좋은 이력은 음수 점수. 반환: [점수, 이유 목록, 걸린 id Set] */
export function sellerFlags(site, s, price = null, desc = null) {
  const r = RULES.seller;
  if (!s || (typeof s === 'object' && Object.keys(s).length === 0)) return [0, [], new Set()];
  const out = [];
  const hits = new Set();
  const add = (hid, text, sc) => {
    hits.add(hid);
    out.push(_reason(sc > 0 ? '판매자' : '안심', text, sc));
  };

  const reviews = s.reviews || 0;
  const rating = s.rating || 0;

  if (site === 'bunjang') {
    if (s.official) add('official', '번개장터 공식 인증 판매자', r.official_bonus);
    const days = daysSince(s.join_date);
    if (days !== null) {
      if (days < r.new_account_days) add('new_account', `가입 ${days}일 된 새 계정`, r.new_account_score);
      else if (days < r.young_account_days) add('young_account', `가입 ${days}일 (3개월 미만)`, r.young_account_score);
    }
    if (!reviews && !s.sales) {
      add('no_history', '거래 후기·판매 이력 없음', r.no_history_score);
      if ((s.products || 0) >= r.many_products_no_review) {
        add('many_products', `후기 없이 매물만 ${s.products}개 올린 계정`, r.many_products_no_review_score);
      }
    }
  }

  if (site === 'joongna') {
    if (!reviews) add('no_history', '판매자 후기 없음', r.joongna_no_review_score);
    if (s.safe_pay === false) add('no_safepay', '안전결제 미지원', r.no_safepay_score);
  }

  if (site === 'daangn') {
    const m = s.manner;
    if (m !== null && m !== undefined) {
      if (m < r.manner_bad) add('manner_bad', `매너온도 매우 낮음 (${m}°C)`, r.manner_bad_score);
      else if (m < r.manner_low) add('manner_low', `매너온도 낮음 (${m}°C)`, r.manner_low_score);
      else if (m >= r.manner_good) add('manner_good', `매너온도 ${m}°C`, r.manner_good_bonus);
      else if (m === r.manner_default && (s.articles || 0) <= 1) {
        add('new_account', '기본 매너온도(36.5°C) 그대로인 새 계정 추정', r.default_manner_new_score);
      }
    }
    if (s.articles === 1) add('single_article', '판매글이 이것 하나뿐', r.single_article_score);
  }

  if (s.meet === false) add('no_meet', '직거래 옵션 꺼짐 (택배만)', r.no_meet_score);
  if (reviews >= r.bad_rating_min_reviews && rating && rating < r.bad_rating) {
    add('bad_rating', `평점 낮음 (${pyFixed(rating, 1)})`, r.bad_rating_score);
  }
  if (reviews >= r.trusted_reviews && rating >= r.trusted_rating) {
    add('trusted', `후기 ${reviews}개 · 평점 ${pyFixed(rating, 1)}`, r.trusted_bonus);
  }
  if (price && price >= r.short_desc_price && desc !== null && desc !== undefined && cpLen(pyStrip(desc)) < r.short_desc_len) {
    add('short_desc', '고가 제품인데 설명이 거의 없음', r.short_desc_score);
  }
  return [out.reduce((a, x) => a + x.score, 0), out, hits];
}

/** 전형적인 수법 조합. 반환: [추가 점수, 최소 등급, 이유 목록] */
export function comboFlags(hits) {
  let bonus = 0;
  let level = '양호';
  const out = [];
  for (const c of RULES.combos) {
    if (!(c.all || []).every((x) => hits.has(x))) continue;
    if (c.any && c.any.length && !c.any.some((x) => hits.has(x))) continue;
    if ((c.unless || []).some((x) => hits.has(x))) continue;
    const b = c.bonus || 0;
    bonus += b;
    if ((_LEVEL_RANK[c.level] ?? 0) > _LEVEL_RANK[level]) level = c.level;
    out.push(_reason('조합', b ? c.label : `${c.label} → ${c.level ?? 'None'}`, b));
  }
  return [bonus, level, out];
}

/** item 에 risk 필드를 붙인다. detail 은 상세 페이지 결과 {description, seller} (없으면 null). */
export function assess(item, detail = null) {
  let desc = item._desc || '';
  let seller = null;
  // 파이썬에서 빈 dict 는 거짓이므로 같은 판단을 한다
  const hasDetail = !!detail && !(typeof detail === 'object' && Object.keys(detail).length === 0);
  if (hasDetail) {
    desc = detail.description || '';
    seller = detail.seller ?? null;
  }
  const site = item.site;
  const [ts, treasons, lookups, thits] = textFlags(item.title + '\n' + desc, site, item.title);
  const [ps, preasons, phits] = priceFlags(item.ratio ?? null, item.tag ?? null,
    Object.hasOwn(item, '_reliable') ? item._reliable : true, intersects(thits, NOT_WHOLE));
  const [ss, sreasons, shits] = sellerFlags(site, seller, item.price ?? null, hasDetail ? desc : null);
  const allhits = new Set([...thits, ...phits, ...shits]);
  const [cb, minLevel, creasons] = comboFlags(allhits);
  let total = Math.max(0, ts + ps + ss + cb);

  const lv = RULES.levels;
  let level = total >= lv.danger ? '위험' : total >= lv.caution ? '주의' : '양호';
  if (_LEVEL_RANK[minLevel] > _LEVEL_RANK[level]) {
    level = minLevel;
    total = Math.max(total, level === '위험' ? lv.danger : lv.caution);
  }

  const allr = [...treasons, ...preasons, ...sreasons];
  if (item.tag !== '의심') {
    for (const hid of [...thits].filter((h) => NOT_WHOLE.has(h)).sort()) {
      allr.push(_reason('표시', _LABEL[hid], 0));
    }
  }
  item.risk = {
    score: total,
    level,
    reasons: [...creasons, ...allr.filter((x) => x.score > 0)],
    good: allr.filter((x) => x.score < 0 || (x.score === 0 && x.cat === '표시')),
    lookups,
    checked: detail !== null && detail !== undefined,
    seller,
  };
  return item;
}
