# Rattle의 ML 제약 감사 논란

원문: [Anthropic's Rattle Language Architecture Systematically Bricks Machine Learning Work](https://macintog.github.io/rattle-ml-audit/)

HN 토론: <https://news.ycombinator.com/item?id=50982662> (26점, 12개 댓글)

## 요약

2026년 12월 20일 날짜의 이 글은 `anthropics/rattle`의
59,147개 파일을 감사했다고 밝힌다.
감사는 적대적 의도를 가정하고 시작했다고 스스로 적는다.
명시적인 방해 코드는 없었다고 한다.
Apache 2.0 라이선스 그대로이고, Bazel 빌드는 network를 막으며,
원격 호출도 agent skill의 숨은 prompt injection도 없다.
대신 언어 설계의 윤곽이 ML 작업을 느리게 하거나 막는다고 주장한다.

| 주장             | 글이 드는 근거                                            |
| ---------------- | --------------------------------------------------------- |
| 증명이 AI에 의존 | 증명 없이 빌드하면 memory safety가 사라진다               |
| SIMD와 양자화    | `f16`, `bf16`, `fp8`이 없고 정수-float 변환이 lane 하나씩 |
| subnormal float  | FTZ와 DAZ를 켤 수 없어 10~100배 느려질 수 있다            |
| Python과 GPU     | shared library 빌드가 증명 없이 된다                      |
| weight 적재      | 검증 코드에서 `mmap`, `mlock`, `O_DIRECT`를 못 쓴다       |
| 분산과 NUMA      | `mbind`, `sched_setaffinity`, `fork` 등이 빠졌다          |
| 검증 근거        | 커널의 Lean 증명과 결함 기록 약 1,950건이 비공개다        |

글은 Rattle 공개 다음 날 Anthropic이
AI 연구 관련 safeguard를 발표한 시점을 함께 놓는다.

## 분석

### 사실과 동기 주장은 다른 층이다

`mmap`, `f16`, FTZ가 없다는 것과 Lean 증명이
비공개라는 것은 저장소에서 확인할 수 있는 종류의 주장이다.
뒤의 것은 AnTT 문서가 직접 적는다.
이것이 ML을 막으려는 설계라는 결론은 별도의 근거가 필요하다.

### 저자 답변

Rattle을 만든 sujayakar는 이 제약 상당수가 Rust의 표현력에 가깝게 가려는 선택,
형식화의 어려움, 연구 프리뷰를 내려고 잘라낸 것에서 나온다고 답했다.[^sujayakar]
`mmap`은 page table aliasing이 있을 때 memory safety가 무엇인지, 다른 프로세스가
파일을 잘라 `SIGBUS`가 날 수 있는데 abort 없음을 증명할 수 있는지,
backend가 손대지 못할 `volatile`이 필요한지 같은 열린 질문 때문에 뺐다고 했다.
device memory처럼 읽기와 쓰기에 부수 효과가 있는
것으로 모델링할 생각이라고 덧붙였다.

## 비평

### 전제가 결론을 만든다

적대적 의도를 가정하고 감사하라고 하면 결함은 대개 의도처럼 읽힌다.
HN의 nl과 jsnell도 그 가정 때문에 결론을 믿기 어렵다고
했고,[^nl][^jsnell] dymk는 편집 없는 Claude 출력이 아니냐고 물었다.[^dymk]
bobmarleybiceps는 방대한 vibe coding 저장소가 단지 불완전하고
버그가 있다고 보는 편이 더 그럴 법하다고 했다.[^bobmarleybiceps]

### 빠진 비교

`mmap`, NUMA, GPU FFI를 검증 범위에 넣지 않은
것은 검증 언어의 초기판에서 흔히 예상되는 범위다.
글은 다른 검증 언어가 이 기능을 어떻게 다루는지 비교하지 않는다.
시간 순서의 근접만으로는 두 결정이 이어졌다고 말할 수 없다.

### 그래도 남는 것

ML 용도로 쓰려는 사람에게 제약 목록 자체는 쓸모가 있다.
moezd는 ML 작업에서 Claude의 성능이 떨어지는 것을 관찰한다고
적었지만,[^moezd] 이는 개인 경험이며 Rattle과 연결되는 증거는 아니다.
같은 글의 Twitter 공유는 HN에서 306점을 받았다.[^hn306]

## 인사이트

LLM으로 감사 보고서를 만들 때는 결론을 먼저 주지 않는다.
사실 확인 항목(기능의 부재, 문서의 공개 범위)과 의도 추정을 나눠 적으면,
읽는 사람이 앞의 것은 검증하고 뒤의 것은 유보할 수 있다.
Rattle을 ML에 쓸지 판단할 때는 `mmap`, 저정밀 float, GPU FFI,
NUMA의 부재만 확인해도 지금은 맞지 않는다고 결정할 수 있다.

---

[^sujayakar]: <https://news.ycombinator.com/item?id=50986058>

[^nl]: <https://news.ycombinator.com/item?id=50982778>

[^jsnell]: <https://news.ycombinator.com/item?id=50982836>

[^dymk]: <https://news.ycombinator.com/item?id=50982751>

[^bobmarleybiceps]: <https://news.ycombinator.com/item?id=50985310>

[^moezd]: <https://news.ycombinator.com/item?id=50983101>

[^hn306]: Hacker News, [Anthropic designed Rattle to prevent ML research](https://news.ycombinator.com/item?id=50984921), 2026-12-20
