# Oxc: JavaScript Oxidation Compiler

<https://oxc.rs/>

<https://github.com/oxc-project/oxc>

HN 토론: <https://news.ycombinator.com/item?id=47117459> (248점, 139개 댓글)

## 소개

Oxc는 Rust로 쓴 고성능 JavaScript 도구 모음이다.
사이트는 자신을 현대 JavaScript 도구의 기반이라고 소개하고, 린터,
포매터, 파서, 변환기, 리졸버, 미니파이어를 한 묶음으로 내놓는다.
저장소는 2023년 2월 9일에 만들어졌고 MIT 라이선스다.
2026년 12월 6일 기준 별은 23,794개, fork는 1,510개이며 열린 이슈는 1,293개다.
사이트 하단에는 VoidZero Inc.와 Oxc 기여자들의
저작권이 적혀 있고 스폰서와 후원자 명단이 있다.
사이트 상단에는 tsrs를 이용한 더 빠른 타입 인식 린팅 발표 배너가 걸려 있다.
tsrs는 [tsrs](../typescript/tsrs.md)에서 다룬다.

### 도구 구성

사이트가 내세우는 도구와 수치는 다음과 같다.

| 도구          | 설명                       | 사이트가 말하는 특징                                                                           |
| ------------- | -------------------------- | ---------------------------------------------------------------------------------------------- |
| Oxlint        | ESLint 호환 린터           | ESLint보다 50~100배 빠름, 800개 이상의 규칙, tsgo 기반 타입 인식 린팅, ESLint JS 플러그인 지원 |
| Oxfmt         | Prettier 호환 포매터(베타) | Prettier보다 30배, Biome보다 3배 빠름, Tailwind 클래스 정렬                                    |
| oxc-parser    | 파서                       | SWC보다 3배 빠름, `.js(x)`와 `.ts(x)` 파싱, Test262 stage4 전부 통과                           |
| oxc-transform | 변환기                     | TypeScript와 JSX, ES2015로의 구문 낮추기, Isolated Declarations DTS 출력, React Fast Refresh   |
| oxc-resolver  | 리졸버                     | Node.js 호환 CJS와 ESM 해석, enhanced-resolve보다 28배 빠름                                    |
| oxc-minify    | 미니파이어(알파)           | 죽은 코드 제거, 구문 단축과 공백 제거, 변수 이름 줄이기                                        |

파서 벤치마크는 MacBook Pro M3 Max에서 typescript.js를 파싱한 값이다.
Oxc가 26.3 ms, SWC가 84.1 ms, Biome가 130.1 ms다.
내비게이션에는 이 밖에 TypeScript Runner와 Type Checker도 도구로 올라 있다.
페이지 맨 위에는 LLM을 위한 `llms.txt`와
전체 문서 묶음 `llms-full.txt` 안내가 있다.

## 분석

### 도구를 하나의 파서 위에 쌓는 구조다

린터, 포매터, 변환기, 미니파이어가 같은
컴파일러 기반에서 나온다는 점이 핵심이다.
각 도구가 따로 코드를 파싱하는 대신 한 번 만든 구문 트리를 공유할 수 있고,
그 덕에 한 도구의 개선이 다른 도구의 속도로 이어진다.
이는 JavaScript 도구 체인에서 Rust 이동이 낱개 도구가
아니라 공통 기반을 바꾸는 방식으로 일어난다는 뜻이다.
이 흐름은
[웹 개발 도구의 Rust 이동](../rust/everything-moving-to-rust.md)에서도 다룬다.

### 호환성을 앞세워 이동 비용을 낮춘다

Oxlint는 ESLint 호환, Oxfmt는 Prettier 호환이라는 이름을 달았다.
기존 설정과 규칙을 그대로 쓸 수 있다는 약속이 이동 비용을 낮추는 전략이다.
ESLint JS 플러그인 지원은 이 전략의 핵심 부분으로,
플러그인 생태계가 가장 큰 장벽이기 때문이다.
이 장벽은
[ESLint를 Rust로 다시 쓰지 않는 이유](why-not-rewrite-eslint-in-rust.md)에서
ESLint 쪽 논거로 나온다.

### 성능 수치가 마케팅의 중심이다

첫 화면은 배수로 가득하다.
50~100배, 30배, 3배, 28배는 모두 비교 대상을
밝힌 숫자이지만 조건은 도구마다 다르다.
수치가 관심을 끄는 방식이라는 점은 사이트 구조에서 분명하다.

## 비평

### 배수의 조건이 사이트에서 갈린다

파서 벤치마크만 측정 환경과 파일이 적혀 있고 나머지 배수는 조건이 보이지 않는다.
50~100배라는 범위는 폭이 두 배인데 어떤 코드베이스에서
어떤 설정으로 재었는지가 첫 화면에는 없다.
배수 자체는 ESLint, Prettier, SWC,
enhanced-resolve처럼 서로 다른 도구와의 비교여서 한 번에 묶어 읽기 어렵다.

HN의 philippta는 도구의 마지막 밀리초까지 줄이는 사람들이 브라우저로
보내는 코드의 성능에는 신경을 덜 쓴다는 점이 놀랍다고 적었다.[^philippta]
wiseowise는 도구 성능을 줄이는 사람과 느린 코드를 내보내는 사람이 같지 않다고
답했고,[^wiseowise] TheAlexLichter는 런타임 성능은
측정과 최적화가 까다롭다고 말했다.[^TheAlexLichter]
사이트의 배수가 모두 도구 자신의 실행 속도에 관한 것이라는 점을 짚은 반응이다.

### 타입 인식 린팅의 기반 표기가 다르다

첫 화면 본문은 타입 인식 린팅이 tsgo 기반이라고 적는데,
같은 화면의 상단 배너는 tsrs를 이용한 더 빠른 타입 인식 린팅 발표를 알린다.
두 문구가 가리키는 구현이 같은 것인지 바뀌는
중인지는 화면만으로는 구별되지 않는다.

### 호환의 범위가 숫자로만 제시된다

800개 이상의 규칙이라는 문구는 ESLint 규칙 가운데 얼마를 덮는지 말하지 않는다.
사이트가 별도의 호환성 페이지를 링크하지만 첫 화면은 규칙 수만 앞세운다.
포매터는 베타이고 미니파이어는 알파라는
성숙도 표시가 도구 이름 옆에 작게만 있다.

### 열린 이슈가 1,293개다

사용자가 많은 프로젝트가 이슈를 쌓는 것은 흔한 일이지만,
성능과 호환의 약속이 큰 만큼 이슈의 성격이 약속의 현실과 가까운지가 중요하다.
이 숫자만으로는 이슈의 종류나 해결 속도를 알 수 없다.

HN의 latchkey는 저장할 때마다 포맷하는 작업 방식에서 입력 도중의 어정쩡한 상태를
Oxc 쪽 도구가 이상하게 바꾸는 일이 있어 Biome이 더 낫다고 썼다.[^latchkey]
이에 AbuAssar는 Oxc 포매터가 아직 알파라고 답했다.[^AbuAssar]
Grom_PE는 인자 없이 oxfmt를 실행하면 현재 디렉터리 아래의 모든 `.js`와
`.ts` 파일을 조용히 다시 포맷해서 소중한 파일이 망가졌다고 경고했다.[^Grom_PE]
tomashubelbauer와 Sammi는 도구가 요청받은 일을 한 것이고
버전 관리가 있어야 한다고 답했다.[^tomashubelbauer][^Sammi]
안전한 기본값과 되돌리는 방법은 도구가 사용자의 기대를 어떻게 정하느냐의 문제다.

## 인사이트

### 도구 체인의 경쟁은 속도에서 호환성과 통합으로 옮겨 간다

속도 수치는 이미 충분히 높아서 새 도구가 모두 앞세우고,
차별화는 어느 도구와 호환되는지와 한 묶음으로 쓸 수 있는지로 옮겨 간다.
Oxc가 린터, 포매터, 변환기를 한 도메인으로 묶는 것은 이 이동을 반영한다.

### 기반 컴파일러의 소유가 도구의 방향을 정한다

VoidZero와 Oxc 기여자들이 이 기반을 맡고
있다는 점은 도구의 로드맵이 한 조직의 선택에 영향을 받는다는 뜻이다.
Cloudflare와 VoidZero의 관계는
[VoidZero가 Cloudflare에 합류](voidzero-joins-cloudflare.md)에서 다룬다.
공통 기반이 효율을 주는 만큼 그 기반의 지배 구조가 사용자에게 중요해진다.

HN의 pier25는 VoidZero의 모든 프로젝트가 멋지지만 어떻게 수익을 낼지 궁금하다고
했고,[^pier25] rk06은 Vite Plus로 수익화할 것이라고 답했다.[^rk06]
vivzkestrel은 Biome이 린트와 포맷과 정렬을 혼자 하는데
왜 세 개의 라이브러리가 필요하냐고 물었다.[^vivzkestrel]
한 도구로 묶느냐, 기반을 공유하되 도구를 나누느냐는 사용자가 마주하는 선택이다.

### 에이전트 시대의 검사 비용이 도구의 용도를 바꾼다

빠른 린트가 사람보다 에이전트의 반복에 더 큰 가치를 준다는 논의가 있다.
사이트가 LLM용 문서 번들을 맨 위에 안내하는 것도 이 방향의 신호다.
도구의 사용자가 사람에서 에이전트로
넓어지면 속도와 문서의 형식이 선택 기준이 된다. 

---

[^philippta]: <https://news.ycombinator.com/item?id=47120090>

[^wiseowise]: <https://news.ycombinator.com/item?id=47120380>

[^TheAlexLichter]: <https://news.ycombinator.com/item?id=47122181>

[^latchkey]: <https://news.ycombinator.com/item?id=47118586>

[^AbuAssar]: <https://news.ycombinator.com/item?id=47119330>

[^Grom_PE]: <https://news.ycombinator.com/item?id=47120110>

[^tomashubelbauer]: <https://news.ycombinator.com/item?id=47120427>

[^Sammi]: <https://news.ycombinator.com/item?id=47120529>

[^pier25]: <https://news.ycombinator.com/item?id=47118208>

[^rk06]: <https://news.ycombinator.com/item?id=47118251>

[^vivzkestrel]: <https://news.ycombinator.com/item?id=47123511>
