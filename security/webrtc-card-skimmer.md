# WebRTC 카드 스키머

원문: [Credit card skimming scripts using WebRTC found on popular shopping sites](https://www.infohawk.com/news/2026-11-27-black-friday-webrtc-skimmer)

HN 토론: <https://news.ycombinator.com/item?id=50668145> (537점, 279개 댓글)

GN 토론: <https://news.hada.io/topic?id=37967>

## 요약

InfoHawk가 2026년 11월 27일에 낸 보안 보고다.
블랙 프라이데이 직전 주에 Lascana, Samsonite, American Tourister,
Revolve, FWRD 온라인 상점에 카드 정보를 가로채는 스크립트가 심겨 있었다.
보고를 받은 뒤 다섯 곳 모두 11월 24일이나 25일에 스크립트를 제거했다.
InfoHawk가 실제 동작을 관찰한 곳은 Lascana뿐이며,
시험용 카드 정보가 제3자에게 전송되는 것을 확인했다.
얼마나 많은 구매자의 정보가 빠져나갔는지는 알 수 없다고 한다.

스크립트는 카드 번호, 만료일, 보안 코드와 이름, 주소, 전화번호,
이메일을 구매자가 입력하는 대로 보내도록 만들어진 것으로 보인다.
상점이 결제를 확인하기 전에 전송하므로 주문이
거절되거나 취소돼도 정보가 빠지고 구매자는 이상을 느끼지 못한다.

| 상점               | 유입 경로                      | 상태                     |
| ------------------ | ------------------------------ | ------------------------ |
| Lascana            | 변조된 Quorum 마케팅 픽셀      | 11월 24일 제거           |
| Samsonite          | 수정된 Seers 쿠키 배너 설정    | 11월 24일 14:25 UTC 제거 |
| American Tourister | 수정된 Seers 쿠키 배너 설정    | 11월 24일 14:25 UTC 제거 |
| Revolve            | Revolve 자체 CDN의 변조된 파일 | 11월 25일 제거 확인      |
| FWRD               | Revolve 자체 CDN의 변조된 파일 | 11월 25일 제거 확인      |

공격은 WebRTC를 쓴다.
WebRTC는 브라우저에서 영상 통화를 하는 기술로,
웹 페이지가 상대와 별도 채널을 열어 데이터를 주고받게 한다.
글은 보안 규칙과 모니터링 도구가 이 채널을 덜 감시하기 때문에
스킴머를 불러오고 훔친 정보를 내보내는 데 쓴 것으로 보인다고 설명한다.
작동은 일곱 단계다.

| 단계 | 내용                                                                             |
| ---- | -------------------------------------------------------------------------------- |
| 1    | 쿠키 배너 설정, CDN 파일, 공유 마케팅 픽셀, 상점 HTML 중 한 곳으로 로더가 들어옴 |
| 2    | Amazon S3 버킷에서 Insds.js 또는 gtage.js를 불러옴                               |
| 3    | 작은 화면이나 터치 화면에서만, 결제 페이지에서만 실행                            |
| 4    | `/_cf/ice` 요청과 `/_cf/rel` 요청으로 WebRTC 연결을 맺음(일반 웹 요청)           |
| 5    | Cloudflare TURN 중계로 데이터 채널을 통해 코드가 도착                            |
| 6    | 조각으로 도착한 코드를 SHA-256 다이제스트로 확인하고 `eval`로 실행               |
| 7    | 카드 정보가 같은 채널로 나감                                                     |

방어책으로 글이 먼저 내놓는 것은 결제 페이지에
`connect-src` 규칙을 두고 쓰는 호스트만 나열하는 것이다.
4단계의 두 요청은 막히고 5~7단계는 `connect-src` 밖의 WebRTC 채널이라
막히지 않지만, 4단계가 막히면 스크립트가 도착하지 않는다는 설명이다.
점검할 흔적으로는 `<brand>-static.s3.amazonaws[.]com`의 스크립트,
`qscripts.s3.amazonaws[.]com/pscript.js` 픽셀의 마지막 줄, Seers 배너 설정의 URL
필드 안 숨은 이미지, 휴대폰 크기 화면 결제 단계의 `/_cf/ice`·`/_cf/rel` 요청,
`KghRtc`, `rtc-signal-v1`, `quickfetch` 문자열을 든다.

글은 더 넓은 경고도 한다.
2026년 11월 16일 Optimizely의 Web Experimentation 제품의 결함으로
공격자가 고객 프로젝트에 악성 코드를 넣었고, Optimizely 서버가 Zoom,
BBC, CNN을 포함한 178개 조직의 방문자에게 이를 전달했다고 한다.
구매자에게는 명세서를 확인하고 카드사에 알려 새 번호를 받으라고 안내한다.
미국 연방법에서 신용카드 무단 결제의 책임은 50달러로 제한되고
번호만 도난됐다면 대체로 0이며 체크카드는 보호가 약하다고 쓴다.

## 분석

### 유입 경로가 셋이라는 점

글은 다섯 사이트에서 세 가지 전달 방식을 보았고
모두 같은 공격 기반 시설에 기대는 것으로 보인다고 한다.
상점 자신의 코드가 아니라 마케팅 픽셀, 쿠키 배너 설정, CDN 파일이 통로였다.
HN에서 miniwark가 어떻게 상점에 들어갔느냐고 묻자 moi2388은 광고
추적 픽셀 제공자의 해킹이라고 답했다.[^miniwark][^moi2388]
상점이 결제 페이지에서 자기가 통제하지 못하는
코드를 돌리는 구조가 공통 원인이다.

### WebRTC의 역할

afavour는 이것이 WebRTC의 기술적 능력과는 관계없으며 덜 감시될 뿐이고,
단순한 HTTP 요청으로도 같은 방식이 가능하다고 썼다.[^afavour]
deathanatos도 WebRTC는 빼내는 수단일 뿐이며
JSON 호출이나 img 태그로도 가능하다고 했다.[^deathanatos]
fidotron은 지금 WebRTC를 만든다면 P2P와
STUN/TURN은 빼야 할 것이라고 했다.[^fidotron]
글이 `connect-src`가 4단계만 막는다고
설명하는 대목은 afavour의 말과 같은 방향의 관찰이다.
WebRTC 채널이 이 규칙 밖에 있어 차단 효과가 4단계에 의존한다.

## 비평

### 피해 규모의 한계

글이 직접 본 유출은 Lascana 한 곳의 시험 카드 정보뿐이다.
나머지는 코드가 설계된 방식에 대한 추정이며,
실제 피해자 수는 알 수 없다고 글이 밝힌다.
모바일에 한정된 이유도 글은 “보인다”고 서술한다.
stryan은 데스크톱에서만 사던 습관이 이득을 봤다고 쓰며
왜 작은 화면이냐고 물었고, coldfloor는 사용자가 감사하기 어렵고
콘텐츠 차단기가 적기 때문이라고 답했다.[^stryan][^coldfloor]

### 결제 구조에 대한 논쟁

__MatrixMan__은 비대칭 암호가 있는데 결제는 아직 대칭 비밀을 쓴다고
지적했고, TheRealPomax는 자기 은행에서는 온라인 결제에 MFA가 필요하다고
답했다.[^__MatrixMan__][^TheRealPomax]
nout은 같은 번호를 재사용할 수 있는 카드 구조 때문에
스키밍이 불가피하다고 봤다.[^nout]
gib444는 페이지 안 카드 입력 폼보다 결제 제공자가 호스팅하는 페이지로의 이동을
선호하며 전환율 때문에 영업 쪽이 이긴 것 같다고 했고,[^gib444] tialaramex는
중간 업체의 그런 페이지가 의심스러워 보여 좋아하지 않았다고 답했다.[^tialaramex]
글은 이런 구조 논쟁을 다루지 않고 결제 페이지의
서드파티 태그 제거와 격리된 결제 프레임을 권한다.

### 광고와 서드파티 스크립트

jszymborski는 이런 이유로 광고 차단에 미안해할 필요가 없다고 썼다.[^jszymborski]
techjamie는 몇 달러를 낸 누구나 임의의 JavaScript를
인터넷에 밀어 넣을 수 있다는 점이 놀랍다고 보탰다.[^techjamie]
snickerer는 서버는 데이터만 주고 브라우저가 동작을 정해야 한다고
했고, IgorPartola는 맞춤 각인이나 3D 편집기 같은 기능은
어떻게 하느냐고 물었다.[^snickerer][^IgorPartola]
이 사건의 경로 가운데 광고 차단기가 막는 것은 마케팅 픽셀 한 가지다.
쿠키 배너와 상점 자신의 CDN을 통한 경로는 광고 차단과 무관하다.

## 인사이트

### 정상 업체를 통해 들어오는 공격

이 사건에서 상점이 믿은 것은 공격자가
아니라 마케팅 업체와 쿠키 배너와 자기 CDN이었다.
상점은 업체를 한 번 검토하고 허용하지만,
그 업체가 보내는 코드는 허용한 뒤에도 바뀐다.
따라서 허용 목록에 있는 출처라는
사실은 지금 내려온 코드가 안전하다는 증거가 되지 않는다.
개인정보 동의를 받으려고 붙인 쿠키 배너가 카드 정보를 훔치는 통로가 된 것은,
규정을 지키기 위한 코드도 똑같이 공격 표면이라는 점을 보여 준다.

### 이미 있던 요구 사항과 실제의 간격

결제 페이지 스크립트를 관리하라는 요구는 이 사건 전에도 있었다.
카드 업계의 보안 표준 PCI DSS는 결제 페이지 스크립트를 승인하고, 무결성을
확인하고, 변조를 감시하라는 요구 사항을 2025년 3월 31일부터 적용했다.[^pci]
다섯 상점이 이를 지켰는지는 알 수 없지만, 외부 보고를
받고서야 스크립트가 제거된 것은 감시가 제때 알리지 못했음을 뜻한다.
목록을 작성하는 일과 바뀐 순간을 알아차리는 일은 다르며,
카드 정보를 지키는 것은 뒤의 능력이다.

### 점검하는 사람이 보지 못하는 화면

스크립트는 작은 터치 화면의 결제 페이지에서만 실행되었다.
보안 담당자가 데스크톱으로 첫 화면을 살피거나 자동 검사기가 홈페이지만
읽으면 아무 문제가 없다고 나온다.
공격자가 피한 것은 탐지 기술보다 점검하는 사람의 습관이었다.
검사는 휴대폰 크기의 터치 화면에서 상품을 담고
시험 카드로 결제 단계까지 가는 실제 구매 과정을 따라야 한다.

### 훔칠 값이 없는 페이지

WebRTC를 막아도 다음 공격자는 다른 통로를 찾는다.
오래가는 방어는 나가는 길을 모두 감시하는 것이 아니라,
상점 페이지에 카드 번호가 존재하지 않게 하는 것이다.
카드 입력을 결제 업체의 격리된 프레임에 두면 상점에
들어온 스크립트가 직접 읽을 값이 줄어든다.
그래도 변조된 상점 페이지가 가짜 입력창을 그릴 수는 있으므로, 프레임 도입이
결제 페이지에서 불필요한 외부 코드를 걷어 내는 일을 대신하지는 못한다.

---

[^miniwark]: <https://news.ycombinator.com/item?id=50668876>

[^moi2388]: <https://news.ycombinator.com/item?id=50669067>

[^afavour]: <https://news.ycombinator.com/item?id=50668592>

[^deathanatos]: <https://news.ycombinator.com/item?id=50669200>

[^fidotron]: <https://news.ycombinator.com/item?id=50669109>

[^stryan]: <https://news.ycombinator.com/item?id=50668600>

[^coldfloor]: <https://news.ycombinator.com/item?id=50669000>

[^__MatrixMan__]: <https://news.ycombinator.com/item?id=50668888>

[^TheRealPomax]: <https://news.ycombinator.com/item?id=50668909>

[^nout]: <https://news.ycombinator.com/item?id=50669501>

[^gib444]: <https://news.ycombinator.com/item?id=50668758>

[^tialaramex]: <https://news.ycombinator.com/item?id=50668983>

[^jszymborski]: <https://news.ycombinator.com/item?id=50668884>

[^techjamie]: <https://news.ycombinator.com/item?id=50669190>

[^snickerer]: <https://news.ycombinator.com/item?id=50670235>

[^IgorPartola]: <https://news.ycombinator.com/item?id=50670401>

[^pci]: PCI Security Standards Council, [Coffee with the Council Podcast: Guidance for PCI DSS E-commerce Requirements Effective After 31 March 2025](https://blog.pcisecuritystandards.org/coffee-with-the-council-podcast-guidance-for-pci-dss-e-commerce-requirements-effective-after-31-march-2025), 2025-03-26
