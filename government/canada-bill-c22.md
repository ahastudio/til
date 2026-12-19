# 캐나다 Bill C-22 합법적 접근법

Tell HN: [Canada just passed privacy-destroying Bill C-22, companies are leaving](https://news.ycombinator.com/item?id=50927980)

GN 토론: <https://news.hada.io/topic?id=39155>

## 요약

게시자 slopinthebag은 캐나다 시민자유협회(CCLA)의 설명을
인용해 Bill C-22가 정부가 모든 디지털 서비스에 감시 도구를
제품에 넣으라고 명령할 수 있게 한다고 소개한다.
대상에는 메신저, 스마트 홈 기기, 노트북, 휴대폰이 들어가고,
사법부의 허가 없이 명령할 수 있으며 명령 자체를 비밀로 할 수 있다고 한다.
회사는 모든 사람의 위치와 접촉 상대,
쓰는 앱을 추적해 최대 6개월 보관해야 할 수 있다고도 한다.

같은 날 정부가 AI를 이용한 사이버 공격으로 핵심 기업과 기반 시설이
무너질 경우에 대비해 현금과 물자를 갖춰 두라고 시민에게 권고했다고 한다.
캐나다 VPN 업체 Windscribe는 이 법을 따르지 않고 캐나다를 떠난다고 발표했다.
게시자는 야당이 모두 법안에 반대했다고도 쓴다.

Windscribe의 발표문은 Bill C-22(Lawful Access Act)가
2026년 12월 16일에 법이 되었다고 말한다.[^windscribe]
회사는 정부가 사용자 메타데이터를 최대 6개월 저장하도록
강제하면서 그 사실을 말하지 못하게 할 수 있다고 설명한다.
11년 동안 사용자 1억 1,500만 명 가운데 누구의 로그도 가진 적이 없어서,
2018년부터 받은 요청 671건 모두에 “저장하지 않으므로 넘길 것이 없다”고
답했고, 이 법은 정부가 그 답을 못 하게 만들 수 있다는 것이다.
회사는 본사를 캐나다 밖으로 옮기기로 했고 새 소재지는 아직 밝히지 않았다.

## 분석

### 법이 노리는 대상의 범위

Tailscale은 5월 법안 단계에서 쓴 글에서 법안의
“전자 서비스 제공자” 정의가 넓어서 전통적인 통신사뿐
아니라 현대 인터넷의 큰 부분을 포함한다고 분석했다.[^tailscale]
그 글에 따르면 핵심 제공자는 정부 접근을 위한 기술 능력을 개발, 시험, 유지해야
할 수 있고, 규정으로 메타데이터 범주를 최대 1년 보관하도록 요구할 수도 있었다.
게시글이 말하는 6개월과 다른 이 숫자는 법안 단계의
설명이므로 통과된 법의 최종 조문과 대조해야 한다.

### 보안 비용이라는 반대 논리

cobychapple은 Salt Typhoon이 AT&T와 Verizon에 침투한 경로가 법이 만들게 한 감청
시스템(CALEA)이었다며, 의무화된 접근 수단이 곧 공격 표면이라고 지적했다.[^coby]
Tailscale의 글도 더 많은 데이터를 모을수록 보안 비용이
커진다는 같은 논리를 제목에 담았다.
정부가 한쪽으로는 AI 사이버 공격에 대비하라고 권고하고
다른 쪽으로는 데이터 수집을 늘리게 한다는 게시글의 지적도 같은 맥락이다.

### 법이 조용히 지나갔다는 증언

Windscribe의 CEO라고 밝힌 yegor는 C-22가 3월에 제출되어 언론과 대중의 관심 없이
하원과 상원을 지났고 사람들은 이미 늦은 오늘에야 깨어났다고 썼다.[^yegor]
nikitaga는 보도는 충분했고 사람들이 신경 쓰지 않았을 뿐이며
인기 있는 총리가 추진한 것도 한 이유라고 반박했다.[^nikitaga]

## 비평

### 조문 해석이 갈린다

게시글은 CCLA의 해석을 그대로 옮기는데
그 해석이 조문과 정확히 맞는지는 댓글에서 갈린다.
hluska는 C-22에 백도어 설치 요구는
없으니 반대하더라도 법을 먼저 읽으라고 답했다.[^hluska]
논쟁의 핵심은 “감시 도구를 넣는 능력”과 “암호화를 약화시키는
백도어”가 같은 것이냐이며, 게시글만으로는 판단할 수 없다.

### 제목의 “companies”와 실제 사례

lovich는 회사가 여럿 떠난다고 하는데
읽은 바로는 Windscribe 하나뿐이라고 물었다.[^lovich]
alexandre_m은 Meta와 Signal이 한 달 전부터 서비스 철수를 예고했다며
눈덩이 효과를 예상했다.[^alexandre]
철수 예고와 철수 완료는 다르고,
제목의 복수형은 아직 하나의 확정 사례와 몇몇 예고를 합친 표현이다.

### 위헌 가능성은 열려 있다

nerdralph는 헌장 8조가 부당한 수색과 압수에서 안전할 권리를
보장하므로 법의 가장 나쁜 부분은 헌장 소송을 겪을 것이라고 보았다.[^nerdralph]
kevin_thibedeau는 33조(예외 조항)가 다른 모든 권리를
정부 뜻에 따라 철회 가능하게 만든다고 덧붙였다.[^kevin]
소송의 결과와 시점은 알려지지 않았고
Windscribe가 말한 대로 법의 핵심 부분이 발효되려면 시간이 걸린다.

## 인사이트

### 같은 법이 여러 나라에 있다

asdfsa32는 영국의 수사권한법(IPA 2016), 호주의 지원 및 접근법(2018),
미국의 CALEA(1994), EU의 Chat Control, 독일의 TKÜV가 비슷한 법이라고
나열하고 캐나다 회사가 어디로 가느냐고 물었다.[^asdf]
tokioyoyo는 이런 흐름이 모든 관할로 퍼지고
있으며 작은 나라가 시험장이라고 보았다.[^tokio]
이전할 곳을 고르는 회사에는 옮겨 갈 곳이 법적 환경이
아니라 앞으로의 입법 방향까지 보고 정해야 하는 문제가 된다.

### 사업자가 쓸 수 있는 장치

Windscribe는 보관 요구를 받으면 알아볼 수 있도록
워런트 카나리(warrant canary) 페이지를 운영한다.
이 페이지가 갱신을 멈추면 비밀 명령을 받았다는 신호가 된다.
비밀 유지 의무가 있는 법에서 이용자가 알 수 있는 거의 유일한 신호이고,
카나리 갱신 중단까지 처벌하는 규정이 있는지는 법 조문을 확인해야 한다.

### 선택하는 이용자의 몫

Leonard_of_Q는 Signal이 철수해도 도메인과 작은 컴퓨터,
인터넷 연결만 있으면 XMPP 서버를 직접 돌릴 수 있다고 답했다.[^leonard]
공급자 의존을 줄이는 선택이지만 자기 서버를 운영하는 부담을 사용자가 진다.
서비스를 고를 때 본사 소재지와 법적 환경, 그리고
서비스가 보관하는 데이터의 종류를 함께 보는 습관이 비용이 가장 낮은 대비다.

---

[^windscribe]: [Windscribe is Leaving Canada](https://windscribe.com/blog/windscribe-is-leaving-canada/)

[^tailscale]: [Canada’s Bill C-22 and the security cost of collecting more data](https://tailscale.com/blog/bill-c22-canada)

[^coby]: <https://news.ycombinator.com/item?id=50929598>

[^yegor]: <https://news.ycombinator.com/item?id=50929681>

[^nikitaga]: <https://news.ycombinator.com/item?id=50929903>

[^hluska]: <https://news.ycombinator.com/item?id=50929420>

[^lovich]: <https://news.ycombinator.com/item?id=50929725>

[^alexandre]: <https://news.ycombinator.com/item?id=50930552>

[^nerdralph]: <https://news.ycombinator.com/item?id=50929103>

[^kevin]: <https://news.ycombinator.com/item?id=50929343>

[^asdf]: <https://news.ycombinator.com/item?id=50929914>

[^tokio]: <https://news.ycombinator.com/item?id=50928893>

[^leonard]: <https://news.ycombinator.com/item?id=50929019>
