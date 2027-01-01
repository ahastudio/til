# Windows 3.1의 WebAssembly 이식판

<https://john-leitch.github.io/win31.html>

Show HN: [Windows 3.1 ported to WebAssembly, no emulator or VM](https://news.ycombinator.com/item?id=51104864)

GN 토론: <https://news.hada.io/topic?id=40012>

## 소개

John Leitch가 만든, browser에서 실행하는 Windows 3.1 이식판이다.
개발자는 WebAssembly의 VM을 빼면 emulator나 VM을 쓰지 않으며,
Opus 5.6으로 만들었다고 소개한다.
앱, 소리, 인쇄, serial 통신이 대체로 동작하지만
아직 거칠어서 실무에는 쓰지 말라고 적었다.

화면에서는 다음을 고를 수 있다.

- 해상도와 16색 또는 256색
- 주사선, 곡면 CRT, 단색 모니터 같은 화면 효과
- 최대 속도 또는 486, 386, 286 PC 속도
- drive C:에 내 파일 추가

## 동작 방식

개발자의 설명에 따르면 실행되는 것은 x86 binary가 아니라,
Clang으로 WebAssembly로 compile한 C 이식 코드다.[^leitch-port]
함께 있는 x86 파일은 resource를 읽는 데만 쓴다.
따라서 Windows에 기본으로 들어 있던 것 밖의 실행 파일은
drive C:에 올려도 실행되지 않는다.[^leitch-run]

개발자는 Opus 5.6이 약 18시간 만에 만들었고,
처음 3시간 안에 booting과 Minesweeper 실행이 가능했다고 말한다.
[^leitch-time]

## 분석

### emulator와 다른 목표

PCjs 같은 emulator는 원래의 운영체제와 프로그램을 그대로 실행한다.
이 프로젝트는 호환성 대신 native 코드처럼 동작하는 이식을 택했다.
개발자도 AI가 적은 노력으로 해낼 수 있는지 보는 시험에 가깝다고
말하며, 실제 Windows 3.1이 훨씬 능력 있다고 인정한다.[^leitch-bench]

### 동작 확인의 방식

mrbuttons454는 `canyon.mid`가 재생되는 것을 보고 완성이라 했고,
[^mrbuttons454] 다른 사람들은 easter egg와 색 theme를 확인했다.
오래 쓴 사람의 기억이 사실상의 시험 항목이 된 셈이다.

## 비평

### 남은 결함

userbinator는 다시 시작할 때 약 11MB를 또 내려받고,
DOS가 없으며 가끔 실행이 멈춘다고 보고한다.[^userbinator]
abrookewood는 파일을 모두 골라 삭제하면 이상한 상태로 재시작된다고
말하고,[^abrookewood] 모바일에서는 double click이 어렵다는 의견이 있다.[^thih9]
개발자도 File Manager가 가장 불안정하다고 인정한다.[^leitch-fm]

### 원본과 권리

개발자는 모든 실행 코드를 source에서 이식했다고 설명하지만,
페이지는 어떤 source를 썼는지와 license를 밝히지 않는다.
natas는 관대한 license로 source를 공개해 달라고 요청한다.[^natas]
Windows는 Microsoft의 제품이므로 배포 근거가 불분명한 점은 위험이다.

## 인사이트

### 정답이 있는 이식 과제

동작의 기준이 분명한 오래된 소프트웨어는 에이전트의
작업을 사람이 눈으로 검사하기 좋은 대상이다.
그래도 화면이 뜨는 것과 모든 경로가 안정적인 것은 다르다.
보존용으로 쓰려면 원본과 나란히 비교하는 시험이 필요하다.

---

[^leitch-port]: <https://news.ycombinator.com/item?id=51113182>

[^leitch-run]: <https://news.ycombinator.com/item?id=51113436>

[^leitch-time]: <https://news.ycombinator.com/item?id=51112892>

[^leitch-bench]: <https://news.ycombinator.com/item?id=51113239>

[^mrbuttons454]: <https://news.ycombinator.com/item?id=51111469>

[^userbinator]: <https://news.ycombinator.com/item?id=51111601>

[^abrookewood]: <https://news.ycombinator.com/item?id=51115303>

[^thih9]: <https://news.ycombinator.com/item?id=51112670>

[^leitch-fm]: <https://news.ycombinator.com/item?id=51113466>

[^natas]: <https://news.ycombinator.com/item?id=51113853>
