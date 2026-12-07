# Deno 종료에 대한 Kitson Kelly의 회고

원문: [The Demise of Deno](https://kitsonkelly.com/posts/demise-of-deno)

HN 토론: <https://news.ycombinator.com/item?id=50748207> (73점, 63개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/ikt7eo/demise_deno> (34점, 14개 댓글)

GN 토론: <https://news.hada.io/topic?id=38418>

## 요약

Kitson P. Kelly가 2026년 12월 2일에 쓴 글이다.
저자는 Deno의 초기 기여자이자 직원 3번이며,
Deno 팀이 Cloudflare로 옮겨 간 일을 개인의 경험으로 돌아본다.
저자는 이번이 인생에서 최고가 이기지 못한 두 번째 일이라고 말한다.
첫 번째는 Dojo Toolkit이다.
IBM이 웹 인터페이스에 Dojo를 골랐을 때 크게 될 기회가 있었지만,
저자가 이끈 Dojo 2는 Angular와 React가 등장한 뒤라 너무 늦었다고 한다.

### Deno에서의 시간

저자는 Ryan Dahl의 Deno 발표를 듣고
TypeScript를 일급으로 다루는 런타임에 끌렸다.
발표 2주 안에 첫 풀 리퀘스트가 받아들여졌고,
2018년 8월 아들이 태어난 육아 휴직 중에도 기여를 이어 갔다.
Deno 전용 미들웨어 서버 프레임워크 oak를 만들었고,
TypeScript 통합과 파이프라인에 많이 기여했다.
Deno에 상위 프레임워크 생태계가 필요하다고 보고 oak를 만들었다는 설명이다.
2019년 2월에는 Ryan을 설득해 시애틀 TSConf에서
함께 발표했고 그때 처음 직접 만났다.
Ryan과 Bert는 투자를 구하는 동안 Bartek과 Luca에게 사비로 급여를 주었다고 한다.
당시 비전은 웹 표준에 집중한 배터리 포함 개발 플랫폼이었고, Ryan이 이를
에지 컴퓨트로 넓혀 같은 코드를 클라우드에서도 돌리는 Deno Deploy가 나왔다.
시드 투자가 들어온 뒤 Ryan의 권유로 직원 3번으로
합류해 VSCode 확장과 런타임에 통합된 언어 서버를 맡았다.
팀은 린터, 포매터, 문서 도구도 런타임에 넣어 코드에서 문서를 로컬에서 만들 수도,
코드를 공개할 때 만들 수도 있는 생태계를 목표로 했다.

그가 떠난 이유는 시간대다.
호주에 있던 저자는 방향을 정하는 자리에 참여하려면 새벽 1시에 깨어 있어야 했고,
크로아티아의 첫 전체 모임에서 같은 방에 모인 에너지를
겪은 뒤 오히려 돌아가서 겪을 소외가 분명해졌다고 한다.
미국이나 영국으로 옮기는 것은 가족에게 맞지 않았다.
Ryan은 두어 번 만류했지만 결국 이해했다고 한다.

### 종료로 가는 신호들

회사 안팎에서 Node.js 호환성을 두고 토론이 있었다.
저자는 이것이 자원을 분산시키는 미끄러운 경사라고 반대했지만,
Ryan은 이를 Deno의 존립 문제로 보았고 결과적으로 선견이었다고 저자는 평가한다.
이후 Deno의 종료 발표에서 Ryan은 Deno가
Node 호환성의 중력에 빨려 들어갔다고 말했다.

3월 18일 저자의 소셜 피드에 퇴사 소식이 쏟아지면서
상황이 심각하다는 것을 알았다고 한다.
저자는 이 대규모 이탈을 3월의 대혼란(March-ageddon)이라 부르며
세부는 모르지만 투자 문제처럼 보였다고 적는다.
그 뒤 Fresh 2 개발이 멈추어 저자는 반려 프로젝트 프레임워크로 Astro를 택했다.
Astro는 Deno에서 잘 돌고 Deno가 `.astro` 파일 포매팅도 해 준다고 한다.
저자는 Bun이 Anthropic에 인수된 일도 큰 신호로 꼽는다.
JavaScript와 TypeScript 런타임의 가치가 Node.js의 대안이 되는
데 있지 않다는 뜻이며, Node.js는 Deno와 Bun에 자극받아 깨어났고
두 런타임은 더 이상 정당한 용도가 없어졌다는 것이다.
저자는 Bun이 사실상 Claude Code의 런타임이 되었고
다른 주인은 섬기지 않을 것이라고 본다.

### 저자의 정리

저자는 Ryan이 더 나은 쥐덫을 만드는 사람이고,
만든 뒤 오래 머무는 기질은 아니라고 본다.
Node.js는 단순한 블로킹 HTTP 서버의 더 나은 쥐덫이었고,
Deno는 더 나은 Node.js였으며 Deno Deploy, JSR, celld도 같은 계열이라는 것이다.
Cloudflare는 어려운 문제를 풀면서 장기 부담을 질 수 있는
조직이라 Ryan과 팀에게 가장 좋은 곳이라고 말한다.
저자는 반려 프로젝트 대부분을 다시 다듬어진 Node.js 생태계로 옮겼다.
완벽하지는 않아도 아는 사람이 쓰면 거의
십 년 전 Deno로 떠날 때보다 훨씬 낫다고 한다.
그래도 하나로 이루어진 잘 짜인 런타임이 그립다고 덧붙인다.

글의 마지막 문단은 에이전트 시대의 교훈이다.
DX에 집중하는 것은 agentic coding 시대에 이기는 방법이 아니고,
에이전트에게 맞는 도구와 좋고 나쁨을 알려 주는 툴체인을 줘야 한다고 한다.
에이전트는 문제에 접근하는 방법을 알려 주면 스스로
도구 상자를 만들고 도구도 만든다는 것이다.
Deno는 이 문제를 이길 위치에 있지 않았다고 본다.
Deno 팀이 Cloudflare로 합류한 발표는
[Deno는 런타임을 내려놓고 Cloudflare에서 celld에 건다](deno-cloudflare.md)에
있다.

## 분석

### 개인사로 쓴 제품 사망 기록이다

글은 기술 평가보다 기여자의 이력과 감정으로 짜여 있다.
Dojo에서 Deno로 이어지는 서사는 같은 구조를 반복한다.
뛰어난 설계가 생태계에서 지는 것을 두 번 겪었다는 이야기다.
이 틀에서 Deno의 종료는 기술의 실패가
아니라 시장의 무게를 이기지 못한 사례가 된다.

HN에서 moonlighter는 IBM 출신으로서, IBM이 Dojo를 고른 것은 화면이 보기 좋아서가
아니라 접근성과 국제화 지원이 가장 좋았기 때문이라고 적었다.[^moonlighter]
정부 기관에 소프트웨어를 팔려면 접근성 요건을 맞춰야 했고,
Dojo는 WebSphere와 Domino 서버에도 포함되어 나갔다는 설명이다.
philbo는 글의 문장이 선택의 이유가 아니라 IBM이
선택했다는 사실만 말하는 것 같다고 읽었다.[^philbo]

### 호환성 논쟁이 중심 축이다

저자는 Node.js 호환성이 Deno가 가려던 길을 흐렸다고 본다.
다른 쪽에서 Ryan은 호환성이 생존 조건이라고 보았다.
같은 사실을 두고 두 사람의 해석이 반대인데,
저자는 이를 예언이 맞았다고 정리한다.
호환성이 없으면 사용자가 오지 않고,
있으면 존재 이유가 흐려지는 이중 구속이 이 대립의 정체다.

HN과 Lobste.rs 댓글도 같은 축에서 갈렸다.
pjmlp는 처음부터 Node 호환을 고려하지 않은 것이 큰 실패였다고
글과 반대로 말했다.[^pjmlp]
손실 없는 이전 경로가 없으면 기업 환경이 새 도구를 받아들이지 않고,
Python과 Ruby의 대체 런타임도 같은 이유로 무시된다는 것이다.
jFriedensreich는 Node 호환을 버린 것이 자신에게는 큰 장점이었지만
너무 일렀다고 했다.[^jFriedensreich]
brn은 호환성을 쫓기 시작했을 때 이미 Bun이 더 잘하고
있어 Deno가 질 신호라고 보았다.[^brn]
Johz는 호환성이 원인이 아니라 증상이고, 근본 문제는
Deno가 Node보다 크게 낫지 않았다는 점이라고 썼다.[^Johz]
.ts 실행은 tsx로, 권한 체계는 컨테이너로, 포매팅은 Prettier로 대체할 수 있어서
Deno는 기능을 더 잘 포장한 것에 가깝다는 설명이다.
pluie는 Deno가 릴리스마다 Node 호환성만 늘리다 npm을 다시 만들고
`node_modules`와 `package.json`까지 되돌렸다며 아쉬워했고,
Deno KV는 영문을 알 수 없는 사업 결정이었다고 썼다.[^pluie]
같은 댓글은 한 번도 회복 불가능한 위기가 아니었는데
스스로 무너졌다는 점이 답답하다고 한다.
dz4k는 정적 사이트 생성기 Lume이 이미 Node로 옮겨 갔다고 알렸다.[^dz4k]

### 에이전트가 런타임의 가치 기준을 바꾼다

글의 마지막 두 문단이 가장 새롭다.
저자의 하네스(harness)는 Deno에 내장된 언어 서버에 붙어 리팩터링을 쓰고,
`deno doc`으로 코드에서 구조화된 문서를 뽑는 스킬을 가르쳤다고 한다.
이 경험에서 나온 결론은 사람에게 편한 DX가 아니라 에이전트가 쓸 수 있는
도구의 구조가 런타임의 가치를 정한다는 것이다.

HN에서 simonw는 이 문장을 인용하며,
개발자의 코드량과 인지 부담을 조금 줄이는 도구는 1년 전만큼 중요하지 않고
그 결과를 아직 정리하지 못했다고 적었다.[^simonw]
chaosprint는 LLM이 나오면 Deno의 문서화가 더 좋은 점이 힘이 되리라 기대했지만,
그 역할을 LLM이 대신하게 되면서 오히려 전환점이 되었다고 썼다.[^chaosprint]
perrygeo는 모범 사례가 개발자 경험에 과하게 맞춰 최적화되었으며,
에이전트에게는 인체공학보다 견고한 의미 체계가 중요하다고 덧붙였다.[^perrygeo]
반대로 kohukohunui는 사람에게 잘 맞는 것이 LLM에도 효율적이고,
일관되지 않은 프레임워크는 에이전트도 느리게 만든다고 했다.[^kohukohunui]

## 비평

### 원인 설명이 저자의 관찰과 추측에 기댄다

저자는 Deno를 떠난 지 수년이 지났고, 3월의 퇴사 소식도 세부는 모른다고 밝힌다.
따라서 종료의 원인으로 든 투자 문제, 호환성 압박,
Ryan의 기질은 모두 바깥에서 본 해석이다.
저자는 Bun이 Claude Code의 런타임이
되었다고도 단정하는데, 근거는 제시하지 않는다.

### 호환성 반대의 비용을 따지지 않는다

저자는 호환성을 반대했다고 말하지만,
호환성 없이 사용자를 얻을 방법은 제시하지 않는다.
호환성을 포기했다면 Deno가 어떤 경로로 채택되었을지가 글에 없고,
선견이었다는 평가는 결과를 보고 내린 해석에 가깝다.

### 결론이 에이전트 시대로 확장된다

DX에 집중하는 것은 이기는 방법이 아니라는
문장은 근거가 한 사람의 하네스 경험이다.
에이전트용 도구가 무엇이어야 하는지,
어떤 지표로 이 주장을 시험할지는 나오지 않는다.
Deno의 DX가 에이전트에게 불리했다는 주장도
구체적으로 어떤 점이 그랬는지 설명하지 않는다.

HN의 bikeshaving은 초기 Deno에 의문스러운 설계 결정이
많았다고 지적했다.[^bikeshaving]
for-await 루프 기반 서버 핸들러가 요청을 직렬로 처리했는데도 1.0에 들어갔고
3년 뒤에야 `Deno.serve()`로 바뀌었으며, package.json을 계속 거부했다는 것이다.
이는 종료의 원인을 시장과 호환성에서 찾는 글의
설명에 설계 판단의 문제를 보태는 의견이다.
저자 kitsonk는 같은 스레드에서 Go를 써 본 적이 없고 Rust가 더 좋았으며,
표준 라이브러리의 일부만 Go에서 영감을 받았고 곧 갈라졌다고 답했다.[^kitsonk]

### 클라우드 사업의 필요가 도구 수익 모델의 어려움을 드러낸다

kev009는 클라우드 사업이 개발 도구로 돈을
벌기 어려운 현실에서 나온 시도라고 보았다.[^kev009]
개발 도구는 대개 기성 기업이나 컨소시엄에서 나오기 때문이다.
저자도 Cloudflare가 장기 부담을 질 수 있는 조직이라고
평가하는데, 두 의견은 도구 자체로 수익을 내는 길이 좁다는 점에서 만난다.
WorldMaker는 Deno Deploy가 사이드 프로젝트 이상으로는
잘 돌지 않았다는 말에 동의하면서도 그 용도에서는
DX와 진짜 scale to zero가 뛰어났다고 했다.[^WorldMaker]
취미 프로젝트 몇 개를 옮겨야 하는데
같은 비용에 그만큼 쉬운 대안이 없다는 것이다.
이 규모의 사용자는 무료로 쓰기 때문에 더 큰 고객이 필요했고,
Cloudflare 인수는 그 관점에서 필연적이었을 수 있다고도 썼다.

## 인사이트

### 기여자의 퇴장과 프로젝트의 퇴장은 따로 읽어야 한다

저자는 시간대 때문에 떠났고, 이는 프로젝트의 운명과 직접 관련이 없다.
그런데 글에서는 개인의 이탈과 프로젝트의 쇠퇴가 한 서사로 이어진다.
결정이 내려지는 시간과 장소에 참여할 수 없는 구조는 원격 기여자에게
공통이어서, 오픈소스 프로젝트의 의사결정이 어디서
이루어지는지가 기여자의 이탈에 영향을 준다.

### 경쟁자가 사라지면 승자의 용도가 다시 정해진다

저자는 Deno와 Bun의 존재가 Node.js를 깨웠다고 본다.
도전자가 일으킨 변화가 기존 제품에
흡수되면 도전자의 존재 이유가 줄어든다는 구조다.
이 논리는 도전자의 가치가 사라진 것이
아니라 생태계 전체로 옮겨 갔다는 해석도 가능하게 한다.
이 해석은 [Thank you, Deno 정리](thank-you-deno.md)에서 볼 수 있다.
Lobste.rs의 kj는 Deno가 느슨하게 io.js의
두 번째 판이었는지도 모른다고 적었다.[^kj]

### 에이전트용 도구는 사람용 도구와 선택 기준이 다르다

사람은 일관된 DX로 한 가지 도구를 오래 쓰지만
에이전트는 필요한 도구를 그때그때 조립한다.
그래서 런타임이 하나의 완결된 경험을 제공하는 것보다 언어 서버, 구조화된 문서,
좋고 나쁨을 알려 주는 툴체인 같은 접점이 얼마나 열려 있는지가 중요해진다.
저자가 Deno의 장점으로 꼽은 것도 사실은 이런 접점이었다. 

---

[^moonlighter]: <https://news.ycombinator.com/item?id=50770634>

[^philbo]: <https://news.ycombinator.com/item?id=50771410>

[^pjmlp]: <https://news.ycombinator.com/item?id=50771803>

[^jFriedensreich]: <https://news.ycombinator.com/item?id=50771934>

[^brn]: <https://lobste.rs/s/ikt7eo/demise_deno#c_1fkgcm>

[^Johz]: <https://lobste.rs/s/ikt7eo/demise_deno#c_fkciwx>

[^simonw]: <https://news.ycombinator.com/item?id=50770317>

[^perrygeo]: <https://news.ycombinator.com/item?id=50776282>

[^kohukohunui]: <https://news.ycombinator.com/item?id=50771433>

[^bikeshaving]: <https://news.ycombinator.com/item?id=50770968>

[^kitsonk]: <https://news.ycombinator.com/item?id=50772174>

[^kev009]: <https://lobste.rs/s/ikt7eo/demise_deno#c_nmxjbs>

[^pluie]: <https://lobste.rs/s/ikt7eo/demise_deno#c_th9jpt>

[^dz4k]: <https://lobste.rs/s/ikt7eo/demise_deno#c_ssqg4g>

[^chaosprint]: <https://lobste.rs/s/ikt7eo/demise_deno#c_gigq9l>

[^kj]: <https://lobste.rs/s/ikt7eo/demise_deno#c_banepx>

[^WorldMaker]: <https://news.ycombinator.com/item?id=50778083>
