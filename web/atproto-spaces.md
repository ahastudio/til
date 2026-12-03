# AT Protocol Spaces 공개 베타

원문: [The Spaces Public Beta is Now Live - AT Protocol](https://atproto.com/blog/the-spaces-public-beta-is-now-live)

HN 토론: <https://news.ycombinator.com/item?id=50719485> (342점, 147개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/jzpnds/atproto_s_private_data_protocol_is_now> (26점, 4개 댓글)

GN 토론: <https://news.hada.io/topic?id=38222>

## 요약

Jim Ray가 2026년 12월 1일에 AT Protocol 블로그에 쓴 공개 베타 발표문이다.
글은 atproto spaces를 출범 이후 가장 큰 확장이라고 부르고,
누구나 공개 인터넷 전체가 아니라 선택한 사람들의 집단과 데이터를 공유하는
애플리케이션을 만들 수 있게 하는 방법이라고 소개한다.
공간(space)은 일기장처럼 개인적일 수도 있고
수천, 수백만 명의 커뮤니티만큼 클 수도 있다고 한다.

공개 베타는 개발자가 spaces 앱을 만들고 시험하고 내놓을 수 있다는 뜻이며,
Atmosphere 전체의 기존 계정으로 로그인하는 사용자가 바로 쓸 수 있다고 한다.
글은 이것이 완전히 새로운 프로토콜이라 거친 부분이 남아 있다고 인정한다.
Bluesky, Self Hosted Social, Eurosky, Blacksky, Northsky와
다른 핵심 인프라 제공자가 spaces 지원을 켰고,
공개 후 24시간 안에 1,300개가 넘는 PDS 호스트가 지원을 켰다고 한다.
자료로는 spaces 안내서, spaces 데이터 튜토리얼과 새 동기화(sync) 방식,
SDK 갱신, spaces 지원이 들어간 참조 PDS,
TypeScript와 Go SDK, Jetstream spaces 유틸리티가 열거된다.
알파는 8월에 나왔고 오늘의 베타는 그때와 많이 다르다고 하며,
글은 설계와 초기 개발 단계가 끝났다고 선언한다.

공간은 글에서 전역 atproto 네트워크의 가볍고 작은 판으로 설명된다.
데이터는 여전히 개인의 PDS에 저장되고 lexicon으로 정의되며
앱이 보여 주고 여러 방식으로 재구성할 수 있다.
전역 atproto가 공개 접근을 위한 것이고
검증과 재방송을 위한 장치를 갖춘 반면,
공간은 사회적 맥락과 그 맥락에 누가 접근할 수 있는지를 정하는 경계를 정의한다.
공간에 접근 권한을 받은 사람이나 앱은 그 안의 모든 데이터에 접근할 수 있다.

Atmosphere Groups는 생태계 개발자들이 spaces 위에서 열린 소셜 그룹을
정의하려고 만든 새 명세다.
글은 그룹이 기본적으로 사회적이고, 모든 종류의 데이터를 담을 수 있으며,
네트워크와 앱 사이에서 상호 운용되고,
앱이 그룹 안 데이터의 동작을 정의할 수 있다고 설명한다.
계정이 Atmosphere 전체에서 이동할 수 있듯이
그룹도 여러 앱에 함께 나타난다는 것이 핵심 주장이고,
사진 공유 앱 Grain에는 Atmosphere Groups가 이미 들어 있다.

마지막 절에서 글은 올해 대부분을 spaces 작업에 썼고
설계 과정을 가능한 한 공개적으로 진행했으며 그 과정이 때로 어수선했다고 적는다.
공개 베타는 출발 신호이지 결승선이 아니며,
상상하지 못한 종류의 앱을 함께 만들자는 말로 끝난다.

## 분석

### 공개를 기본값으로 둔 프로토콜에 경계를 더한다

atproto는 공개 데이터를 검증하고 재방송하도록 설계된 프로토콜이었고,
글은 spaces를 그 위에 접근 경계를 정의하는 층으로 놓는다.
데이터가 개인의 PDS에 남고 lexicon으로 정의된다는 점은 그대로이므로,
달라지는 것은 데이터의 저장 위치가 아니라 누가 읽을 수 있느냐다.
글이 공간을 전역 네트워크의 축소판이라고 부르는 이유는
같은 계정, 같은 lexicon, 같은 앱 모델을 비공개 맥락에서 쓰게 하려는 데 있다.

이 설계의 이점은 개발자가 새 신원 체계나 새 저장소를 만들지 않고
이미 있는 계정으로 비공개 집단 앱을 만들 수 있다는 것이다.
HN의 capital_guy는 알파로 친구들과 간단한 앱을 만들어 써 봤다며,
atproto의 잠재력이 이것으로 열릴 것이라고 적었다.[^capital_guy]
danabramov는 페이지에 링크로 묻혀 있는 spaces 안내서가
공간이 어떻게 동작하는지 보여 주는 훌륭한 시각적 입문이라고
소개했다.[^danabramov]

### 베타의 의미는 개발자가 기댈 수 있는 범위에 있다

글이 숫자로 내세우는 것은 24시간 안에 켜진 1,300개 PDS 호스트다.
개발자 입장에서 이 숫자는 사용자의 PDS가 spaces를 지원할 가능성이
높다는 신호이고, 앱을 내놓을 때 사용자가 기존 계정으로 로그인할 수 있다는
글의 약속과 연결된다.
SDK와 참조 PDS, Jetstream 유틸리티가 함께 나온 것도
앱 개발에 필요한 부품이 한 번에 갖춰졌다는 뜻이다.

알파에서 베타까지 바뀐 부분을 글은 개발자들이 반박하고 어려운 질문을 한
덕분이라고 설명한다.
설계를 공개로 진행했다는 말과 함께 읽으면,
이 프로토콜이 결정 이전의 논의를 거쳐 나왔다는 것이 글이 말하는 신뢰의 근거다.

### Atmosphere Groups가 시범 앱의 자리를 맡는다

글은 Bluesky가 atproto로 소셜 앱을 만드는 시범이었듯
Atmosphere Groups가 spaces의 시범이라는 구도를 쓴다.
Bluesky는 하나의 앱이었지만 그룹은 명세이고,
여러 앱이 같은 그룹을 보여 줄 수 있다는 점이 다르다.
Grain이 이미 그룹을 내장했다는 문장이 그 약속의 첫 사례다.

HN 스레드에는 이 구도에 기대는 프로젝트가 여럿 나왔다.
FinalDestiny는 Discord를 본뜬 자체 호스팅 채팅 플랫폼 colibri가
비공개 메시지와 서버를 위해 비공개 데이터 프로토콜을 기다려 왔다고
했고,[^FinalDestiny]
varun_ch는 tangled.org가 비공개 저장소를 지원하면
채택의 마지막 장벽 중 하나가 사라질 것이라고 했다.[^varun_ch]
johnecheck는 프로토콜 위에서 전부 동작하는 knotless.dev가
곧 spaces로 비공개 저장소를 지원할 것으로 예상했다.[^johnecheck-knotless]

## 비평

### 접근 통제가 어떻게 지켜지는지 글에 나오지 않는다

글은 공간이 접근 경계를 정의하고
접근 권한을 받으면 그 안의 모든 데이터를 읽을 수 있다고 말한다.
그 경계가 PDS 운영자를 향해서도 성립하는지,
데이터가 암호화되는지, 권한은 누가 어떻게 부여하고 철회하는지는
글에 나오지 않고, 안내서와 명세로 넘겨진다.
비공개 데이터라는 말이 약속하는 범위가 이 글만으로는 정해지지 않는다.

HN의 evbogue는 암호화한 보관소를 만들어 키를 로컬에 두고
암호문을 아무 서버나 atproto에 저장하면 되지 않느냐고 물었다.[^evbogue]
pfraze는 그것이 앞으로의 과제이며 자신이 구상 중인 방안이 있지만
암호 체계는 자신의 전문이 아니라고 답하고 저장소 하나를 링크했다.[^pfraze]
암호화가 현재 공간의 속성이 아니라는 신호로 읽을 수 있고,
발표문이 이 점을 직접 다루지 않은 것은 독자가 가장 먼저 묻는 질문이 비어 있다는
뜻이다.

Lobste.rs의 goldstein은 spaces 발표 글들이 기술 설명이 가볍다며,
암호화가 있는지와 공간마다 firehose가 따로 있는지를 물었다.[^goldstein]
op라는 사용자는 안내서 세 편을 링크하며 spaces가 접근 통제만 제공하고 암호화는
없다고 답했다.[^op-lobsters]
robalex는 공간의 레코드가 다른 레코드처럼 PDS에 저장되므로
PDS 운영자가 사용자의 비공개 데이터를 볼 수 있을 것이라고 짚었고,
이메일에서 Gmail이 내용을 보는 모델과 같은지를 물었다.[^robalex]
goldstein은 그 링크들을 읽고 공간 구성원이 한 명이라도 있는 모든 앱과 PDS의
관리자가
그 공간의 모든 내용을 읽을 수 있고, 공간은 일반 Relay를 거치지 않는다고
정리했다.[^goldstein-summary]
발표문이 비워 둔 신뢰 모델이 안내서에서는 읽을 수 있다는 뜻이지만,
글만 읽은 독자는 비공개라는 말에서 그 정도의 보장을 기대하기 쉽다.

### 접근 단위가 공간 전체라는 점이 세밀한 공유를 어렵게 한다

글은 접근 권한을 받으면 공간 안의 모든 데이터를 읽을 수 있다고 적는다.
lnxsxu는 어린이 축구 클럽이 하나의 집단이어도
일정과 팀 사진은 별도의 공간으로 둘 것이라고 했다.
달력 앱이 킥오프가 10시로 바뀐 것을 아는 것은 합당하지만,
같은 앱이 사진 앨범까지 훑어보는 것은 학부모에게 설명하기 어렵다는
이유다.[^lnxsxu]
공간 하나가 권한의 최소 단위라면 데이터 종류마다 공간을 쪼개야 하고,
그때 집단의 구성원이 공간마다 따로 관리되는 부담이 생긴다.

### 1,300개 호스트는 쓰임을 말하지 않는다

글이 제시한 숫자는 spaces 지원을 켠 PDS 호스트 수다.
지원이 켜졌다는 것은 앱이 쓸 수 있는 바탕이 생겼다는 뜻이지
앱이나 사용자가 있다는 뜻이 아니다.
전체 PDS 호스트 중 비율이나 공간의 수, 사용 중인 앱의 수는 글에 없다.

HN의 Analemma_는 Twitter가 이를 쓰지 않을 것이고
Threads는 사업 이유가 없으며 Mastodon은 큰 재설계가 필요하니
결국 Bluesky 전용에 머물러 의미가 없을 것이라고 예측했다.[^Analemma_]
aeturnum은 atproto가 이미 Bluesky 밖의 여러 곳에서 쓰이고 있지만
큰 중앙 소셜 미디어가 채택하지 않을 것이라는 점은 맞다고 답했다.[^aeturnum]
ascorbic은 Cloudflare가 EmDash CMS의 플러그인 등록부를 atproto 위에 만들었고
이 기능으로 유료 플러그인을 지원할 수 있게 되어 기대한다고 적었다.[^ascorbic]
채택이 소셜 서비스의 대형 사업자가 아니라 이런 개별 사례에서 나온다는 것이
현재까지의 증거다.

### 저장 용량과 운영 비용에 대한 언급이 없다

공간의 데이터는 각 사용자의 PDS에 저장되므로 비공개 데이터가 늘면
PDS 운영자의 저장 비용도 늘어난다.
HN에서 Vinnl이 PDS가 어떤 한도를 두는지 묻자,[^Vinnl]
johnecheck는 현재 주로 요청 속도, 대역폭, blob 크기 제한이며
비공개 데이터가 들어오면 전체 저장 용량이 중요해져
PDS가 상한과 유료 단계를 도입할 것으로 예상했다.[^johnecheck-limits]
jrv는 Bluesky가 운영하는 PDS가 개별 blob 업로드를 50MB로 제한한다고 문서를
인용했다.[^jrv]
글은 이 비용이 누구에게 돌아가는지 다루지 않는다.

## 인사이트

### 비공개 공간은 작은 소프트웨어의 백엔드가 된다

HN의 jauntywundrkind는 YC가 모집하는 분야 가운데
에이전트가 오후에 만드는 일회용 앱을 위한 호스팅이 있다는 글을 인용하며,
인증과 권한, 동료와의 공유를 처리해 주는 곳이 필요하다고 했다.
그는 atproto가 원래도 확장성과 생태계가 좋은 백엔드 서비스였지만
이전에는 자기 네트워크를 운영해야 했고,
이제는 사업을 공개 상태로 atproto 위에서 돌리는 것을 상상할 수 있다고
적었다.[^jauntywundrkind]
공간이 사용자 네 명짜리 도구에 계정과 권한과 저장소를 한 번에 주는 구조라면,
앱을 만드는 비용의 큰 부분이었던 사용자 관리가 프로토콜로 옮겨 간다.
그 부작용으로 앱의 차별점이 데이터를 쥐고 있는 데서
데이터를 다루는 방식으로 이동한다.

### 탈중앙의 쟁점이 중개자에서 접근 경계로 옮겨 간다

jonstaab은 nostr의 입장에서 이 기능이 좋다고 하면서,
atproto가 PDS로 탈중앙 구조를 만들고도
주권이 없는 DID와 Relay 같은 중앙 병목으로 다시 중앙화한다고 비판했다.
그의 평가로는 spaces는 PDS를 중개자 없는 데이터 저장소로 드러내고,
이는 nostr에서 클라이언트가 Relay를 직접 쓰는 방식과 같다.[^jonstaab]
글이 전역 네트워크를 검증과 재방송이 있는 공개 접근으로,
공간을 접근 경계가 있는 맥락으로 구분한 것과 겹친다.
Lobste.rs의 goldstein이 정리했듯 공간은 일반 Relay를 거치지 않는다.[^goldstein-summary]
공간에는 재방송이 없으므로 발견과 초대가 어떻게 이뤄지는가가 남는 질문이고,
이 부분의 설계가 중앙화 비판에 대한 답을 정할 것이다.

### 그룹의 이식성은 데이터 경계와 구성원 관리의 분리를 요구한다

글의 약속은 계정이 이동하듯 그룹이 여러 앱에 함께 나타난다는 것이다.
lnxsxu의 사례처럼 한 집단이 데이터 종류마다 다른 공간을 쓴다면
앱마다 같은 구성원을 재사용하는 방식이 필요하다.
iorekz는 이를 서로 다른 앱이 같은 그룹 구성원을 재사용하는 것이라고
정리했다.[^iorekz]
구성원 목록이 공간 밖의 독립된 대상이어야 하고
공간은 그 목록을 참조하는 경계가 되어야 한다는 방향이다.
Atmosphere Groups 명세가 이 분리를 얼마나 다루는지가
그룹이 앱 사이를 이동할 수 있느냐를 가르는 지점이다.

---

[^capital_guy]: <https://news.ycombinator.com/item?id=50722009>

[^danabramov]: <https://news.ycombinator.com/item?id=50725529>

[^FinalDestiny]: <https://news.ycombinator.com/item?id=50721578>

[^varun_ch]: <https://news.ycombinator.com/item?id=50720027>

[^johnecheck-knotless]: <https://news.ycombinator.com/item?id=50721789>

[^evbogue]: <https://news.ycombinator.com/item?id=50720993>

[^pfraze]: <https://news.ycombinator.com/item?id=50721013>

[^lnxsxu]: <https://news.ycombinator.com/item?id=50720402>

[^Analemma_]: <https://news.ycombinator.com/item?id=50720043>

[^aeturnum]: <https://news.ycombinator.com/item?id=50720357>

[^ascorbic]: <https://news.ycombinator.com/item?id=50725755>

[^Vinnl]: <https://news.ycombinator.com/item?id=50722214>

[^johnecheck-limits]: <https://news.ycombinator.com/item?id=50724449>

[^jrv]: <https://news.ycombinator.com/item?id=50722821>

[^jauntywundrkind]: <https://news.ycombinator.com/item?id=50723074>

[^jonstaab]: <https://news.ycombinator.com/item?id=50721499>

[^iorekz]: <https://news.ycombinator.com/item?id=50720437>

[^goldstein]: <https://lobste.rs/s/jzpnds/atproto_s_private_data_protocol_is_now#c_cffwzq>

[^op-lobsters]: <https://lobste.rs/s/jzpnds/atproto_s_private_data_protocol_is_now#c_gqxsbw>

[^robalex]: <https://lobste.rs/s/jzpnds/atproto_s_private_data_protocol_is_now#c_mzjtly>

[^goldstein-summary]: <https://lobste.rs/s/jzpnds/atproto_s_private_data_protocol_is_now#c_kg94qk>
