# RSA-2048 해독 소문

트윗: [There are rumors that one of the frontier labs cracked 2048-bit RSA](https://twitter.com/franzbruckhoff/status/2125947141730251005)

트윗: [Just came off a call. There are still rumors that one of the frontier AI labs cracked 2048-bit RSA](https://twitter.com/franzbruckhoff/status/2126472666718613584)

트윗: [Elon Musk adds weight to the rumour that AI has cracked 2048-bit RSA](https://twitter.com/tomhfh/status/2127117711608049763)

HN 토론: <https://news.ycombinator.com/item?id=50696721> (2점, 0개 댓글)

## 요약

세 트윗은 2026년 11월 26일부터 30일까지 이어진 같은 소문을 다룬다.
프런티어 AI 연구소 한 곳이 2048비트 RSA를 깼다는 소문이다.

### 11월 26일 Franz Bruckhoff의 첫 트윗

조회수 210만의 긴 트윗이다.
연구소들이 아무것도 발표하지 않은 것은 소문이 거짓이라는 증거가 아니라고 한다.
그런 발견은 비밀로 유지되기 때문이라는 것이다.
근거로 미국의 발명 비밀 유지법(Invention Secrecy Act)과 간첩법(Espionage Act),
독일의 비밀 특허(Geheimpatent) 제도를 든다.
국가 안보에 위협이 되는 기술을 정부와 협의하지 않고 공개하면 종신형 위험이
있다고 쓴다.

이어서 재귀적 자기 개선(RSI)이 이뤄졌다는 전제 아래 AI가 RSA를 깼다는
가정이 그럴듯하다고 쓴다.
AI가 리만 가설을 비롯한 여러 추측을 풀었다는 점을 근거로 삼는다.
RSA는 곱셈은 쉽고 소인수분해는 어렵다는 비대칭에 기대므로, 이를 되돌리는
알고리즘이 없다는 사실에 안전을 의존한다고 설명한다.

결론은 두 갈래다.
공황에 빠질 이유가 있지만 없기도 하다고 한다.
RSA를 깰 만큼 강한 AI라면 훨씬 강한 새 암호도 만들 것이고, 서구 문명이 무너질
일이라면 패치가 빠르게 나올 것이므로 걱정하지 않고 오히려 기대한다고 맺는다.

### 11월 28일 Franz Bruckhoff의 두 번째 트윗

조회수 440만이다.
통화를 마치고 쓴다며, 소문이 여전하다는 말로 시작해 대비책 열 가지를 든다.

| 번호 | 조치                                                            |
| ---- | --------------------------------------------------------------- |
| 1    | RSA SSH 키를 Ed25519로 교체                                     |
| 2    | ECDSA 인증서를 쓰는 TLS 1.3을 우선                              |
| 3    | RSA로 암호화한 이메일에 민감한 내용을 담지 않기                 |
| 4    | 최고 기밀 통신에는 Signal 사용                                  |
| 5    | 가능하면 X25519 + ML-KEM 하이브리드 양자 내성 암호로 전환       |
| 6    | RSA 인증 서명을 신뢰하지 않기                                   |
| 7    | 순방향 비밀성이 없던 RSA 전송 비밀은 교체                       |
| 8    | RSA SSH 호스트 키와 사용자 키를 모두 비활성화                   |
| 9    | RSA로 서명한 소프트웨어 업데이트와 JWT 같은 토큰을 불신         |
| 10   | ECDSA 인증서의 신뢰 사슬에 RSA 인증서나 RSA CA 키가 있으면 이전 |

이어서 영향을 받지 않는 것도 적는다.
비트코인은 secp256k1 타원곡선과 SHA-256을 쓰므로 영향이 없고,
AES로 암호화한 디스크와 비밀번호 관리자 저장소도 안전하다고 한다.
WhatsApp과 Signal의 메시지 암호화는 타원곡선 키 합의, AES-256, HMAC-SHA256에
기대므로 괜찮고, Signal은 이미 양자 내성 암호를 쓰므로 조금 더 안전하다고 한다.
마지막 줄은 자신도 이 열 가지를 다 하지는 않았다는 고백이다.

### 11월 30일 Tom Harwood의 트윗

조회수 38만의 짧은 트윗이다.
Franz Bruckhoff의 두 번째 트윗을 인용하며 Elon Musk가 소문에 무게를 더했다고
쓴다.
2048비트 RSA를 617자리 수를 두 소수로 나누는 일의 어려움에 기댄 흔한
암호라고 풀어 쓰고, AI가 이를 쉽게 인수분해할 수 있다면 인터넷 보안의 큰 기둥이
무너진다고 적는다.
Musk가 무슨 말을 했는지는 트윗에 없다.

## 분석

### 소문의 경과

세 트윗은 이미 열흘 가까이 돌던 소문 위에 있다.
아래 표는 이 문서에 나오는 날짜를 정리한 것이다.

| 날짜       | 사건                                                           |
| ---------- | -------------------------------------------------------------- |
| 2026-09-03 | Cognition의 Eric Lu가 RSA-260(862비트)의 인수를 올림[^wiki]    |
| 2026-09-19 | Stephen A. Weis가 RSA-896을 인수분해함[^wiki]                  |
| 2026-11-12 | Eric Lu가 RSA-270(895비트)을 인수분해함[^wiki]                 |
| 2026-11-25 | HN에 소문을 다룬 글이 올라 517점, 댓글 384개를 얻음[^hn-rumor] |
| 2026-11-26 | Franz Bruckhoff의 첫 트윗                                      |
| 2026-11-27 | The Times가 수학자들의 경고를 보도함[^gn-times]                |
| 2026-11-28 | Franz Bruckhoff의 대비책 열 가지                               |
| 2026-11-30 | Tom Harwood의 트윗                                             |

소문의 출처는 트윗이 아니다.
HN의 jerf는 Scott Aaronson이 자신의 블로그 댓글에서 연구소들이 소인수분해를
다항 시간에 푼 결과를 쥐고 있다는 소문을 여러 번 들었다고 썼다고 전하며,
그가 소문을 얼마나 믿을지 모르겠다고 하고 내용이 전달 과정에서 왜곡됐을 수
있다고도 했다고 옮겼다.[^jerf]
같은 댓글은 Andrew Curran이 이 소문이 약 열흘째 이어지고 있다고 쓴 인용
트윗도 싣는다.[^jerf]

### 현재 기록과 2048비트의 거리

공개된 인수분해 기록은 2020년까지 829비트(RSA-250)였다.
2026년 들어 862비트(RSA-260), 896비트(RSA-896), 895비트(RSA-270)가 이어서
올라왔다.[^wiki]
RSA-2048은 617자리 수이므로 Tom Harwood의 설명과 맞는다.[^wiki]
기록과 2048비트 사이에는 1,100비트 이상의 간격이 있다.
Franz Bruckhoff는 이 간격을 언급하지 않는다.

### 소문 내용의 변화

Aaronson이 전한 소문은 다항 시간 소인수분해 알고리즘이 있다는 것이었다.
Franz Bruckhoff의 첫 트윗은 이를 2048비트 RSA가 이미 깨졌다는 말로 바꾼다.
알고리즘이 있다는 것과 특정 크기의 수를 실제로 인수분해했다는 것은 다른
주장이다.
11월 30일 Andrew Curran의 트윗은 또 다르게 격자 암호를 겨냥한 진전이라고
추정한다. 이는 별도 문서(Anthropic 암호 분석 돌파구 주장)에서 다룬다.
세 문장은 같은 연구소를 가리키지만 대상이 소인수분해, 2048비트 인수분해,
격자 문제로 서로 다르다.

### 대비책 열 가지의 근거

열 가지 가운데 여러 개는 RSA 소문과 상관없이 이미 권장되는 조치다.
TLS 1.3은 정적 RSA와 정적 Diffie-Hellman 암호 모음을 없앴다.[^rfc8446]
같은 RFC는 서버가 이전 버전용으로 정적 RSA를 계속 지원하면 TLS 1.3 연결에서도
서버를 사칭할 수 있으므로 모든 버전에서 정적 RSA를 끄라고 권한다.[^rfc8446]
7번의 순방향 비밀성이 없던 RSA 전송 비밀이 이 경우를 가리킨다.

5번의 하이브리드(hybrid)는 이미 쓰이고 있다.
HN의 Merrill은 자신의 브라우저가 TLS 1.3, X25519MLKEM768, AES_256_GCM으로
연결되어 있다고 알렸다.[^Merrill]
Signal의 블로그는 ML-KEM 768에서 얻은 비밀을 기존 타원곡선 키와 섞어
공격자가 둘을 모두 깨야 하게 만든다고 설명한다.[^signal]
트윗이 든 두 알고리즘 이름 가운데 ML-KEM-768은 이 설명과 맞는다.

## 비평

### 발표가 없다는 사실을 증거로 쓰는 논법

첫 트윗의 중심 논증은 연구소가 발표하지 않았으므로 숨기고 있다는 것이다.
이 논법은 발표가 있으면 깬 것이고 없으면 숨긴 것이어서 어떤 관찰로도 틀릴 수
없다.
HN의 pona-a는 출처가 네 단계를 거친 소문이므로 증거 기준을 갖고 7일을 기다려
뉴스에 나오지 않으면 거짓일 가능성이 높다고 썼다.[^pona-a]
반대로 simonebrunozzi는 연구소가 정부에 알리고 비밀 유지 명령을 받았다면
겉으로는 같게 보일 것이라고 했다.[^simonebrunozzi]
globular-toast는 2차 세계대전 때 블레츨리 파크에서 1만 명이 비밀을 지킨
선례를 들었고,[^globular-toast]
BoxOfRain은 전시의 반역죄 처벌과 개인 간 통신 수단의 부재가 달랐다고
답했다.[^BoxOfRain]
어느 쪽도 증거가 아니라 개연성을 다투고 있다.

### 법적 근거의 범위

트윗은 발명 비밀 유지법을 근거로 든다.
미국 법전 35편 181조는 특허 출원의 공개나 특허 부여가 국가 안보에 해롭다고
판단될 때 특허청장이 해당 발명을 비밀로 하라고 명령하고 출원의 공개와 특허
부여를 보류하는 절차를 정한다.[^usc181]
조문의 대상은 특허 출원이다.
간첩법과 독일의 비밀 특허 제도가 암호 분석 결과의 공개를 막는지는 트윗이
법 이름만 들 뿐 조문이나 사례를 제시하지 않는다.
연구소가 특허를 내지 않고 결과를 두는 경우에 이 조문이 어떻게 적용되는지는
트윗에서 알 수 없다.

### 리만 가설에서 RSA로 가는 비약

트윗은 AI가 리만 가설을 풀었으니 RSA도 풀었을 법하다고 잇는다.
GeekNews가 요약한 The Times 기사에서 Peter Scholze는 순수한 수학적 난도로는
공개키 암호를 깨는 것이 리만 가설을 푸는 것보다 어렵지 않다고
평가했다.[^gn-times]
이는 두 문제가 같은 종류라는 주장이 아니라 난도를 견준 것이다.
HN의 hattmall은 지금까지의 성과 대부분이 널리 믿어지던 명제의 증명이었던 반면
암호를 깨는 일은 널리 받아들여진 가설을 반증하는 일이라고 짚었다.[^hattmall]
octoberfranklin도 한쪽은 수조 개까지 수치로 검증된 믿음의 증명이고 다른 쪽은
널리 거짓이라 믿어지던 것을 보이는 일이라고 구분했다.[^octoberfranklin-rh]

### ECC로 옮기라는 권고의 전제

대비책의 1, 2, 8, 10번은 RSA에서 타원곡선(ECC)으로 옮기라는 권고다.
이 권고는 소인수분해가 깨져도 ECC는 안전하다는 전제를 쓴다.
HN의 _flag는 소인수분해가 유한체의 이산 로그와 가깝지만 암호용 타원곡선의
이산 로그와는 그렇지 않아 별개의 돌파가 필요하다고 설명했다.[^_flag]
octoberfranklin은 수체 체(Number Field Sieve)가 정수에서 작동하고 타원곡선군에는
소수 같은 생성 구조가 없으므로 소인수분해의 진전이 ECC를 위협하지 않는다고
했다.[^octoberfranklin-ecc]
반면 Geof25는 인수분해와 이산 로그가 사실상 같은 문제이며 타원곡선도 매우
가능성이 높다고 했고,[^Geof25]
steinwinde는 RSA가 깨지면 ECC도 곧 깨질 가능성이 크니 ECC와 ML-KEM 같은 서로
다른 방식을 섞어 쓰자고 했다.[^steinwinde]
트윗이 이 의견 차이를 다루지 않는 것은 열 가지 중 ECC 쪽 항목이 소문의 내용에
따라 효과가 달라질 수 있다는 점에서 한계다.

### 인용만 있는 세 번째 트윗

Tom Harwood의 트윗에는 Musk의 발언이 인용되지 않았고 새 근거도 없다.
첫 두 트윗이 각각 210만, 440만 조회를 얻은 뒤 같은 소문이 다른 독자층으로
옮겨간 것이다.
소문이 퍼진 규모와 소문이 사실일 가능성은 별개다.

## 인사이트

### 소문과 상관없이 하는 대비

소문이 맞든 틀리든 쓸 수 있는 대비가 있다.
사용 중인 암호 알고리즘의 목록을 만들고, 알고리즘을 바꿀 수 있는 구조로 두고,
TLS를 1.3으로 올리며 정적 RSA를 끄고, 가능한 곳에서 하이브리드 방식을 쓰는
것이다.
이 권고는 이 글에서 도출한 것이며 세 트윗이 한 것이 아니다.
Franz Bruckhoff도 자신이 열 가지를 다 하지는 않는다고 썼다.

### 모아 둔 암호문의 문제

HN의 onlyrealcuzzo는 암호가 풀릴 날을 기다리며 암호화된 패킷을 대량으로 저장해
온 쪽이 있다면 결과가 무엇이겠느냐고 물었다.[^onlyrealcuzzo]
7번 항목이 순방향 비밀성이 없던 비밀을 교체하라는 이유가 이 질문과 이어진다.
첫 트윗의 패치가 빠르게 나올 것이라는 낙관은 이미 저장된 과거 트래픽에는
닿지 않는다.

### 소문을 가릴 관찰

소문의 가장 강한 형태는 신뢰할 만한 이론가가 연구소들에 암호학적 발견이 있을
것으로 거의 확신한다고 말했다는 것이다.[^jerf]
이 근거가 멈추는 곳은 같은 말에서 내용이 왜곡됐을 수 있다고 덧붙인 대목이다.
결론을 바꿀 관찰은 구체적이다.
아직 인수분해되지 않은 RSA 번호(예를 들어 RSA-280)의 인수가 공개되어 누구나
나눗셈으로 검증하는 경우다.
Eric Lu가 RSA-260의 인수를 올린 방식이 그런 형태였다.[^wiki]
그런 게시가 나오면 RSA 소문은 사실이 되고, 없는 동안에는 간격이 1,100비트 이상
남아 있는 상태가 현재 공개된 사실이다.

---

[^wiki]: Wikipedia, [RSA Factoring Challenge](https://en.wikipedia.org/wiki/RSA_Factoring_Challenge), 2026-11-16

[^hn-rumor]: Hacker News, [Rumors swirling that labs might have cracked Factoring in P](https://news.ycombinator.com/item?id=50643065), 2026-11-25

[^gn-times]: GeekNews, [AI가 공개키 암호를 위협할 수 있다고 수학자들이 경고](https://news.hada.io/topic?id=38021), 2026-11-29

[^rfc8446]: IETF, [RFC 8446: The Transport Layer Security (TLS) Protocol Version 1.3](https://www.rfc-editor.org/rfc/rfc8446), 2018-08-10

[^usc181]: Cornell Law School Legal Information Institute, [35 U.S. Code § 181 - Secrecy of certain inventions and withholding of patent](https://www.law.cornell.edu/uscode/text/35/181)

[^signal]: Signal, [Signal Protocol and Post-Quantum Ratchets](https://signal.org/blog/spqr/)

[^jerf]: <https://news.ycombinator.com/item?id=50643250>

[^Merrill]: <https://news.ycombinator.com/item?id=50644068>

[^pona-a]: <https://news.ycombinator.com/item?id=50646204>

[^simonebrunozzi]: <https://news.ycombinator.com/item?id=50652675>

[^globular-toast]: <https://news.ycombinator.com/item?id=50653173>

[^BoxOfRain]: <https://news.ycombinator.com/item?id=50653591>

[^hattmall]: <https://news.ycombinator.com/item?id=50651698>

[^octoberfranklin-rh]: <https://news.ycombinator.com/item?id=50665783>

[^_flag]: <https://news.ycombinator.com/item?id=50644477>

[^octoberfranklin-ecc]: <https://news.ycombinator.com/item?id=50673089>

[^Geof25]: <https://news.ycombinator.com/item?id=50643890>

[^steinwinde]: <https://news.ycombinator.com/item?id=50666076>

[^onlyrealcuzzo]: <https://news.ycombinator.com/item?id=50644262>
