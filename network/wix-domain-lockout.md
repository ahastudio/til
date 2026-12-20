# Wix 도메인 이전 환불과 계정 잠금

Ask HN: [Wix refunded my com domain transfer, locked my account, and now claims ownership](https://news.ycombinator.com/item?id=50962809)

HN 토론: <https://news.ycombinator.com/item?id=50962809> (663점, 201개 댓글)

GN 토론: <https://news.hada.io/topic?id=39302>

## 요약

0-day가 2026년 12월 19일 Hacker News에 올린 질문이다.
글쓴이는 여러 해 동안 소유해 온 도메인을 다른 registrar에서 Wix로 이전했다.
이전 직후 Wix는 결제를 환불하고,
이전 외에는 아무 활동이 없던 하나뿐인 계정을 막았다고 한다.

Wix는 신분증과 은행 카드 사진을 이메일로 보내라고
요구했고, 보안이 확보된 KYC 업로드 링크는 제공하지 않았다.
글쓴이는 Registered Name Holder(RNH)이자 도메인 관리자의 법적 이름과 일치하는
사진을 제출했지만, Wix는 계정을 풀지도 EPP 코드(Auth Code)를 주지도 않았다.
ICANN에 민원을 넣었으나 답은 2~3주에 한 번 오고,
그때마다 Wix에 코드를 요청했다는 증거를 더 달라고 한다.
Wix는 환불했으므로 도메인은 더 이상 글쓴이의 재산이 아니고
Wix의 것이라고 말한다고 한다.
글은 비슷한 registrar 잠금을 해결한 사람이 있는지 묻고 끝난다.

글쓴이는 댓글에서 도메인이 `.com`이라고
밝혔고, Wix의 답변이라며 두 문장을 옮겼다.
하나는 환불된 이상 목록상 소유자가 아니고 원래 만료일까지 Wix 명의의
등록 도메인이라는 내용이고, 다른 하나는 더 이상 재산이 아니므로
EPP 코드를 줄 수 없다는 내용이다.[^0-day-quote1][^0-day-quote2]

## 분석

### 환불과 소유는 다른 문제다

가장 먼저 달린 반응은 Wix의 논리가 도메인 업계의 상식과 다르다는 지적이었다.
30년 가까이 도메인에 투자해 왔다는 kolp는 이전을 받은
registrar가 이전을 거절하고 환불하면 이전은 실패한 것으로 보고,
도메인은 원래 registrar로 돌아간다고 했다.[^kolp]
같은 사람은 도메인 분쟁 전문 변호사 John Berryhill에게 먼저 문의해 보라고
권했고, ohashi도 도메인 방어 사건에서
승률이 가장 높은 변호사라고 거들었다.[^ohashi]

결제가 문제의 출발일 가능성도 나왔다.
londons_explore는 은행이나 자동 사기 방지 장치가 결제를
되돌렸을 수 있으니 다른 결제 수단으로 다시 내 보라고 했다.[^londons_explore]
글쓴이는 실물 카드로 결제했고 취소(reversed)가
아니라 환불(refunded)되었다고 답했다.[^0-day-refund]
stef25는 은행이 그 둘을 구분하느냐고 되물었다.[^stef25]

### 실행할 수 있는 절차

johnxmp2026은 세 경로를 제시했다.
ICANN에 Wix의 소유권 주장 이메일을 붙여 이의를 제기하고
ICANN Ombudsman에게 답이 느린 문제를 알리는 것, `.com` 운영사인 Verisign과
원래 registrar에 연락해 TDRP를 제기해 달라고 하는 것, 지원팀을 건너뛰고
Wix 법무팀에 EPP 코드의 수동 발급을 요청하는 것이다.[^johnxmp2026]
글쓴이는 세 가지를 모두 했고
ICANN Ombuds Office에도 지연을 알렸다고 답했다.[^0-day-done]

applicanofbeans는 Wix에서 이런 일이 흔하다고 했다.
일선 지원 담당에게는 해결 권한이 없고,
법무팀에 이메일을 보내면 풀릴 것이라고 했다.[^applicanofbeans-legal]
bojangleslover는 회사가 아니라 개인 소유라면 소액 재판을
생각해 볼 수 있다고 했다.[^bojangleslover]

### registrar를 고르는 기준

스레드에서 큰 비중을 차지한 줄기는 어디에서 도메인을 등록하느냐였다.
applicanofbeans는 registrar가 본업인 곳을 쓰라고 하며, Wix, Squarespace,
Cloudflare에서는 도메인이 부업이라 문제가 생겼을 때 도메인을 아는
사람과 얘기하기 어렵다고 했다.[^applicanofbeans-registrar]
pier25와 calmworm은 호스팅 회사를 도메인 registrar로 쓰지 말라고
했다.[^pier25][^calmworm]

의견이 갈리는 곳은 Cloudflare다.
machomaster는 어떤 날이든 Cloudflare를 GoDaddy나 Namecheap보다 택한다고
했고,[^machomaster] applicanofbeans는 기업 고객이 아니면 Cloudflare의
지원이 느려 문제가 생겼을 때 며칠을 기다려야 한다고
맞섰다.[^applicanofbeans-cloudflare]
nkmnz는 도메인이 부업인 회사가 고객이 성공해야 더 많은 서비스를 팔 수 있어서
낫다고 보았고, icantevenhold는 도메인을 파는 것이 본업인 회사가
그 경험을 더 잘 만든다고 반대 결론을 냈다.[^nkmnz][^icantevenhold]
pocksuppet은 nameserver는 쉽게 바꿀 수 있지만
도메인 등록이 통제권의 뿌리라고 짚으며, Porkbun에 등록하고
Cloudflare DNS를 쓰는 조합을 예로 들었다.[^pocksuppet]

## 비평

### 한쪽 진술만으로 구성된 사건

스레드에서 확인할 수 있는 사실은 글쓴이의 서술이 전부다.
도메인 이름도, Wix와 주고받은 이메일 전문도 공개되지 않았다.
akshayrajeshwar, gib444, kolp, magnusdopus2는 모두 이메일 원문이나 도메인에
대한 정보를 요청했다.[^akshayrajeshwar][^gib444][^magnusdopus2]
magnusdopus2는 상표 문제 같은 사연이 더 있는 것 같다고 했다.

Wix 쪽의 반응으로 글쓴이가 옮긴 것은 Trustpilot 후기에 달린 답변 하나다.
계정을 찾았고 직접 연락해 도움을 드리겠다는 내용이다.[^0-day-trustpilot]
따라서 Wix가 왜 환불하고 계정을 막았는지에 대한 Wix의 설명은
스레드에 없고, 어떤 판단이 옳은지는 이 글만으로 알 수 없다.
다만 글쓴이가 옮긴 두 문장이 실제 Wix의 입장이라면,
kolp와 johnxmp2026이 말한 업계 절차와 어긋난다는 점은 분명하다.

### 신원 확인을 두고 엇갈린 경험

글쓴이는 안전하지 않은 이메일로
신분증과 카드 사진을 요구받은 것을 문제로 삼는다.
반면 comrade1234는 Enom 계정이 잠겼을 때 여권을 올리고
전화 통화까지 해야 했지만 그런 요구가 있어서 고마웠다고 했다.[^comrade1234]
applicanofbeans는 중요한 도메인이면 가입할 때 자발적으로 KYC를 거치라고
했는데, ghostghostghost는 Porkbun이 신분증을 알 수 없는 외부 업체에 올리게 해서
Cloudflare로 갔다고 했다.[^ghostghostghost]
신원 확인 자체의 옳고 그름보다 확인을 받는 경로가 안전한지가 쟁점인데,
스레드의 반응은 이 둘을 자주 섞는다.

### 경험담이 근거를 대신하는 부분

스레드의 상당 부분은 GoDaddy 이전 뒤 도메인이 비싼 매물로
바뀌었다거나,[^vanchor3] Namecheap가 사모펀드에
인수된 뒤 품질이 나빠졌다는 일화였다.[^pembrook]
일화는 선택 기준을 떠올리게 하지만,
사건의 원인이나 해결 방법을 뒷받침하지는 않는다.
회사의 소재국을 이유로 Wix를 쓰지 않는다는 댓글과
보이콧을 말하는 댓글도 있었다.[^humans][^recroad]
소재국은 이 분쟁에서 Wix의 절차가 틀렸는지와 관계가 없는 정보이고,
정치적 논쟁으로 번지면서 글쓴이의 질문에서 멀어졌다.

## 인사이트

### 도메인 등록은 다른 서비스와 같은 바구니에 두지 않는다

pier25와 calmworm의 조언은 호스팅과 도메인을 분리하라는 것이다.
이유는 호스팅이 막히면 서비스만 옮기면 되지만,
도메인 등록이 막히면 이름 자체를 잃기 때문이다.
pocksuppet이 말한 대로 통제권의 뿌리는 등록에 있고,
나머지 서비스는 바꿀 수 있다.

이에 대한 반론도 있다.
jurgenburgen은 한 공급자에 몰리는 것이 합리적일 수 있고,
위험은 빨리 옮길 수 있는지에 달렸다고 했다.[^jurgenburgen]
patient5058이 말한 대로 한 곳에 모든 것을 두는 위험은
계정이 정지되는 순간 한꺼번에 드러난다.[^patient5058]
결국 분리의 가치는 이름이 잠긴 뒤에도 연락할 사람이 있는지로 가려진다.

### 이전 직후에 소유자가 어느 쪽에도 속하지 않는 구간이 생긴다

글쓴이의 상황은 도메인이 원래 registrar를
떠난 뒤 새 registrar에서 완료되지 않은 상태에서 벌어졌다.
Aissen은 Wix가 사실상 Tucows 재판매업체라 이전 과정에 지연이 끼고,
새 registrar를 겪어 본 뒤 후회해도 ICANN의 60일 잠금 때문에
곧바로 나올 수 없다는 점을 지적했다.[^aissen]
이전이라는 절차가 한 번의 승인으로 끝나지 않고 두 registrar와 소유자 사이의
합의에 기대므로, 어디서 막히든 소유자는 도움을 받을 창구가 없는 구간에 놓인다.

InsideOutSanta는 소송이나 연락이 필요할 때를 대비해 자기 관할의 작은
registrar를 쓰라고 했고,[^InsideOutSanta] whilenot-dev는 ICANN이
공개한 공인 registrar 목록에서 지역 업체를 고르라고 했다.[^whilenot-dev]
두 조언 모두 분쟁이 생겼을 때 닿을 수 있는
상대를 미리 정해 둔다는 같은 생각에 기반한다.

### 공식 경로가 느릴 때 공개 압박이 빠른 경로가 된다

글쓴이는 ICANN 민원의 답이 2~3주에 한 번 온다고 했다.
akshayrajeshwar는 소란을 일으켜 공개적으로 망신을 주라고 권했고,
qwertox는 요즘은 그것이 통하는 유일한 방법인 것 같다고 답했다.[^qwertox]
asah는 Wix 임원에게 직접 알리겠다고 했다.[^asah]
같은 글이 두 번 올라온 것도 같은 맥락이다.[^anenefan]

공개 압박이 빠른 것은 절차가 정당해서가
아니라 회사가 평판 비용을 계산하기 때문으로 보인다.
이 구조에서는 문제를 겪은 사람 중 공개할 수단과
용기를 가진 사람만 빨리 해결된다.
TDRP나 ICANN의 절차가 같은 사건을 더 빨리 처리하지 못하는 한,
기술 커뮤니티의 주목은 절차의 대체물이 된다.

---

[^0-day-quote1]: <https://news.ycombinator.com/item?id=50965414>

[^0-day-quote2]: <https://news.ycombinator.com/item?id=50964476>

[^kolp]: <https://news.ycombinator.com/item?id=50963762>

[^ohashi]: <https://news.ycombinator.com/item?id=50963818>

[^londons_explore]: <https://news.ycombinator.com/item?id=50964307>

[^0-day-refund]: <https://news.ycombinator.com/item?id=50964368>

[^stef25]: <https://news.ycombinator.com/item?id=50964860>

[^johnxmp2026]: <https://news.ycombinator.com/item?id=50964060>

[^0-day-done]: <https://news.ycombinator.com/item?id=50965156>

[^applicanofbeans-legal]: <https://news.ycombinator.com/item?id=50963837>

[^bojangleslover]: <https://news.ycombinator.com/item?id=50964807>

[^applicanofbeans-registrar]: <https://news.ycombinator.com/item?id=50963871>

[^pier25]: <https://news.ycombinator.com/item?id=50964800>

[^calmworm]: <https://news.ycombinator.com/item?id=50964931>

[^machomaster]: <https://news.ycombinator.com/item?id=50964346>

[^applicanofbeans-cloudflare]: <https://news.ycombinator.com/item?id=50964270>

[^nkmnz]: <https://news.ycombinator.com/item?id=50965266>

[^icantevenhold]: <https://news.ycombinator.com/item?id=50965298>

[^pocksuppet]: <https://news.ycombinator.com/item?id=50964868>

[^akshayrajeshwar]: <https://news.ycombinator.com/item?id=50963621>

[^gib444]: <https://news.ycombinator.com/item?id=50964678>

[^magnusdopus2]: <https://news.ycombinator.com/item?id=50965797>

[^0-day-trustpilot]: <https://news.ycombinator.com/item?id=50964872>

[^comrade1234]: <https://news.ycombinator.com/item?id=50963833>

[^ghostghostghost]: <https://news.ycombinator.com/item?id=50965532>

[^humans]: <https://news.ycombinator.com/item?id=50964743>

[^recroad]: <https://news.ycombinator.com/item?id=50965786>

[^jurgenburgen]: <https://news.ycombinator.com/item?id=50964021>

[^patient5058]: <https://news.ycombinator.com/item?id=50963665>

[^aissen]: <https://news.ycombinator.com/item?id=50965645>

[^InsideOutSanta]: <https://news.ycombinator.com/item?id=50964374>

[^whilenot-dev]: <https://news.ycombinator.com/item?id=50964276>

[^qwertox]: <https://news.ycombinator.com/item?id=50963821>

[^asah]: <https://news.ycombinator.com/item?id=50964199>

[^vanchor3]: <https://news.ycombinator.com/item?id=50964713>

[^pembrook]: <https://news.ycombinator.com/item?id=50964159>

[^anenefan]: <https://news.ycombinator.com/item?id=50964292>
