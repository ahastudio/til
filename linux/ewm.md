# ewm Emacs Wayland 컴포지터

<https://codeberg.org/ezemtsov/ewm>

HN 토론: <https://news.ycombinator.com/item?id=51099258> (74점, 4개 댓글)

## 소개

ewm은 Smithay 기반으로 Rust로 작성한 Linux 데스크톱 환경이다.
Emacs 세션 안에서 동적 모듈로 실행되며,
그래픽 응용 프로그램이 일반 Emacs 버퍼로 나타난다.
라이선스는 GPL-3.0 이상이고 niri의 코드 일부를 포함한다.
프로젝트 홈페이지는 따로 없고 저장소의 위키가 설정 안내를 맡는다.

## 주요 기능

- Wayland 응용 프로그램을 Emacs 버퍼로 다루기
- Emacs 방식의 창 관리, 초점, 단축키, 전체 화면
- 다중 모니터와 분수 배율
- xdg-desktop-portal과 PipeWire를 통한 화면 공유
- 입력기와 키보드 설정의 Emacs 통합

중첩 실행은 지원하지 않아 TTY에서 시작해야 한다.
`s-d`로 앱을 실행하며, 개발용으로는 `compositor/test.sh`를 쓴다.

## 분석

### 창 관리자를 편집기 안으로

EXWM의 창 하나당 버퍼 하나 모델과 niri의 백엔드 구조를 합친 설계다.
익힌 단축키를 화면 확인 없이 입력하는 흐름을 그래픽 창까지 넓히는 것이 목표다.

### 에이전트를 쓴 개발

저자는 초기 구현에 여러 에이전트 도구를 썼고,
지금은 주로 niri 등 참조 구현과의 차이를 찾는 데 쓴다고 밝힌다.

## 비평

### 안정성의 근거

컴포지터가 멈추면 세션 전체가 멈춘다.
README는 매일 쓸 만큼 빠르고 안정적이라고
말하지만 시험 범위나 지원 하드웨어는 제시하지 않는다.
Emacs 안에서 모듈로 실행되므로 편집기와 화면의 장애가 서로 영향을 줄 수 있다.

## 인사이트

### Wayland로 옮기는 Emacs 사용자의 선택지

dicytea는 Emacs가 Wayland 컴포지터가 되는 꿈이
오랜만에 이뤄졌다고 반긴다.[^dicytea]
correlatequint는 흥미롭지만 Wayland를 싫어해 X11에 남겠다고 한다.
[^correlate]
LLM 사용을 피하려는 사람에게 README는 River 기반의 reka를 대안으로 권한다.

---

[^dicytea]: <https://news.ycombinator.com/item?id=51111454>

[^correlate]: <https://news.ycombinator.com/item?id=51111379>
