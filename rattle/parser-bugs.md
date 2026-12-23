# Rattle parser의 버그 세 가지

원문: [Three bugs in Anthropic's verified Rattle parser](https://modulovalue.com/blog/bugs-in-a-verified-parser/)

HN 토론: <https://news.ycombinator.com/item?id=50958822> (529점, 138개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/22yiyc/three_bugs_anthropic_s_verified_rattle> (60점, 25개 댓글)

GN 토론: <https://news.hada.io/topic?id=39280>

## 요약

Modestas Valauskas가 2026년 12월 19일에 쓴 글이다.
Anthropic이 하루 전에 연구 프리뷰로 공개한 Rust 유사 언어 Rattle의
syntax에서 버그 세 개를 찾았다고 한다.
Rattle의 parser는 형식 검증되어 있다.
이 언어와 증명 도구 AnTT는 [Anthropic의 Rattle](rattle.md)에서 다룬다.

세 버그는 모두 올바른 프로그램을 거부한다.
각각 몇 토큰만 다른 대조 프로그램이 있고, 그쪽은 받아들여진다.

첫 버그는 hint, 곧 `#[allow(...)]` 같은 속성을 `match` 갈래,
매개변수, 문장 앞에 둘 수 있는 규칙에서 나온다.
parser는 hint의 모든 토큰을 검사하고, 닫는 `]` 바로 뒤의 토큰까지 본다.
그 토큰이 문자열, 문자, 바이트 리터럴이면 hint를 거부한다.

둘째 버그는 `always`, `canceled`, `panics_only_if`, `spec`, `total_if`가
contract 절을 시작하는 단어이면서 다른 자리에서는 평범한 이름이라는 데서 나온다.
bound 목록 뒤에 이런 단어와 `{`가 오면 parser가 멈추는데,
trait의 상위 bound 뒤처럼 절이 올 수 없는 곳에서도 그렇게 한다.

셋째 버그는 `for`가 두 가지 일을 한다는 데서 나온다.
하나는 higher-ranked bound인 `for<'a> Fn(&'a u8)`이고,
다른 하나는 한 target의 contract를 말하는 `for "x86-64-v3" { .. }`이다.
bound 목록 뒤에서는 모든 `for`를 새 bound의
시작으로 읽으므로 target 절이 실패한다.
저자는 `for` 뒤의 `<`만 확인해도 충분했을 것이라고 쓴다.

저자는 사자 사냥꾼 농담을 든다.
작은 우리를 만들어 그 안에 들어가서 세상의 나머지를 우리 안쪽이라고
정의하면 사자가 우리 안에 있게 된다는 이야기다.
Rattle의 증명은 parser가 specification과 일치함을 보이는데,
specification이 작성자의 의도와 조금 다르게 쓰여 있다고 본다.
정의상 parser는 옳고 거부된 프로그램은 형식상 Rattle이 아니지만,
저자는 hint 하나 때문에 `match`가 깨지는 것을
아무도 의도하지 않았다고 보고 이를 버그라고 부른다.
결론은 형식 검증이 parser가 specification대로 동작함을 증명하지만
specification이 의도를 말하는지는 증명하지 못한다는 것이다.

글 끝의 추가 항목에 따르면 HN 사용자 gavinray가 Rattle 컴파일러를
직접 빌드해 세 버그를 모두 재현했고, 저자가 그 오류 메시지를 글에 실었다.
저자는 specification에서 컴파일러를 이끌어 내는 개발을 연구하며,
Dart parser와 drift의 SQLite parser에서도 비슷한 버그를 찾은 적이 있다고 쓴다.

## 분석

### 세 버그의 공통 구조

세 버그는 서로 다른 규칙에서 나왔지만 모양이 같다.
한 구성 요소는 어디에서나 허용되고 다른 구성 요소도
어디에서나 허용되는데, 둘이 겹치는 한 자리에서만 거부된다.
HN에서 skissane은 이를 orthogonality 위반이라고 불렀다.
따로는 허용되지만 이유 없이 함께는 쓸 수 없는 구성이라는 뜻이다.[^skissane]
이 진단이 맞다면 버그 분류는 개별 사례가 아니라 성질로 할 수 있다.

Rattle을 만든 sujayakar는 HN과 Lobste.rs 양쪽에 같은 질문을 남겼다.
세 사례를 보면 parser에 대해 증명해 둘 만한 더 높은
수준의 정리가 있는지, 있다면 논문을 알려 달라는 것이다.
저장소의 광선 추적기는 실수 위의 경로 추적을 specification으로 삼고
그것이 렌더링 방정식으로 수렴한다는 정리를 따로 증명해서
specification 자체의 오류를 줄인다고 설명했다.[^sujayakar][^sujayakar-lobsters]

GeekNews의 sniper45han은 HN 스레드에서 Rattle 제작자가
직접 사례를 모두 인정했다고 전하며, 구현 검증과 별개로
specification 실수 자체를 막을 장치가 필요하다고 했다.[^sniper45han]

### 답으로 제시된 성질들

두 토론에서 나온 답은 비슷한 방향이다.
Quin은 왕복 성질(round-trip property)을 들었다.
독립적으로 만든 AST를 출력하고 다시 parse하면 같은 AST가 나와야 한다는 것이다.
그는 hint가 의미에 영향이 없고 `match` 갈래 앞에 허용된다면,
유효한 갈래 앞에 유효한 hint를 끼워도 parse 결과가
변하지 않아야 한다는 성질도 첫 버그를 잡았을 것이라고 짚었다.[^quin]
HN의 kennethanceyer도 `parse(print(ast)) = Ok(ast)` 형태의 검사를 제안했지만,
버려지는 hint는 잡지 못한다는 한계를 스스로 적었다.[^kennethanceyer]

pervognsen은 lexer와 parser를 문맥 자유 문법 같은
사람이 읽기 쉬운 선언적 형태와 연결하는 정리가 있는지 물었다.
자신은 설계와 검증에 유한하게 매개변수화한 LL(1) 문법을
쓴다고 밝혔다.[^pervognsen]
ltratt는 더 단호했다.
문맥 자유 문법 밖으로 나가면 specification이 훨씬 어려워지고,
중간 규모 언어의 재귀 하강 parser가 작성자의 기대와 같은
언어를 받아들이는 경우를 아직 본 적이 없다고 했다.[^ltratt]

### contextual keyword라는 설계 선택

둘째 버그는 부차적으로 설계 논쟁을 불러왔다.
HN에서 quuxplusone은 contract 단어들이 다른 자리에서는
평범한 이름이라는 설계가 C++에서 contextual keyword라고
불리며, 하위 호환 때문에 떠안은 나쁜 생각이라고 비판했다.
하위 호환이 필요 없는 새 언어가 왜 처음부터 도입했느냐는 물음이다.[^quuxplusone]
vatsachak은 키워드와 식별자를 분리하라고 했고, yyny는 키워드가 수백 개이면
`type` 대신 `kind`를 쓰는 불편이 커진다고 반박했다.[^vatsachak][^yyny]
이 사례에서 보면 contextual keyword는 편의를 주지만
parser가 한 단어를 두 가지로 읽는 자리를 만든다.

## 비평

### 검증된 범위가 어디까지인지

HN의 pastel8739는 Rattle의 README를 인용했다.
표면 언어에 정의된 의미가 아직 없으므로 프런트엔드가
Rattle 소스를 MIR로 옮기는 과정은 신뢰해야 한다고 쓰여 있고,
위협 모델 문서에는 프런트엔드의 알려진 버그를 적는 절이 있다는 것이다.
그는 그래서 제목이 말하는 허점이 놀랄 일은 아니라고 보았다.[^pastel8739]
mbrubeck은 프런트엔드 전체는 아니지만 parser는 형식화되어 있다고
저장소의 syntax 폴더를 가리켰다.[^mbrubeck]
jakubadamw는 Claude에게 Rattle을 CakeML과 비교하게 했더니 소스에서
MIR로 가는 구간이 신뢰 틈이라고 답했다면서, 이 한계가
저자들에 의해 충분히 전달되지 않았을 뿐이라고 했다.[^jakubadamw]

이렇게 보면 글의 구도가 약간 달라진다.
글은 검증된 parser에도 버그가 있다고 말하고,
저자도 정의상 parser는 specification에 맞다고 인정한다.
쟁점은 증명이 틀렸느냐가 아니라 specification이 의도를 담았느냐이고,
그 점은 README가 이미 신뢰 영역으로 표시한 곳과 겹친다.

### 버그의 방향과 크기

dymk는 세 버그가 모두 올바른 코드를 거부하는 쪽이고,
parser가 틀려야 한다면 이쪽이 낫다고 했다.
잘못된 코드를 받아들이는 버그만큼 위험하지 않다는 뜻이다.[^dymk]
이 견해는 실용적이지만 한계가 있다.
Rattle이 겨냥하는 것은 증명된 프로그램이므로,
정상 프로그램이 거부되면 증명 작업 자체가 막힌다.
gw0은 상수가 65,536 scalar를 넘으면 거부된다는 제한도 찾았다고
했는데, 유니코드 분해 문자열이 278 KB였다는 사례다.[^gw0]

### 증명의 책임을 누구에게 묻는가

Lobste.rs에서 eaon이 같은 문장을 반복해 말하게 된다고 했고,
amw-zero는 그것이 당연해서 하나 마나 한 말이라고 반박했다.[^eaon][^amw-zero]
wrs는 사람들이 formally verified to match the spec 대신 proven correct라고
말하는 것이 문제라고 짚었다.[^wrs]
david_chisnall은 전체 동작을 쓰는 specification은 또 하나의 프로그램이므로
유용한 검증은 속성의 집합이고, 암호 코드의 시간 불변성처럼 버그 없음이
아니라 쌓아 올릴 성질을 준다고 했다.[^david_chisnall]
bramh는 LLM이 코드에서 specification을 만들면 잘못된 코드는
잘못된 specification을 낳고 아무도 그것을 읽지 않는다고 지적했다.[^bramh]
이 쟁점은 글의 증거로 풀리지 않는다.
세 버그는 specification이 틀리는 경로를 보여 줄 뿐 그 경로가
AI가 만든 specification에서 특히 흔한지는 말하지 않는다.

Lobste.rs에서는 어조 문제도 나왔다.
yshui는 저자가 LLM에 의존하지 않고 자기 말로 썼으면 좋았겠다고
했고,[^yshui] zesterer는 경험 없는 분야에 거액을 들고
들어와 결과물을 내놓는 회사들에 지쳤다고 했다.[^zesterer]
이는 글의 논지가 아니라 Anthropic에 대한 감정에 가깝다.

## 인사이트

### 소프트웨어 검증에서 specification의 크기

HN의 olaird25는 형식 검증이 수학에서는 몇 줄의 Lean으로 정확히 진술되지만
소프트웨어에서는 specification이 수천 줄이고
일부는 주관적이라고 했다.[^olaird25]
pflenker는 질문이 코드가 내 생각대로 하느냐에서 증명이 내 생각을
증명하느냐로 바뀔 뿐이라고 했고,[^pflenker] fwlr은 생각 A, 설명 t(A), AI의 표현
B가 모두 검증되어도 B가 A라는 보장이 없다는 그림으로 같은 점을 설명했다.[^fwlr]
rkangel은 verification이 명세대로인지를, validation이 올바른 것을
명세했는지를 뜻하므로 후자는 여전히 사람의 일이라고 정리했다.[^rkangel]

이 글이 보여 주는 것은 그 구분의 구체적 사례다.
parser 같은 작은 대상에서도 specification은 의도와 몇 토큰 어긋날 수 있다.
그렇다면 증명이 끝났다는 사실은 검토의 끝이
아니라 검토 대상이 specification으로 좁혀졌다는 뜻이 된다.

### 증명된 도구도 사용자 앞에서 시험된다

저자가 버그를 찾은 방법은 증명이 아니라 대조 프로그램을 만드는 것이었다.
몇 토큰만 다른 프로그램 둘을 만들고 하나만 받아들여지는 경우를 찾았다.
gavinray는 컴파일러를 직접 빌드해 세 버그를 재현했고,
저자는 그것을 글의 추가 항목에 넣었다.[^gavinray][^modulovalue]
공개 다음 날 외부 사용자가 이 일을 해냈다는 점에서,
형식 검증과 사용자 시험은 서로를 대체하지 못하고 다른 종류의 틈을 찾는다.

### 속성으로 specification을 검증하기

sujayakar의 질문은 이 글의 가장 실용적인 부분이다.
specification을 그대로 두고 그에 대한 정리를 하나 더 증명하는
방식은 광선 추적기에서 이미 쓰였다.
왕복 성질, hint 삽입 불변성, orthogonality 같은
후보는 모두 parser specification에 대한 정리로 진술할 수 있다.
어느 것이 세 버그를 모두 잡을지는 열려 있고,
여러 성질을 합쳐 둘 만하다는 점이 두 토론의 공통된 방향이다.

---

[^skissane]: <https://news.ycombinator.com/item?id=50960147>

[^sujayakar]: <https://news.ycombinator.com/item?id=50962427>

[^sujayakar-lobsters]: <https://lobste.rs/s/22yiyc/three_bugs_anthropic_s_verified_rattle#c_h959h8>

[^sniper45han]: <https://news.hada.io/topic?id=39280#cid71962>

[^quin]: <https://lobste.rs/s/22yiyc/three_bugs_anthropic_s_verified_rattle#c_3hpta9>

[^kennethanceyer]: <https://news.ycombinator.com/item?id=50962921>

[^pervognsen]: <https://lobste.rs/s/22yiyc/three_bugs_anthropic_s_verified_rattle#c_wzd0ga>

[^ltratt]: <https://lobste.rs/s/22yiyc/three_bugs_anthropic_s_verified_rattle#c_khpipq>

[^quuxplusone]: <https://news.ycombinator.com/item?id=50961528>

[^vatsachak]: <https://news.ycombinator.com/item?id=50959302>

[^yyny]: <https://news.ycombinator.com/item?id=50963928>

[^pastel8739]: <https://news.ycombinator.com/item?id=50959895>

[^mbrubeck]: <https://news.ycombinator.com/item?id=50960277>

[^jakubadamw]: <https://news.ycombinator.com/item?id=50959401>

[^dymk]: <https://news.ycombinator.com/item?id=50961114>

[^gw0]: <https://news.ycombinator.com/item?id=50965125>

[^eaon]: <https://lobste.rs/s/22yiyc/three_bugs_anthropic_s_verified_rattle#c_tgfkxs>

[^amw-zero]: <https://lobste.rs/s/22yiyc/three_bugs_anthropic_s_verified_rattle#c_exdspo>

[^wrs]: <https://lobste.rs/s/22yiyc/three_bugs_anthropic_s_verified_rattle#c_6gkudj>

[^david_chisnall]: <https://lobste.rs/s/22yiyc/three_bugs_anthropic_s_verified_rattle#c_veog2n>

[^bramh]: <https://lobste.rs/s/22yiyc/three_bugs_anthropic_s_verified_rattle#c_qds7ho>

[^yshui]: <https://lobste.rs/s/22yiyc/three_bugs_anthropic_s_verified_rattle#c_jysncw>

[^zesterer]: <https://lobste.rs/s/22yiyc/three_bugs_anthropic_s_verified_rattle#c_hc69a4>

[^olaird25]: <https://news.ycombinator.com/item?id=50959538>

[^pflenker]: <https://news.ycombinator.com/item?id=50964406>

[^fwlr]: <https://news.ycombinator.com/item?id=50959716>

[^rkangel]: <https://news.ycombinator.com/item?id=50963069>

[^gavinray]: <https://news.ycombinator.com/item?id=50960450>

[^modulovalue]: <https://news.ycombinator.com/item?id=50964652>
