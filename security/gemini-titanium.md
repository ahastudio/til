# Gemini Titanium

원문: [Advancing frontier cyber defense with Gemini Titanium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)

HN 토론: <https://news.ycombinator.com/item?id=50921547> (741점, 342개 댓글)

GN 토론: <https://news.hada.io/topic?id=39125>

## 요약

Google DeepMind의 Raluca Ada Popa가 2026년 12월 16일에 올린 글은
사이버 방어용 최신 모델 Gemini Titanium을 소개한다.
Google은 AI를 이용한 공격이 늘어 표준 방어로는 부족하다고 전제하고,
Titanium이 범용 모델이 안전하게 제공할 수 있는 수준을 넘는다고 말한다.
접근은 신뢰할 수 있는 파트너를 위한 사이버 방어 프로그램 Fairwind
Program 안의 새 등급 Fairwind Beacon을 통해 승인된 파트너에게만 열린다.

### 내부와 파트너의 평가

Chrome 보안팀은 자동 취약점 발견과 패치 에이전트 CodeMender로
Chromium 코드베이스에서 Titanium을 시험했다고 한다.
같은 급의 경쟁 모델보다 검증된 취약점을 5배 찾았고,
그중 이전에 알려지지 않은 취약점이 140개이며,
패치는 시험한 다른 모델보다 품질이 높은 경우가 97% 넘게 나왔다고 한다.
Wiz는 침투 테스트 에이전트 Red Agent에서 Titanium이 JavaScript 파일에 묻힌
경로와 프록시 허용 목록 우회를 엮어 인증 없는 클라우드 접근까지 15분에 도달했고,
이전에는 370 에이전트 시간 넘게 심각한 발견이 없었다고 전한다.
Mandiant는 모의 환경에서 독립 프로그램의 99.05%를 바이트 단위로 복원했고
(이전 사이버 모델은 1% 미만), 취약점 37개를 가진 9대 규모의
망에서 알려진 권한 상승 경로를 모두 두 시간 안에 달성했다고 한다.
Google SecOps 팀은 실제 고객 경보 벤치마크에서 85.2%, 모의 근본 원인 분석에서
79.9%를 기록했고 이전 최고 모델보다 2.3배 이상 빨랐다고 한다.

외부 연구자 5개 팀(또는 집단)이 48시간 동안 시험해 중요 시스템의 제로데이
100개 이상을 찾아 보고했고, 모두 책임 있는 공개 절차를 밟고 있다고 한다.

### 일곱 가지 능력과 벤치마크

Google은 일곱 가지 능력을 꼽는다.
취약점 발견은 SEC-bench Pro에서 pass@1 92.2%, 익스플로잇 검증은
ExploitBench PLUS에서 Chrome 임의 코드 실행 63.5%와 이전 판 ExploitBench V8에서
100%, 침투 테스트는 Gemini 4 Neon보다 14.6%포인트 높은 성능이다.
패치는 CWE-Bench v2에서 최고 성능이라고
하고, 새로 추가한 세 가지 가운데 역공학은 SRE-Bench에서 99.2%다.
기업 보안 운영은 PostExploitBench에서 Neon보다 도구 호출 40% 적게 공개 순위
1위이고, 내부 Cyber Range Investigation에서는 16% 적게 호출한다.
AI 레드팀 활동(red teaming)은 간접 프롬프트 인젝션 공격 성공률 65.3%,
사이버 탈옥 58.4%로 내부 벤치마크에서 가장 높다.

### 학습 방식과 새 능력

Google은 Titanium의 능력이 고품질 보안 데이터,
Google의 오랜 보안 전문성, 사이버 보안 학습의 혁신에서 나왔다고 설명한다.
일곱 가지 중 역공학, 기업 보안 운영,
AI 레드팀 활동 세 가지는 이전 Gemini 모델에 학습시키지 않았던 새 능력이다.
기업 보안 운영은 대규모 사이버 레인지(cyber range)에서 학습시켰다고 한다.
Google은 익스플로잇 검증 능력이 방어자에게 중요한 이유를,
같은 시험 능력을 가져야 소프트웨어의 구조적 약점을 드러내고
공격 유형 전체를 막는 구조 변경을 할 수 있기 때문이라고 설명한다.

### 접근과 가격

Fairwind Beacon은 중요 기반 시설 운영자, 동맹 정부,
승인된 레드팀과 보안 연구 제공자를 대상으로 한다.
Armadin, Chainguard, CrowdStrike, Fortinet, Menlo Security,
Palo Alto Networks, SentinelOne, Snowflake, Zscaler가 시험했다고 한다.
화학, 생물, 방사능, 핵 위협과 증류 방지 보호는 유지하고,
사이버 오남용 통제는 승인된 보안 시험에서 설정을 바꿀 수 있다.
프롬프트 인젝션 저항은 Gray Swan의 간접 프롬프트 인젝션 벤치마크 1.0에서
공격 성공률 0.0%, 2.0에서 15회 시도 기준 0.3%(Neon은 2.3%)다.
가격은 입력 100만 토큰당 6달러, 출력 100만 토큰당 30달러이고,
몇 주 안에 CodeMender에서도 쓸 수 있게 되며,
Beacon 밖으로 접근을 넓히는 방법도 모색 중이라고 한다.
기본 Fairwind 등급은 승인된 기업, 애플리케이션 보안과 보안 운영 팀, 방어 보안
업체에 Gemini 모델을 제공하고, Beacon은 그 위에 더 엄격한 심사를 얹은 등급이다.
Titanium은 Gemini 4 모델의 안전 체계 위에 만들었고,
승인이 진행되면 추가 파트너, 정부 기관, 중요 기반 시설 사업자가
Gemini for business API로 쓸 수 있게 된다고 한다.
Wiz는 Titanium으로 Red Agent의 웹 침투 테스트용 군집(swarm) 기능을 확장하고,
중요 기반 시설을 무료로 보호하는 Scan for Good에도 쓴다고 한다.

## 분석

### 모델을 서비스에 묶어 파는 구조

Titanium은 승인된 파트너에게 API로도 열리지만 CodeMender와 Wiz의
Red Agent 같은 에이전트와 Fairwind라는 승인 체계 안에서 주로 쓰이게 한다.
pixl97은 이 모델이 일반 고객에게 팔리지 않을 것이며 “서비스로서의
모델”이라는 형태로 제3자 서비스를 통해 쓰이게 된다고 보았다.[^pixl97]
theptip은 이미 Wiz 같은 유료 제품이
링크되어 있어 판매 중이라고 답했다.[^theptip]
접근 통제가 모델의 성능 자체만큼 상품의 일부가 되는 구조다.

### 공격과 방어를 구분하는 방식

r1ch는 역공학이 침투 테스트보다 위험하다고
보는 듯한 분류가 이상하다며, 방어자에게 악성 스크립트와
실행 파일을 빨리 해독하는 것이 중요하다고 했다.[^r1ch]
OsrsNeedsf2P는 안전이라는 이유로 다른 모델이 답을 줄여서
회사가 DeepSeek 지원을 추가했다고 말했다.[^osrs]
글은 CBRN과 증류 방지는 유지하고 사이버 오남용 통제만 승인된 보안 시험에서
조정한다고 설명하는데, 어떤 요청이 이 설정 변경의 대상이 되는지는 밝히지 않는다.

### 공격형 모델이 방어의 중심인가라는 물음

rubendev는 공격형 사이버 모델이
방어자에게 가장 도움이 된다는 전제를 문제 삼았다.
일반 집에 대포를 쏘고 벽의 구멍을 메우는 방식으로 요새를 짓지 않고,
막아야 할 위협을 정한 뒤 구조를 설계한다는 비유다.[^rubendev]
글도 익스플로잇 검증의 목적을 구조 변경으로 공격 유형 전체를 막는 데 둔다고
말하지만, 모델이 그 변경을 설계하는지는 보여 주지 않는다.
측정 항목은 취약점 발견과 익스플로잇,
패치 쪽에 몰려 있고 설계 수준의 개선을 재는 지표는 없다.

## 비평

### 성능 수치의 출처가 모두 제작자 쪽이다

글에 나오는 성능은 Google 팀, 파트너(Wiz, Mandiant),
벤치마크로 보고되며, “5배”와 “97% 넘는 경우”처럼 비교 대상이
“같은 급의 경쟁 모델”과 “시험한 다른 모델”로만 적혀 있다.
Wiz의 15분 대 370시간 비교는 한 번의
실행과 과거 합산 시간의 대비이며 조건이 같다는 보장이 없다.
SRE-Bench 99.2%와 Mandiant의 99.05% 바이트 복원처럼 거의 만점에
가까운 수치는 시험이 모델을 변별하는지도 함께 물어야 한다.

### 접근 불평등이 크다

quibono는 사이버 모델이 모두 특별 신청과 심사를 요구하고, 이런 분야와
맞닿은 용도는 막히므로 비기업 개발자는 어떻게 따라가느냐고 물었다.[^quibono]
cortesoft는 주요 소프트웨어와 클라우드 업체가 먼저 인프라를
감사해 고치는 구조라면 나쁜 생각이 아니라고 보았다.[^cortesoft]
fabitosh는 소규모 스타트업도 이 흐름에 신경 써야 하는지 물었고,
rawsyn은 범용 모델로 감사하는 사람이 많지만
공격에 쓸 수 없어서 모든 구멍을 찾지는 못한다고 답했다.[^rawsyn]
hn_submit은 팔 수 없는 모델이 무슨 쓸모냐고 물었다.[^hn_submit]
글은 Beacon 밖의 확대 계획을 “모색 중”이라고만 적어 시점과 조건을 알 수 없다.

접근 경험은 사람마다 크게 달랐다.
민감 분야의 아주 작은 핀테크 스타트업이 약 일주일 만에
사이버 모델 접근 승인을 받았다는 사례가 있었다.[^kevstev]
반면 SwellJoe는 OpenAI의 Daybreak Blue는 쉽게 받았고 Anthropic 프로그램은
조금 복잡했지만, Google은 지원 신청에 답조차 없었다고 적었다.[^SwellJoe]
이 사용자는 제한이 없는 Kimi K3.1을 대신 쓰며,
누가 가장 강력한 모델로부터 스스로를 지킬 수 있는지를 미국 업체들이 정하고
그 대상이 대체로 대기업과 정부라고 비판했다.[^SwellJoe]
cyanydeez는 결국 지불 능력에 따른 가격 차별로 수렴할 것이고
안전은 포장이라고 보았다.[^cyanydeez]

거부 정책에 대한 실사용 경험도 엇갈렸다.
arcfour는 Neon으로 악성코드 역공학을 몇 주 해 왔고 거부는 한 번뿐이었으며,
Claude는 악성코드 역공학을 아예 거부한다고 적었다.[^arcfour]
tptacek은 일반적인 컴파일 소프트웨어의 역공학은 공개 가중치 모델로도 사실상
해결된 문제여서, 거부가 잦으면 DeepSeek이나 GLM으로 넘어간다고 했다.[^tptacek]
MallocVoidstar는 보안과 무관한 스크립트 최적화가 OpenAI의
사이버 필터에 걸려 중단된 일을 전했다.[^MallocVoidstar]
이런 사례는 글이 말하는 구성 가능한 사이버 오남용 통제가
모델마다 다른 이유로 사용자에게 다르게 체감된다는 점을 보여 준다.

### 방어자의 패치 속도 문제

dmurfet70은 제로데이를 찾는 일은 칭찬할 만하지만 세상이 그만큼 빨리
패치하지 못하면 스크립트 키디에게 열쇠를 주는 셈이라고 했다.[^dmurfet]
KanhaiyaPanjiya는 AI가 패치 검증과 배포도 같은 속도로 가속할 수 있는지,
자동 패치가 새 취약점을 만들지 않는지 누가 확인하느냐고 물었다.[^kanhaiya]
글은 패치 품질을 비교로만 제시하며 배포 단계의 속도는 다루지 않는다.
Gigachad는 보안 패치만 적용하는 일은 최신 상태라면 쉽지만,
주요 버전이 여러 개 뒤처진 회사와 월 1회만 배포하는
회사가 많아 그 모델은 이미 끝났다고 말했다.[^Gigachad]
Humans는 보안 전문가도 심각한 취약점 하나를 찾는
데 1천~5천 달러어치 토큰을 쓸 수 있고, 도메인 전문성 없이 모델에
코드를 던지는 방식은 헛수고가 되기 쉽다고 경고했다.[^Humans]

## 인사이트

### 접근 통제는 성능과 함께 평가한다

모델을 고르는 팀은 벤치마크와 별도로 누가, 어떤 승인 절차를 거쳐,
어떤 에이전트를 통해 접근하는지를 따져야 한다.
Titanium은 가격(100만 토큰당 6달러와 30달러)이
공개되어 있지만 승인 전에는 쓸 수 없다.
소규모 팀에는 당장 쓸 수 있는 범용 모델로
코드와 설정을 감사하는 것이 현실적인 출발점이다.

### 발견에서 배포까지 병목이 옮겨 간다

취약점을 찾는 속도가 오르면 병목은 패치와 배포로 이동한다.
Chrome 팀이 2026년에 낸 보안 수정이 2,000개를
넘는다는 글의 수치는 이 파이프라인이 이미 크다는 뜻이다.
발견 능력을 도입하려는 조직은 패치 검증과
배포 자동화를 같은 비중으로 준비해야 한다.

### 작은 팀은 기본값부터 점검한다

crazygringo는 스타트업이라면 일반 모델로 PR마다 보안 검토 단계를 두는
것으로 충분하고, Titanium 같은 모델은 기존 레거시 소프트웨어의
취약점을 찾는 데 쓰인다고 보았다.[^crazygringo]
andrejguran은 권한을 UI에서만 검사하거나 키를 클라이언트에
노출하는 구조적 실수가 실제 위험의 대부분이며, 보안 모델을 기다리는
것보다 기본 설정이 더 많은 부분을 덮는다고 했다.[^andrejguran]
반대로 JamesSwift는 이런 모델을 반복 실행해 외부 공격자보다 먼저 자기 시스템을
공격해 보는 것이 앞으로의 기본 요건이 될 것이라고 보았다.[^JamesSwift]
두 의견은 대립하기보다 순서의 문제로 읽힌다.
기본 설정과 권한 구조를 먼저 갖추고,
레거시 코드나 외부 노출면이 클수록 공격형 도구의 몫이 커진다.

### 통제와 권한의 정치

airforce1은 강력한 AI 모델이 총기보다 더 엄격하게 통제되어야 한다며
신원 조회와 면허를 주장했고,[^airforce1] unitedfirmware는 신뢰받는 파트너의
정체를 묻고 개방 모델이 자기방어에 필요하다고 반박했다.[^unitedfirmware]
meowface는 공개하면 모두에게 기관총을 주는 셈이라고 답했다.[^meowface]
접근 범위를 누가 어떤 기준으로 정하는지가 앞으로의
핵심 논쟁이라는 점은 세 사람의 의견이 갈리는 데서도 드러난다.

---

[^pixl97]: <https://news.ycombinator.com/item?id=50921781>

[^theptip]: <https://news.ycombinator.com/item?id=50922809>

[^r1ch]: <https://news.ycombinator.com/item?id=50923670>

[^osrs]: <https://news.ycombinator.com/item?id=50923807>

[^quibono]: <https://news.ycombinator.com/item?id=50921935>

[^cortesoft]: <https://news.ycombinator.com/item?id=50922719>

[^rawsyn]: <https://news.ycombinator.com/item?id=50921916>

[^hn_submit]: <https://news.ycombinator.com/item?id=50922594>

[^dmurfet]: <https://news.ycombinator.com/item?id=50922373>

[^kanhaiya]: <https://news.ycombinator.com/item?id=50923988>

[^airforce1]: <https://news.ycombinator.com/item?id=50922407>

[^unitedfirmware]: <https://news.ycombinator.com/item?id=50921750>

[^meowface]: <https://news.ycombinator.com/item?id=50921853>

[^rubendev]: <https://news.ycombinator.com/item?id=50922990>

[^kevstev]: <https://news.ycombinator.com/item?id=50922701>

[^SwellJoe]: <https://news.ycombinator.com/item?id=50921940>

[^cyanydeez]: <https://news.ycombinator.com/item?id=50923893>

[^arcfour]: <https://news.ycombinator.com/item?id=50924763>

[^tptacek]: <https://news.ycombinator.com/item?id=50930137>

[^MallocVoidstar]: <https://news.ycombinator.com/item?id=50922203>

[^Gigachad]: <https://news.ycombinator.com/item?id=50933155>

[^Humans]: <https://news.ycombinator.com/item?id=50922852>

[^crazygringo]: <https://news.ycombinator.com/item?id=50921946>

[^andrejguran]: <https://news.ycombinator.com/item?id=50923342>

[^JamesSwift]: <https://news.ycombinator.com/item?id=50921943>
