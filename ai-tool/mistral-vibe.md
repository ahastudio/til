# Mistral Vibe

<https://mistral.ai/products/vibe/>

HN 토론: <https://news.ycombinator.com/item?id=50774578> (482점, 161개 댓글)

GN 토론: <https://news.hada.io/topic?id=38433>

## 소개

Mistral Vibe는 Mistral AI의
AI 채팅 어시스턴트이자 업무와 코드를 위한 에이전트다.
회사는 이를 대화형 어시스턴트(업무용 Vibe, 예전 Le Chat)와
코딩 에이전트(코드용 Vibe)를 하나로 묶은 제품이라고 설명한다.
Le Chat은 이제 Vibe이며 대화, 설정, 요금제는 그대로 이어진다고 밝힌다.
페이지의 첫 문구는 큰 코드베이스를 위한 코딩 에이전트이고,
둘째 문구는 장기 과제를 위한 에이전트로 지식과 도구에 능숙하다는 것이다.
화면의 모델 표시는 Mistral Large 4다.
FAQ는 Voxtral 기반 음성 입력도 지원한다고 답한다.

제품은 macOS와 Windows용을 내려받게 하고
Linux, iOS, Android는 곧 나온다고 표시한다.
같은 화면에는 터미널, 웹, iOS, Android,
VS Code, Slack에서 쓸 수 있다고 적혀 있다.
코드용 시작 방법은 터미널에서 CLI를 설치하거나,
ACP로 VS Code, JetBrains, Zed에서 열거나,
Vibe에서 원격 에이전트로 코딩 작업을 시작해 CLI로 돌아와 이어 가는 것이다.

### 요금제

| 요금제     | 가격                  | 설명                                                                     |
| ---------- | --------------------- | ------------------------------------------------------------------------ |
| Free       | 무료                  | 일상 과제를 위한 개인 AI 에이전트, 빠른 답과 웹 검색과 간단한 작업       |
| Pro        | 월 14.99달러          | 하루 종일 코딩과 오래 걸리는 작업까지 Vibe 전체 사용, 교육용 요금제 있음 |
| Team       | 사용자당 월 24.99달러 | 팀을 위한 안전한 협업 작업 공간                                          |
| Enterprise | 영업 문의             | 맞춤 모델, UI, 도구로 만드는 사설 배포                                   |

Pro와 Team은 공정 사용 한도와 Mistral의 이용 약관을 따른다.
Enterprise 고객은 온프레미스, 사설 클라우드,
Mistral Cloud에서 데이터 상주를 보장받으며 배포할 수 있다.
회사 데이터로 모델을 추가 학습하는 기능은
Mistral Forge를 통해 Enterprise 배포에서만 제공된다고 한다.

### 페이지가 보여 주는 코드 시연

페이지의 대화형 시연은 EC2의 미리보기 서비스에서 서버 측 요청 위조(SSRF)로
IAM 역할 자격 증명이 새어 나간 사고를 다룬다.
Vibe는 먼저 웹을 검색해 AWS 문서, OWASP 치트 시트,
MITRE ATT&CK 항목을 출처로 달아 네 단계의 공격 사슬을 설명한다.
확인 방법으로는 CloudTrail에서 미리보기 서비스 역할로 맡은
세션 가운데 VPC 밖에서 온 것을 찾는 조회문을 내놓는다.
수정 순서는 IMDSv2를 홉 한도 1로 강제하고, 탈취된 세션을
폐기해 자격 증명을 교체하고, 서비스를 고치고, 역할 권한을 줄이는 차례다.
이어 코드 세션에서 저장소를 읽고 호스트 이름 검증 함수와
리다이렉트 수동 처리, 검증한 IP 고정, 회귀 시험 8개를 추가한다.
시험은 61개가 통과했고 타입 검사도 깨끗하며
브랜치를 만들어 PR #481을 열었다고 보여 준다.
변경은 파일 3개, 104줄 추가와 12줄 삭제이고 행동은 일곱 번으로 표시된다.
PR 설명에는 위험, 시험, 롤백, 범위 밖 항목이 적혀 있고
IMDSv2 강제(SEC-1043)와 역할 축소(SEC-1044)는 별도 이슈로 남긴다.

### 쓰임새

페이지는 세 갈래의 쓰임새를 든다.
이해는 여러 출처의 소식 요약, 스프레드시트와 데이터베이스 분석, 심층 조사다.
산출물 작성은 PDF, 이사회 자료, RFP 응답,
PRD, 보고서와 회의 준비 자료, 이메일 초안이다.
실행은 도구 사이의 작업 이동, 문서 처리와 계약 검토와
후보자 선별 같은 대량 처리이며 필요한 곳에는 사람의 확인 지점을 둔다고 한다.
반복 워크플로는 재사용할 수 있는 에이전트로 묶거나 트리거로 실행하도록 예약한다.
코드 쪽은 기능 작성과 시험 생성, 밤사이 비동기 에이전트의 PR, 아키텍처 추적,
팀 관례 학습, GitHub와 GitLab과 Jira 연동, 이전과 리팩터링과 의존성 갱신을 든다.
100개 넘는 도구와 연결되며 MCP를 완전히 지원한다고 한다.

## 분석

### 두 제품을 하나의 이름으로 묶었다

Le Chat이라는 이름을 버리고 Vibe로 합친 것은
대화형 어시스턴트와 코딩 에이전트의 경계를 지우겠다는 결정이다.
한 제품에서 조사하고 문서를 만들고 코드를 쓰는 흐름을 이어 준다.
코드용과 업무용이라는 이름이 아직 남아 있어 두 면의 구분은 제품 안에서 남는다.

### 주권을 가격표 뒤에 두는 전략이다

Free에서 Pro, Team은 일반 구독이고
데이터 상주와 사설 배포, 모델 추가 학습은 Enterprise로 넘어간다.
회사는 이를 소유하는 지능이라는 문구로 내세운다.
개인과 팀의 구독이 입구가 되고
주권을 요구하는 조직이 계약으로 들어오게 하는 구조다.

### 시연이 설득하는 방식

시연은 조사, 진단, 구현, 시험, PR까지 이어지는 한 번의 대화다.
작업 범위를 좁혀 시험과 롤백까지 갖춘 PR을 만드는 모습이 보인다.
별도 이슈로 범위 밖을 명시하는 PR 설명은
에이전트가 해야 할 일의 한계를 스스로 긋는 장면이다.

## 비평

### 모든 주장이 회사의 서술이다

장기 과제, 신뢰할 수 있는 결과물, 개발자는 아키텍처와
비즈니스 로직에 집중한다는 문장은 모두 제작사의 주장이다.
시연은 하나의 정리된 시나리오이고
실패나 수정 요청이 없는 장면으로 구성되어 있다.
다른 코드베이스나 다른 문제에서 같은 품질이 나오는지는 페이지로 판단할 수 없다.

HN에서는 직접 써 본 반응이 나왔다.
Joeri는 Claude의 대안으로 일주일쯤 써 보니 채팅은 거의 같았고
심층 조사에서만 Mistral이 더 빠르고 Claude가 더 철저했다고 적었다.[^Joeri]
같은 작업을 Claude Code에 시켜 보니 Mistral 자체 모델과 GLM,
DeepSeek 모두 대체로 비슷하게 해냈지만 대부분의 작업에서 품질 차이가 있었고,
Vibe 하네스는 기본기만 하는 정도였다고 한다.
schmorptron은 CLI가 꽤 불편하고 스마트 승인이 제대로 작동하지 않으며
호스팅된 모델이 지금은 매우 느리다고 했다.[^schmorptron]
jbellis는 Mistral의 모델이 거의 2년 뒤처졌다고 적었고,[^jbellis]
dangoodmanUT는 Mistral 모델을 최전선이라 부르지 않겠다고 했다.[^dangoodmanUT]
반대로 kaffekaka는 OpenAI나 Anthropic에 의존하지 않는 느낌이 매우 좋고
평범한 개발에는 최상위 모델이 필요하지 않다고 적었다.[^kaffekaka]

모델의 위치를 두고도 의견이 갈렸다.
tensor는 Mistral Large 4가 아직 학습 중이라 포화되지 않았다고
했고,[^tensor] tjwebbnorfolk는 가중치가 Hugging Face에 공개되고
호스팅과 벤치마크도 있어 이미 끝난 모델이라고 반박했다.[^tjwebbnorfolk]
같은 사람은 3,800개의 Blackwell GPU가 작은 기업 데이터센터의 5분의 1쯤이라며
유럽의 학습 용량이 안타까운 상태이고 유럽 기준으로나 최전선이라고
덧붙였다.[^tjwebbnorfolk-capacity]
imtringued는 Artificial Analysis에서 Luna가
Mistral Large 4보다 높게 나온다고 짚었다.[^imtringued-luna]

### 기능의 성숙도와 한도가 드러나지 않는다

Pro가 모든 기능과 장시간 코딩을 제공한다고
하지만 공정 사용 한도의 크기는 적혀 있지 않다.
Linux와 모바일은 곧 나온다는 표시만 있고 시점이 없다.
비동기 에이전트가 밤새 PR을 올린다는
기능이 어떤 한도와 권한으로 동작하는지도 설명이 없다.
HN에서는 이 빈칸을 사용자들이 숫자로 채우려 했다.
adev_는 유럽의 Pro가 월 14.99유로이고
Vibe 사용량 255유로와 기본 API 한도 25유로가 포함된다고 적었고,[^adev_]
ctolsen은 약 15달러에 300유로어치쯤이라고 했다.[^ctolsen]
두 숫자가 다르고 어느 쪽도 제작사의 표기가 아니어서
한도의 크기는 여전히 확정되지 않는다.
jacobgorm은 월 구독 토큰이 가벼운 작업으로 하루 이틀 만에 소진되었고 곧 토큰
단위 과금으로 바뀐다는 발표가 있어 다른 제공자를 찾았다고 했다.[^jacobgorm]
mvid는 연간 구독의 약관이 중간에 바뀌었고
회사가 환불해 주었다고 덧붙였다.[^mvid-refund]

### 비교 대상이 없다

코딩 에이전트가 많은 시점에서 이 페이지에는
다른 도구와의 비교나 벤치마크가 없다.
큰 코드베이스에 강하다는 첫 문구의 근거도 제시되지 않는다.
모델 이름 Mistral Large 4만 표시되어 어느 모델이
어느 작업을 맡는지는 알 수 없다.

baoooooooooooo는 이 페이지가 무엇에 관한 것인지 도무지 알 수 없다며
하네스의 이름만 바꾼 것이냐고 물었고, 가장 분명한 설명이 맨 아래 FAQ의
Le Chat이 이제 Vibe라는 문장뿐이라고 했다.[^baoooooooooooo]
MBCook은 큰 코드베이스에 어떻게 좋은지 홈페이지에서
한 가지도 보지 못했다고 적었다.[^MBCook]
두 반응은 첫 문구가 약속하는 내용과
페이지가 보여 주는 근거 사이의 간격을 짚는다.
mvid는 Mistral이 최근 서드파티 하네스 사용을 막았고
이번 발표가 그것과 관련 있을 것이라고 했다.[^mvid]
lloeki는 이를 가장 어리석은 수라고 불렀다.[^lloeki]
OpenCode나 Pi를 쓸 수 있다는 점이 매력이었는데 Vibe CLI 하네스는 충분하지 않고,
`vibe-acp`로 화면을 돌려도 하네스에 묶이며, OpenAI는 서드파티 도구를
명시적으로 허용하고 Anthropic도 같은 결정을 보류했다는 이유다.[^lloeki]

### 승인과 샌드박스를 하네스가 맡는 문제

CLI의 승인 기능을 두고 논쟁이 이어졌다.
imtringued는 Codex가 읽기 전용 샌드박스로 무해한 읽기 명령을 자동 승인하듯
샌드박스는 하네스가 기본으로 지원해야 한다고 했다.[^imtringued-sandbox]
fodkodrasz는 에이전트가 우회를 스스로 판단할 수 있는 승인 체계는 겉치레이고
가상화처럼 강제되는 경계가 필요하다고 맞섰다.[^fodkodrasz]
페이지는 시연의 PR 설명에서 위험과 롤백을 밝히지만
실행 중 권한을 어떻게 제한하는지는 말하지 않는다.

## 인사이트

### 어시스턴트 제품의 경쟁이 코드 에이전트로 수렴한다

대화형 어시스턴트가 코드 에이전트와 한 제품으로
합쳐진다는 방향은 여러 회사에서 보인다.
코딩이 가장 측정하기 쉽고 값을 매기기 쉬운 장기 과제이기 때문이다.
Vibe라는 이름이 코딩 용어를 제품 전체의 이름으로 삼은 것도 이 수렴을 말한다.

### 데이터 상주가 유럽 회사의 차별점이 된다

Sovereign AI를 내세우는 메뉴 구조와 데이터 상주,
온프레미스 배포 약속은 같은 방향이다.
기능 수준이 비슷해지면 어디에서
누구의 통제 아래 돌아가는지가 선택 기준이 될 수 있다.
다만 이 기준은 대형 고객에게만 유효하고
개인과 소규모 팀은 구독의 가격과 한도를 본다.

HN의 반응은 이 차별점이 얼마나 단단한지를 시험한다.
Fnoord는 AMSL이 Mistral을 사내 설치로 망 분리 환경에서 쓴다고
적었는데,[^Fnoord] 이는 Enterprise 약속이 실제 고객에게 쓰이는 사례다.
brokegrammer는 Mistral 사용자 다수가
미국이나 중국을 지지하지 않으려는 정치적 이유로 쓰며
유럽에서 호스팅된다는 점이 주된 판매 포인트라고 보았다.[^brokegrammer]
luplex는 미국 회사의 GDPR 준수가 클라우드법 때문에 법적으로 다투어지고
데이터센터가 유럽에 있어도 마찬가지라고 했다.[^luplex]
steinwinde는 개인정보가 미국에 저장되는 하위 처리자(Intercom)가 약관에 있는
듯하다며 유럽적이고 GDPR을 준수한다는 평가를 의심했다.[^steinwinde]
데이터 상주를 파는 회사의 약속은 모델 서버뿐 아니라 지원 도구 같은 주변 하위
처리자까지 같은 기준으로 지켜져야 성립한다는 점이 이 논쟁에서 드러난다.

### 에이전트의 좋은 결과물은 범위를 정하는 기술이다

시연에서 PR을 작게 유지하고 나머지를 별도 이슈로 돌린 것은
에이전트가 좋은 결과를 내는 방식의 한 예다.
작업 범위, 시험, 롤백 방법을 함께 내놓으면 사람의 검토 비용이 줄어든다.
이 시연이 대표 사례인지는 알 수 없지만
기대하는 결과의 모양은 분명하게 보여 준다. 

---

[^Joeri]: <https://news.ycombinator.com/item?id=50775703>

[^schmorptron]: <https://news.ycombinator.com/item?id=50776252>

[^jbellis]: <https://news.ycombinator.com/item?id=50775789>

[^dangoodmanUT]: <https://news.ycombinator.com/item?id=50779809>

[^kaffekaka]: <https://news.ycombinator.com/item?id=50776371>

[^baoooooooooooo]: <https://news.ycombinator.com/item?id=50775472>

[^MBCook]: <https://news.ycombinator.com/item?id=50778683>

[^mvid]: <https://news.ycombinator.com/item?id=50775700>

[^tensor]: <https://news.ycombinator.com/item?id=50780555>

[^tjwebbnorfolk]: <https://news.ycombinator.com/item?id=50780964>

[^tjwebbnorfolk-capacity]: <https://news.ycombinator.com/item?id=50780988>

[^imtringued-luna]: <https://news.ycombinator.com/item?id=50782141>

[^adev_]: <https://news.ycombinator.com/item?id=50783158>

[^ctolsen]: <https://news.ycombinator.com/item?id=50785553>

[^jacobgorm]: <https://news.ycombinator.com/item?id=50785057>

[^mvid-refund]: <https://news.ycombinator.com/item?id=50785616>

[^lloeki]: <https://news.ycombinator.com/item?id=50782193>

[^imtringued-sandbox]: <https://news.ycombinator.com/item?id=50781995>

[^fodkodrasz]: <https://news.ycombinator.com/item?id=50782398>

[^Fnoord]: <https://news.ycombinator.com/item?id=50780616>

[^brokegrammer]: <https://news.ycombinator.com/item?id=50782600>

[^luplex]: <https://news.ycombinator.com/item?id=50782219>

[^steinwinde]: <https://news.ycombinator.com/item?id=50782461>
