# NSA PQC 즉시 전환 권고

원문: [NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/)

HN 토론: <https://news.ycombinator.com/item?id=50730738> (2393점, 1175개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/ysw16u/nsa_advises_immediate_transition_post> (140점, 76개 댓글)

GN 토론: <https://news.hada.io/topic?id=38259>

## 요약

미국 국가안보국(NSA)이 2026년 12월 2일에 낸 보도자료다.
NSA는 국가안보시스템(National Security Systems, NSS)의 소유자, 운영자,
공급업체에 양자 내성 암호(post-quantum cryptography, PQC)로의 전환을
즉시 앞당기라고 권고한다.
현대화를 미루면 민감한 정보가 노출되고 비용이 늘며 핵심 임무 시스템이
차질을 빚는다는 것이 이유다.

권고의 직접적인 근거는 두 가지다.
하나는 Frontier SI 기업들이 미국 정부와 협의해 현재 쓰이는 일부 암호
시스템의 보안에 영향을 주는 최근 발견을 책임 있게 공개했다는 점이다.
이 위협이 양자 컴퓨팅에 대한 기존 우려와 겹쳐 민감 정보를 지키는 암호
시스템에 중대한 위협이 된다고 NSA는 쓴다.
다른 하나는 적대 세력이 이미 암호화된 정보를 수집하고 있으며, 해독 능력이
생기는 때를 기다린다는 점이다.

펌웨어 서명과 하드웨어 신뢰 기반(hardware root of trust)은 장치 수명
동안 알고리즘을 바꾸기 어렵다는 점이 따로 강조된다.
구매 단계에서 양자 내성 보호를 넣지 않으면 영속적인 취약점이 생기고 하드웨어
교체 비용이 든다고 한다.

NSA가 NSS 소유자와 운영자에게 요구하는 일은 세 가지다.
상업용 국가안보 알고리즘 모음 2.0(Commercial National Security Algorithm
Suite 2.0, CNSA 2.0)의 구현을 우선하고, 양자에 취약한 암호 의존성을 찾고,
현대화 계획을 세우는 것이다.
이와 함께 계속 우선해야 할 조치로 여섯 가지를 든다.

- 공개 키 알고리즘, 디지털 서명, 펌웨어 검증 수단을 포함한 암호 의존성 목록화
- 갱신이 어려운 양자 내성 펌웨어 서명과 하드웨어 신뢰 기반의 우선 도입
- 조달 시 CNSA 2.0 요건 명시와 적절히 검증된 제품 우선
- 이미 배치된 장비의 전환 계획 수립, 필요하면 하드웨어 교체 포함
- 알고리즘 갱신에 필요한 연산 능력과 메모리를 갖춘 cryptographic agility 확보
- 적용되는 요건에 따른 양자에 취약한 시스템의 추적과 보고

다음 단계는 암호 의존성 목록화, 위험 평가, 분류와 구현의 세 단계로
적혀 있고, 공급업체의 PQC 준비 상태를 확인하고 완화 조치를 지금 시행하라는
말이 붙는다.
보도자료는 NSA가 같은 날 낸 권고문 Immediate Actions to Push Toward
Post-Quantum과 PQC 자료 허브를 관련 링크로 단다.

## 분석

### 발표가 이름을 대지 않는 것

보도자료는 어떤 알고리즘이 위협받는지, 발견이 어떤 종류의 공격인지 밝히지
않는다.
문장에 나오는 것은 Frontier SI 기업이 정부와 협의해 공개한 발견이 현재 쓰이는
일부 암호 시스템의 보안에 영향을 준다는 사실뿐이다.
그래서 보도자료에서 사실로 읽히는 것은 권고의 방향과 조치 목록이고,
무엇이 깨졌는가는 보도자료 바깥의 추론에 속한다.

보도자료가 Frontier SI라고만 쓰는 SI도 설명이 없다.
Lobste.rs의 chc4는 대통령 행정명령이 인공지능을 super intelligence로 바꿔
부르게 했고 정부 기관이 그 용어를 쓴다고 적었다.[^chc4]

### 두 위협을 한 문장에 묶는 구성

보도자료는 새 발견의 위협과 양자 컴퓨팅에 대한 기존 우려를 나란히 놓는다.
양자 컴퓨터가 실용 수준이 되기 전이라도 지금 수집한 암호문을 나중에
풀 수 있다는 논리가 뒤를 받친다.
이 논리는 지금 수집하고 나중에 복호화(harvest now, decrypt later)로 불리며,
보호 기간이 긴 정보일수록 전환 시점이 앞당겨진다.

Filippo Valsorda는 같은 날 쓴 글에서 이 구성을 읽는다.
그는 양자 컴퓨터의 큰 진전이 어디에도 언급되지 않으므로 이 발견이 고전
공격일 가능성이 크다고 본다.[^filippo-post]
이것은 보도자료에 적힌 사실이 아니라 한 암호 엔지니어의 해석이다.
Lobste.rs의 harrigan은 CNSA 계열이 2015년 무렵부터 NSS에 P-384를 요구해
왔다고 짚었고,[^harrigan]
tuxes는 이 발표를 최근 결과가 NSA의 PQC 추진을 약화하지 않는다고 NSS 운영자에게
알리는 것으로 읽었다.[^tuxes]

### 대상은 NSS, 영향은 그 바깥까지

권고의 수신자는 NSS와 그 공급업체다.
다만 NSS 공급망에 들어가려는 제품은 CNSA 2.0을 따라야 하므로, 조달 요건을
명시하라는 항목은 민간 제품 일정에도 영향을 준다.
HN에서 6thbit는 NSA의 PQC 추진이 기업 서비스 제공자의 도입을 앞당길 것이며,
Cloudflare가 정한 2029년 전면 PQC 목표가 2028년으로 당겨질 수 있다고
전망했다.[^6thbit]
이는 댓글 작성자의 예측이다.

또 다른 논점은 하이브리드 방식이다.
AlanYx는 CNSA 2.0이 순수 PQC를 밀며 2033년까지 고전 알고리즘 구성 요소를
금지하고 하이브리드는 상호 운용 때문에 전환기에만 용인한다고 적었다.
그는 NIST가 하이브리드를 권장하고 ANSSI와 BSI가 NIST 쪽, NCSC와 ASD가 NSA 쪽에
가깝다고 정리했다.[^alanyx]
보도자료는 하이브리드를 언급하지 않는다.

## 비평

### 이름 없는 위협은 긴급성을 검증할 수 없게 한다

권고의 강도는 즉시라는 단어에 실려 있지만, 그 강도를 지탱하는 발견의 내용은
공개되지 않았다.
읽는 사람은 어느 알고리즘을 먼저 바꿔야 하는지, 어느 정도 시간이 있는지
보도자료에서 알 수 없다.
HN의 bananaquant는 기술적 세부가 없는 상태에서 보이는 주된 근거는 수집된
암호문이 나중에 풀릴 수 있다는 점이며, 현재 알고리즘이 깨졌다는 말은
아니라고 읽었다.[^bananaquant]
같은 문장이 두 가지로 읽히는 것 자체가 정보 부족의 증거다.

aftbit는 AI가 고전 알고리즘의 수학을 공격할 수 있다면 PQC가 검증된 기존
알고리즘보다 강하다고 볼 이유가 무엇이냐고 물었고,[^aftbit]
답글에서 aseipp는 격자 문제가 오래 연구된 방정식 풀이 문제와 닮았다는 점을
이유로 들었다.[^aseipp]
다만 이는 PQC가 새 발견에 면역이라는 근거가 아니라 기존 연구가 두터운 영역이라는
설명에 그친다.

### 같은 날의 두 메시지가 온도를 다르게 말한다

HN의 RobinL은 같은 날 나온 다른 보도자료를 인용했다.
그 글은 최근 SI의 발전이 해당 암호에 즉각적이고 광범위한 위협을 주지는
않는다고 평가하면서도 산업계와 정부가 디지털 기반을 신속히 업그레이드해야
한다고 말한다.[^robinl]
즉시 전환을 권고하는 글과 즉각적이고 광범위한 위협은 아니라는 글이 같은 날
함께 나왔고, 두 글의 독자가 다르다는 사정은 어디에도 적혀 있지 않다.
둘을 조화시키는 방법으로 위협이 지금은 소수에게만 현실적이라는 해석이
가능하지만, 이는 추론이다.
Lobste.rs의 owen은 앞선 문장의 공개가 격자 암호에 대한 이론 공격이었다고
보고, 두 메시지가 모순이 아니라 PQC에는 위협이 없고 고전 알고리즘에는 있다는
뜻이라고 읽었다.[^owen]

### 숨은 정보가 만드는 소문의 공백

공개된 정보가 적을수록 해석은 외부에서 채워진다.
HN의 CSMastermind는 Cloudflare 최고경영자가 Twitter에서 브리핑을 받았다고
밝히고 RSA나 타원곡선 암호를 쓰는 모든 것을 의심하라고 답했다고
전했다.[^csmastermind]
이 내용은 전언의 전언이며 NSA 문서가 확인해 주는 바가 없다.
권고 자체는 신중한 문장인데, 그 공백에 더 강한 문장들이 들어차는 구조다.

## 인사이트

### 펌웨어 서명이 먼저 시한을 받는다

보도자료가 펌웨어 서명과 하드웨어 신뢰 기반을 따로 떼어 말하는 이유는 교체
주기에 있다.
서버 소프트웨어는 인증서를 바꾸면 되지만, 공장에서 굳힌 신뢰 기반은 장치가
퇴역할 때까지 남는다.
그래서 권고의 구체적 요구가 알고리즘 선택보다 조달 단계의 요건 명시에 쏠려
있다.
지금 사는 장비의 서명 방식이 10년 뒤의 위험을 정한다.

### 알고리즘 교체 능력이 평가 항목이 된다

여섯 가지 조치 중 암호 민첩성은 특정 알고리즘이 아니라 갱신 능력을 요구한다.
연산 능력, 메모리, 용량의 여유를 미리 확보하라는 말은 어느 알고리즘이 다음에
깨질지 모른다는 전제를 깔고 있다.
이 전제는 이번 발견이 무엇이든 성립하고, 그래서 이 항목은 발견의 내용이
공개되지 않아도 따를 수 있는 조치다.

### 일정표가 위험 평가보다 먼저 움직인다

권고는 위협의 크기를 숫자로 말하지 않고 일정의 방향만 말한다.
이런 방식에서는 기관이 먼저 달력을 당기고, 민간이 그 달력에 맞춰 위험을
역산한다.
Anthropic의 격자 암호 결과를 둘러싼 소동은 Ben Recht가 쓴 글에서
[Cryptopocalypse](cryptopocalypse.md), 암호 사고 검토 그룹의 성명에서
[CIRG](cryptography-incident-review-group.md)와
[격자 결과 평가](anthropic-lattice-cryptography-findings.md)로 따로 다뤄진다.
그 소동과 이 보도자료가 같은 주에 겹쳤다는 점은 사실이지만, 둘의 인과는
보도자료에 적혀 있지 않다.

---

[^filippo-post]: Filippo Valsorda, [What to Make of the NSA Advisory](https://words.filippo.io/nsa-advisory/), 2026-12-02

[^6thbit]: <https://news.ycombinator.com/item?id=50731699>

[^alanyx]: <https://news.ycombinator.com/item?id=50732344>

[^aftbit]: <https://news.ycombinator.com/item?id=50731897>

[^aseipp]: <https://news.ycombinator.com/item?id=50732564>

[^bananaquant]: <https://news.ycombinator.com/item?id=50731168>

[^robinl]: <https://news.ycombinator.com/item?id=50730989>

[^csmastermind]: <https://news.ycombinator.com/item?id=50741464>

[^harrigan]: <https://lobste.rs/s/ysw16u/nsa_advises_immediate_transition_post#c_aglbxr>

[^tuxes]: <https://lobste.rs/s/ysw16u/nsa_advises_immediate_transition_post#c_qdcwu6>

[^chc4]: <https://lobste.rs/s/ysw16u/nsa_advises_immediate_transition_post#c_9epmth>

[^owen]: <https://lobste.rs/s/ysw16u/nsa_advises_immediate_transition_post#c_x5gmnc>
