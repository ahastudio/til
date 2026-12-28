# TinyApps: 작은 소프트웨어 목록

<https://tinyapps.org/>

HN 토론: <https://news.ycombinator.com/item?id=51073734> (369점, 79개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/kx1prm/tinyapps_interesting_resource_for_retro> (6점, 0개 댓글)

## 소개

주로 Windows용의 작고 잘 만든 소프트웨어를 모은 오래된 목록이다.
Palm OS와 macOS 분류도 있다.
지금은 가끔 쓰는 기술 블로그와 문서 보관소 역할이 크다.

## 선정 기준

1. 1.44MB를 넘지 않는다.
2. 광고 프로그램이 아니다.
3. VB, MFC, .NET 런타임이 필요 없다.
4. 되도록 무료이고 소스 코드를 제공한다.

설치 없이 자기 폴더 밖을 건드리지 않는 프로그램에는 green award 표시를 붙인다.
내려받은 파일은 SHA-256 해시로 확인할 수 있고,
백신 오탐을 피하려 압축 파일에 암호를 걸었다.

## 분석

크기 제한은 의존성과 설치 흔적까지 거르는 기준으로 작동한다.
omnibs는 예전에 유틸리티를 찾을 때 먼저 둘러봤다며
PuTTY, WinSCP 같은 도구를 꼽는다.[^omnibs]

## 비평

목록이 오래되어 지금의 Windows에서
동작하는지와 보안 갱신 여부는 따로 확인해야 한다.
암호를 건 압축 파일은 백신 검사도
지나치게 되므로 받은 파일을 직접 점검하는 것이 좋다.

## 인사이트

flashtech는 비대한 앱이 많은 때에 이런 모음이 더 값지다며
자기 CLI 도구의 단순함을 `claude.md`의 원칙으로 넣겠다고 한다.[^flashtech]
크기 한도를 숫자로 정하면 「가볍게」라는 요청이 확인할 수 있는 조건이 된다.

---

[^omnibs]: <https://news.ycombinator.com/item?id=51077219>

[^flashtech]: <https://news.ycombinator.com/item?id=51078368>
