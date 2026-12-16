# used-deals-android — 중고 최저가 찾기 안드로이드 앱 (Capacitor)

당근·번개장터·중고나라를 한 번에 검색하는 화면을 **폰 앱**으로 묶은 것입니다.
파이썬 서버 없이 폰 안에서 검색·시세·사기 가능성 1차 검증까지 합니다.

## 구조 (무엇이 어디에 있나)

| 위치 | 내용 |
|---|---|
| `../used-deals/index.html` | 화면 원본 (파이썬판과 같이 씀). 앱 안에서는 서버 `/api` 대신 `window.UsedDealsApp` 을 부름 |
| `../used-deals-js/` | 계산 코드 (사기 검증·검색 후처리·사이트 응답 읽기) |
| `src/app.js` | 앱 안의 검색·검증 처리. 파이썬 `/api/search`, `/api/check` 와 같은 일 |
| `scripts/build-web.mjs` | `www/` 를 만듦: 화면 복사 + `app.js` 묶기 (esbuild) |
| `android/` | Capacitor 가 만든 안드로이드 프로젝트 |
| `test/` | 앱 묶음이 화면과 제대로 이어지는지 확인하는 테스트 (가짜 응답) |
| `../../.github/workflows/used-deals-apk.yml` | GitHub 에서 APK 를 빌드하는 작업 |

### 사이트 접속 방법

폰 앱의 화면(WebView)에서 다른 사이트를 `fetch` 로 부르면 CORS(다른 사이트 접속 제한)에 막힙니다.
그래서 앱 안에서는 **안드로이드 네이티브 HTTP**(`CapacitorHttp`)로 접속합니다.

- `used-deals-js/src/sites.js` 의 `capacitorFetchText(CapacitorHttp)` 가 그 접속 함수입니다.
- `createSites()` 를 그냥 부르면 앱 안에서는 자동으로 네이티브 HTTP, 그 밖에서는 `fetch` 를 씁니다.
- 동시에 6개까지만 접속합니다 (파이썬판 상세 조회 동시 6개와 같게, 사이트 차단 예방).

## APK 만들기

### 방법 1. GitHub 에서 (권장, PC 설치 필요 없음)

1. 이 폴더나 `used-deals-js` 를 바꿔 push 하면 자동으로 빌드됩니다.
   직접 돌리려면 저장소 **Actions → 중고 최저가 안드로이드 APK → Run workflow**.
2. 빌드가 끝나면 같은 브랜치의 `dist/used-deals-debug.apk` 에 APK 가 올라갑니다 (실행 화면 아래 **Artifacts → used-deals-debug-apk** 에도 있음).
3. 폰으로 옮겨 설치 (설정에서 "출처를 알 수 없는 앱 설치" 허용 필요).

### 방법 2. 내 PC 에서

필요한 것: Node 24 이상, JDK 21, Android SDK (Android Studio 설치 시 같이 깔림).

```
npm ci
npm run apk        # = 화면 묶기 → cap sync → gradlew assembleDebug
```

결과: `android/app/build/outputs/apk/debug/app-debug.apk`

### 테스트

```
npm run build:web && npm test        # 앱 묶음 테스트 6개
cd ../used-deals-js && npm test      # 계산 코드 테스트 53개
```

## 아직 확인 못 한 것

- **실제 사이트 접속과 실제 폰 실행.** 작업한 곳에서 세 사이트와 안드로이드 SDK 다운로드(dl.google.com)가 막혀 있어,
  사이트 응답은 가짜 응답으로만, APK 빌드는 GitHub Actions 에 맡겼습니다.
- 서명은 디버그 키입니다 (설치·테스트용). 플레이 스토어에 올리려면 따로 서명 키가 필요합니다.
