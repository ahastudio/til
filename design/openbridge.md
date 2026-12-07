# OpenBridge: 산업용 UI 디자인 시스템

<https://www.openbridge.no/>

<https://github.com/Ocean-Industries-Concept-Lab/openbridge-webcomponents>

HN 토론: <https://news.ycombinator.com/item?id=50778049> (424점, 97개 댓글)

GN 토론: <https://news.hada.io/topic?id=38443>

## 소개

OpenBridge는 해사(maritime)와 산업 현장의
인터페이스를 위한 오픈소스 디자인 시스템이자 가이드라인이다.
사이트는 안전하고 효율적이고
확장 가능한 인터페이스를 만들기 위한 것이라고 소개한다.
오슬로 건축디자인대학(AHO)의
Ocean Industries Concept Lab(OICL)이 개발을 이끈다.[^faq]
설립자는 인터랙션 디자인 교수 Kjetil Nordby다.[^jip]
2017년부터 노르웨이 연구위원회와 EU가 지원한 연구 프로젝트를 거치며
발전했고, 첫 공개 오픈소스 버전은 2020년 3월에 나왔다.[^about]

### 해결하려는 문제

한 선박에 수십 개의 시스템이 있고
각각 인터페이스와 상호작용 방식과 정보 표현이 다르다.
이 불일치가 교육 비용을 키우고 효율을 떨어뜨리며 사고
위험을 높인다고 사이트는 설명한다.[^about]
OpenBridge는 애플리케이션 구조, 스타일, 아이콘,
정보 시각화의 표준을 제공해 이 문제를 줄이겠다고 한다.[^about]
기대 효과로 비용 절감, 안전성 향상, 학습 속도, 규정 준수를 든다.

### 디자인 자원

디자이너는 Figma의 OpenBridge 라이브러리와 아이콘 팩으로 작업한다.
사례 문서는 풍력 보조 추진, 조언 시스템, 통합 시스템, 계기, 자동화,
AR 프레임워크, 작은 화면, 경보(BAM·CAM), 애플리케이션 패턴을 다룬다.[^design]
BAM은 IEC 62923이 다루는 Bridge Alert Management, 곧 선교의 경보 관리다.[^about]
4.0과 5.0 버전의 문서는 더 이상 유지하지 않고 아카이브에 둔다.[^design]

### 코드 라이브러리

코드는 Lit 기반 웹 컴포넌트로 만들었고 TypeScript를 쓴다.
저장소는 핵심 라이브러리 아래에 Vue, React, Angular,
Svelte용 자동 생성 래퍼 패키지를 두고, Storybook과 라이브 데모를 제공한다.
v1.0.0은 컴포넌트 200개 이상을 구현한 첫해의 마무리였고,
노르웨이의 Sverre Magnus 왕자가 공식으로 공개했다.
v2.0.0은 약 60개 컴포넌트와 약 100건의 수정을 더했다.
`develop` 브랜치는 `next`, `stable` 브랜치는
분기마다 갱신되어 `latest`로 npm에 배포한다.

### 규정

가이드라인은 IMO의 SOLAS V장 15규칙, MSC/Circ.982,
MSC.1/Circ.1609(S-Mode), IEC 62288, IEC 62923(BAM), W3C의 WCAG 2.1,
Google Material v3의 아이콘 지침을 고려했다고 밝힌다.[^about]
OpenBridge를 쓴 제품에 대한 공식 승인 절차는 아직 없고,
자발적 준수 제도를 도입할 수 있다고 한다.[^about]
FAQ는 OpenBridge를 쓰는 각 애플리케이션이 해당 용도와
지역의 규정에 맞게 따로 조정해야 한다고 덧붙인다.[^faq]

### 라이선스와 재원

각 버전과 각 커밋은 공개 후 180일 동안 AGPL-3.0-only이고,
그 뒤에는 Apache 2.0으로도 쓸 수 있다.
산업 공동 프로젝트(JIP) 회원은 변경 날짜 전에도
AGPL 의무 없는 상업 라이선스를 받는다.
JIP 2단계의 현금 기여는 소 2만~5만 NOK, 중 5만~15만 NOK, 대 15만~25만 NOK 세
구간이고, 설계 가이드의 남은 변형 6,000여 개를 구현하는 것이 목표다.[^jip]
연구 프로젝트로는 MishMash, Norwegian Maritime AI Centre,
OpenZero, OpenRemote, OpenAR 등이 진행되거나 끝났다.[^about]

## 분석

### 표준으로 접근한다

이 프로젝트는 컴포넌트 모음이 아니라 규정과 연구에 근거한 표준을 지향한다.
해사 규정을 고려 대상으로 명시하고, 연구 프로젝트마다 AR,
원격 운항, 에너지 같은 영역을 확장한다.
일관된 표준이라는 주장의 근거가 연구 이력과 규정 참조에 놓인다.

HN의 atombender는 UI가 형편없다는 비판이 많지만 AHO와 노르웨이 연구위원회,
Lloyd's Register Foundation, EU가 참여한 프로젝트이며
IEC 62288과 IMO 지침, DNV 선급 표기에 맞춰 개발되었다고 썼다.[^atombender]
dhx는 데모가 ECDIS UI가 아니며, IHO S-52가 요구하는
시간대별 색상 모드를 데모가 구현한다고 짚었다.[^dhx]

### 밝기를 네 단계로 나눈다

HN의 jeroenhd는 밤, 어둠, 밝음, 아주 밝음의
네 가지 밝기 단계를 가장 인상적으로 꼽았다.[^jeroenhd-bright]
라이트와 다크 두 가지에 그치는 다른 인터페이스와 달리 환경 조도에
맞추는 설계가 기본에 들어 있다는 평가다.

### 라이선스가 시간으로 열린다

AGPL을 먼저 적용하고 180일 뒤 Apache 2.0을 허용하는 구조다.
HN의 jeroenhd는 이 모델이 기업의 무임승차를 막으려는 것으로 보이지만
충분히 열려 있다고 평가했다.[^jeroenhd-license]
JIP 회원에게는 지연 없는 상업 사용을 주어 개발 재원을 마련하는 설계이기도 하다.

## 비평

### 대비와 가독성에 대한 지적이 갈린다

HN에서 가장 많은 반론은 데모의 대비가 낮다는 것이다.
Animats는 선교 계기의 UI로 소개된 화면이 옅은 회색 위의 짙은 회색이고
위젯에 테두리가 없으며, 해사 계기는
직사광선부터 폭풍 속 밤까지 읽혀야 한다고 썼다.[^animats]
상업 항공기의 ARINC 661은 읽기 쉬운 것이 먼저이고
예쁜 것은 다음인데, OpenBridge는 쓸모보다 멋이
먼저인 최신 웹 디자인에 가깝다는 비교도 했다.[^animats-arinc]

반대로 frank00001은 선교는 바깥을 보려고 거의 어둡게 유지하므로
비행기와 반대 환경이라고 설명했다.[^frank00001]
rkagerer는 선박이 야간 시력을 보존하려고 선교 조명을 줄이고
붉은 불빛을 쓰기도 한다고 덧붙였다.[^rkagerer]
nomel은 제품 홍보 사진의 선교가 밝고 고대비 반전을 쓰고
있다며 어둠이 필수라는 주장에 반대했다.[^nomel]
조도가 환경마다 다르다는 점은 합의되지만,
기본 팔레트가 어느 환경에 맞는지는 갈린다.

### 숫자와 단위를 떨어뜨려 놓는다

mopsi는 위젯이 네 가지 글자 크기를 쓰고 단위가 숫자와 떨어져 있어 `30`과
`30`이 퍼센트인지 RPM인지 기억에 의존해야 한다고 지적했다.[^mopsi]
산업 인터페이스 설계 경험을 근거로 `라벨, 값, 단위` 순서가 가장 읽기 쉽고
말하는 순서와 같아야 한다는 원칙을 말했다.[^mopsi-rule]
이에 AlienRobot은 매일 쓰는 숙련자에게 정적 정보는 공간을 낭비하므로
위치가 고정되어 있으면 문제가 없다고 반박했다.[^alienrobot]
V__도 항공기 UI에 단위와 라벨이 빠진 경우가 많다고 맞섰다.[^v-underscore]
어느 쪽 가정이 맞는지는 운영자를 대상으로 한 사용 테스트가 있어야 가려진다.

### 터치 화면이 제어에 맞는지 묻는다

structural은 이런 화면이 정보 표시에는 좋지만 제어에는 나쁜데도 더 작고
싸게 만들려고 제어까지 화면에 올렸으며, 사고가 나야 그 방식이
새롭지도 좋지도 않다는 점이 받아들여진다고 썼다.[^structural]
detourdog는 젖은 손에서는 터치 화면이 듣지 않고,
먹통이 된 화면이 터치 미인식 때문인지 시스템 정지 때문인지 알 수 없다며
항해 계기에는 물리 손잡이를 선호한다고 했다.[^detourdog]
OpenBridge는 표시와 제어를 모두 다루므로,
이 질문이 규정 준수나 컴포넌트 수와 별개로 남는다.

### 제조사가 쓸 이유가 약하다

moonlighter는 해사 시장의 큰 업체가 Furuno, Raymarine,
Garmin이고 선장들은 어느 회사의 UI에 익숙한지로 고른다고 썼다.
OpenBridge로 표준화하면 업체의 차별 요소가
사라지므로 큰 업체가 채택할 유인이 없다는 것이다.[^moonlighter]

## 인사이트

### 규정을 인용하는 것과 사용 테스트는 다른 증거다

규정 참조와 연구 이력은 설계의 근거를 보여 주지만
읽기 쉬운지는 보여 주지 않는다.
jcranmer는 SCADA 시스템을 위키피디아로만 읽은
디자이너의 작품 같다고 썼다.[^jcranmer]
이 평가의 맞고 틀림과 별개로, 표준을 내세우는 프로젝트는
운영자 대상의 읽기 속도와 오독률 같은 측정값을 함께 내놓을 때 설득력이 커진다.

### 산업 UI는 웹 디자인 유행과 다른 기준을 쓴다

비판의 상당수는 같은 한 가지로 모인다.
Animats가 ARINC 661을 들어 말한 대로 항공과 해사의 계기에서는
대비와 판독성이 앞서고 미학은 그 뒤라는 전통이 있다.
OpenBridge가 웹 디자인의 현대적 감각을 해사에 들여온다는
목표는 이 전통과 부딪히는 지점에서 시험받는다.

### 업종 표준은 사용자보다 공급자의 구조로 갈린다

공개된 표준이 있어도 제조사의 이익 구조가 바뀌지 않으면 채택은 느리다.
starkparker는 Ignition HMI가 산업 시스템에 이 라이브러리를
통합했다고 소개했다.[^starkparker]
해사가 아닌 산업 소프트웨어의 위젯 수요가 먼저 생기고
그 쪽에서 레퍼런스가 쌓일 가능성을 보여 주는 사례다.

---

[^about]: OpenBridge, [About OpenBridge | Explore maritime UI standards — OpenBridge](https://www.openbridge.no/about-openbridge)

[^jip]: OpenBridge, [JIP info | Discover OpenBridge Developments — OpenBridge](https://www.openbridge.no/jip-info-1)

[^design]: OpenBridge, [Design | Explore Design Resources — OpenBridge](https://www.openbridge.no/design)

[^faq]: OpenBridge, [FAQs 1 — OpenBridge](https://www.openbridge.no/faqs)

[^atombender]: <https://news.ycombinator.com/item?id=50782801>

[^dhx]: <https://news.ycombinator.com/item?id=50784405>

[^jeroenhd-bright]: <https://news.ycombinator.com/item?id=50778450>

[^jeroenhd-license]: <https://news.ycombinator.com/item?id=50779604>

[^animats]: <https://news.ycombinator.com/item?id=50780397>

[^animats-arinc]: <https://news.ycombinator.com/item?id=50781155>

[^frank00001]: <https://news.ycombinator.com/item?id=50781931>

[^rkagerer]: <https://news.ycombinator.com/item?id=50782730>

[^nomel]: <https://news.ycombinator.com/item?id=50782189>

[^mopsi]: <https://news.ycombinator.com/item?id=50783396>

[^mopsi-rule]: <https://news.ycombinator.com/item?id=50784755>

[^alienrobot]: <https://news.ycombinator.com/item?id=50783667>

[^v-underscore]: <https://news.ycombinator.com/item?id=50783731>

[^structural]: <https://news.ycombinator.com/item?id=50779435>

[^detourdog]: <https://news.ycombinator.com/item?id=50783620>

[^moonlighter]: <https://news.ycombinator.com/item?id=50779264>

[^jcranmer]: <https://news.ycombinator.com/item?id=50781085>

[^starkparker]: <https://news.ycombinator.com/item?id=50781062>
