// 앱 안에서 검색·검증을 직접 처리한다 (파이썬 서버 app.py 의 /api/search, /api/check 역할).
// 화면(index.html)은 window.UsedDealsApp 이 있으면 서버 대신 이것을 부른다.
import { Capacitor, CapacitorHttp } from '@capacitor/core';
import { analyze, checkOne, createSites, capacitorFetchText, BUYING_WORDS, toInt } from '../../used-deals-js/src/index.js';

// 폰 앱 안이면 안드로이드 네이티브 HTTP(CORS 제한 없음), 아니면 브라우저 fetch
const sites = createSites(Capacitor.isNativePlatform() ? capacitorFetchText(CapacitorHttp) : undefined);

function errText(e) {
  return e && e.message ? e.message : String(e);
}

/** /api/search 와 같은 입력(q, sites, exclude, min, max, sold, strict)을 받는다. */
export async function search(qs) {
  const q = String(qs.q ?? '').trim();
  if (!q) throw new Error('검색어를 입력하세요');
  const siteList = String(qs.sites ?? 'daangn,bunjang,joongna').split(',').filter(Boolean);
  const exclude = qs.exclude === undefined ? BUYING_WORDS : String(qs.exclude).split(',').map((w) => w.trim());
  // 당근 '내 동네' (화면이 JSON 글자로 보냄). 없으면 전국 검색
  let regions = [];
  try { regions = qs.regions ? JSON.parse(qs.regions) : []; } catch { regions = []; }
  sites.setDaangnRegions(regions);
  return analyze(q, {
    sites: siteList,
    exclude,
    minPrice: toInt(qs.min ?? ''),
    maxPrice: toInt(qs.max ?? ''),
    includeSold: qs.sold === '1',
    strict: (qs.strict ?? '1') === '1',
  }, sites);
}

/** /api/check 와 같은 입력(site, key, title, ratio, tag, price, reliable)을 받는다. */
export async function check(qs) {
  if (!(qs.site in sites.DETAILS) || !qs.key) throw new Error('site/key 필요');
  try {
    return await checkOne({
      site: qs.site, key: qs.key, title: qs.title ?? '', ratio: Number(qs.ratio ?? '1'),
      tag: qs.tag ?? '', price: qs.price ?? '', reliable: (qs.reliable ?? '1') === '1',
    }, sites);
  } catch (e) {
    throw new Error(`상세 조회 실패: ${errText(e)}`);
  }
}

/** 동네 이름으로 당근 동네 후보 찾기 (전국) */
export async function findRegions(keyword) {
  try {
    return await sites.findDaangnRegions(keyword);
  } catch (e) {
    throw new Error(`동네 찾기 실패: ${errText(e)}`);
  }
}

globalThis.UsedDealsApp = { search, check, findRegions, native: Capacitor.isNativePlatform() };
