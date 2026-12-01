# GitButler의 Fair Source 전환

원문: [GitButler is now Fair Source | Butler's Log](https://blog.gitbutler.com/gitbutler-is-now-fair-source)

HN 토론: <https://news.ycombinator.com/item?id=41184037> (94점, 102개 댓글)

GN 토론: <https://news.hada.io/topic?id=16281>

## 요약

GitHub와 GitButler의 공동 창업자 Scott Chacon이 2024년 8월 6일에 GitButler
블로그에 쓴 글로, 읽는 데 4분이 걸린다.
GitButler가 Fair Source 운동의 첫 회원사 가운데 하나가 되었다는 발표다.
Fair Source는 폐쇄 소스를 기본값으로 두던 회사가 소스를 공개하도록 돕겠다는
움직임이라고 소개한다.

글은 몇 달 전 클라이언트 소스 코드를 GitHub에 공개한 데서 출발한다.
공개 전 몇 주 동안 팀은 어떤 라이선스를 쓸지 오래 논쟁했다고 한다.
사용자가 코드를 보고 배우고 빌려 쓰게 하고 싶지만, 투자자와 직원이 있고 제품
위에 수익 사업을 세워야 하기 때문이다.
AGPL과 BUSL이 후보였고, Sentry가 Codecov 소스를 공개하면서 같은 고민을 겪는 것을
보고 Sentry가 새로 만든 Functional Source License(FSL)를 따르기로 했다.

글은 FSL을 경쟁 금지 조항이 있고 2년 뒤 MIT 같은 허용적 라이선스로 바뀌는 사업
친화적 라이선스로 설명한다.
자유와 개방성과 보호 사이의 균형이 맞는다고 보며, 소스를 공개하면서 방어 가능한
사업을 짜느라 애쓰지 않아도 된다는 점을 이점으로 든다.
다만 경쟁 금지 때문에 OSI 기준을 충족하지 못하므로 오픈 소스라고 부를 수 없고,
소스 공개(source available)라는 표현은 약하고 오해를 부른다고 보았다.
그래서 Sentry와 같은 처지의 회사들이 모여 정한 이름이 Fair Source다.

글은 마지막에 폐쇄 소스 소프트웨어를 가진 회사에 Fair Source를 검토해 보라고
권한다.
사용자의 자유와 개발자의 지속 가능성을 함께 잡는 새 소스 코드 라이선스 방식으로
더 많은 소프트웨어를 공개하자는 호소다.
같은 날 나온 자매 글 「The Future of Open Source」와 Sentry의 글, Chad
Whitacre의 「The Historical Case for Fair Source」를 배경 자료로 안내한다.

## 분석

### 중심 주장은 이름을 붙여서 선택지를 만든다는 것이다

글이 푸는 문제는 법이 아니라 이름이다.
라이선스는 이미 있었고(FSL), 그 라이선스로 공개한 소스를 무엇이라 부를지가 빠져
있었다는 것이다.
오픈 소스라고 부르면 OSI 정의에 어긋나고, 소스 공개라고 부르면 약하다는 두 가지
이유 때문에 제3의 이름이 필요했다고 쓴다.
이 구도는 Sentry가 2023년 Codecov 소스를 오픈 소스라고 소개했다가 비판받은
경험과 이어진다.
Sentry의 David Cramer는 당시 글에서 이 용어 사용이 실수였다고 인정했고, 자신들이
쓰는 BUSL이 자유에 대한 제한 때문에 OSI 기준을 충족하지 못한다고
설명했다.[^sentry-lets-talk]

### Fair Source의 정의는 세 가지 조건이다

글 자체는 정의를 길게 풀지 않고 링크로 넘긴다.
Sentry의 발표문은 Fair Source를 공개적으로 읽을 수 있는 소프트웨어이면서,
생산자의 사업 모델을 지킬 최소한의 제한 아래 사용과 수정과 재배포를 허용하고,
지연된 오픈 소스 공개(DOSP)를 거치는 소프트웨어로 정의한다.[^sentry-fair]
첫째와 셋째 조건은 선을 분명히 긋고, 둘째 조건 안에서 다양한 시도를 허용하겠다는
것이 Sentry의 설명이다.
Sentry의 FSL 외에 Keygen의 Fair Core License(FCL)와 MariaDB의 BUSL도 이 정의에
맞는 라이선스로 인정한다고 한다.[^sentry-fair]
DOSP는 회사가 망하거나 소프트웨어를 원치 않는 방향으로 끌고 가도 커뮤니티나 다른
회사가 이어받을 수 있게 하는 장치이며, 오픈 코어와 구별되는 지점이라고 Sentry는
쓴다.[^sentry-fair]

### GitButler 저장소가 쓰는 라이선스

GitButler 저장소의 LICENSE 파일은 제목이 Functional Source License, Version 1.1,
MIT Future License이고 약칭은 FSL-1.1-MIT이며, 저작권 표기는 GitButler Inc의
2023년부터 2024년까지다.[^gb-license]
원문이 말한 대로 2년 뒤 MIT로 바뀌는 변형을 쓰는 것이다.
저장소는 2023년 1월에 만들어졌고, GitHub의 라이선스 판별은 표준 SPDX 식별자가
아니라 other로 표시한다.
그래서 도구가 라이선스를 자동으로 분류하는 환경에서는 오픈 소스 라이선스가 아닌
것으로 다뤄질 수 있다.

## 비평

### 원문이 설명하지 않는 부분

글은 FSL의 핵심인 경쟁 금지 조항이 정확히 무엇을 막는지 쓰지 않는다.
HN의 snotrockets는 라이선스의 경쟁 사용 정의가 폭넓게 읽힐 수 있어 상업
환경에서는 지뢰밭처럼 보인다고 우려했다.[^snotrockets]
WesolyKubeczek도 경쟁의 의미를 규정하는 일이 어려울 것이라며, 제품 이용 조건이
여러 번 번복된 다른 사례를 떠올렸다.[^wesolykubeczek]
원문은 이 우려에 답하지 않으므로, 도입을 고려하는 쪽은 라이선스 본문의 경쟁 사용 정의를 읽어야 한다.

### 두 해라는 기간과 이름의 설득력

HN의 layer8은 두 해 동안 소스가 닫혀 있어도 이를 도입하려는 회사는 두 해 묵은
코드 위에서도 사업을 할 수 있으니, 두 해는 이 모델을 매력적으로 만들기에 너무
짧을 수 있다고 걱정했다.[^layer8]
이름에 대해서는 samatman이 오픈 소스와 나란히 놓이는 순간 Fair Source가 덜 열려
있으면서 오픈 소스도 충분히 공정하다는 비교가 이름 자체에 들어 있다고
불편함을 적었다.[^samatman]
3np는 새 용어를 받아들이지 말고 라이선스를 이름(FSL)으로 부르거나 이미 쓰이는
source-available로 분류하자고 했고, Fair Source 로비 단체와 이 라이선스의 관계
때문에 혼동되는 이름이 의도된 것일 수 있다고 의심했다.[^3np]
글은 소스 공개가 약한 표현이라고 했지만, 이 이름이 더 정확한 표현인지에 대한
근거는 쓰지 않는다.

### 사업적 성과의 근거

Sentry의 발표문은 1만 개가 넘는 조직의 컴플라이언스 부서가 Fair Source 라이선스
아래 Sentry를 내부에서 돌려도 안전하다고 판단했고, 이것이 Sentry의 경제적 기반을
흔들지 않았다고 말한다. 클라우드 고객은 10만 곳, 연 매출은 1억 달러를 넘었다고
한다.[^sentry-fair]
이는 Sentry가 자사 사례를 밝힌 수치이며, GitButler의 선택이 같은 결과로
이어지는지는 이 글에서 확인되지 않는다.
GitButler 글은 제품의 매출이나 공개 뒤 변화를 쓰지 않는다.

## 인사이트

### 라이선스 논쟁이 갈리는 지점

HN 스레드는 사실상 한 질문으로 갈렸다.
오픈 소스가 최선이라는 쪽에서 andrewstuart2는 모든 클라우드가 리눅스를 돌릴 수
있기 때문에 경쟁자 가운데 고를 수 있다는 점을 들어, 엄격한 오픈 소스가 세상에
가장 큰 이익이라고 보았다.[^andrewstuart2]
반대쪽의 hn_throwaway_99는 어떤 종류의 소프트웨어에서는 이익을 얻는 쪽이 Google,
Amazon, Microsoft뿐이라면 그것이 최선의 이익이라고 할 수 없다고 했고, 사례에
따라 다르다고 답했다.[^hn_throwaway_99]
godelski는 투명하게 코드를 개발해 생계를 잇기 어렵다는 사실이 수십 년의 경험으로
드러났다고 보태, 이 선택의 동기를 정리했다.[^godelski]
한쪽은 자유의 범위를, 다른 쪽은 만드는 사람이 대가를 받는 경로를 먼저 세우는
점에서 의견이 갈린다.

### AGPL로는 왜 안 되는가

MadsRC는 AGPL로 모두에게 공개하고 자신들에게는 상용 라이선스를 주는 이중
라이선스가 더 간단하지 않느냐고 물었다.[^madsrc]
weinzierl은 MongoDB가 AGPL로는 클라우드 사업자를 충분히 막지 못해 소스 공개
모델로 옮겼다고 답했고,[^weinzierl]
Sentry의 whit537은 회사들이 개별적으로 자체 호스팅하는 것은 허용하되 경쟁 SaaS만
막고 싶은데 많은 회사가 AGPL을 일괄 금지해 쓰지 못한다는 점을 이유로
들었다.[^whit537]
이 대화는 Fair Source가 오픈 소스의 변형이 아니라 AGPL이 풀지 못하는 두
문제(클라우드 사업자와 기업의 AGPL 금지)를 겨냥한 별도 선택이라는 점을 보여
준다.

### 도입 전에 살펴볼 것

이 글이 주는 실용적 질문은 어떤 소스가 어떤 조건에서 쓰이는지다.
FSL 소스를 사내에서 쓰거나 고쳐 쓰는 것은 허용되지만 경쟁 제품으로 되파는 것은
막히므로, 사내 도구와 상용 제품에 쓰는 경우를 나눠 라이선스 본문의 경쟁 사용
정의와 대조해야 한다.
개발 도구를 고르는 팀이라면 도구의 라이선스가 오픈 소스인지 FSL 같은 소스 공개
방식인지를 도입 기준표에 넣어 둘 만하다.
이는 이 문서가 도출한 점검 방법이며 원문이 제안한 것은 아니다.

---

[^sentry-lets-talk]: Sentry Blog, [Let's Talk About Open Source](https://blog.sentry.io/lets-talk-about-open-source/), 2023-08-03

[^sentry-fair]: Sentry Blog, [Sentry is now Fair Source](https://blog.sentry.io/sentry-is-now-fair-source/), 2024-08-06

[^gb-license]: GitHub, [gitbutlerapp/gitbutler LICENSE.md](https://github.com/gitbutlerapp/gitbutler/blob/master/LICENSE.md)

[^snotrockets]: <https://news.ycombinator.com/item?id=41186919>

[^wesolykubeczek]: <https://news.ycombinator.com/item?id=41185042>

[^layer8]: <https://news.ycombinator.com/item?id=41184542>

[^samatman]: <https://news.ycombinator.com/item?id=41186047>

[^3np]: <https://news.ycombinator.com/item?id=41187088>

[^andrewstuart2]: <https://news.ycombinator.com/item?id=41184390>

[^hn_throwaway_99]: <https://news.ycombinator.com/item?id=41185555>

[^godelski]: <https://news.ycombinator.com/item?id=41185224>

[^madsrc]: <https://news.ycombinator.com/item?id=41184627>

[^weinzierl]: <https://news.ycombinator.com/item?id=41184703>

[^whit537]: <https://news.ycombinator.com/item?id=41184829>
