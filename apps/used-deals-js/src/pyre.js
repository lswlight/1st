// 파이썬과 똑같이 동작하게 하는 작은 도우미 모음.
// - pyRe: 파이썬 정규식(re 모듈) 문법을 자바스크립트 RegExp로 바꾼다.
//   파이썬은 \b \d \s \w 를 유니코드(한글 포함) 기준으로, '.'은 줄바꿈만 빼고, '$'는
//   "끝 또는 마지막 줄바꿈 앞"으로 해석한다. 자바스크립트는 기본이 달라서 그대로 쓰면
//   '디엠dm주' 같은 문장에서 결과가 달라진다. 그래서 같은 뜻이 되도록 풀어서 바꾼다.
// - pyRound / pyFixed: 파이썬 round()와 f"{x:.1f}"(반올림할 때 짝수 쪽으로) 흉내.
// - cpLen / cpSlice: 파이썬 문자열 길이·자르기(코드포인트 기준) 흉내.
// - rawDecode: 파이썬 json.JSONDecoder().raw_decode(s, idx) 흉내.

const PY_WS = '\\t\\n\\x0b\\x0c\\r\\x1c-\\x20\\x85\\xa0\\u1680\\u2000-\\u200a\\u2028\\u2029\\u202f\\u205f\\u3000';
const PY_W = '\\p{L}\\p{N}_';
const WORD_BOUNDARY = `(?:(?<=[${PY_W}])(?![${PY_W}])|(?<![${PY_W}])(?=[${PY_W}]))`;

export function translatePy(src) {
  let out = '';
  let i = 0;
  let inClass = false;
  while (i < src.length) {
    const c = src[i];
    if (!inClass && src.startsWith('[\\s\\S]', i)) {
      out += '[^]';
      i += 6;
      continue;
    }
    if (c === '\\') {
      const n = src[i + 1];
      i += 2;
      switch (n) {
        case 'd': out += '\\p{Nd}'; break;
        case 'D': out += '\\P{Nd}'; break;
        case 's': out += inClass ? PY_WS : `[${PY_WS}]`; break;
        case 'S': out += inClass ? '\\S' : `[^${PY_WS}]`; break;
        case 'w': out += inClass ? PY_W : `[${PY_W}]`; break;
        case 'W': out += inClass ? '\\W' : `[^${PY_W}]`; break;
        case 'b': out += inClass ? '\\x08' : WORD_BOUNDARY; break;
        case 'A': out += '^'; break;
        case 'Z': out += '$'; break;
        default: out += '\\' + n;
      }
      continue;
    }
    if (inClass) {
      if (c === ']') inClass = false;
      out += c;
      i += 1;
      continue;
    }
    if (c === '[') {
      inClass = true;
      out += c;
      i += 1;
      if (src[i] === '^') { out += '^'; i += 1; }
      if (src[i] === ']') { out += '\\]'; i += 1; }
      continue;
    }
    if (c === '.') { out += '[^\\n]'; i += 1; continue; }
    if (c === '$') { out += '(?=\\n?$)'; i += 1; continue; }
    out += c;
    i += 1;
  }
  return out;
}

/** 파이썬 정규식 문자열 → RegExp. ignoreCase=true 는 re.I 에 해당. global=true 는 finditer/findall 용. */
export function pyRe(src, { ignoreCase = false, global = false } = {}) {
  return new RegExp(translatePy(src), 'u' + (ignoreCase ? 'i' : '') + (global ? 'g' : ''));
}

/** re.escape 에 해당 (u 플래그에서 허용되는 문자만 이스케이프). */
export function reEscape(s) {
  return s.replace(/[\\^$.*+?()[\]{}|/]/g, '\\$&');
}

/** 파이썬 str.isdigit() 에 가까운 판단 (유니코드 숫자). */
export function isDigitStr(s) {
  return s.length > 0 && /^\p{Nd}+$/u.test(s);
}

/** 파이썬 str.split() (인자 없이): 공백 기준으로 나누고 빈 조각은 버린다. */
export function pySplit(s) {
  return s.split(pyRe('\\s+')).filter((x) => x !== '');
}

/** 파이썬 str.strip() */
export function pyStrip(s) {
  return s.replace(pyRe('^\\s+'), '').replace(new RegExp(`[${PY_WS}]+$`, 'u'), '');
}

export function cpLen(s) {
  let n = 0;
  for (const _ of s) n += 1; // eslint-disable-line no-unused-vars
  return n;
}

export function cpSlice(s, start, end) {
  return Array.from(s).slice(start, end).join('');
}

function isExactTie(absX, nd) {
  const s = absX.toFixed(Math.min(100, nd + 30));
  const frac = s.split('.')[1] || '';
  return /^50*$/.test(frac.slice(nd));
}

/** 파이썬 f"{x:.{nd}f}" 와 같은 문자열 (정확히 가운데면 짝수 쪽으로). */
export function pyFixed(x, nd) {
  if (!Number.isFinite(x)) return String(x);
  const neg = x < 0 || Object.is(x, -0);
  const ax = Math.abs(x);
  let s = ax.toFixed(nd); // 가운데면 큰 쪽으로 올림
  if (isExactTie(ax, nd)) {
    const digits = s.replace('.', '');
    const last = Number(digits[digits.length - 1]);
    if (last % 2 === 1) {
      const dec = (BigInt(digits) - 1n).toString().padStart(nd + 1, '0');
      s = nd ? `${dec.slice(0, dec.length - nd)}.${dec.slice(dec.length - nd)}` : dec;
    }
  }
  return (neg ? '-' : '') + s;
}

/** 파이썬 round(x) / round(x, nd) */
export function pyRound(x, nd) {
  if (!Number.isFinite(x)) return x;
  if (nd === undefined || nd === 0) {
    const f = Math.floor(x);
    const diff = x - f;
    let r;
    if (diff > 0.5) r = f + 1;
    else if (diff < 0.5) r = f;
    else r = f % 2 === 0 ? f : f + 1;
    return r === 0 ? 0 : r; // -0 없애기
  }
  const v = Number(pyFixed(x, nd));
  return v === 0 ? 0 : v;
}

/** 파이썬 statistics.median (정렬된 배열이 아니어도 됨) */
export function median(values) {
  const a = [...values].sort((x, y) => x - y);
  const n = a.length;
  if (!n) throw new Error('no median for empty data');
  const h = Math.floor(n / 2);
  return n % 2 ? a[h] : (a[h - 1] + a[h]) / 2;
}

/**
 * 파이썬 json.JSONDecoder().raw_decode(s, idx) 흉내.
 * s[idx] 에서 시작하는 JSON 값 하나를 읽고 [값, 끝 위치] 를 돌려준다.
 */
export function rawDecode(s, idx) {
  const end = scanValue(s, idx);
  return [JSON.parse(s.slice(idx, end)), end];
}

function scanString(s, i) {
  // s[i] === '"'
  i += 1;
  while (i < s.length) {
    const c = s[i];
    if (c === '\\') { i += 2; continue; }
    if (c === '"') return i + 1;
    i += 1;
  }
  throw new SyntaxError('Unterminated string starting at ' + i);
}

function scanValue(s, i) {
  const c = s[i];
  if (c === '"') return scanString(s, i);
  if (c === '{' || c === '[') {
    let depth = 0;
    while (i < s.length) {
      const ch = s[i];
      if (ch === '"') { i = scanString(s, i); continue; }
      if (ch === '{' || ch === '[') depth += 1;
      else if (ch === '}' || ch === ']') {
        depth -= 1;
        if (depth === 0) return i + 1;
      }
      i += 1;
    }
    throw new SyntaxError('Unterminated JSON value');
  }
  const m = /^(?:-?(?:0|[1-9]\d*)(?:\.\d+)?(?:[eE][+-]?\d+)?|true|false|null)/.exec(s.slice(i, i + 400));
  if (!m) throw new SyntaxError('Expecting value at ' + i);
  return i + m[0].length;
}

/** 파이썬 urllib.parse.quote (safe='/') */
export function pyQuote(s, safe = '/') {
  let out = encodeURIComponent(String(s)).replace(/[!'()*]/g, (ch) => '%' + ch.charCodeAt(0).toString(16).toUpperCase());
  for (const ch of safe) {
    const enc = '%' + ch.charCodeAt(0).toString(16).toUpperCase().padStart(2, '0');
    out = out.split(enc).join(ch);
  }
  return out;
}

/** 파이썬 urllib.parse.urlencode (dict 순서 유지, quote_plus) */
export function pyUrlencode(params) {
  return Object.entries(params)
    .map(([k, v]) => `${pyQuote(k, '').replace(/%20/g, '+')}=${pyQuote(String(v), '').replace(/%20/g, '+')}`)
    .join('&');
}
