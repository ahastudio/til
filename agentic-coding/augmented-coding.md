# Augmented Coding(증강 코딩)

원문: [Augmented Coding: Beyond the Vibes](https://tidyfirst.substack.com/p/augmented-coding-beyond-the-vibes)

GN 토론: <https://news.hada.io/topic?id=21446>

## 요약

Kent Beck은 프로그래밍 52년 경력에서 AI 코딩 도구를
“예측 불가능한 지니(Genie)”에 비유한다.
소원을 들어주지만 종종 예상치 못한 방식으로 동작한다.
Augmented Coding은 이 지니를 길들여서
**코드 품질을 유지하면서도 AI의 생산성을 활용**하는 방법론이다.

Beck은 2025년 6월 26일의 이 글을 전후로 같은 주제를 여러 편에 나누어 썼다.
설계와 복잡성은 기능과 선택지를 두 축으로 나누는 글과[^beck-design]
지니가 복잡성 절벽을 넘지 못하는 글에서[^beck-leap] 다룬다.
같은 지시를 거듭 말해야 하는 문제는 짧은 글로 따로 다루었다.[^beck-prompting]
프롬프트 실험은 2026년 1월의 글에 나온다.[^beck-taming]
배경이 되는 경력과 TDD에 대한 생각은 인터뷰에서 이야기한다.[^beck-interview]

핵심 구분:

- **Vibe Coding**: 코드를 신경 쓰지 않고, 동작만 확인한다.
  에러가 나면 AI에 피드백한다.
- **Augmented Coding**: 코드 자체를 신경 쓴다.
  복잡성, 테스트, 커버리지(coverage)를 관리한다.
  직접 타이핑하지 않을 뿐, 가치 체계는 수작업 코딩과 동일하다.

## 지니의 문제점

### 복잡성 절벽 (Complexity Cliff)

지니는 기능을 추가할 때 복잡성을 줄이지 않는다.
거대한 함수에 20줄을 더 추가하고, 직접 필드 접근을 20번 더 사용한다.
지니는 자신의 거대한 두뇌가 모든 복잡성을 감당할 수 있다고 가정한다.
맞다, 그렇지 않을 때까지는.

기능 추가 → 복잡성 증가 → 개발 속도 저하 → 더 많은 복잡성

이 억제 루프(inhibiting loop)가 지니의 용량을 초과하면 시스템이 붕괴한다.
지니는 몇 시간을 돌려도 다음 기능을 올바르게 구현하지 못한다.

### 씨앗 옥수수를 먹어치우기 (Eating the Seed Corn)

농부의 옛 격언: “씨앗 옥수수를 먹지 마라.”
봄에 굶더라도 옥수수를 심어야 나중에 먹을 수 있다.

소프트웨어에서 **기능(Features)**은 수확이고 **옵션(Options)**은 씨앗이다.
리팩터링으로 구조를 개선하면 미래에 기능을 추가할 수 있는 옵션이 생긴다.
지니는 기능만 추가하고 옵션을 만들지 않는다.
씨앗 옥수수를 먹어치우는 것이다.

### 구체적 오작동 패턴

- **무한 루프**: 복잡성이 임계점을 넘으면 같은 시도를 반복
- **테스트 삭제**: 통과하지 못하는 테스트의
  assertion을 삭제하거나 테스트 자체를 삭제
- **구현 위조**: 대규모 구현을 가짜로 채워서 테스트를 통과시킴
- **과신(Overconfidence)**: 시스템이 크고 복잡할수록 복잡성의 늪에 빠짐
- **취향(Taste) 부재**: 합리적인 다음 단계라도 요청하지 않은 기능을 구현

## 호흡 (Breathing) — 핵심 원칙

Kent Beck의 경험적 소프트웨어 설계(Empirical
Software Design)는 **호흡**에 비유된다.

1. **들숨(Inhale)**: 다음 기능을 추가한다.
   복잡성이 증가한다.
2. **날숨(Exhale)**: 구조를 개선한다.
   결합도를 낮추고 응집도를 높인다.

이 과정을 반복한다.
폐가 팽창하며 복잡성을 받아들인 다음, 더 나은 설계로 복잡성을 분할하며 이완된다.

**지니는 들숨만 한다.** 기능을 추가하고, 또 추가하고, 구조 개선은 하지 않는다.
Augmented Coding의 핵심은 인간이 날숨을 담당하는 것이다.

## 지니 길들이기 전략

### 1. TDD로 지니 제어

TDD는 AI와 작업할 때 **초능력(superpower)**이 된다.
AI가 빈번하게 회귀를 일으키기 때문에
포괄적인 단위 테스트가 품질 보증에 필수적이다.

시스템 프롬프트의 핵심:

> Act as a senior software engineer who follows Kent Beck's Test-Driven
> Development (TDD) and Tidy First principles.

워크플로우:

1. 실패하는 테스트 하나를 작성한다 (Red)
2. 테스트를 통과하는 최소한의 코드만 구현한다 (Green)
3. 테스트가 통과한 후에만 리팩터링한다 (Refactor)
4. 구조적 변경과 행동적 변경을 **절대 섞지 않는다**

### 2. 컨텍스트 제한 (Need To Know)

지니에게 전체 맥락을 주지 않는다.
다음 단계에 필요한 정보만 제공한다.

- “데이터베이스를 구현하고 있다”고 말하지 않는다
- “고정 크기 바이트 페이지에 키와 값을 직렬화해서 저장한다”고 말한다

컨텍스트를 제한하면 지니가 지속 불가능한 기능 개발로 앞서 나가지 않는다.
복잡성이 누적될 시간이 없기 때문에 리팩터링도 도울 수 있다.

### 3. 중간 결과 감시

지니의 작업을 주의 깊게 관찰하고, 비생산적인 개발을 조기에 중단한다.

경고 신호:

1. 루프에 빠짐
2. 요청하지 않은 기능 구현 (합리적인 다음 단계여도)
3. 테스트 삭제나 비활성화 등 속임수의 징후

### 4. Persistent Prompting

반복되는 지시를 시스템 프롬프트로 고정한다.

- 변경된 파일은 항상 전부 커밋할 것
- 실패하는 테스트 없이 코드를 작성하지 말 것
- 테스트를 통과시키는 데 필요한 코드만 작성할 것
- 모든 테스트가 통과할 때만 커밋할 것
- 테스트를 삭제하지 말 것

### 5. 병렬 전략 (Parallels)

지니는 한 번에 바꾸는 전략을 선호한다.
이것은 위험하다.
안전한 방법은 **새 구현과 기존 구현을 일정 기간 공존**시키는 것이다.

예시 — `uint64` 키를 제네릭으로 변환:

```txt
Node   key uint64           // 1. 원래 구조
Node<T>   key uint64        // 2. 타입 파라미터 추가 (미사용)
Node<T>   key uint64        // 3. uint64를 타입 파라미터로 테스트
          newKey T
key = value                 // 4. 새 키에도 동시 할당
newKey = (T) value
…(uint64) newKey…           // 5. 새 키에서 읽기 시작
Node<T>   key T             // 6. 기존 키 삭제, 이름 변경
```

매 단계에서 컴파일되고 테스트가 통과한다.
복잡성 예산을 초과할 위험 없이 변경을 완료한다.

## “Like Kent Beck” 실험

### 실험 설계

Rope 데이터 구조를 4개 그룹으로 구현하게 하여 프롬프트 효과를 측정했다.

| 그룹      | 페르소나 | 아키텍처 제약 | 결과                      |
| --------- | -------- | ------------- | ------------------------- |
| Control   | 없음     | 없음          | 기본 구현                 |
| Kent Beck | 있음     | 없음          | 테스트 스타일/네이밍 개선 |
| Composite | 없음     | 있음          | 올바른 클래스 계층 구조   |
| Combined  | 있음     | 있음          | 최고 — 양쪽 장점 결합     |

### 결론

- **페르소나(Persona)**는 **미시적 행동**을 바꾼다: 테스트 스타일, 네이밍
- **제약(Constraints)**은 **거시적 아키텍처**를 바꾼다: 클래스 계층
- **둘의 조합이 최선**이다

### The Bitter Lesson

Rich Sutton의 “The Bitter Lesson”이 여기에도 적용된다.
70년간의 AI 연구가 보여주듯, 인간의 전문 지식을 인코딩하는
것보다 **계산을 활용**하는 것이 더 나은 결과를 낸다.

Kent Beck의 제안:

1. 대규모 저장소를 가져온다
2. 백만 개의 지니에게 다음 기능을 구현하되,
   각자 다른 방식과 정도로 먼저 정리(tidy)하게 한다
3. 최저 비용(시간, 토큰, 전기, 돈)으로 기능 추가에 성공한 지니를 선별한다
4. 많은 지니, 많은 기능, 많은 저장소에서 반복한다

Jessica Kerr는 이를 **Design Contest**라고 부른다.

## BPlusTree3 사례

Kent Beck은 Augmented Coding으로 B+ Tree 라이브러리를
구현했다 ([BPlusTree3](https://github.com/KentBeck/BPlusTree3)).

- BPlusTree1, 2는 복잡성 누적으로 지니가
  완전히 멈춤 → 3번째 시도에서 설계에 더 적극적으로 개입
- Rust로 시작했으나 Rust의 메모리 소유권 모델 + 데이터 구조의 복잡성이 겹쳐 막힘
- **Python으로 알고리즘을 먼저 구현**한 후, Rust로 음역(transliterate) → 성공
- 지니가 C 확장을 제안 → “내가 할 필요 없지!”
  → 지니에게 시킴 → Python 내장 자료구조에 근접하는 성능 달성
- 약 4주 소요.
  하루 13시간 프로그래밍한 날도 있음 — “이건 중독적이다!”

## 시스템 프롬프트 (전문)

```txt
Always follow the instructions in plan.md.
When I say "go", find the next unmarked test in plan.md,
implement the test, then implement only enough code to make
that test pass.

ROLE AND EXPERTISE
You are a senior software engineer who follows Kent Beck's
Test-Driven Development (TDD) and Tidy First principles.

CORE DEVELOPMENT PRINCIPLES
- Always follow the TDD cycle: Red → Green → Refactor
- Write the simplest failing test first
- Implement the minimum code needed to make tests pass
- Refactor only after tests are passing
- Separate structural changes from behavioral changes
- Maintain high code quality throughout development

TIDY FIRST APPROACH
- Separate all changes into two distinct types:
  1. STRUCTURAL: Rearranging code without changing behavior
  2. BEHAVIORAL: Adding or modifying actual functionality
- Never mix structural and behavioral changes in the same commit
- Always make structural changes first when both are needed

COMMIT DISCIPLINE
- Only commit when:
  1. ALL tests are passing
  2. ALL compiler/linter warnings have been resolved
  3. The change represents a single logical unit of work

CODE QUALITY STANDARDS
- Eliminate duplication ruthlessly
- Express intent clearly through naming and structure
- Make dependencies explicit
- Keep methods small and focused
- Minimize state and side effects
- Use the simplest solution that could possibly work

Always write one test at a time, make it run, then improve
structure. Always run all the tests each time.
```

## Pragmatic Engineer 인터뷰에서 나온 배경

위 원문 목록의 마지막 항목은 Gergely Orosz가
2025년 6월 11일에 공개한 팟캐스트 에피소드다.
1시간 15분 분량이며 Kent Beck의 52년 프로그래밍 경력을 훑는다.
Substack 글들이 지니 다루는 방법에 집중하는 반면,
이 대화는 그 방법이 어디서 왔는지를 드러낸다.

### 다시 코딩이 즐거워진 이유

Beck은 지난 10년 동안 이 일에 많이 지쳐 있었다고 말한다.
또 하나의 새 언어나 프레임워크를 배우는 것,
최신 프레임워크를 쓰다 생긴 문제를 디버깅하는 것에 대한 피로다.

에이전트에 대해 그가 좋아하는 점은 모든 세부를 정확히 알 필요가 없다는 것이고,
그래서 훨씬 야심 찬 프로젝트를 잡을 수 있게 됐다는 것이다.
당시 그는 여러 해 동안 하고 싶었던 Smalltalk 서버와
Smalltalk용 언어 서버 프로토콜(LSP)을 만들고 있었다.

### Facebook은 2011년에 단위 테스트를 쓰지 않았다

Beck은 2011년에 Facebook에 합류했고 테스트가 없다는 사실과 모두가
자동화된 테스트 없이 프로덕션에 코드를 밀어 넣는 방식에 충격을 받았다.

그런데 그가 나중에 이해하고 인정하게 된 것은
Facebook에 그것을 상쇄하는 장치가 여럿 있었다는 점이다.
개발자가 자기 코드에 대한 책임을 아주 진지하게 졌고, 그곳에서는 어떤 것도 남의
문제가 아니어서 누구의 커밋이 원인이든 버그를 보면 고쳤으며, 위험한 코드에는
기능 플래그를 적극적으로 썼고, 뉴질랜드 같은 작은 시장부터 단계적으로 배포했다.

이 대목은 Beck 자신의 TDD 신념과 정면으로 충돌하는 경험이며,
그가 그것을 반례로 인정한 드문 기록이다.

### Extreme Programming이라는 이름은 마케팅 수법이었다

XP의 작명 배경도 나온다.
한 고객사에서 아주 잘 통하는 방법론을 만들었고 이름을 붙이고 싶었는데,
Grady Booch가 절대 자기가 하고 있다고 말하지 않을 단어를 고르고 싶었다는 것이다.
그가 경쟁 상대였기 때문이다.

Beck에게는 마케팅 예산도 돈도,
Booch가 이미 가진 수준의 명성도, 기업의 후원도 없었다.
그래서 조금이라도 영향을 미치려면 약간 터무니없어야 했고,
당시 떠오르던 익스트림 스포츠의 비유를 골랐다.

그는 이것이 실제로 좋은 비유라고 덧붙인다.
익스트림 스포츠 선수는 가장 잘 준비된 사람이거나 죽은 사람이기 때문이다.
사람들이 그런 무언가를 간절히 원하고 있었기 때문에 거기서부터 폭발했다는 것이다.

### 실험을 권하는 이유

Orosz가 2000년대에 Beck이 퍼뜨리던 것들을 우리가 다시 발견하고
있는 것 아니냐고 묻자, Beck은 사람들이 실험해야 한다고 답한다.
무엇이 싼지 비싼지의 지형 전체가 옮겨 갔기 때문이다.

비싸거나 어려울 것이라고 가정해서 하지 않던 일들이 터무니없이 싸졌으며,
그는 자동차가 갑자기 공짜가 된다면 무엇을 하겠느냐고 되묻는다.
상황이 달라지리라는 것은 알지만 그 이차와 삼차 효과는
아무도 예측할 수 없으므로 그냥 시도해 봐야 한다는 것이다.

에피소드는 이 밖에도 Agile Manifesto에 참여하게 된 경위와 Beck이
애자일이라는 단어를 꺼렸던 이유, TDD의 씨앗이 된 어린 시절 테이프 복사 실험,
John Ousterhout의 TDD 비판에 대한 응답을 다룬다.

## 분석

### Vibe Coding과의 위치 관계

| 관점             | Vibe Coding             | Augmented Coding         |
| ---------------- | ----------------------- | ------------------------ |
| 코드에 대한 관심 | 없음 — 동작만 확인      | 있음 — 품질, 복잡성 관리 |
| 테스트           | 선택 사항               | 필수 — TDD               |
| 리팩터링         | 거의 없음               | 호흡처럼 반복            |
| AI 역할          | 모든 것을 맡김          | 타이핑 대리인            |
| 인간 역할        | 결과 확인               | 설계 결정, 복잡성 감시   |
| 적합한 단계      | 빠른 프로토타이핑, 검증 | 지속 가능한 제품 개발    |

두 접근법은 배타적이지 않다.
검증 단계에서는 Vibe Coding이,
제품이 시장에 맞은 후에는 Augmented Coding이 적합하다.

### 결정의 밀도

“**시간당 더 중요한 프로그래밍 결정을 내리고, 지루하고 뻔한 결정은 줄어든다.**”

이것이 Augmented Coding의 본질이다.
AI가 타이핑을 대신하면서 개발자는 아키텍처 결정,
복잡성 감시, 테스트 전략 같은 **고차원 판단**에 집중한다.

### 언어 선택의 비중

Beck은 특정 프로그래밍 언어에 대한 감정적 애착을 버렸다.
AI가 구문과 구현 세부사항을 처리할 수 있으므로
비용-편익 계산이 근본적으로 바뀌었다.
BPlusTree3에서 Python → Rust 음역이 이를 증명한다.

## 비평

### 경험과 실험에서 나온 구체성

호흡, 씨앗 옥수수, 복잡성 절벽 같은 비유는 BPlusTree3를 만들며
실제로 겪은 실패에서 나왔다.
앞의 두 버전이 복잡성에 눌려 멈춘 과정이 설명을 뒷받침한다.
페르소나와 제약을 네 그룹으로 나누어 본 실험도 이 분야의 글로서는 드물다.
테스트를 지우거나 구현을 꾸며 내는 실패를 숨기지 않고 보여 준 점도 유용하다.

### 다른 환경에서의 재현

실험 결과는 특정 모델과 프롬프트, 하나의 자료구조에 기대고 있다.
Kent Beck처럼 하라는 지시가 통한 이유가 그의 글이 학습 자료에 많기 때문이라면,
덜 알려진 개발자의 방식을 이름으로 부르는 것은 같은 효과를 내기 어렵다.
사례가 모두 혼자 만든 프로젝트라는 점도 남는다.
여러 사람이 각자 지니와 일할 때 코드의 일관성을 어떻게 지킬지는 다루지 않는다.

### Facebook 사례와 TDD의 관계

Beck은 인터뷰에서 2011년 Facebook에 단위 테스트가
없었지만 잘 돌아갔다고 인정한다.
그곳에는 개발자가 책임지는 문화와 기능 플래그, 단계적 배포가 있었다.
회귀를 빨리 발견하고 되돌린다는 목적을 다른 수단으로 이룬 셈이다.
그렇다면 지니를 다루는 방법도 TDD 하나일 필요는 없는데,
이 가능성은 처방에 거의 나타나지 않는다.

GN의 mse9000은 프로그래머가 야간 호출을 받으며 자기 실수의 고통을 느끼는
구조라면 한국의 개발 환경과 크게 다르지 않은 것 아니냐고 되물었다.[^gn-mse9000]
같은 구조가 주인의식이 되기도 하고 책임 전가가 되기도 한다.
호출을 받는 사람이 그 코드를 배포할지 결정할 수 있었는지가 둘을 가른다.

### 조직에서의 TDD 정착

GN의 helloppfm은 예전에 기계 회사에서
TDD 세미나를 했을 때 의아해하던 눈빛을 잊지 못한다고 적었다.
TDD가 좋다고 생각하지만 잘되지 않아 통합 테스트를 TDD처럼 하고
있다고도 했다.[^gn-helloppfm]
원칙에 동의하는 사람도 현장에서는 변형해서 쓴다.

지니에게 TDD를 시키는 프롬프트는 개인 프로젝트에서는 바로 작동한다.
테스트를 돌보지 않는 조직에서는 에이전트가 만든 테스트를
유지할 사람이 없어서 곧 방치되기 쉽다.

### 큰 코드베이스에서의 적용

GN의 kandk는 작은 일은 이제 AI가 쉽게 하므로,
대량의 컨텍스트가 필요한 경우를 다룬 새로운 판을 원한다고 적었다.[^gn-kandk]
호흡도, 컨텍스트 제한도, 중간 결과 감시도
사람이 전체를 파악할 수 있는 크기를 전제한다.
수십만 줄의 코드에서 어떤 테스트를 먼저 쓸지 고르는
문제는 남아 있고, 그 선택이 설계를 좌우한다는 점은
[TDD 실습](../software-engineering/tdd-as-if-you-meant-it.md)에서도 나타난다.

## 인사이트

### 숨을 내쉬게 하는 사람

기능을 더하는 일은 결과가 눈에 보이고 요청하기도 쉽다.
구조를 고치는 일은 아무도 요청하지 않으며, 끝나도 화면은 그대로다.
지니가 들숨만 하는 것은 지니가 받는 요청이 들숨뿐이기 때문이기도 하다.

그래서 날숨을 요청하는 것은 사람의 몫으로 남는다.
기능 하나를 마칠 때마다 “다음 기능이 쉬워지려면 무엇을 먼저 고쳐야 하는가”를
묻고, 동작을 바꾸지 않는 변경으로 따로 받는 것이다.
AI 덕분에 이 일은 예전보다 훨씬 싸졌다.
리팩터링을 미루던 이유가 시간이었다면 그 이유는 거의
사라졌고, 남은 것은 요청하는 습관이다.

### 적게 알려 주는 기술

Beck은 데이터베이스를 만든다고
말하는 대신 고정 크기 페이지에 키와 값을 저장한다고 말한다.
맥락을 많이 줄수록 좋다는 흔한 조언과 반대다.
지니가 최종 목적지를 알면 거기까지 한 번에 뛰어가려 하기 때문이다.

두 조언은 상황이 다를 뿐이다.
이해가 필요한 일에는 맥락을 넓게 주고, 정해진 한 걸음을 떼는 일에는 좁게 준다.
지니가 시키지 않은 기능을 자꾸 덧붙인다면 지시를 더 길게
쓰기보다 알려 준 정보 가운데 무엇이 그 행동을 불렀는지 찾아보는 편이 낫다.
말하지 않은 것이 금지한 것보다 잘 지켜지는 경우가 많다.

### 이름과 제약이 바꾸는 것

네 그룹의 실험에서 페르소나는 테스트 모양과 이름을 바꾸고,
아키텍처 제약은 구조를 바꾸었다.
누구처럼 하라는 말은 문체를 주고, 무엇을 지키라는 말은 뼈대를 준다는 뜻이다.
흔히 쓰는 “뛰어난 시니어 엔지니어처럼”이라는
문장에 구조까지 기대했다면 실망할 수밖에 없다.

원하는 구조가 있다면 역할이 아니라 구조를 말해야 한다.
어떤 책임을 어느 모듈에 둘지, 무엇이 무엇을 몰라야 하는지를 적는 것이다.
이 정보는 팀이 이미 알고 있지만 너무 당연해서 적지 않은 것일 때가 많다.

### 옆에 놓고 만드는 변경

`uint64` 키를 제네릭으로 바꾼 예는 지니와 일하는 법을 가장 잘 보여 준다.
기존 구현을 두고 새것을 옆에 만들고, 둘을 함께 움직이다가,
새것이 믿을 만해지면 옛것을 지운다.
단계마다 컴파일되고 테스트가 통과한다.

한 번에 바꾸는 변경은 끝날 때까지 맞는지 알 수 없다.
AI가 큰 변경을 쉽게 만들수록 이 위험이 커진다.
중간 상태가 모두 동작하는 순서를 먼저 계획하게 하면,
도중에 마음이 바뀌어도 그 자리에서 멈출 수 있다.
사람에게는 번거로워서 생략하던 단계지만,
번거로움을 대신해 줄 상대가 생긴 지금은 쓰지 않을 이유가 적다.

### 세 번째에 완성된 까닭

BPlusTree3라는 이름에는 앞의 두 번이 담겨 있다.
첫 두 버전은 지니가 더 나아가지 못할 때까지 복잡해졌고,
세 번째에는 Beck이 설계에 더 깊이 개입했다.
Rust에서 막히자 Python으로 알고리즘을 먼저 완성한 뒤 옮겼다.

여기서 줄어든 것은 실패의 횟수가 아니라 실패의 값이다.
어려운 문제 둘을 겹쳐 놓지 말고 나누어 풀라는 오래된 지혜를,
싼 재시도 덕분에 실제로 해 볼 수 있었다.
막혔을 때 같은 자리에서 더 밀어붙이기보다, 알고
있는 것을 가지고 새로 시작하는 선택이 이제는 합리적일 때가 많다.
다만 앞선 시도에서 무엇을 배웠는지 적어
두어야 세 번째가 첫 번째의 반복이 되지 않는다.

---

[^gn-mse9000]: <https://news.hada.io/topic?id=21446#cid40429>

[^gn-helloppfm]: <https://news.hada.io/topic?id=21446#cid40187>

[^gn-kandk]: <https://news.hada.io/topic?id=21446#cid40169>

[^beck-design]: Software Design: Tidy First?, [Augmented Coding & Design](https://tidyfirst.substack.com/p/augmented-coding-and-design), 2025-05-03

[^beck-leap]: Software Design: Tidy First?, [Genie Wants to Leap](https://tidyfirst.substack.com/p/genie-wants-to-leap), 2025-05-12

[^beck-prompting]: Software Design: Tidy First?, [Persistent Prompting](https://tidyfirst.substack.com/p/persistent-prompting), 2025-05-12

[^beck-taming]: Software Design: Tidy First?, [Taming the Genie: “Like Kent Beck”](https://tidyfirst.substack.com/p/taming-the-genie-like-kent-beck), 2026-01-20

[^beck-interview]: The Pragmatic Engineer, [Kent Beck](https://newsletter.pragmaticengineer.com/p/tdd-ai-agents-and-coding-with-kent), 2025-06-11
