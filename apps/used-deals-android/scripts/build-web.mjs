// www/ 를 만든다: ../used-deals/index.html 화면 + src/app.js 묶음(app.js)
// 화면 원본은 하나만 두고(파이썬판과 같이 씀) 여기서 복사해 앱용 한 줄만 더한다.
import { build } from 'esbuild';
import { mkdirSync, readFileSync, writeFileSync, rmSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(dirname(fileURLToPath(import.meta.url)));
const out = join(here, 'www');
rmSync(out, { recursive: true, force: true });
mkdirSync(out, { recursive: true });

await build({
  entryPoints: [join(here, 'src/app.js')],
  bundle: true,
  format: 'iife',
  target: ['chrome89'],
  outfile: join(out, 'app.js'),
  charset: 'utf8',
  logLevel: 'warning',
});

let html = readFileSync(join(here, '../used-deals/index.html'), 'utf8');
// 화면 스크립트(<script> 한 개, src 없음) 바로 앞에 앱 묶음을 넣는다 (window.UsedDealsApp 준비)
const at = html.indexOf('<script>');
if (at < 0 || html.indexOf('<script>', at + 1) >= 0) throw new Error('index.html 구조가 바뀌어 app.js 를 넣을 자리를 못 찾았습니다');
html = html.slice(0, at) + '<script src="app.js"></script>\n' + html.slice(at);
// 앱 안에는 웹앱 설치 파일이 필요 없다
html = html.replace(/<link rel="manifest"[^>]*>\n?/, '');
writeFileSync(join(out, 'index.html'), html);
console.log('www/ 준비 완료');
