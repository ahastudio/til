# RSCode

<https://rscode.app/>

<https://github.com/rokartur/rscode>

HN 토론: <https://news.ycombinator.com/item?id=50872936> (186점, 154개 댓글)

GN 토론: <https://news.hada.io/topic?id=38917>

## 소개

RSCode는 Artur Rok이 VS Code를 Rust로 다시 만든 네이티브 편집기이다.
저장소 설명은 “Visual Studio Code, rebuilt in Rust”이고,
현재는 VS Code 1.151.0의 작업대(workbench)와 편집기,
서비스를 Rust로 구현해 GPUI 위에 올렸다고 한다.
확장은 VS Code의 확장 호스트에서 Bun으로 그대로 실행한다.
VS Code를 포크한 것이 아니라 포트만 담은 저장소이며,
빌드는 별도로 체크아웃한 VS Code 릴리스 태그의 소스를 읽기만 한다.
라이선스는 Apache-2.0이고 Microsoft와 무관하다고 밝힌다.
확장은 기본적으로 Open VSX에서 받고 다른 갤러리도 스토어로 추가할 수 있다.
저장소는 2026년 11월 25일에 만들어졌고 별이 1만 2천 개를 넘었다.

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
README는 현재 이 비교를 최신 릴리스 노트로 안내한다.

### 범위

저장소는 VS Code 1.151.0에서 포트가 다루는 부품 442개를 장부(ledger)로 추적하고,
그중 412개가 상위와 1:1로 일치하며 30개에 열린 차이가 남았다고 적는다.
부품은 상위 저장소의 폴더 하나(기능, 서비스, 내장 확장)이고
상위 테스트나 이름 붙은 검사가 통과하면 일치로 센다.
장부에는 마일스톤 과제도 있어서 항목 677개 중 647개가 끝났다.
156개 부품은 의도적으로 뺐는데 AI 기능, Microsoft 서비스,
텔레메트리, 원격과 터널, 네이티브 앱이 대체하는 Electron 계층이다.
열린 차이가 가장 많은 곳은 웹뷰(7개)와
편집기 브라우저 계층(5개), 터미널(3개)이다.

번역은 UI 문자열 사용처 7,697곳 가운데 7,162곳이 언어 팩 조회를 거친다고 한다.
한국어를 포함한 15개 언어 팩이 있으며,
대부분은 v1.148.0 기준으로 7,162곳 중 7,069곳을 채운다.

### 배포와 제작 비용

배포 형태는 macOS ZIP(Intel, Apple silicon), Windows 설치 파일과 휴대용 ZIP,
Linux AppImage, DEB, RPM, Flatpak, Snap, 압축 파일이고 Nix 플레이크도 있다.
설치는 터미널 스크립트나 Homebrew, Scoop, WinGet으로 할 수 있으며,
스크립트는 GitHub 릴리스의 SHA-256 값으로 내려받은 파일을 검사한다.
macOS는 Apple silicon과 Intel 모두 Developer ID로 서명하고
공증하며, 스스로 갱신한다.
Windows는 최신 릴리스 v1.151.0.3부터 설치 파일과
`rscode.exe`가 서명되고, 그 앞의 1.151.0.1은 서명되지 않았다.
Linux는 미리보기로 glibc 2.39 이상과 WebKitGTK 4.1이 필요하고,
웹뷰는 X11이 필요하다고 README는 적는다.
저장소는 rscode.dev와 rscode.org가 프로젝트와 무관하다고
경고하고, GitHub 릴리스와 rscode.app에서만 내려받으라고 안내한다.
소스 빌드에는 Rust, cargo-gc, Bun, Node.js, Zig가 필요하다.

이 포트는 2026년 11월 23일부터 12월 16일까지 Claude Code, Codex,
Antigravity가 2,027개 세션에서 모델을 149,399회 호출해 만들었고,
OpenRouter 정가로 환산한 비용은 10,726달러라고 저장소가 밝힌다.
캐시된 토큰 181억 개를 읽는 비용은 3,653달러이고,
같은 토큰을 정가 입력으로 치면 74,018달러라고 같은 문서가 적는다.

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

### 써 본 사람들이 보고하는 빈틈

GeekNews의 snopluie는 Windows에서 내려받아 프로젝트를
열자마자 충돌했다고 썼다.[^snopluie]
rafina는 Zed의 Go 지원이 부족해 대안으로 써 보려 했는데 설정 창에서 값이
바뀌지 않았다며 아직 겉만 비슷하게 구현된 것 같다고 했다.[^rafina]
hellojkw는 VS Code 설정을 JSON으로 열어 붙여 넣으면 적용되고
테마도 바뀌지만 무엇이 적용되었는지는 알 수 없다고 했다.[^hellojkw]

### 비용 표기는 정가 환산이다

PoignardAzur는 약 1만 달러라는 비용이
부유한 개발자의 새 취미냐고 묻는다.[^poignard]
viraptor는 이런 비용 표기가 보통 API 정가이며
월 200달러 구독 한 달로 썼을 가능성이 크다고 답한다.[^viraptor]
저장소의 10,726달러도 OpenRouter 정가 환산이고
캐시 읽기 토큰을 정가 입력으로 치면 7만 4천 달러라고 같은 문서가 적는다.

## 인사이트

### 에이전트가 만든 대형 포트의 신뢰는 장부와 검사로 얻는다

442개 부품과 일치 412개, 열린 차이 30개, 제외 156개, 이를 세는 CI 검사가
README에 공개되어 있어, 포트의 완성도를 주장 대신 숫자로 따질 수 있다.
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

[^snopluie]: <https://news.hada.io/topic?id=38917#cid71690>

[^rafina]: <https://news.hada.io/topic?id=38917#cid71682>

[^hellojkw]: <https://news.hada.io/topic?id=38917#cid71686>
