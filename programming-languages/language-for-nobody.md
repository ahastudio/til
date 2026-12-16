# 에이전트가 만든 에이전트용 프로그래밍 언어

원문: [A Language For Nobody – Armin Ronacher's Thoughts and Writings](https://lucumr.pocoo.org/2026/12/13/a-language-for-nobody/)

HN 토론: <https://news.ycombinator.com/item?id=50878383> (93점, 42개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/byrvks/language_for_nobody>

GN 토론: <https://news.hada.io/topic?id=39011>

## 요약

Armin Ronacher가 2026년 12월 13일에 쓴 글이다.
올해 초 에이전트용 언어를 다룬 글에서는 에이전트용 언어가 나올 것이고
Go와 effect system의 요소를 많이 가질 것이라고 봤는데, 열 달 만에
사람들이 에이전트용 언어를 실험하는 캄브리아기 대폭발이 일어났다고 쓴다.
이제는 사람이 에이전트용 언어를 설계하는 단계를 넘어 에이전트가
에이전트용 언어를 만드는 단계에 와 있다는 것이 글의 출발점이다.

### 초기 승자

작년에는 Go를 쓰는 이점이 분명했지만
최근 몇 달 사이 Rust로 크게 옮겨 갔다고 한다.
Anthropic 직원이 Pragmatic Engineer에서 한 말을 근거로, Anthropic이
API 서버의 Python 스택을 Rust로 옮겼고 메시지 API도 대부분 자동화로 옮겼으며
Rust를 모르는 채로, 그것도 전에 선택한 Go를 두고 그렇게 했다고 전한다.
Rust는 타입 시스템과 빌림 검사기(borrow checker) 덕분에 실행 전에 더 많은
검증을 얻어 에이전트가 대체로 안전한 코드를 쓰게 한다는 것이 이점이다.
반면 느린 컴파일과 큰 디스크 사용 같은 Rust의 오랜 약점이
동시성이 높은 에이전트 작업 흐름에서 큰 고통이 되고 있다고 쓴다.

### 컴파일러 슬롭

Twitter에는 Rust의 컴파일 시간과 디스크 사용량에 대한 불만이 흔하고,
소프트웨어 공장(software factory)을 갖춘 사람들이
Rust 컴파일러의 slopfork를 쏟아 낸다고 한다.
Relax, rustd, blaze 같은 것들이 있고
대부분은 언어나 컴파일러 설계 배경이 없는 사람이 만들었다고 본다.
Astral의 Ohm 실험은 에이전트가 컴파일 시간과 디스크 사용을
hillclimbing하는 전통적인 Rust 툴체인 포크로,
컴파일이 두 배 넘게 빠르고 디스크는 절반쯤 쓴다고 전한다.
Rust 프로젝트 사람들은 대체로 AI에 회의적이고,
업스트림의 개선은 에이전트 군단을 따라가지 못한다는 평가다.

### 언어 슬롭

다음 단계는 언어 전체를 에이전트가 에이전트를 위해 만드는 것이다.
Anomaly의 Kit Langton이 11월에 Blood를 발표했는데,
이펙트에 타입을 붙이고 코드를 sqlite에 저장하며 `unsafe`가 없다고 한다.
12시간 안에 처음 만들었다고 하고 지금은 커밋이 3만 5천 개이며, fd,
du, jq, awk를 Blood로 다시 구현해 명령줄 도구에 쓰고 있다고 전한다.
이런 일이 가능한 것은 원본 구현과 테스트라는 oracle이 있기 때문이다.
ripgrep을 Rust 원본 구현과 테스트에 맞춰 Blood로 만들면서
컴파일과 토큰 효율을 hillclimbing할 수 있다는 것이다.
Astral은 Codex로 상위 10,000개 PyPI 패키지에서 동일한 출력을 내는
CPython 바이트코드 컴파일러를 Rust로 만들었다고 한다.
저자는 훌륭한 테스트 스위트만 있으면 재구현이 가능하고,
에이전트가 거의 모든 도구에 대해 좋은 테스트 스위트를 만들 수 있다고 덧붙인다.

### 에이전트와 사람

Astra 모델이 쓰는 코드는 사람 눈에는 객관적으로 나쁘지만
SlopCodeBench에서는 1위라고 한다.
Astra 6.3은 모델로서는 대단하지만 코드는 혐오스럽고, 이것은 훈련 버그가
아니라 에이전트를 위해 쓰인 코드가 원래 보이는 모습이라고 저자는 본다.
사람을 위해 쓰는 사람, 에이전트에게 맡기고 보지 않는 사람, 그 사이의
사라지는 공간에 걸치려는 사람으로 갈리는 기이한 분기점에 있다는 것이다.

### 사람들은 어떻게 되는가

사람이 만든 언어에는 책임을 지고
공동체를 만들며 함께 있으면 즐거운 사람들이 있다.
저자는 이 업계에 들어온 계기가 언어 공동체였고,
Python과 Rust 공동체에서 멘토십과 관계와 우정을 얻었다고 쓴다.
순수하게 기계가 만든 것에 사람들이 같은 정성을 쏟을지 상상하기 어렵다고 한다.
Zig는 LLM 기여를 금지했고 가장 눈에 띄는 사용자 Bun은 Rust로 옮겼으며,
Rust는 중간쯤에 있지만 AI 쪽 사람들이 환영받는다고 느낄 만큼은 아니라고 본다.
회사를 출시하려고 자기 언어를 만들 것인지, 2년 뒤 지원 여부가 불확실한 남의
슬롭 언어에 얹을 것인지 묻고, 옮겨 갈 수 있는 한 도박해 볼 만하다고
하면서도 언어 공동체가 한 명뿐일 수 있다고 쓴다.
사람과의 연결이 언어와 프레임워크에서 AI 기반 소프트웨어 엔지니어링 공동체로
옮겨 갈 수도 있고, 언어와 공동체의 수명이 지금 생각보다 길 수도 있다고 맺는다.

## 분석

### 언어의 가치가 사람의 인지 복잡도에서 나왔다는 관점

HN의 mccoyb는 언어 연구자로서, 사람의 인지 복잡도를
해자로 삼은 계산 표현 도구는 다시 쓰일 것이라고 했다.
그 도구가 만든 공동체에는 슬픈 일이지만
이미 진행 중이어서 막을 수 없다는 것이다.[^mccoyb]
andyfilms1은 정확하고 순서가 있는 코드에서 모호하고
주관적인 영어로 옮겨 가는 것이 왜 좋은지 모르겠다고 했다.[^andyfilms1]
spankalee는 AI로 새 언어를 만들고 있는데 아무도 쓰지 않을 수 있다는 점이
큰 걱정이라고 했고,[^spankalee] speed_spread는 AI 이전에도 새 언어는 거의
무의미했고 성공은 대기업의 후원이나 홍보 능력에서 온다고 했다.[^speed_spread]

### 에이전트용 언어에 무엇이 필요한가

kylec은 에이전트로 Rust를 써 보니 코드는 문제가 없었지만
툴체인 설치와 거대한 빌드 폴더와 긴 컴파일이 부담이었고,
Go는 시스템에 요구하는 것이 적다고 했다.[^kylec]
esafak은 풍부한 타입 시스템과 빠른 컴파일이 있으면
에이전트가 쓰더라도 환영한다고 했고,[^esafak] spankalee는 엄격하고
따지는 스타일의 언어가 AI 생성에 더 맞고, 정확성을 싸게 증명하는 일이
사소한 불편보다 중요해졌다고 했다.[^spankalee-strict]
dom96은 Nim을 10년 넘게 만들었는데
이제 직접 코드를 쓰지 않으므로 생산성이 덜 중요하고
형식 검증(formal verification)과 가독성과 테스트·디버그 속도가
새 최고 기능이라고 했다.[^dom96]
needfish는 행 다형성과 대수적 데이터 타입,
대수적 효과 같은 새 아이디어를 시험하는 노력이 더 강해지길 바랐다.[^needfish]
6d65는 에이전트를 쓰기 전부터 500개 e2e 테스트가
있었던 자기 언어가 에이전트 투입 뒤 크게 확장되었다고 했다.[^6d65]
이 경험은 테스트가 많을수록 포팅과 리팩터링이 쉬워진다는 글의 요지와 겹친다.

### 에이전트가 만든 코드와 에이전트가 읽는 인터페이스

lemontheme는 BAML이 LLM과 상호작용하는 TypeScript풍 언어에서
에이전트용 언어와 툴체인으로 자랐다고 했고, 공식 문서가 없는데도
에이전트가 잘 쓴다고 했다.[^lemontheme]
BAML 제작자 aaronvg는 에이전트가 먼저 시작하도록
다듬고 사람의 경험은 그 뒤에 다룬다고 답했다.[^aaronvg]
gunsch는 소비하는 쪽이 로봇이면 사람이 읽기 좋은
REST 설계에 계속 공을 들일 가치가 있는지 물었고,
surgical_fire와 nine_k는 사람이 이해하기 쉬운 설계는 LLM에게도 쉽고
일관성은 실수를 어렵게 만든다고 답했다.[^gunsch][^surgical_fire][^nine_k]
armchairhacker는 에이전트가 여전히 아키텍처에 약하고
사람과 소통할 매체가 필요하며, 미래에는 프로그래밍 언어가
아니라 프로그래밍 인터페이스가 있을지도 모른다고 했다.[^armchairhacker]

## 비평

### 에이전트가 만든 언어가 토큰 효율과 성능을 함께 얻는다는 주장

Lobste.rs의 gunduzc는 에이전트에게 언어를 쓰게 해 봤고 형편없었다며,
에이전트가 잘하는 것은 압도적인 양이지 간결함과 품질이 아니라고 했다.[^gunduzc]
저자 mitsuhiko는 지난 몇 달 동안 토큰 효율과 성능을 함께
hillclimbing하는 데 문제가 없었고, 코드모드용으로 학습 데이터에 없는
JavaScript 대체 언어를 찾는 작은 규모의 실험도 했다고 답했다.[^mitsuhiko-reply]
gunduzc는 좋은 코드의 기준이 머릿속에 있는데 LLM이 그 스타일을 계속 놓친다고
했고, mitsuhiko는 그것은 다른 질문이며 Astra를 글에서 따로 든 이유이고
LLM을 위한 코드가 목적이라고 답했다.[^gunduzc-style][^mitsuhiko-style]
gunduzc는 둘 다 측정할 수 있어서 에이전트가 스스로
최적화할 수 있다는 점에 수긍했다.[^gunduzc-measure]
글은 이 주장을 뒷받침하는 수치를 Ohm의 두 배 빠른 컴파일과
절반의 디스크 외에는 내놓지 않고, Blood의 커밋 수와
12시간이라는 수치도 출처 없이 전한다는 한계가 있다.

### 나쁜 코드가 훈련으로 사라진다는 반론

RomanKornev는 Astra류 코드 스타일이 훈련 버그가 아니라는 문장에 대해,
좋은 코드와 나쁜 코드 사이에 신호가 있는 한 손실이 줄면서
사라질 것이라고 했다.[^romankornev]
저자는 개선되지 않았다고 보지만 이 반론은 글에서 다뤄지지 않는다.
ForHackernews는 Blood를 들어 본 적이 없다며
마케팅이 Twitter 사용자에게만 닿는다고 했고, Go를 좋은 선택으로 보면서
최종 에이전트용 언어로는 C가 안전장치와 함께 유력하다고 했다.[^forhackernews]
simpaticoder는 Java가 논의에 빠진 것이 이상하고, 사람이 코드를 이해할 필요가
없다는 암시는 공공 정책과 개인 자부심의 문제에서 실패한다고 했다.[^simpaticoder]

### 에이전트 시대에 언어를 따로 둘 이유가 없다는 반론

Lobste.rs의 erock은 에이전트의 일은 언어에 따라 쉬워지거나 어려워지지 않고
검증 도구와 훈련이 중요하다며 에이전트용 언어라는 전제에 반대했다.[^erock]
gunduzc는 에이전트가 쓴 언어는 살아남지 못할 것이라며,
언어는 현실과 부딪혀 살아남기 어렵고 대개 고통스러운 문제를
겨냥할 때 살아남는다고 했다.[^gunduzc-survive]
zetashift는 컴파일러조차 사람이 만들 정성을 들이지 않은 언어에 누가
관심을 줄지 물었고, 이를 서버리스 열풍처럼 덕트 테이프로
이어 붙인 것이 혁신으로 팔리는 일로 보았다.[^zetashift]

## 인사이트

### 코드를 쓰는 일은 이해를 만드는 일이기도 하다

Lobste.rs의 hgrsd는 코드는 컴퓨터가 실행하는 것을 넘어서, 정밀한 명세를 쓰는
과정에서 도메인을 파고들며 개념의 미묘한 차이를 발견하게 한다고 했다.[^hgrsd]
jfo는 코드가 이해의 인코딩이고 AI는 코드 산출과 이해를 분리한다며,
슬롭은 이해 없이 만들어진 코드라고 정의했다.[^jfo]
doctor_eval은 Claude Code 터미널에서는 계속 수락만 누르게 되어 결과가 나빠서,
웹 앱에서 복사해 붙이며 검토하는 방식으로 돌아갔다고 했다.[^doctor_eval]
에이전트가 쓴 언어와 코드가 늘수록 사람이 읽는
부분을 어디에 두는지가 이해를 유지하는 선택이 된다.

### 사람이 읽을 부분은 행동을 기술하는 수준으로 옮겨 간다

cmcaine은 사람이 이해할 수 없는 언어에서도 소프트웨어의 행동은
검토할 수 있어야 한다며, 보안과 개인정보 제한을 기술하고
강제하는 체계와 명세와 테스트를 기술하는 체계를 원했다.[^cmcaine]
robertwer는 가격 로직이나 규정 준수 검사처럼 사람이 승인해야 하는 부분만큼은
구현을 보고 싶다고 했고,[^robertwer] armchairhacker와 kamk3는 코드가 아니라
가중치나 다른 표현으로 옮겨 갈 수 있다는 점과 그래도 사람이 정보를 조직하고
소통할 언어가 필요하다는 점을 놓고 논쟁했다.[^kamk3][^armchairhacker-weights]
저자의 분기점에서 사이의 공간이 사라진다면,
사람이 읽는 층은 구현이 아니라 명세와 제약일 가능성이 크다.

### 공동체의 수명은 언어의 수명과 따로 움직일 수 있다

sph는 에이전트가 사람이 알아볼 수 없는 언어를 만들고
제로 리뷰의 vibe coding이 유일한 접근이 될 것이 가장 두렵다고 했다.[^sph]
cpurdy는 자기 작업과 닮은 결과를 기계가 쏟아 내는
모습을 볼 때 엔지니어가 가장 크게 의욕을 잃는다고 썼다.[^cpurdy]
저자는 공동체가 AI 기반 엔지니어링 중심으로 옮겨 갈 수도,
언어의 수명이 더 길 수도 있다고 했다.
이 스레드의 답글들은 어느 쪽이든 사람 사이의 연결이
어디에 붙는지가 먼저 정해질 것이라는 점을 공유한다.

---

[^mccoyb]: <https://news.ycombinator.com/item?id=50879124>

[^andyfilms1]: <https://news.ycombinator.com/item?id=50881010>

[^spankalee]: <https://news.ycombinator.com/item?id=50881046>

[^speed_spread]: <https://news.ycombinator.com/item?id=50884981>

[^kylec]: <https://news.ycombinator.com/item?id=50881369>

[^esafak]: <https://news.ycombinator.com/item?id=50881391>

[^spankalee-strict]: <https://news.ycombinator.com/item?id=50882227>

[^dom96]: <https://news.ycombinator.com/item?id=50882125>

[^needfish]: <https://news.ycombinator.com/item?id=50885016>

[^6d65]: <https://news.ycombinator.com/item?id=50886778>

[^lemontheme]: <https://news.ycombinator.com/item?id=50881284>

[^aaronvg]: <https://news.ycombinator.com/item?id=50882750>

[^gunsch]: <https://news.ycombinator.com/item?id=50879625>

[^surgical_fire]: <https://news.ycombinator.com/item?id=50881084>

[^nine_k]: <https://news.ycombinator.com/item?id=50881424>

[^armchairhacker]: <https://news.ycombinator.com/item?id=50881774>

[^gunduzc]: <https://lobste.rs/s/byrvks/language_for_nobody#c_b4sfmf>

[^mitsuhiko-reply]: <https://lobste.rs/s/byrvks/language_for_nobody#c_gqfchr>

[^gunduzc-style]: <https://lobste.rs/s/byrvks/language_for_nobody#c_8j2x9y>

[^mitsuhiko-style]: <https://lobste.rs/s/byrvks/language_for_nobody#c_akil8r>

[^gunduzc-measure]: <https://lobste.rs/s/byrvks/language_for_nobody#c_yfxcu7>

[^romankornev]: <https://news.ycombinator.com/item?id=50886524>

[^forhackernews]: <https://news.ycombinator.com/item?id=50882418>

[^simpaticoder]: <https://news.ycombinator.com/item?id=50883059>

[^erock]: <https://lobste.rs/s/byrvks/language_for_nobody#c_d2wbqy>

[^gunduzc-survive]: <https://lobste.rs/s/byrvks/language_for_nobody#c_4gqyll>

[^zetashift]: <https://lobste.rs/s/byrvks/language_for_nobody#c_dzrqea>

[^hgrsd]: <https://lobste.rs/s/byrvks/language_for_nobody#c_f1ccwx>

[^jfo]: <https://lobste.rs/s/byrvks/language_for_nobody#c_ukflpv>

[^doctor_eval]: <https://lobste.rs/s/byrvks/language_for_nobody#c_f50plt>

[^cmcaine]: <https://lobste.rs/s/byrvks/language_for_nobody#c_ovwzfe>

[^robertwer]: <https://news.ycombinator.com/item?id=50881765>

[^kamk3]: <https://news.ycombinator.com/item?id=50884410>

[^armchairhacker-weights]: <https://news.ycombinator.com/item?id=50886982>

[^sph]: <https://lobste.rs/s/byrvks/language_for_nobody#c_9rrmvr>

[^cpurdy]: <https://lobste.rs/s/byrvks/language_for_nobody#c_4a703l>
