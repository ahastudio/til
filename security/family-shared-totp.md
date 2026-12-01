# 가족 공용 TOTP 코드

원문: [Your family should have a shared two-factor authentication code](https://shkspr.mobi/blog/2026/11/your-family-should-have-a-shared-two-factor-authentication-code/)

HN 토론: <https://news.ycombinator.com/item?id=50687538> (372점, 132개 댓글)

GN 토론: <https://news.hada.io/topic?id=38070>

## 요약

Terence Eden이 2026년 11월에 블로그에 올린 글이다.
“엄마, 폰이 망가져서 새 번호예요. 저장해 주세요” 같은 가족 사칭 문자 사기를
막으려면 가족이 같은 TOTP(시간 기반 일회용 비밀번호) 코드를 공유하자는 제안이다.
어릴 때 모르는 사람의 차를 타지 말라고 배웠고 가족끼리 암호를 정해 두었던
경험에서
출발한다.
다만 사람은 잊고, 암호는 엿들리고, 믿던 사람이 배신할 수 있으니 더 나은 기술이
있다는 것이다.

방법은 네 단계다.

1. TOTP용 새 QR 코드를 만든다.
2. 가족 모두가 같은 코드를 각자의 인증 앱에 스캔한다.
3. 가족인지 확인하려면 상대에게 현재 코드의 앞 절반을 묻는다.
4. 상대가 이쪽을 확인하도록 이쪽의 뒤 절반을 알려 준다.

모든 앱이 정확히 같은 숫자를 보이는지 확인하라고 한다.
QR 코드는 저자가 만든 브라우저 안에서 돌아가는 생성기로 만들 수 있고, 데이터를
어디에도 보내지 않는다고 한다.
생성기에는 5분이나 10분짜리 코드를 고르는 옵션도 있지만 일부 보안 앱이 이를
지원하지
않으므로, 등록할 때 가족의 모든 기기가 같은 코드를 보이는지 확인하라고 한다.
저자는 코드를 반씩 읽는 이유를 코드가 바뀔 때까지 기다리는 시간을 줄이기
위해서라고
설명한다.
앞 세 자리를 추측해 맞힐 확률은 1,000분의 1이며 받아들일 만한 위험이라고 본다.
양방향으로 확인하는 이유는 사기꾼이 코드를 모르면서 맞다고 말하기 쉽기 때문이다.

글은 이 방식이 막지 못하는 다섯 가지 실패를 적는다.

| 실패            | 내용                                                                  |
| --------------- | --------------------------------------------------------------------- |
| 기기 탈취       | 코드가 든 기기를 도난당하거나 해킹당하면 코드를 읽어 줄 수 있음       |
| 강요            | 협박받는 사람이 올바른 코드를 말함                                    |
| 중간자 가로채기 | 중간 사람이 양쪽의 코드를 전달해 서로를 확인한 것처럼 보이게 함       |
| 사칭            | 코드를 공유한 가족 누구든 서로를 사칭할 수 있음                       |
| 시간 어긋남     | 두 폰의 시계가 어긋나 코드가 맞지 않을 수 있음(이전·다음 코드를 허용) |

저자는 AI로 목소리를 복제하기 쉬워졌고 화상 통화도 완전히 안전하지 않으며
이 방식은 완벽하지 않다고 밝힌다.
그래도 습관으로 만들어야 효과가 있고 가족 대화에 한 겹의 보호를 더하는 간단한
방법이라고 결론짓는다.

## 분석

### 문제를 푸는 방식의 선택

가족 암호의 약점은 한 번 노출되면 재사용된다는 점이다.
TOTP는 30초마다 바뀌므로 엿들은 코드가 다음 통화에서 쓸모없어진다.
공유 비밀(시드)은 QR 코드를 스캔할 때 한 번만 전달되고, 그 뒤 매 통화에서
공개되는
것은 일회용 값뿐이다.
글이 코드를 반씩 나누는 것은 이 구조를 양방향 확인으로 확장한 변형이다.
HN의 swiftcoder는 말로 하는 암호는 거의 언제나 호출과 응답 구조여서 양방향으로
신뢰를 확인해야 한다고 짚었다.[^swiftcoder]
글의 방식은 그 요건을 기존 인증 앱으로 구현한 것이다.

### 앞 세 자리의 안전성

앞 세 자리를 아는 사기꾼은 1,000번에 한 번 맞힌다는 계산은 한 번의 시도를 전제로
한다.
khron은 6자리 코드를 쓰는 이유가 추측을 어렵게 하기 위해서라며 세 자리는 너무
간단하다고 반박했다.[^khron]
IncreasePosts는 수천 건의 AI 사기 전화를 받는 것이 아니라면 190분의 1 정도의
추측 확률로도 충분하다고 보았다.[^IncreasePosts]
이 논쟁은 위협의 규모에 달려 있다.
표적이 불특정 다수에게 걸어 보는 사기와 특정 가족을 노리는 공격은 허용 가능한
추측 확률이 다르다.

## 비평

### 정작 필요한 순간에 쓸 수 없다

글의 첫 장면은 폰이 망가져 새 번호로 연락하는 경우다.
그런데 이 방식은 인증 앱이 든 폰이 있어야 하고, 폰을 잃으면 코드도 함께 잃는다.
eqvinox는 가장 먼저 꼽을 실패를 기기 분실이나 고장으로 인한 사용 불능이며 그것이
이 도구가 필요한 상황과 겹친다고 지적하고 복구 코드가 빠져 있다고
썼다.[^eqvinox]
croes도 같은 모순을 짚었다.[^croes]
tonyhart7은 인증 앱을 백업하면 된다고 답했고,[^tonyhart7]
kennywinker는 폰을 잃고 새 폰에 코드를 옮기기 전까지는 가족이 본인을 확인할
방법이
없다고 되받았다.[^kennywinker]
백업이 있어도 공백 시간이 사기가 노리는 시간대와 겹친다는 것이다.

### 실사용 장벽

blue_sauce_bean은 시간에 민감한 코드를 같은 순간에 확인해야 하고 모르는 번호의
전화를
받는 사람이 누구냐는 점에서 비현실적이라고 썼다.[^blue_sauce_bean]
pavel_lishin은 부모나 노인을 돌보는 사람은 낯선 번호도 받는다고
답했다.[^pavel_lishin]
mahboi는 가족 중 누구도 이해하지 못하고 코드를 잃어버릴 것이라고 했고,[^mahboi]
sixhobbits는 같은 노력을 들일 바에는 가족에게 모의 사기 보이스 메시지를 보내
교육하는 편이 낫다고 보았다.[^sixhobbits]
글도 어르신이나 산만한 아이에게는 습관으로 만드는 것이 필요하다고 인정한다.
GeekNews의 tyeolrik은 아빠와 엄마에게 하라고 하면 귀찮고 할 줄 모른다며 하지
않는다고
적었다.[^tyeolrik]

### 다른 유형의 사기에는 닿지 않는다

humblefly는 가장 흔한 가족 대상 사기가 “감옥에 있어서 보석금이 필요하다”나
“해외에서 물건을 도난당했다”인데 이 방식은 그런 경우에 소용이 없다고
지적했다.[^humblefly]
zzzeek도 체포되어 폰이 없다는 이야기로 코드 제시를 피하는 것이 쉽다고
썼다.[^zzzeek]
글의 제안은 사칭자가 가족의 연락처를 흉내 낼 때를 전제로 하고,
피해자가 스스로 확인 절차를 건너뛰게 만드는 시나리오는 다루지 않는다.

## 인사이트

### 기술적 해법과 단순한 해법의 거리

가장 많이 나온 대안은 코드가 아닌 사람의 기억에 의존하는 방식이었다.
dghlsakjg는 공용 암호나 본인만 아는 엉뚱한 질문(예: 뉴욕 집 소파 위의 그림)이면
사전 설정 없이 충분하다고 썼고,[^dghlsakjg]
rpdillon은 어릴 적 캠핑장 번호처럼 즉석에서 고른 무작위 기억을 쓴다고
했다.[^rpdillon]
jgrahamc는 같은 문제에 대해 가족이 외운 단어 쌍(Dry Soup)을 쓰는 더 단순한
방법을 따로 소개했다.[^jgrahamc]
russdill은 암호가 공유되면 한 가족에게서 얻은 질문을 다른 가족에게 쓸 수 있다고
지적했고,[^russdill]
이는 TOTP도 마찬가지로 가진 문제(사칭, 중간자)와 닿아 있다.
두 방식을 가르는 것은 보안 강도가 아니라 가족이 실제로 외우고 쓸 수 있는가다.

### 확인 절차는 습관이 되어야 한다

글의 마지막 주장은 가족과 대화 시작마다 암호를 묻는 것이 어색해도 정기적으로
하면
정상으로 느껴진다는 것이다.
mistercow는 TOTP는 규모를 위한 것이지 신뢰성을 위한 것이 아니며,
실제 시스템에서 TOTP는 최종 심판이 되지 않고 실패하면 확장되지 않는 백업
절차(가족
암호를 외우는 것 같은)로 돌아간다고 지적했다.[^mistercow]
이 관찰은 이 글의 방식에도 적용된다.
코드가 맞지 않을 때 가족이 어떻게 서로를 확인할지(복구 절차)를 미리 정해 두지
않으면, 코드 체계는 평소에는 돌아가다가 필요한 순간 실패한다.

---

[^swiftcoder]: <https://news.ycombinator.com/item?id=50689406>

[^khron]: <https://news.ycombinator.com/item?id=50689721>

[^IncreasePosts]: <https://news.ycombinator.com/item?id=50689882>

[^eqvinox]: <https://news.ycombinator.com/item?id=50688671>

[^croes]: <https://news.ycombinator.com/item?id=50688836>

[^tonyhart7]: <https://news.ycombinator.com/item?id=50689222>

[^kennywinker]: <https://news.ycombinator.com/item?id=50689790>

[^blue_sauce_bean]: <https://news.ycombinator.com/item?id=50688446>

[^pavel_lishin]: <https://news.ycombinator.com/item?id=50689338>

[^mahboi]: <https://news.ycombinator.com/item?id=50689654>

[^sixhobbits]: <https://news.ycombinator.com/item?id=50689911>

[^humblefly]: <https://news.ycombinator.com/item?id=50690235>

[^zzzeek]: <https://news.ycombinator.com/item?id=50689527>

[^dghlsakjg]: <https://news.ycombinator.com/item?id=50689064>

[^rpdillon]: <https://news.ycombinator.com/item?id=50689157>

[^jgrahamc]: <https://news.ycombinator.com/item?id=50689659>

[^russdill]: <https://news.ycombinator.com/item?id=50689874>

[^mistercow]: <https://news.ycombinator.com/item?id=50689194>

[^tyeolrik]: <https://news.hada.io/topic?id=38070#cid70818>
