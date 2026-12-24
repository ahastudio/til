# Claude의 작업 거부에 대한 HN 토론

Tell HN: [Claude Is Stopping My Everything](https://news.ycombinator.com/item?id=51019938)

GN 토론: <https://news.hada.io/topic?id=39559>

## 요약

HN 사용자 cik가 2026년 12월 23일에 올린 글이다.
직접 만든 프로토콜과 직접 만든 보드에 fuzzing을 하려 했는데,
개발자 본인인데도 Claude가 모든 모델에서 작업을 막는다고 한다.
글쓴이는 과거 투자자이기도 했다고 밝히며,
2027년이 다 된 때에 기본적인 일을 하려고 도구와 싸울 이유가 없다고 쓴다.
Claude를 그만 쓰고, 전에는 관심이 없던 open-weight 모델을 알아보겠다고 한다.

글은 짧고, 막힌 메시지나 프롬프트는 싣지 않았다.
내용의 대부분은 “불만을 나눠 달라”는 요청에 답한 댓글에서 나온다.

### 댓글이 전한 거부 사례

| 작업                                   | 결과                                                       |
| -------------------------------------- | ---------------------------------------------------------- |
| 공개된 수학 난제 연구                  | Opus 5.6이 “cryptanalysis”로 분류해 차단[^fireflysentinel] |
| 고객 코드의 취약점 점검                | Sonnet 5.6에서 Sonnet 5로 전환[^pmontra]                   |
| 계산화학, 구조생물학 프로젝트          | 폴더 대부분이 곧바로 5.0으로 전환[^the__alchemist]         |
| 발견한 취약점을 막을 nginx 정규식 작성 | 맥락을 설명해도 거부[^jamesbfb]                            |
| 자기 소유 IoT 기기를 인터넷에서 분리   | `[cyber]` 표시가 반복[^janee]                              |

다른 회사의 모델도 예외가 아니다.
오픈소스 정규식 엔진을 고치던 jaynetics는 OpenAI의 Sol에 fuzzing을 맡겼더니,
처리 시간이 급증하는 패턴이 나올 때마다 작업이 중단됐다고 했다.[^jaynetics]
DeepSeek이 평범한 가족 여행 계획을 거절했다는 경험도 있다.[^dmichulke]

## 분석

### 소유권과 안전장치의 판단 근거

글쓴이의 핵심 논거는 대상이 자기 것이라는 점이다.
그러나 모델이 받는 것은 문장과 파일뿐이라, 자기 프로토콜을
시험하는 사람과 남의 프로토콜을 공격하는 사람을 구별하기 어렵다.
onion2k는 악용을 막아 달라는 요구가 있었고,
나쁜 일을 막는 조치는 좋은 일도 일부 막는다고 설명했다.[^onion2k]
digitaltrees도 정당한 침투 시험인지 어떻게 확인하겠느냐고
되물었다.[^digitaltrees]

Anthropic은 이 문제를 신원 확인으로 풀려 한다.
Cyber Verification Program은 승인된 사용자에게 사이버 안전장치를
완화하며, 개인 연구자와 오픈소스 관리자도 가장 낮은
단계인 Defense Access를 신청할 수 있다.[^cvp]
vbezhenar는 이 승인을 받은 뒤로 마지막 거부가
언제였는지 기억나지 않는다고 했다.[^vbezhenar]

### 이탈을 쉽게 만드는 조건

댓글에는 여러 모델을 한 창구로 부르는
LLM 라우터(LLM router)나 다른 하네스(harness)로 옮겼다는 말이 많다.
Geof25는 거부될 것 같은 작업만 다른 에이전트에 넘긴다고 했고,[^geof25] janee는
구독을 해지하고 GLM으로 옮겼더니 비용이 줄고 막히는 일도 없다고 했다.[^janee]
모델을 바꾸는 비용이 낮으면 거부는 안전 문제이면서 동시에 고객 유지 문제가 된다.

### 거부보다 다루기 힘든 불일관성

__alexs는 어떤 세션에서는 `sudo`를 언급하기만 해도 불평하고,
다른 세션에서는 커널 드라이버를 고쳐 묻지도 않고 올린다고 했다.[^__alexs]
막는 기준을 예측할 수 있으면 작업을 나누어 맡길 수 있지만,
같은 일이 되다 말다 하면 계획을 세우기 어렵다.

## 비평

### 원인을 가릴 정보의 부족

글에는 어떤 모델에서 어떤 요청이 어떤 메시지와 함께 막혔는지 나오지 않는다.
분류기가 막은 것인지, 모델이 스스로 거절한 것인지,
프로젝트 설정이 영향을 준 것인지 구별할 수 없다.
ithkuil은 메모리와 규칙 파일, 도구 출력이 맥락을
오염시켜 사람마다 겪는 정도가 다를 수 있다고 추측했다.[^ithkuil]
“모든 모델에서” 막힌다는 말도 Claude 안의 모델을 뜻하는지 분명하지 않다.

### 불만을 모으는 글의 표본

불만을 나눠 달라고 청한 글에는 불만이 모인다.
그 안에서도 keraf는 석 달 동안 옛 게임기의 게임을
역공학(reverse engineering)하면서 제한을 만난 적이 없다고
했고,[^keraf] oxi113은 분야에 따라 크게 다르다고 보았다.[^oxi113]
댓글의 수로 거부가 얼마나 잦은지 추정할 수는 없다.

### 다루지 않은 검증 절차

글쓴이의 작업은 Cyber Verification Program이 겨냥하는
사례에 가깝지만, 글은 신청 여부를 말하지 않는다.
다만 이 절차가 불만을 모두 없애지는 못한다.
안내문은 승인된 뒤에도 허용된 보안 작업이 거부되거나 차단될 수 있다고
적고, 가입자에게 데이터 보관을 요구한다.[^cvp]
사이버 영역의 절차이므로 수학, 화학,
생물학에서 막힌 사람에게는 답이 되지 않는다.

## 인사이트

### 권한 증명이라는 빠진 층

write2munish는 결제 업계가 비슷한 문제를 범위가
정해진 승인과 책임 소재로 풀었다고 비교했다.[^write2munish]
지금의 안전장치는 요청의 내용으로 위험을 추정하고,
검증 프로그램은 사람 단위로 완화한다.
그 사이에 “이 저장소와 이 기기는 내 것”이라고 자산 단위로 증명하는
방법이 있다면, 글쓴이 같은 사례를 넓은 권한 없이 풀 수 있다.
도메인 소유를 DNS 기록으로 확인하는 방식이 가까운 선례다.

### 안전장치와 가격 차등의 경계

colinhb는 분류기로 영역을 나누는 기술이 있으면
영역마다 다른 값을 매길 유인도 생긴다고 보았다.[^colinhb]
그런 계획이 있다는 증거는 글과 댓글에 없다.
그래도 이용자가 안전 조치와 상품 구분을 구별하려면,
무엇이 왜 막혔고 어떻게 이의를 제기하는지가 공개되어야 한다.

### 작업 흐름의 대비책

거부를 가끔 생기는 장애로 보면 대비책은 단순해진다.
Kim_Bruning은 주된 작업에서 하네스와 모델 버전을 고정하고,
몇 주 지켜본 뒤에 바꾼다고 했다.[^kim_bruning]
지시문과 시험을 특정 모델에 묶지 않고 두 번째 모델로 같은 작업을 돌려 두면,
어느 한 회사의 기준이 바뀌어도 일이 멈추지 않는다.
직접 돌리는 모델이 꼭 필요한 것은 아니다.
Izmaki는 최상위 모델에 견줄 환경을 갖추려면 약 8,000달러가 든다며,
여러 해 치 구독료에 해당한다고 지적했다.[^izmaki]

---

[^fireflysentinel]: <https://news.ycombinator.com/item?id=51022197>

[^pmontra]: <https://news.ycombinator.com/item?id=51022628>

[^the__alchemist]: <https://news.ycombinator.com/item?id=51023917>

[^jamesbfb]: <https://news.ycombinator.com/item?id=51021311>

[^janee]: <https://news.ycombinator.com/item?id=51023091>

[^jaynetics]: <https://news.ycombinator.com/item?id=51021084>

[^dmichulke]: <https://news.ycombinator.com/item?id=51022429>

[^onion2k]: <https://news.ycombinator.com/item?id=51022885>

[^digitaltrees]: <https://news.ycombinator.com/item?id=51023160>

[^cvp]: Claude Help Center, [Cyber Verification Program](https://support.claude.com/en/articles/14604842-cyber-verification-program), 2026-10-06

[^vbezhenar]: <https://news.ycombinator.com/item?id=51021762>

[^geof25]: <https://news.ycombinator.com/item?id=51022986>

[^__alexs]: <https://news.ycombinator.com/item?id=51021508>

[^ithkuil]: <https://news.ycombinator.com/item?id=51022415>

[^keraf]: <https://news.ycombinator.com/item?id=51021499>

[^oxi113]: <https://news.ycombinator.com/item?id=51022867>

[^write2munish]: <https://news.ycombinator.com/item?id=51023467>

[^colinhb]: <https://news.ycombinator.com/item?id=51021376>

[^kim_bruning]: <https://news.ycombinator.com/item?id=51021481>

[^izmaki]: <https://news.ycombinator.com/item?id=51022557>
