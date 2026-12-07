# Big List of Slop

원문: [The Big List of Slop](https://ohadravid.github.io/posts/2026-11-list-of-slop/)

HN 토론: <https://news.ycombinator.com/item?id=50717363> (6점, 1개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/5kmyma/big_list_slop>

## 요약

Ohad Ravid가 2026년 11월 30일 자기 블로그에 올린 글이다.
글은 slop을 통계적으로 그럴듯하지만
가치를 주지 않는 코드(또는 모든 글)로 정의한다.
LLM이 설계상 사람보다 slop을 더 많이 만든다고
쓰고(근거는 달지 않고 인용 필요 표시를 붙인다), 저자가 여전히 코드를 읽는
사람으로서 실제로 본 slop 패턴과 효과를 본 처방을 모았다고 한다.
이 글에 쓴 코드는 LLM에서 영감을 받았지만
코드와 글 모두 LLM으로 만들지 않았다고 밝힌다.
코드를 계속 읽는 이유는 주로 그 일을 좋아해서라고 각주에 적는다.

패턴마다 두 가지 점수를 붙인다.
로봇 이모지 세 칸은 얼마나 slop 같은지(사람 같아 보이는 것에서
순수한 slop까지)이고, 얼굴, 위험 표시, 폭탄은 얼마나 나쁜지다.
😐은 사소한 흠에 가깝고 ☣️은 위험하며 💥은 시한폭탄이다.
아래 표는 글의 목차를 순서대로 정리한 것이다.

| 패턴                                           | 얼마나 slop 같은가 | 얼마나 나쁜가 | 처방                                                                                   |
| ---------------------------------------------- | ------------------ | ------------- | -------------------------------------------------------------------------------------- |
| MacGyver Class                                 | 중간(잘 위장됨)    | 💥            | 설계 결함의 징후이므로 설계를 고친다. 이미 누가 만들었는지 확인하고 아니면 PR을 나눈다 |
| Validate, Don't Parse                          | 중간               | 😐            | 표현력이 되는 언어면 검사를 지우거나 정렬이 보장되는 타입을 쓴다                       |
| Load-bearing Façade                            | 중간               | 😐            | 쓰이지 않는 파사드는 걷어 낸다. 아직 필요하다고 주장하는 것이 정말 필요한지 확인한다   |
| Paranoia-Driven Tests                          | 중간               | ☣️            | 가치를 내지 않는 테스트는 지운다                                                       |
| Insanity-Driven Tests                          | 매우 높음          | ☣️            | 같은 처방, 지우고 넘어간다                                                             |
| Sneaky Dict Side Dish                          | 낮음               | 💥            | 중요하면 타입과 문서를 주고 아니면 지운다                                              |
| Thesaurus-Oriented Naming                      | 중간               | ☣️            | 가장 단순한 이름을 쓴다                                                                |
| Pinching Keystrokes                            | 낮음               | 😐            | 널리 쓰이는 약어가 아니면 전체 이름을 쓴다                                             |
| Parsing XML with Regexes                       | 중간               | ☣️            | 피한다. 다른 곳에서 틀어진 징후이므로 근본 원인을 고친다                               |
| Disposable Reusable {Closure,Struct,Interface} | 중간               | ☣️            | 한 번만 쓰는 구성물은 줄인다                                                           |

### 각 패턴의 내용

MacGyver Class는 NIH(Not Invented Here)와 god class의 현대판이다.
락과 소켓을 묶은 `LockableSocket`처럼 목적이 분명하지 않은 저수준 구성물을
만드는 것이며, 재사용할 수 있는 모양으로 제대로 만들 가능성이 거의 없다고 한다.
같이 일하는 사람이 있다면 누군가 이미 만들었을 가능성이 크고,
이런 클래스는 대개 설계 결함의 증상이라고 쓴다.

Validate, Don't Parse는 Parse, don't validate의 반대다.
정렬된 목록을 만든 뒤 정렬되었는지 `assert`로 다시 검사하는 식으로
정확성에 필요한 준비를 하되 결과를 타입 시스템에 담지 않는다.
처방은 `SortedVec<T>` 같은 타입으로 보장하는 것이다.
딕셔너리에 넣고 들어 있는지 확인하거나 목록에 넣고 비어 있지 않은지
확인하거나 문자열을 다듬고 길이를 검증하는 형태도 같은 부류로 든다.

Load-bearing Façade는 단계 여럿을 하나로 감싸는
파사드(`get_foo`)가 리팩터링으로 `Bar`가 필요 없어진 뒤에도
`make_bar`를 테스트와 부수 효과를 이유로 남겨 두는 문제다.
처방은 각질 제거이며, 아직 필요하다고
주장하는 것이 정말 필요한지 늘 확인하라는 것이다.

Paranoia-Driven Tests는 일어나지 않는 일을 확인하는 테스트(`sum(1, 2) != 5`,
`"boogieman" not in validate_stuff()`)이고,
모든 테스트는 주주 가치를 내야 하며 저자가 주주라고 쓴다.
Insanity-Driven Tests는 이를 극단으로 끌어 함수의
모든 줄(메트릭 관찰, 로그 호출)을 시험하는 것이다.
데이터셋에 있었고 저자가 낡은 코드에서 직접 보았으며
`unittest`에 `assertLogs`가 있고 더한 것도 보았다고 말한다.
둘 다 변경 감지 테스트(Change-Detector Tests)의 변종으로, 처방은 지우는 것이다.

Sneaky Dict Side Dish는 Dict Soup의 변종이다.
정식 API에 넣기 괴로운 것을 반환값의 딕셔너리(`{“task_took_ms”: ..., “missed”:
...}`)로 몰래 내보내는 방식이며 해가 되니 피하라고 한다.

Thesaurus-Oriented Naming은 동의어 사전에서 고른 이름(Coupler,
Junction, Nexus, Conduit)이 `connect`와 `Connection`으로
충분한 자리를 차지해 사람이 읽기 어렵게 만든다는 지적이다.
Pinching Keystrokes는 토큰을 줄이도록
학습된 모델이 `import json as j` 같은 약어를 쓰는 것이다.

Parsing XML with Regexes는 JSON 문자열에서 값을 정규식으로
뽑거나 `replace`를 겹쳐 즉석 이스케이프를 하는 것이다.
특정 상황의 모든 경우를 덮어도 터지기를 기다리는 버그라고
하며, 다른 곳에서 일이 틀어졌다는 신호이므로 올바른 라이브러리를
가져오는 것보다 근본 원인을 고치는 편이 도움이 된다고 한다.
Disposable Reusable {Closure,Struct,Interface}는 이름 붙이고
문서화하고 시험하지만 한 번만 쓰는 구성물이다.

글은 새로 발견하는 slop을 계속 보태겠다고 하며,
독자가 slop 제보를 이메일로 보낼 수 있다고 적는다.

## 분석

### slop의 정의가 가치의 유무에 걸려 있다

글이 slop을 정의하는 기준은 틀린 코드가 아니라 가치 없는 코드다.
`validate_list_is_sorted`에 대해 가치는 없지만
정확하고 잘못된 `make_sorted_list`를 잡기도 한다고
인정하듯, 많은 패턴이 동작은 하되 읽는 비용만 늘린다는 점에서 slop이다.
그래서 나쁨의 척도가 코드의 정확성이 아니라 읽는
사람과 코드베이스에 남기는 부담에 놓인다.

### 처방의 공통 방향은 타입과 삭제다

처방은 두 가지로 모인다.
검증을 타입으로 올리거나(`SortedVec`) 아예 지우는 것이다.
지우라는 처방이 테스트, 파사드, 약어, 일회용 구성물에 반복된다.
사람이 만든 코드와 달리 LLM은 덧붙이는 쪽으로 기울어서,
읽는 사람의 일이 쓰는 일보다 더 빨리 늘어난다는 전제가 깔려 있다.

### 이모지 점수는 해학이지만 구분은 실제로 쓸 만하다

두 점수는 slop 같은 정도와 해로운 정도를 분리한다.
`Sneaky Dict Side Dish`가 slop 같지 않아도(🤖⚪⚪) 가장 해로울(💥) 수 있다는
표시는, LLM이 쓴 티가 나는 것과 위험한 것이 별개의 질문이라는 점을 보여 준다.

## 비평

### 실제 사례가 없다는 지적이 나왔다

Lobste.rs에서 legoktm은 이 글이 실제 코드의 예를 보태면 좋겠다고
했고, 자신은 Insanity-Driven Tests와 Pinching Keystrokes만 겪었으며
Parsing XML with Regexes는 거꾸로라고 했다.[^legoktm]
사람이 생산자를 통제할 때 정규식으로 XML을 파싱해도 된다는 것을 알지만,
LLM을 쓰면 오히려 제대로 된 파서를 쓴다는 것이다.[^legoktm]
글의 코드는 스스로 LLM에서 영감을 받은 가상 예제이고 출처를 달지 않는다.

### LLM의 특징과 사람의 특징이 섞여 있다

글은 LLM이 slop을 더 많이 만든다고
쓰지만 이는 설계상 그렇다는 주장으로 근거가 없다.
Lobste.rs의 ohrv는 이 글이 LLM에 관한 것이지만
사람도 부실한 코드를 쓰므로 실은 관행에 대한 이야기라고 했다.[^ohrv]
gcupc는 같은 개념을 사람에게서 본 예로 코드가 3천 줄도 안 되는데
엔터프라이즈 패턴이 겹겹이 붙은 코드베이스를 들며,
이런 일을 하는 특별히 다작인 부류의 사람이 있다고 했다.[^gcupc]
어떤 패턴이 LLM 고유이고 어떤 것이 오래된 습관인지는 글이 구분하지 않는다.

### 언어에 따라 패턴이 다르다는 점이 빠졌다

NoaBogart는 Sneaky Dict Side Dish를 지적하며 글쓴이는 맵이 전부인 Clojure를
싫어할 것이라고 했고,[^NoaBogart] kototama는 하나의 자료 구조에 100개의
함수가 낫다는 철학에 따라 키를 용도별로 고정한다고 답했다.[^kototama]
글의 처방은 Python과 Rust 중심의 정적 타입 사고방식에 기대고 있다.
serce는 주로 TS와 Java 코드를 만드는데 자신이 보는 slop의 표지는 목록과
꽤 다르다고 했고,[^serce] 글쓴이에게 어떤 언어를 쓰는지 되묻는 댓글도 있었다.
pimeys는 Rust에서 매일 고치는 slop으로 메서드와
트레이트 없이 자유 함수만 쓰는 것, enum 대신 문자열을 쓰는 것,
타입이 있는 ID 대신 해시맵을 쓰는 것을 꼽았다.[^pimeys]
wini는 itertools나 strum, thiserror 같은 이미 쓰는
의존성을 두고 직접 구현하는 것을 들었다.[^wini]

## 인사이트

### LLM이 남기는 과정의 흔적이 또 다른 slop의 표지로 꼽힌다

Lobste.rs에서 polyfloyd는 LLM이 목표에 이르는 과정의
흔적을 코드에 남기는 것을 또 다른 표지로 들었다.
호출이 예상치 못하게 실패한 뒤 모델이 고치고 나서 “이 당연한 인자를
처음부터 넣었어야 했다” 같은 주석을 남기는 식이다.[^polyfloyd]
ancienthero는 사람은 이런 주석을 쓰지 않아 학습 데이터에 흔치 않을
텐데 왜 나타나는지 모르겠다고 했고,[^ancienthero] theblacklounge는 단계별로
코드를 보여 주는 튜토리얼이나 StackOverflow의 수정 답변에서 흔한 형식이라고
했으며,[^theblacklounge] dvogel은 트랜스포머의 상대 토큰 위치 때문에
주석이 함수 호출 앞에 반복될수록 더 많이 붙는 경향이라고 보았다.[^dvogel]
abeyer는 무엇이 깨진 뒤에 덧붙인 주석은 사람 코드에도 있다고 했다.[^abeyer]
Psentee는 동료가 쓰는 도구가 커밋 메시지를 코드 주석에 넣는다고 했다.
diff로 볼 때는 말이 되지만 최종 파일에서는 이번 커밋에서
지워진 코드를 가리키는 횡설수설이 된다는 것이다.[^Psentee]
jado는 코딩 목표를 이루려고 합성 데이터와 검증 가능한 보상의 강화학습이
최전선 모델을 이런 비인간적 행동으로 밀고 있다고 보았다.[^jado]
toastal은 README가 표로 가득한 것도 표지라고 했다.
사람은 표를 만들고 유지하기 까다로워 피한다는 것이다.[^toastal]

### 코드를 읽는 비용이 새로운 병목으로 이야기된다

HN에서 ethnrob은 예전에는 깔끔한 코드를 쓴 서로를 칭찬했는데
이제는 AI의 도움을 받은 사람이 읽기 좋은 코드를 쓰는 것을 칭찬하게 되었고
후자를 잃어 가고 있다고 했다.[^ethnrob]
Lobste.rs에서 colonelpanic은 기업 코드베이스가
유지보수 불가능한 쓰레기 더미가 되는 데 10년쯤 걸렸는데
에이전트 코딩으로는 2년에서 3년이면 되리라고 했다.[^colonelpanic]
MatheusRich는 Validate, Don't Parse를 두고 LLM이 소심하고
방어적인 코드를 쓴다며 공감했다.[^MatheusRich]
whjms는 Anthropic 모델로 Java를 짜게 하면 곳곳에 널 검사를 넣어 끔찍했고
때로는 코드가 실패해도 괜찮다고 했다.[^whjms]
이는 글에 없는 해석이다.

### 같은 패턴을 지침과 점검 스킬로 되돌려 막는다

jmmv는 이 모든 것을 `AGENTS.md`에 “이렇게 하라”는 긍정문으로 옮기고 사후
점검용 리뷰 스킬을 만들면 모델이 이런 slop을 거의 만들지 않는다고 썼다.[^jmmv]
klardotsh는 자유 함수 문제만 겨냥한 적대적 리뷰 스킬을 만들었고,
그 대가로 반복 루프에 토큰을 쓴다고 했다.[^klardotsh]
lynndotpy는 TDD를 지지하는 사람으로서 이 목록의 의미 없는
테스트를 AI 이전에도 사람이 썼다고 했다.[^lynndotpy]
목록의 이름과 처방이 사람의 리뷰 말투를
넘어 에이전트에게 주는 지침의 재료가 된다는 뜻이다.
이는 글에 없는 해석이다.

### 목록은 코드 리뷰 체크리스트로 쓸 수 있다

열 가지 패턴은 이름과 처방이 붙어 있어 리뷰 댓글의 공용어가 된다.
어떤 변경이 일회용 구성물이거나 한 곳에서만 쓰는
인터페이스라고 짚을 때 이름이 있으면 설득이 빠르다.
[Anthropic의 조율 패턴 글][coord]이 다룬 검증 단계에
이런 체크리스트를 넣는 방식을 생각할 수 있다.
이는 글에 없는 해석이다.

---

[^legoktm]: <https://lobste.rs/s/5kmyma/big_list_slop#c_bmtfmo>

[^ohrv]: <https://lobste.rs/s/5kmyma/big_list_slop#c_gfofik>

[^gcupc]: <https://lobste.rs/s/5kmyma/big_list_slop#c_rfnckh>

[^NoaBogart]: <https://lobste.rs/s/5kmyma/big_list_slop#c_brszkj>

[^kototama]: <https://lobste.rs/s/5kmyma/big_list_slop#c_o2mbbu>

[^polyfloyd]: <https://lobste.rs/s/5kmyma/big_list_slop#c_usgmjb>

[^ancienthero]: <https://lobste.rs/s/5kmyma/big_list_slop#c_gtr88a>

[^theblacklounge]: <https://lobste.rs/s/5kmyma/big_list_slop#c_l8muuz>

[^dvogel]: <https://lobste.rs/s/5kmyma/big_list_slop#c_ct9y8z>

[^abeyer]: <https://lobste.rs/s/5kmyma/big_list_slop#c_djam1n>

[^ethnrob]: <https://news.ycombinator.com/item?id=50717478>

[^colonelpanic]: <https://lobste.rs/s/5kmyma/big_list_slop#c_zzufpr>

[^MatheusRich]: <https://lobste.rs/s/5kmyma/big_list_slop#c_s9sidn>

[^whjms]: <https://lobste.rs/s/5kmyma/big_list_slop#c_b0l1ni>

[^Psentee]: <https://lobste.rs/s/5kmyma/big_list_slop#c_u6byzk>

[^jado]: <https://lobste.rs/s/5kmyma/big_list_slop#c_ftyqm6>

[^toastal]: <https://lobste.rs/s/5kmyma/big_list_slop#c_ah5jnd>

[^serce]: <https://lobste.rs/s/5kmyma/big_list_slop#c_jhx8lg>

[^pimeys]: <https://lobste.rs/s/5kmyma/big_list_slop#c_cdj2ro>

[^wini]: <https://lobste.rs/s/5kmyma/big_list_slop#c_nhkxsm>

[^jmmv]: <https://lobste.rs/s/5kmyma/big_list_slop#c_3zqfgc>

[^klardotsh]: <https://lobste.rs/s/5kmyma/big_list_slop#c_0owldo>

[^lynndotpy]: <https://lobste.rs/s/5kmyma/big_list_slop#c_tvhmvd>

[coord]: multi-agent-coordination-patterns.md
