# RSCode

<https://rscode.app/>

<https://github.com/rokartur/rscode>

HN 토론: <https://news.ycombinator.com/item?id=50872936> (175점, 144개 댓글)

## 소개

RSCode는 Artur Rok이 VS Code 1.150.0을 Rust로 다시 만든 네이티브 편집기이다.
작업대(workbench)와 편집기, 서비스를 Rust로 쓰고 GPUI 위에 올렸으며,
확장은 VS Code의 확장 호스트에서 Bun으로 그대로 실행한다.
VS Code를 포크한 것이 아니라 포트만 담은 저장소이며,
빌드는 VS Code 릴리스 태그의 체크아웃을 읽기만 한다.
라이선스는 Apache-2.0이고 Microsoft와 무관하다고 밝힌다.
확장은 Open VSX에서 받고 다른 VS Code 갤러리도 스토어로 추가할 수 있다.

### 측정 결과

VS Code 1.148.0 소스(파일 21,627개)를 따뜻한 캐시로 열어 5회 중앙값을
냈고, 세 편집기는 모두 기본 설정의 릴리스 빌드이다.

| 항목                   | RSCode | VS Code 1.150.0 | Zed 1.32.0 |
| ---------------------- | ------ | --------------- | ---------- |
| 폴더가 열린 창         | 0.83초 | 1.10초          | 1.07초     |
| 준비 완료(CPU 안정)    | 1.9초  | 12.6초          | 2.7초      |
| 최대 메모리(footprint) | 199MiB | 1153MiB         | 326MiB     |
| 90초 시점 메모리       | 176MiB | 747MiB          | 185MiB     |
| 유휴 CPU               | 0.0%   | 0.3%            | 0.4%       |
| 종료                   | 0.14초 | 0.98초          | 0.35초     |

측정은 Mac Studio 한 대에서 같은 방식으로 했고,
다른 작업이 함께 돌아 세 편집기 모두 조용한 기기보다 느리다고 적는다.

### 범위

VS Code 1.150.0의 부품 442개가 1:1로 일치한다고 하며,
부품은 상위 저장소의 폴더 하나(기능, 서비스, 내장 확장)이고
상위 테스트나 이름 붙은 검사가 통과하면 일치로 센다.
156개는 의도적으로 뺐는데 AI 기능, Microsoft 서비스, 텔레메트리,
원격과 터널, 네이티브 앱이 대체하는 Electron 계층이다.
UI 문자열 3,162개 중 1,534개(48%)가 표시 언어를 따르고
나머지는 모든 언어에서 영어로 나온다.

### 배포와 제작 비용

macOS는 서명과 공증을 거쳐 스스로 갱신한다.
Linux는 미리보기로 glibc 2.39 이상과 WebKitGTK 4.1이 필요하고
웹뷰는 X11 세션에서만 된다.
Windows는 시험판으로 설치 파일이 서명되지 않아 SmartScreen이 경고한다.
소스 빌드에는 Rust, cargo-gc, Bun, Node.js, Zig가 필요하다.

이 포트는 2026년 11월 23일부터 12월 11일까지 AI 에이전트가
1,997개 세션, 모델 호출 145,096회, 토큰 187억 개로 썼고,
OpenRouter 정가로 환산한 비용은 10,434달러라고 저장소가 밝힌다.
모델별로는 Claude Opus 5.5가 10,055달러로 대부분을 차지한다.

## 분석

### 기능 일치를 부품 단위 장부로 관리한다

일치 여부를 느낌이 아니라 상위 테스트나 이름 붙은 검사로
부품마다 기록하고, 뺀 부품도 이유와 함께 장부에 남긴다.
에이전트가 만든 대형 포트에서 진행 상황을 사람이 점검할 수 있게 하는 구조이다.

### 성능 비교는 한 대의 기기와 한 작업에 한정된다

가장 큰 차이는 준비 완료 시간(1.9초 대 12.6초)과
최대 메모리(199MiB 대 1153MiB)이다.
측정은 Mac Studio 한 대와 대형 폴더 하나이므로,
일반 작업 흐름의 체감은 이 표만으로 알 수 없다.

## 비평

### 확장 생태계와 원격 기능이 쟁점이다

pjmlp는 플러그인 생태계가 없으면 의미가 없어서
Electron 기반을 감수한다고 쓴다.[^pjmlp]
NitpickLawyer는 devcontainer나 원격 기능을 지원하는지 묻는데,
저장소는 원격과 터널을 의도적 제외 대상으로 적는다.[^nitpick][^stephbook]
dofm은 Zed가 쓸 만한 원격을 갖춘 것이 전환 계기였고
VS Code의 원격은 매우 가치 있지만 매우 크다고 한다.[^dofm]

### 유지보수 지속성에 대한 의문이 크다

orbital-decay는 유용해 보이지만 방향이 없어 보인다며
포기할지, VS Code와 계속 맞출지 묻는다.[^orbital]
blks는 버려져 아무도 이어받지 않을 것이라고 보고,[^blks]
daakni는 언제나 얼마나 오래 유지되느냐가 문제라고 한다.[^daakni]
반대로 rererereferred는 프로젝트가 끝난 상태로 볼 수는 없느냐고 묻고,[^rerere]
jrm4는 쓰지 않는 소화기가 놀고 있다고 불평하는 것과 같다고 한다.[^jrm4]
_blob은 이미 있는 소프트웨어를 다시 만드는 데 수십억 토큰을
쓰는 것을 소프트웨어판 패스트 패션에 비유한다.[^blob]

### 비용 표기는 정가 환산이다

PoignardAzur는 약 1만 달러라는 비용이
부유한 개발자의 새 취미냐고 묻는다.[^poignard]
viraptor는 이런 비용 표기가 보통 API 정가이며
월 200달러 구독 한 달로 썼을 가능성이 크다고 답한다.[^viraptor]
저장소의 10,434달러도 OpenRouter 정가 환산이고
캐시 읽기 토큰을 정가 입력으로 치면 7만 달러라고 같은 표가 적는다.

## 인사이트

### 에이전트가 만든 대형 포트의 신뢰는 장부와 검사로 얻는다

442개 부품과 156개 제외 항목, 이를 세는 CI 검사가 README에 공개되어 있어,
포트의 완성도를 주장 대신 숫자로 따질 수 있다.
다만 HN 반응처럼 사용 의지와 유지보수 계획은 장부 바깥의 문제로 남는다.

### 저사양 기기에서의 쓸모가 실제 수요이다

Cupprum은 12인치 구형 MacBook에 Fedora를 깔아 여행용으로 쓰는데,
이런 기기에서 가벼운 편집기가 필요하다고 한다.[^cupprum]
jackjeff는 Zed로 옮겼지만 확장 때문에 가끔 VS Code를 실행해야 하며
이 포트가 출구가 될 수 있다고 본다.[^jackjeff]
rekabis는 macOS 배포가 dmg가 아니라 zip인 이유를 저자에게 묻는다.[^rekabis]

---

[^pjmlp]: <https://news.ycombinator.com/item?id=50875133>

[^nitpick]: <https://news.ycombinator.com/item?id=50874488>

[^stephbook]: <https://news.ycombinator.com/item?id=50875416>

[^dofm]: <https://news.ycombinator.com/item?id=50876075>

[^orbital]: <https://news.ycombinator.com/item?id=50874803>

[^blks]: <https://news.ycombinator.com/item?id=50883281>

[^daakni]: <https://news.ycombinator.com/item?id=50874444>

[^rerere]: <https://news.ycombinator.com/item?id=50875915>

[^jrm4]: <https://news.ycombinator.com/item?id=50877038>

[^blob]: <https://news.ycombinator.com/item?id=50877390>

[^poignard]: <https://news.ycombinator.com/item?id=50874472>

[^viraptor]: <https://news.ycombinator.com/item?id=50874528>

[^cupprum]: <https://news.ycombinator.com/item?id=50876359>

[^jackjeff]: <https://news.ycombinator.com/item?id=50874566>

[^rekabis]: <https://news.ycombinator.com/item?id=50881006>
