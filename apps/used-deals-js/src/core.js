// 검색 결과 후처리 — app.py 에서 사이트 접속과 상관없는 계산만 옮긴 것.
// (나눔 판별, 검색어 일치, 같은 글 묶기, 시세 중앙값·할인율·태그 계산, 최저가 추천)
// 사이트 접속이 필요한 부분은 sites.js 에 있고, analyze() 가 둘을 잇는다.
import * as scam from './scam.js';
import { pyRe, reEscape, isDigitStr, pySplit, pyRound, median } from './pyre.js';

// 판매글이 아닌 '삽니다'·'교환 원해요' 글을 거르는 기본 단어
export const BUYING_WORDS = ['구합니다', '구해요', '구매합니다', '삽니다', '매입', '구함', '사요',
  '교환 원', '교환원', '[교환]', '교환만', '교환 구', '교환구',
  '구매)', '[구매]', '(구매)', '구매합니다'];

// 시세가 이보다 낮은 값싼 생활용품은 '부품·액세서리 초저가(의심)' 판정을 하지 않는다
// (옷걸이 9,000원이 묶음 판매 3만 원 때문에 의심으로 숨겨지던 문제)
export const SUSPECT_MIN_MEDIAN = 50000;

export const FREE_MAX = 1000; // 이 금액 이하는 '나눔'이라고 적힌 글만 남긴다 (1원·100원 미끼글 제거)
const _FREE_RE = pyRe('나눔(?!\\s*(?:안|불가|x|X|아님))');

const _NUM_RE = /^[+-]?(?:\d(?:_?\d)*)?(?:\.(?:\d(?:_?\d)*)?)?(?:[eE][+-]?\d(?:_?\d)*)?$/;

/** 파이썬 int(float(str(v).replace(",", ""))) — 숫자로 못 바꾸면 null */
export function toInt(v) {
  if (v === null || v === undefined || typeof v === 'boolean') return null;
  const s = String(v).replace(/,/g, '').trim();
  if (!s || !_NUM_RE.test(s) || !/\d/.test(s)) return null;
  const n = Number(s.replace(/_/g, ''));
  if (!Number.isFinite(n)) return null;
  const r = Math.trunc(n);
  return r === 0 ? 0 : r;
}

/** 1,000원 이하는 제목·본문에 '나눔'이 있을 때만 통과. 통과한 글은 tag='나눔' 대상. */
export function priceOk(it) {
  const p = it.price;
  if (p === null || p === undefined || p < 0) return false;
  if (p > FREE_MAX) return true;
  return _FREE_RE.test((it.title ?? '') + ' ' + (it._desc || ''));
}

// 같은 이름의 다른 모델: 검색어에 없는데 제목에 있으면 다른 물건으로 본다
// ('아이폰 15 프로' 검색에 '프로맥스', '갤럭시 s24' 검색에 '울트라'가 섞이지 않게)
export const VARIANTS = [
  '맥스|max',
  '울트라|ultra',
  '(?<!케어)(?<!케어 )플러스|(?<!care)(?<!care )plus|[a-z]\\d{1,2}\\+',
  '미니(?!멀)|mini',
  '라이트(?!닝|블루|그레이|그린|핑크|퍼플|골드|실버)|(?<![a-z])lite(?![a-z])', // 라이트닝·라이트블루 등은 제외
  '(?<![a-z])fe(?![a-z])',
  '엣지|(?<![a-z])edge(?![a-z])',
].map((v) => pyRe(v));

const _WS = pyRe('\\s+', { global: true });

/**
 * 검색어의 모든 단어가 제목에 들어 있는지(띄어쓰기·대소문자 무시).
 * 검색어에 없는 파생 모델명(맥스·울트라·플러스·미니 등)이 제목에 있으면 다른 모델로 보고 뺀다.
 * desc(본문)를 주면: 단어가 제목에 없어도 본문에 있으면 인정한다. 단, 검색어 단어 중
 * 하나 이상은 제목에 있어야 한다 (본문에만 스치듯 나온 다른 물건을 막기 위해).
 * 파생 모델명 검사는 제목으로만 한다.
 */
export function matches(q, title, desc = '') {
  const ql = q.toLowerCase();
  const tl = title.toLowerCase();
  for (const v of VARIANTS) {
    if (v.test(tl) && !v.test(ql)) return false;
  }
  const dl = (desc || '').toLowerCase();
  const has = (tok, text) => (isDigitStr(tok)
    // '미니 6'이 '256GB'의 6에, '프로 2'가 'A2190'의 2에 걸리지 않도록 숫자 앞뒤를 확인
    // 날짜(21.1.15)·버전(15.2)의 숫자도 제외
    ? pyRe('(?<![\\d.])' + reEscape(tok) + '(?!\\.?\\d)').test(text)
    : text.replace(_WS, '').includes(tok));
  let inTitle = 0;
  const toks = pySplit(ql);
  for (const tok of toks) {
    if (has(tok, tl)) { inTitle += 1; continue; }
    if (!dl || !has(tok, dl)) return false;
  }
  return !toks.length || inTitle > 0;
}

/** 매물 하나가 검색어와 맞는지 (제목 + 본문이 있으면 본문까지) */
export const matchesItem = (q, it) => matches(q, it.title, it._desc || '');

const _NOT_KEY = /[^0-9a-z가-힣]/g;

/**
 * 제목(기호·띄어쓰기 무시)과 가격이 같고 사이트가 다른 글을 하나로 합친다.
 * 대표 글에 also=[{site,url}]을 붙여 다른 곳에도 올라온 것을 알린다.
 */
export function mergeCrossposts(items) {
  const out = [];
  const seen = new Map();
  for (const it of items) {
    const k = JSON.stringify([it.title.toLowerCase().replace(_NOT_KEY, ''), it.price ?? null]);
    const rep = seen.get(k);
    if (rep !== undefined && rep.site !== it.site && (rep.also || []).every((o) => o.site !== it.site)) {
      (rep.also ??= []).push({ site: it.site, url: it.url });
      rep._sample = (rep._sample || it._sample) ?? null; // 파이썬 `a or b` 처럼 값이 없으면 null
      continue;
    }
    if (!seen.has(k)) seen.set(k, it);
    out.push(it);
  }
  return out;
}

const containsAny = (title, words) => words.some((w) => title.includes(w));

/** 2단계 검색의 시작 가격(부품 기준선): 표본 시세의 35%. 0원부터 보면 케이스·필름만 나온다. */
export function priceFloor(q, results, exclude, minPrice, strict = true) {
  const words0 = exclude.filter((w) => w);
  const sp = results
    .filter((i) => i.price && i.price > FREE_MAX && !containsAny(i.title, words0) && (!strict || matchesItem(q, i)))
    .map((i) => i.price)
    .sort((a, b) => a - b);
  let floor = 0;
  if (sp.length) {
    const m0 = median(sp);
    const core0 = sp.filter((p) => p >= m0 * 0.35);
    const m1 = core0.length ? median(core0) : 0;
    floor = m1 >= SUSPECT_MIN_MEDIAN ? Math.trunc(m1 * 0.35) : 0;
  }
  return Math.max(floor, minPrice || 0);
}

/** 정확도순과 낮은가격순에 같은 매물이 겹치면 하나로 합친다 (표본 표시는 유지). */
export function dedupe(results) {
  const uniq = new Map();
  for (const it of results) {
    const k = JSON.stringify([it.site, it.key]);
    if (uniq.has(k)) {
      const u = uniq.get(k);
      u._sample = (u._sample || it._sample) ?? null;
    } else {
      uniq.set(k, it);
    }
  }
  return [...uniq.values()];
}

/** 나눔·제외어·제목 불일치·판매완료·가격 범위로 거른다. */
export function filterItems(q, results, { exclude = [], minPrice = null, maxPrice = null, includeSold = false, strict = true } = {}) {
  const words = exclude.filter((w) => w);
  const kept = [];
  for (const it of results) {
    const p = it.price;
    if (!priceOk(it)) continue;
    if (containsAny(it.title, words)) continue;
    if (strict && !matchesItem(q, it)) continue;
    if (!includeSold && !(it.status === '판매중' || it.status === '')) continue;
    if (minPrice && p < minPrice) continue;
    if (maxPrice && p > maxPrice) continue;
    kept.push(it);
  }
  return kept;
}

/**
 * 시세(중앙값)·할인율(ratio)·태그(나눔/의심/저렴)·시세 신뢰도를 계산해 kept 에 붙인다.
 * kept 는 가격순으로 정렬된다. 반환: { median, spread, reliable, prices }
 */
export function priceStats(kept) {
  // 나눔(1,000원 이하)은 시세·통계 계산에서 뺀다
  const prices = kept.filter((i) => i.price > FREE_MAX).map((i) => i.price).sort((a, b) => a - b);
  // 시세는 정확도순 표본으로만 잡는다 (낮은가격순 결과가 섞이면 시세가 낮게 왜곡됨)
  let sample = kept.filter((i) => i._sample && i.price > FREE_MAX).map((i) => i.price).sort((a, b) => a - b);
  if (!sample.length) sample = prices;
  let med = sample.length ? median(sample) : 0;
  // 액세서리·박스 같은 초저가 글이 시세를 끌어내리지 않도록 한 번 더 걸러 중간값을 잡는다
  const core = sample.filter((p) => p >= med * 0.35);
  if (core.length) med = median(core);
  for (const it of kept) {
    const ratio = med ? it.price / med : 1;
    it.ratio = pyRound(ratio, 3);
    if (it.price <= FREE_MAX) it.tag = '나눔';
    else if (ratio < 0.35 && med >= SUSPECT_MIN_MEDIAN) it.tag = '의심'; // 부품·액세서리·미끼 가격일 가능성
    else if (ratio <= 0.8) it.tag = '저렴';
    else it.tag = '';
  }
  kept.sort((a, b) => a.price - b.price);
  // 시세 신뢰도: 본품 가격의 3사분위/1사분위 (가방·지갑처럼 다른 물건이 섞이면 커진다)
  const n = core.length;
  const spread = n >= 4 && core[Math.floor(n / 4)] ? core[Math.floor((n * 3) / 4)] / core[Math.floor(n / 4)] : 1;
  const reliable = spread <= scam.RULES.price.spread_limit;
  for (const it of kept) it._reliable = reliable;
  return { median: med, spread, reliable, prices };
}

/**
 * 판매자 상세를 확인할 매물을 고른다. 부분품·액세서리·여러 모델 나열 글은 빼고,
 * 미끼 가격 구간(시세 55% 미만)에서 절반, 그 위의 가장 싼 매물에서 나머지를 뽑는다.
 */
export function pickTargets(kept, deep = 36) {
  const whole = kept.filter((i) => i.tag !== '의심' && i.tag !== '나눔'
    && ![...scam.textFlags(i.title)[3]].some((h) => scam.NOT_WHOLE.has(h)));
  const baitR = scam.RULES.price.bait_ratio;
  const nBait = Math.floor(deep / 2);
  const targets = whole.filter((i) => i.ratio < baitR).slice(0, nBait);
  return targets.concat(whole.filter((i) => i.ratio >= baitR).slice(0, deep - targets.length));
}

/** 가장 싼 '안전' 매물 최대 3건: 판매자 검사를 마쳤고 양호, 부품·하자 고지 아님, 미끼 가격 아님 */
export function pickBest(kept) {
  return kept.filter((i) => i.tag !== '의심' && i.tag !== '나눔' && i.risk.checked && i.risk.level === '양호'
    && !i.risk.good.some((g) => g.cat === '표시')
    && !i.risk.good.some((g) => g.text.includes('하자'))
    && i.ratio >= scam.RULES.price.bait_ratio).slice(0, 3);
}

function nowStamp(d = new Date()) {
  const p = (x) => String(x).padStart(2, '0');
  return `${d.getFullYear()}-${p(d.getMonth() + 1)}-${p(d.getDate())} ${p(d.getHours())}:${p(d.getMinutes())}:${p(d.getSeconds())}`;
}

function errText(e) {
  return `${e?.name ?? 'Error'}: ${e?.message ?? e}`;
}

/**
 * app.py 의 analyze() 와 같은 흐름.
 * deps = { SITES: {site: async q => items}, CHEAP: {site: async (q, minPrice) => items},
 *          getDetail: async (site, key) => {description, seller} }
 * 실제 접속 함수는 sites.js 의 createSites(fetchText) 가 만들어 준다.
 * 사이트 결과는 sites 배열 순서대로 이어 붙인다(파이썬은 먼저 끝난 순서).
 */
export async function analyze(q, opts = {}, deps) {
  const {
    sites = ['daangn', 'bunjang', 'joongna'], exclude = BUYING_WORDS, minPrice = null, maxPrice = null,
    includeSold = false, strict = true, deep = 36,
  } = opts;
  const { SITES, CHEAP, getDetail } = deps;
  let results = [];
  const errors = {};

  const first = sites.filter((s) => s in SITES);
  const r1 = await Promise.allSettled(first.map((s) => SITES[s](q)));
  r1.forEach((r, i) => {
    if (r.status === 'fulfilled') results.push(...r.value);
    else errors[first[i]] = errText(r.reason); // 한 사이트가 실패해도 나머지는 보여준다
  });

  const floor = priceFloor(q, results, exclude, minPrice, strict);
  const second = sites.filter((s) => s in CHEAP && !(s in errors));
  const r2 = await Promise.allSettled(second.map((s) => CHEAP[s](q, floor)));
  r2.forEach((r, i) => {
    if (r.status === 'fulfilled') results.push(...r.value);
    else if (!(second[i] in errors)) errors[second[i]] = `낮은가격순 검색 실패 ${errText(r.reason)}`;
  });

  results = dedupe(results);
  let kept = filterItems(q, results, { exclude, minPrice, maxPrice, includeSold, strict });
  const st = priceStats(kept);

  // 같은 글을 여러 곳에 올린 경우 하나로 묶고 다른 곳 링크를 붙인다
  kept = mergeCrossposts(kept);
  const counts = Object.fromEntries(sites.map((s) => [s, 0]));
  for (const it of kept) counts[it.site] = (counts[it.site] || 0) + 1;

  // 사기 검사: 본품으로 보이는 싼 매물 상위 deep 개는 상세(판매자 이력·본문)까지 확인
  const targets = pickTargets(kept, deep);
  const details = new Map();
  const r3 = await Promise.allSettled(targets.map((i) => getDetail(i.site, i.key)));
  r3.forEach((r, idx) => { if (r.status === 'fulfilled') details.set(targets[idx], r.value); });
  for (const it of kept) {
    scam.assess(it, details.has(it) ? details.get(it) : null);
    delete it._desc;
    delete it._reliable;
    delete it._sample;
  }
  const risky = kept.filter((i) => i.risk.level === '위험').length;
  const best = pickBest(kept);
  const { prices } = st;
  const q1 = prices.length ? prices[Math.floor(prices.length / 4)] : 0;
  return {
    query: q,
    count: kept.length,
    raw_count: results.length,
    per_site: counts,
    risky,
    best: best.map((i) => kept.indexOf(i)),
    price_floor: floor,
    checked: details.size,
    lookup_sites: scam.RULES.lookup_sites,
    stats: {
      median: st.median, spread: pyRound(st.spread, 2), reliable: st.reliable,
      min: prices.length ? prices[0] : 0, max: prices.length ? prices[prices.length - 1] : 0, q1,
    },
    items: kept,
    errors,
    fetched_at: nowStamp(),
  };
}

/** app.py 의 /api/check 와 같은 일: 매물 하나의 상세를 가져와 다시 검사한다. */
export async function checkOne({ site, key, title = '', ratio = 1, tag = '', price = null, reliable = true }, deps) {
  const item = { site, title, ratio: Number(ratio), tag, price: toInt(price), _reliable: reliable };
  scam.assess(item, await deps.getDetail(site, key));
  return item.risk;
}
