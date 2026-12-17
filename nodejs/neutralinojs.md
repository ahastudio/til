# Neutralinojs

> Build lightweight cross-platform desktop apps with JavaScript, HTML, and CSS

<https://neutralino.js.org/>

<https://github.com/neutralinojs/neutralinojs>

HN 토론: <https://news.ycombinator.com/item?id=35711013> (115점, 73개 댓글)

GN 토론: <https://news.hada.io/topic?id=2046>

## 소개

Neutralinojs는 JavaScript, HTML, CSS로 데스크톱 앱을 만드는 프레임워크다.
프로젝트는 Electron과 NW.js의 대안을 내세운다.
두 프레임워크는 Chromium과 Node.js를 앱에 함께 묶어서
단순한 앱도 프레임워크가 앱 소스보다 커진다는 것이 프로젝트의 문제 제기다.
Neutralinojs는 Chromium을 넣지 않고
운영체제에 있는 웹 브라우저 라이브러리 (Linux에서는 gtk-webkit2)를 쓴다.

핵심 구조는 두 가지다.
네이티브 작업은 보안 WebSocket 연결로 처리하고,
웹 콘텐츠는 내장된 정적 웹 서버가 내보낸다.
개발자에게는 내장 JavaScript 클라이언트 라이브러리가 제공된다.
프로젝트는 압축하지 않은 단순한 앱이 약 2MB, 압축하면 약 0.5MB라고 말한다.
Linux, Windows, macOS, 웹, Chrome에서 동작하고, Angular,
React, Svelte, Vue 같은 프런트엔드 프레임워크를 쓸 수 있다.
다른 언어로 쓴 백엔드는 확장 IPC로 붙이고,
소스 파일의 일부로 쓰려면 자식 프로세스 IPC를 쓴다.

### 설치와 빌드

설치는 `npm install -g @neutralinojs/neu`로 CLI를 받는 것으로 시작한다.
`neu build`는 한 번에 모든 지원 플랫폼의 바이너리를 `dist` 디렉터리에 만든다.
산출물은 Linux(x64, armhf, arm64), macOS(x64, universal, arm64),
Windows(x64) 바이너리와 모든 플랫폼이 공유하는 `resources.neu` 파일이다.
`resources.neu`는 ASAR 아카이브여서 npm의 asar 도구로 풀 수 있다.
배포 방법은 휴대용 zip, 독립 설치 파일, 네트워크 기반의 작은 설치 파일이다.

### 실행 모드

앱은 네 가지 모드로 실행할 수 있다.
`window`가 기본값이며 운영체제의 네이티브 창에서 앱을 연다.
`browser`는 사용자의 기본 브라우저에서 앱을
열어 웹 앱이 운영체제 기능에 접근하게 한다.
`cloud`는 프로세스를 백그라운드 서버로 돌려 앱을 공용 네트워크에 노출하며,
문서는 휴대폰으로 컴퓨터를 제어하는 웹 앱을 예로 든다.
`chrome`은 Chrome 애플리케이션으로 실행한다.

### 최신 릴리스

GitHub의 최신 릴리스는 2026-11-30의 v6.11.0이다.
`tryFallbackModes` 설정을 켜면 window 모드 실행이 실패했을 때 window,
chrome, browser 순으로 다시 시도한다.
`logging.format` 설정으로 로그 형식을 바꿀 수 있고,
`filesystem.getOpenedFiles()`가 새로 추가되었다.
저장소는 C로 분류되며 2018년에 시작되었고, 핵심은 MIT 라이선스다.
프로젝트는 v3.0 출시 때 새 기능을 소개하는 영상을 공개했다.[^v3]

## 분석

### 브라우저 엔진을 가져오지 않는 설계

프로젝트가 크기와 의존성을 줄이는 방법은 렌더링 엔진을 빼는 것이다.
Chromium을 묶는 프레임워크는 모든 사용자에게 같은 엔진을 보장하는 대신 앱 크기를
늘리고, Neutralinojs는 반대로 크기를 얻는 대신 엔진을 운영체제에 맡긴다.
2MB 안팎의 크기와 컴파일러가 필요 없다는 장점은 모두 이 선택에서 나온다.
GeekNews의 iolothebard는 이것이 예전의
앱스프레소와 같은 방식이라고 짚었다.[^iolothebard]
이 토론의 올린이 xguru는 당시 Windows에서 IE에 의존하는
호환성 문제가 있었지만 Edge가 Chromium 기반으로
옮겨 가면 Electron보다 가볍게 쓰기 좋아질 것이라고 썼다.[^xguru]

### 모드가 만드는 적용 범위

네 가지 모드는 같은 앱을 창, 브라우저, 서버, Chrome 앱으로 돌리게 한다.
`browser` 모드와 `cloud` 모드는 데스크톱 프레임워크를 로컬 웹 앱의
네이티브 브리지, 또는 가벼운 메시지 브로커로 바꾼다.
v6.11.0의 `tryFallbackModes`는 같은 구조를 실패 처리에 이용한 것으로, WebView2가
없는 Windows에서 앱이 멈추는 대신 브라우저 모드로 계속 실행될 수 있다.

### 언어 중립적인 확장 방식

백엔드는 확장 IPC로 어떤 언어로든 붙이고,
프레임워크 자체를 자식 프로세스로 쓸 수도 있다.
Electron처럼 Node.js 런타임이 앱에 들어가지 않으므로
네이티브 쪽 코드는 개발자가 고른 언어로 별도 프로세스에서 돈다.
프런트엔드는 웹 기술이고
네이티브는 프로세스 간 통신이라는 분리가 구조의 특징이다.

## 비평

### 엔진 차이의 비용은 다루지 않는다

운영체제의 웹 뷰를 쓰면 Linux의 gtk-webkit2,
Windows의 WebView2처럼 플랫폼마다 렌더링 엔진과 버전이 달라진다.
홈페이지는 크기와 의존성의 이점을 길게 설명하지만, 이 차이 때문에
같은 앱이 플랫폼마다 다르게 보이거나 동작할 수 있다는 점은 말하지 않는다.
`tryFallbackModes`가 WebView2 부재를 예로
드는 것은 이 위험이 실제로 있다는 뜻이다.
HN 토론에서 whywhywhywhy는 Chrome 하나로만 테스트하는 데 익숙한 개발자가 많아서
다른 엔진 지원이 큰 부담이라고 말했다.[^whywhywhywhy]
meandmycode는 웹 개발자는 이미 이 문제를 겪고 있고
요즘 브라우저는 서로 훨씬 비슷하다고 반박했다.[^meandmycode]
flak48은 엔진을 앱에 묶지 않으면 엔진 버그가 발견될 때마다 사용자에게
새 바이너리를 배포해야 해서 영향이 더 크다고 짚었다.[^flak48]

### 크기 수치의 조건

“2MB”와 “0.5MB”는 단순한 앱의 크기이고,
어떤 앱을 어떤 플랫폼에서 어떻게 측정했는지는 홈페이지에 없다.
운영체제의 웹 뷰는 앱 바깥에 있으므로 앱 크기에는 들어가지 않지만
사용자의 컴퓨터에는 존재해야 한다.
비교 대상이 되는 Electron 앱의 크기도 수치로
제시되지 않아 비교는 질적인 설명에 머문다.

### Node.js 생태계와 Windows 설정

Node.js 모듈을 쓸 수 없다는 점은 HN 토론에서 반복해서 나온 약점이다.
iansinnott는 Neutralino가 유망해 보였지만 node 모듈을
지원하지 않아 기존 생태계를 쓸 수 없다는 이유로 접었다고 썼다.[^iansinnott]
lf-non은 확장을 어떤 언어로든 써서 WebSocket으로 앱과 통신하면
되므로 치명적이지 않다고 답했다.[^lf-non]
schemescape는 첫 앱 튜토리얼이 Windows에서 흰 화면이
나오면 관리자 권한으로 명령을 실행해 UWP의 localhost 접근 제한을 풀라고
안내하는 점이 마음에 걸린다고 했다.[^schemescape]

### cloud 모드의 위험

`cloud` 모드는 프레임워크를 공용 네트워크에 노출하는 구성이다.
문서는 `nativeBlockList`와 `nativeAllowList`로
위험한 네이티브 작업을 막거나 허용하라고 경고하고,
관리자 권한으로 시작하면 웹 앱도 같은 권한을 가진다고 적는다.
파일 조작과 명령 실행을 노출하는 API가 있는
프레임워크에서는 이 설정을 빠뜨린 배포의 피해가 크다.

### 공식 바이너리의 범위

배포 문서는 공식 사전 빌드 바이너리가 x64와 armhf, arm64의 Linux 계열뿐이라고
밝히고 다른 구조는 소스에서 직접 빌드하라고 안내한다.
또한 사전 빌드 바이너리를 쓰기 전에 보안 정책을 확인하라고 적는다.
무엇을 확인해야 하는지는 홈페이지에서 알 수 없다.

## 인사이트

### 선택 기준은 렌더링 일관성이다

작은 크기와 낮은 의존성이 우선인 도구, 사내 유틸리티,
설치 파일이 작아야 하는 앱에는 Neutralinojs의 구조가 맞는다.
화면이 모든 플랫폼에서 픽셀 단위로 같아야 하거나 최신 웹 기능에
의존하는 앱은 엔진을 묶는 방식이 안전하다.
결정은 대상 플랫폼의 웹 뷰에서 앱을 먼저 돌려 보고 내리는 편이 좋다.

### 네이티브 API 노출 범위를 설정으로 줄인다

`cloud`나 `browser` 모드로 배포하는 앱은 `nativeAllowList`에
필요한 함수만 적는 방식이 기본이 되어야 한다.
데스크톱 앱 전체를 허용 목록 없이 배포하는 것은 웹 페이지가
파일과 명령 실행에 닿게 두는 것과 같다.

### 확장 IPC는 언어 선택을 분리한다

프런트엔드 팀이 JavaScript로 화면을 만들고
네이티브 팀이 Rust나 Go로 확장을 짜는 구성이 가능하다.
이때 둘 사이의 계약은 IPC 메시지 형식이므로,
앱 전체의 호환성은 그 형식을 문서화하고 테스트하는 데 달려 있다.

---

[^v3]: [Neutralinojs v3.0 release and upcoming features - YouTube](https://www.youtube.com/watch?v=h_0Mmcx5C_M)

[^whywhywhywhy]: <https://news.ycombinator.com/item?id=35712032>

[^meandmycode]: <https://news.ycombinator.com/item?id=35712151>

[^flak48]: <https://news.ycombinator.com/item?id=35712845>

[^iansinnott]: <https://news.ycombinator.com/item?id=35711972>

[^lf-non]: <https://news.ycombinator.com/item?id=35712726>

[^schemescape]: <https://news.ycombinator.com/item?id=35714919>

[^iolothebard]: <https://news.hada.io/topic?id=2046#cid1751>

[^xguru]: <https://news.hada.io/topic?id=2046#cid1748>
