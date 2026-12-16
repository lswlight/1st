// 사이트별 검색·상세 파싱 — app.py 의 search_*, cheap_*, detail_*, _rsc_payload 를 옮긴 것.
//
// ⚠ 실제 사이트 접속으로는 아직 확인하지 못했다 (작업한 환경에서 세 사이트 접속이 막혀 있었음).
//    파이썬 원본과 같은 가짜 응답을 넣었을 때 같은 결과가 나오는지만 대조했다 (compare/ 참고).
//
// 접속은 fetchText(url, headers) 함수를 바깥에서 넣어 준다.
//  - 넣지 않으면 pickFetchText(): 폰 앱(Capacitor) 안이면 네이티브 HTTP, 그 밖에서는 fetch.
//  - 직접 넣으려면 createSites(capacitorFetchText(CapacitorHttp)) 처럼 쓴다.
import { pyRe, rawDecode, pyUrlencode, pyQuote } from './pyre.js';
import { toInt } from './core.js';

export const UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
  + '(KHTML, like Gecko) Chrome/131.0 Safari/537.36';
export const TIMEOUT_MS = 15000;
export const PRICE_PAGES = 3; // 낮은가격순으로 더 볼 페이지 수 (번개장터·중고나라)

export class HTTPError extends Error {
  constructor(status, statusText) {
    super(`HTTP Error ${status}: ${statusText}`);
    this.name = 'HTTPError';
    this.status = status;
  }
}

/** 기본 접속 함수 (fetch 사용). 폰 앱에서는 네이티브 HTTP 로 바꿔 끼운다. */
export async function defaultFetchText(url, headers = {}) {
  const res = await fetch(url, { headers: { 'User-Agent': UA, ...headers }, signal: AbortSignal.timeout(TIMEOUT_MS) });
  if (!res.ok) throw new HTTPError(res.status, res.statusText);
  return new TextDecoder('utf-8', { fatal: false }).decode(await res.arrayBuffer());
}

/**
 * Capacitor 네이티브 HTTP 로 접속하는 함수를 만든다.
 * 폰 앱 안에서는 브라우저 fetch 가 CORS(다른 사이트 접속 제한)에 막히므로
 * 안드로이드 쪽 HTTP(CapacitorHttp)로 대신 접속한다. CORS 제한을 받지 않는다.
 *
 * @param http CapacitorHttp 플러그인 (import { CapacitorHttp } from '@capacitor/core')
 *             이 파일이 @capacitor/core 에 묶이지 않도록 바깥에서 넣어 준다.
 */
export function capacitorFetchText(http) {
  if (!http || typeof http.get !== 'function') throw new Error('CapacitorHttp 플러그인이 필요합니다');
  return async function fetchText(url, headers = {}) {
    const res = await http.get({
      url,
      headers: { 'User-Agent': UA, ...headers },
      responseType: 'text',
      connectTimeout: TIMEOUT_MS,
      readTimeout: TIMEOUT_MS,
    });
    if (!res || res.status < 200 || res.status >= 300) throw new HTTPError(res ? res.status : 0, 'native');
    const d = res.data;
    // 응답이 JSON 이면 플러그인이 미리 객체로 바꿔 줄 때가 있어 글자로 되돌린다
    if (typeof d === 'string') return d;
    if (d == null) return '';
    return JSON.stringify(d);
  };
}

/** 앱 안(Capacitor 네이티브)이면 네이티브 HTTP, 아니면 fetch 를 쓴다. */
export function pickFetchText() {
  const cap = globalThis.Capacitor;
  const http = cap?.Plugins?.CapacitorHttp;
  if (cap?.isNativePlatform?.() && http) return capacitorFetchText(http);
  return defaultFetchText;
}

/** 동시에 n 개까지만 접속하게 묶는다 (파이썬판 상세 조회 동시 6개와 맞춤, 사이트 차단 예방). */
export function limitConcurrency(fn, n = 6) {
  let active = 0;
  const queue = [];
  const next = () => {
    if (active >= n || !queue.length) return;
    active += 1;
    const [args, resolve, reject] = queue.shift();
    Promise.resolve().then(() => fn(...args)).then(resolve, reject).finally(() => { active -= 1; next(); });
  };
  return (...args) => new Promise((resolve, reject) => { queue.push([args, resolve, reject]); next(); });
}

/** 파이썬 dict.get(k, default) 흉내: 키가 있으면 값이 null 이어도 그 값을 돌려준다 */
const g = (o, k, d = null) => (o && typeof o === 'object' && Object.hasOwn(o, k) ? o[k] : d);

const _NEXT_F = pyRe('self\\.__next_f\\.push\\(\\[1,("(?:[^"\\\\]|\\\\.)*")\\]\\)', { global: true });

/** Next.js RSC 조각(self.__next_f.push([1,"..."]))을 이어 붙여 원문을 복원 */
export function rscPayload(html) {
  return [...html.matchAll(_NEXT_F)].map((m) => JSON.parse(m[1])).join('');
}

function pyFloat(x) {
  const v = Number(x);
  if (x === '' || Number.isNaN(v)) throw new Error(`ValueError: could not convert string to float: '${x}'`);
  return v;
}

export function createSites(fetchText = pickFetchText(), { maxConcurrent = 6 } = {}) {
  if (maxConcurrent) fetchText = limitConcurrency(fetchText, maxConcurrent);
  // ───────────── 번개장터 ─────────────
  async function bunjangPage(q, sort, cursor = null, minPrice = null) {
    const params = { policyKey: 'pw.product.keyword', q, sort, size: 60 };
    if (minPrice) params.minPrice = Math.trunc(minPrice);
    if (cursor) params.cursor = cursor;
    const data = JSON.parse(await fetchText('https://api.bunjang.co.kr/api/search/v8/web/search?' + pyUrlencode(params)));
    const grid = data?.data?.responses?.mainGrid?.searchResponse ?? {};
    const items = [];
    for (const p of grid.data ?? []) {
      if (p.type !== 'PRODUCT' || p.ad) continue;
      const img = (p.productImage || '').replaceAll('{res}', '400');
      items.push({
        site: 'bunjang',
        title: g(p, 'name', ''),
        price: toInt(p.price),
        image: img,
        url: `https://m.bunjang.co.kr/products/${p.pid}`,
        key: String(p.pid),
        location: '',
        time: g(p, 'updatedAt', ''),
        status: p.status === 'SELLING' ? '판매중' : '예약/완료',
      });
    }
    return [items, grid.nextCursor ?? null];
  }

  /** 정확도순 1페이지 (시세 계산용 표본). */
  async function searchBunjang(q) {
    const [items] = await bunjangPage(q, 'score');
    for (const it of items) it._sample = true;
    return items;
  }

  /** 부품 기준선 이상 가격만 낮은가격순으로 여러 페이지 (최저가 탐색용). */
  async function cheapBunjang(q, minPrice) {
    let items = [];
    let cursor = null;
    for (let i = 0; i < PRICE_PAGES; i += 1) {
      const [page, next] = await bunjangPage(q, 'price_asc', cursor, minPrice);
      cursor = next;
      items = items.concat(page);
      if (!cursor) break;
    }
    return items;
  }

  // ───────────── 당근마켓 ─────────────
  // 당근 웹 검색은 정렬·다음 페이지가 없고 한 번에 약 50~60건만 준다.
  // 그래서 '내 동네'(in=동네이름-번호)를 정하면 동네마다 따로 검색해 합친다 (최대 5곳).
  let daangnRegions = [];
  const DAANGN_STATUS = { Ongoing: '판매중', Reserved: '예약중', Closed: '판매완료' };

  /** 검색 결과 HTML/JSON 글자에서 매물 배열을 꺼낸다 (buySellArticles 또는 fleamarketArticles). */
  function daangnArticles(text) {
    for (const key of ['"buySellArticles":[', '"fleamarketArticles":[']) {
      const i = text.indexOf(key);
      if (i >= 0) return rawDecode(text, i + key.length - 1)[0];
    }
    return null;
  }

  function daangnItem(a) {
    let href = g(a, 'href', '') || a.webUrl || '';
    if (href.startsWith('https://www.daangn.com')) href = href.slice('https://www.daangn.com'.length);
    return {
      site: 'daangn',
      title: g(a, 'title', ''),
      price: toInt(a.price),
      image: a.thumbnail || '',
      url: 'https://www.daangn.com' + href,
      key: href,
      _desc: a.content || '',
      _sample: true,
      location: g(a.region || {}, 'name', ''),
      time: a.boostedAt || g(a, 'createdAt', ''),
      status: Object.hasOwn(DAANGN_STATUS, String(a.status)) ? DAANGN_STATUS[a.status] : g(a, 'status', ''),
    };
  }

  /** 동네 하나(또는 동네 없이 전국)로 검색 */
  async function searchDaangnIn(q, region = null) {
    const params = region ? { in: `${region.name}-${region.id}`, q } : { q };
    const html = await fetchText('https://www.daangn.com/kr/search/buy-sell/?' + pyUrlencode(params));
    let arr = daangnArticles(html);
    if (!arr && region) {
      // 검색 페이지 모양이 다르면 동네 목록 페이지의 데이터 주소로 한 번 더 본다
      const alt = await fetchText('https://www.daangn.com/kr/buy-sell/all/?'
        + pyUrlencode({ in: `${region.name}-${region.id}`, search: q, _data: 'routes/kr.buy-sell._index' }));
      arr = daangnArticles(alt);
    }
    return (arr || []).map(daangnItem);
  }

  async function searchDaangn(q) {
    if (!daangnRegions.length) return searchDaangnIn(q);
    const pages = await Promise.allSettled(daangnRegions.map((r) => searchDaangnIn(q, r)));
    const ok = pages.filter((p) => p.status === 'fulfilled');
    if (!ok.length) throw pages[0].reason; // 모든 동네가 실패했을 때만 오류
    const seen = new Set();
    const items = [];
    for (const p of ok) {
      for (const it of p.value) {
        if (seen.has(it.key)) continue; // 이웃 동네 검색에 같은 글이 겹치면 하나만
        seen.add(it.key);
        items.push(it);
      }
    }
    return items;
  }

  /** 당근 검색에 쓸 동네 정하기: [{id, name}] (최대 5곳) */
  function setDaangnRegions(list) {
    daangnRegions = (Array.isArray(list) ? list : [])
      .filter((r) => r && r.name && r.id !== undefined && r.id !== null && /^\d+$/.test(String(r.id)))
      .slice(0, 5)
      .map((r) => ({ id: String(r.id), name: String(r.name) }));
    return daangnRegions;
  }

  /**
   * 동네 이름으로 당근 동네 후보 찾기 (전국). 예: '합정동' → 서울특별시 마포구 합정동 (id 231)
   * 당근 웹이 쓰는 공개 동네 찾기 주소를 쓴다.
   */
  async function findDaangnRegions(keyword) {
    const kw = String(keyword || '').trim();
    if (!kw) return [];
    const data = JSON.parse(await fetchText('https://www.daangn.com/kr/api/v1/regions/keyword?' + pyUrlencode({ keyword: kw })));
    const locs = (data && (data.locations || data.regions)) || [];
    return locs.filter((x) => x && x.id !== undefined && x.name).map((x) => ({
      id: String(x.id),
      name: String(x.name),
      label: [x.name1, x.name2, x.name3].filter(Boolean).join(' ') || String(x.name),
      depth: x.depth ?? null,
    }));
  }

  // ───────────── 중고나라 ─────────────
  async function joongnaPage(q, sort = null, page = 1, minPrice = null) {
    const params = {};
    if (sort) params.sort = sort;
    if (page > 1) params.page = page;
    if (minPrice && Math.trunc(minPrice)) params.minPrice = Math.trunc(minPrice);
    const qs = Object.keys(params).length ? '?' + pyUrlencode(params) : '';
    const payload = rscPayload(await fetchText('https://web.joongna.com/search/' + pyQuote(q) + qs));
    const m = pyRe('"totalSize":\\d+,"searchStartDT":"[^"]*","items":\\[').exec(payload) || /"items":\[\{"seq"/.exec(payload);
    if (!m) return [];
    const mEnd = m.index + m[0].length;
    const start = payload.indexOf('[', payload[mEnd - 1] === '[' ? mEnd - 1 : m.index);
    if (start < 0) throw new Error('ValueError: substring not found');
    const [arr] = rawDecode(payload, start);
    const stateMap = { 0: '판매중', 1: '예약중', 2: '판매완료', 3: '판매완료' };
    const items = [];
    for (const p of arr) {
      if (!p || typeof p !== 'object' || !('seq' in p)) continue;
      const img = (p.url || '').replaceAll('size=150', 'size=400');
      items.push({
        site: 'joongna',
        title: g(p, 'title', ''),
        price: toInt(p.price),
        image: img,
        url: `https://web.joongna.com/product/${p.seq}`,
        key: String(p.seq),
        location: p.mainLocationName || '',
        time: p.sortDate ? p.sortDate.replaceAll(' ', 'T') + '+09:00' : '',
        status: typeof p.state === 'number' && Object.hasOwn(stateMap, p.state) ? stateMap[p.state] : '판매중',
      });
    }
    return items;
  }

  /** 추천순 1페이지 (시세 계산용 표본). */
  async function searchJoongna(q) {
    const items = await joongnaPage(q);
    for (const it of items) it._sample = true;
    return items;
  }

  /** 부품 기준선 이상 가격만 낮은가격순으로 여러 페이지를 동시에. */
  async function cheapJoongna(q, minPrice) {
    const pages = [];
    for (let p = 1; p <= PRICE_PAGES; p += 1) pages.push(joongnaPage(q, 'PRICE_ASC_SORT', p, minPrice));
    return (await Promise.all(pages)).flat();
  }

  // ───────────── 상세(판매자 정보) ─────────────
  async function detailBunjang(pid) {
    const d = JSON.parse(await fetchText(`https://api.bunjang.co.kr/api/pms/v1/products/${pid}/detail/web`)).data;
    const shop = d.shop || {};
    return {
      description: g(g(d, 'product', {}), 'description', ''),
      seller: {
        name: shop.name ?? null, join_date: shop.joinDate ?? null,
        reviews: shop.reviewCount ?? null, rating: shop.reviewRating ?? null,
        sales: shop.salesCount ?? null, official: !!shop.isOfficialSeller,
        products: d.shopProductCount ?? null,
        meet: (d.product?.trade || {}).inPerson ?? null,
      },
    };
  }

  async function detailJoongna(seq) {
    const p = rscPayload(await fetchText(`https://web.joongna.com/product/${seq}`));
    let i = p.indexOf('"productSeq":' + String(seq));
    if (i < 0) i = p.indexOf(`"productSeq":"${seq}"`);
    let obj = {};
    if (i >= 0) [obj] = rawDecode(p, p.lastIndexOf('{', i));
    const m = pyRe('"aggregateRating":\\{[^}]*"ratingValue":([\\d.]+),"reviewCount":(\\d+)').exec(p);
    return {
      description: g(obj, 'productDescription', ''),
      seller: {
        name: obj.nickName ?? null,
        reviews: m ? parseInt(m[2], 10) : 0,
        rating: m ? pyFloat(m[1]) : 0,
        safe_pay: obj.isSafePayment ?? null,
        meet: (obj.tradeType || {}).isMeet ?? null,
      },
    };
  }

  async function detailDaangn(href) {
    const html = await fetchText('https://www.daangn.com' + href);
    const j = html.indexOf('"seller":{"id"');
    let seller = {};
    if (j >= 0) {
      const [o] = rawDecode(html, j + 9);
      seller = { name: o.nickname ?? null, manner: o.score ?? null, articles: (o.articles || []).length };
    }
    const c = pyRe('"content":("(?:[^"\\\\]|\\\\.)*")').exec(html);
    return { description: c ? JSON.parse(c[1]) : '', seller };
  }

  const SITES = { daangn: searchDaangn, bunjang: searchBunjang, joongna: searchJoongna };
  // 당근 웹은 정렬·다음 페이지를 지원하지 않아 표본 검색만 한다
  const CHEAP = { bunjang: cheapBunjang, joongna: cheapJoongna };
  const DETAILS = { daangn: detailDaangn, bunjang: detailBunjang, joongna: detailJoongna };

  const cache = new Map();
  /** 상세 결과를 10분 동안 기억한다. */
  async function getDetail(site, key) {
    const ck = `${site}\u0000${key}`;
    const hit = cache.get(ck);
    if (hit && Date.now() - hit[0] < 600000) return hit[1];
    const d = await DETAILS[site](key);
    cache.set(ck, [Date.now(), d]);
    return d;
  }

  return {
    SITES, CHEAP, DETAILS, getDetail,
    bunjangPage, searchBunjang, cheapBunjang, searchDaangn, searchDaangnIn, setDaangnRegions, findDaangnRegions, joongnaPage, searchJoongna, cheapJoongna,
    detailBunjang, detailJoongna, detailDaangn,
  };
}
