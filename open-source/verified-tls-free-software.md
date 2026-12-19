# 검증된 TLS 구현과 자유 소프트웨어

원문: [the one ring | joey](https://joeyh.name/blog/entry/the_one_ring/)

Lobste.rs 토론: <https://lobste.rs/s/yqtvak/one_ring>

GN 토론: <https://news.hada.io/topic?id=39138>

## 요약

자유 소프트웨어 개발자 Joey가 2026년 12월 15일에 쓴 짧은 블로그 글이다.
자유 소프트웨어가 현재의 주기를 끝낼 조짐이 보이며,
그중 가장 무서운 것은 자신을 유혹하는 것이라고 한다.
그 유혹은 형식 증명을 갖춘 TLS 구현이다.

### 글의 주장

글에 따르면 이 TLS 구현은 어셈블리 코드와 그 증명으로 이루어지며,
둘 다 사람이 쓰지 않았고 사람이 이해할 필요도 없다.
사람이 신경 쓰는 소스 코드는 증명된 정리로 쓴 명세이고,
이 명세를 바꾸면 어셈블리와 증명을 다시 만들어야 한다.
그런데 이 재생성에 “거의 무한한 자원”이 들어서, 무한히 부자가 되든지 소수의
무한히 부유한 주체에게 다시 만들어 달라고 빌어야 한다는 것이 글의 우려다.

글쓴이는 보안 구멍이 영원히 없는 TLS 구현을 갖고 싶고, 지금 쓰는 구현이
유지보수가 끊긴 뒤 vibe-maintained 상태가 되어 갈아탈 곳을 찾고 있다.
갈아타려는 계기는 그 구현에 들어 있는 인라인 어셈블리가 다른 라이선스의
프로젝트에서 복사되어 LLM으로 세탁된 사례였다.
나란히 놓고 한참 보아야 알아볼 정도였고, 라이선스는 고쳐졌지만
세탁된 어셈블리를 제대로 이해하는 사람은 없을 것이며,
이런 코드가 이미 배포판에 들어가 있다고 한다.

증명된 TLS 구현이 배포판에 들어가지 않기는 어렵다고 글은 말한다.
desert island test와 재현 가능한 빌드(reproducible build)는
소수의 관심사이고, 오픈 소스 공동체는 이미 기계 산출물을
소스 코드처럼 다루는 비탈길을 한참 내려왔다는 것이다.
글은 그것이 나오면 자신이 링크할지 묻고, 조용히 `LD_LIBRARY_PATH`로
걸어 두면 아무도 모를 것이라며 “My precious”로 맺는다.

### 글이 가리키는 프로젝트

글은 TLS 구현의 이름을 각주에서 verified-garbage라고만 적는다.
이 이름은 Verified Garbage라는
실험적 형식 검증 암호 라이브러리의 발표문에 해당한다.
발표문은 암호 알고리즘과 CPU 명령어 집합을 Lean 명세로 쓰고,
알고리즘마다 아키텍처마다 어셈블리를 구현해 그 어셈블리가 명세와 같고
constant-time임을 증명한다고 설명한다.[^vg]
LLM의 도움으로 모든 알고리즘을 모든 명령어 집합에서 다루며,
pyca/cryptography가 쓰는 알고리즘을 모두 지원하고 x86,
x86-64, ARMv7, ARM64, PPC64le, RISCV64에서 돈다고 한다.[^vg]
명세는 LLM이 쓰고 사람이 검토했으며 이 명세가 신뢰 컴퓨팅
기반(trusted computing base)으로 남는다고 스스로 밝힌다.[^vg]
Rust 라이브러리와 rustls 암호 제공자로 배포되며
벤치마크는 OpenSSL과 AWS-LC를 기준으로 비교한다.[^vg]

## 분석

### 소스의 정의가 이동한다

글의 핵심은 사람이 읽는 코드가 아니라 명세와
증명이 소스가 되는 시점의 자유 소프트웨어 정의다.
수정할 권리는 소스를 고쳐 다시 만들 수 있다는 가정에 기댄다.
명세를 고쳐도 산출물을 다시 만들 비용이 사람이 감당할 수준이
아니면 이 권리는 형식으로만 남는다는 것이 글의 걱정이다.
Debian의 desert island test가 이런 상황을 검사하는 기준이다.
hsivonen이 이 시험이 Debian 자유 소프트웨어 지침에
대한 라이선스 호환성 분석 도구라고 설명했다.[^hsivonen]

### 이미 시작된 기계 산출물의 유입

글쓴이의 현재 라이브러리 사례처럼 LLM으로 세탁된 어셈블리가
이미 배포판에 들어 있다는 것이 이 유혹이 새롭지 않다는 근거다.
검증되지 않은 기계 산출물은 이해되지 않고 출처도 흐리다는 점에서,
증명된 기계 산출물보다 나쁜 조건이라는 대비가 글 속에 있다.
그래서 더 나은 쪽을 거부하기 어렵다는 것이 “유혹”의 의미다.

### 비용 문제의 두 가지 읽기

frogulis는 “거의 무한한 자원”이 정확히 무엇인지 물었고,[^frogulis]
gasche는 명세에서 코드와 증명 전체로 가는 비용을 뜻한다고 답했다.[^gasche]
사람이 쓴 검증된 라이브러리를 유지하는 일도 수고지만
무한한 자원은 필요 없고, LLM이 쓴 더 큰 검증 라이브러리는 처음 쓰는 데도
고치는 데도 사람에게 훨씬 비쌀 수 있다는 것이다.[^gasche2]
이 논쟁은 비용이 증명 검사의 컴퓨팅인지,
코드를 다시 생성하는 LLM 추론인지에 따라 다르게 읽힌다.

## 비평

### 글이 가리키는 대상이 TLS 구현이 아니다

pyfisch는 verified-garbage가 TLS를 구현하지 않고
암호 기본 요소의 명세와 어셈블리 구현의 증명을 제공하며,
rustls의 제공자로 쓸 수 있을 뿐이라고 지적했다.[^pyfisch]
rustls는 신뢰할 만한 TLS 구현이지만 정확성이 증명되었다고 하지 않아서, 기본
요소의 명세가 모두 맞아도 TLS의 논리 오류는 남을 수 있다는 것이다.[^pyfisch]
tuxes도 글이 혼란스럽다며 형식 검증된 암호 기본 요소는 이미 널리 쓰이고,
HACL*, ValeCrypt, EverCrypt의 코드가 Firefox, 리눅스 커널,
mbedTLS, Wireguard 등에 들어 있다고 했다.[^tuxes]
valdemar는 10년 넘게 검증된 TLS 구현 Project Everest가 있었지만
모두가 쓰지는 않았다는 점을 상기시켰다.[^valdemar]
sdt는 각주를 “확인했는데
쓰레기라 링크하지 않겠다”는 뜻으로 오해했다고 했다.[^sdt]
글의 걱정을 이 사례에 정확히 대입하기는 어렵고,
일반적인 흐름에 대한 걱정으로 읽어야 한다.

### 무한한 자원이라는 전제

op는 모든 Lean 증명이 GitHub Actions의 무료 CI 러너에서 약 30분이면 처음부터
빌드된다고 직접 포크해 확인했고 “거의 무한한 자원” 주장은 거짓이라고 했다.[^op]
lpil은 글이 말하는 것이 증명 검사가 아니라 갱신된 명세에서
LLM으로 구현을 다시 생성하는 비용이라고 정정했다.[^lpil]
op는 그렇다면 이 저장소가 무한한 자원으로 만들어졌는지 물으며
LLM 추론 가격이 해마다 몇 자릿수씩 내려간다고 답했다.[^op2]
tuxes는 이런 일은 LLM 이전에도 있었고
OpenSSH가 형식 검증된 libcrux에서 ML-DSA 구현을 가져온다고 했다.[^tuxes2]
논점은 재생성 비용이 구조적으로 커지는지 가격 하락으로
풀리는지이며, 글은 이 부분에 숫자를 내지 않는다.

### 이해하지 않아도 된다는 태도

coby는 사람이 쓰지 않았고 이해할 필요도 없다는 구절이 이해하기 어렵다며, 점근적
최적성이나 부채널 공격 가능성, 다른 소프트웨어와의 뜻밖의 상호작용은 구현에 따라
달라서 코드와 명세를 모두 이해하지 않으면 자신 있게 말할 수 없다고 했다.[^coby]
tuxes는 Haskell 타입 검사기가 함수의 반환을 보증하듯 증명 검사기가 더 많은
부분을 검사할 뿐이고, 더 보장을 원하면 명세를 확장하면 된다고 답했다.[^tuxes3]
coby는 명세를 코드로 모델링하려면 그 코드를 이해해야 하고,
문제는 지금이 “이해 이후의 시대”라는 일반적인 믿음이라고 되받았다.[^coby2]
dseum은 형식 검증은 명세의 이론을 이해하는 신뢰할 개체가 적어도 하나는
있어야 하며 업계 다수는 AI를 이미 신뢰할 개체로 취급한다고 지적했다.[^dseum]
이 논쟁에서 합의되는 점은 신뢰의 근거가 명세이고,
그 명세를 누가 읽는지가 관건이라는 것이다.

### 형식 검증에 대한 오해

essen은 통과하는데 깨진 형식 검증이 가능하다는 것을
사람들이 언제 깨달을지 물었고,[^essen]
marcecoll은 지금 형식 방법을 흉내 내는 사례가 많다며 스페인 법을 형식화했다는
주장이 사실은 참조 교차 검사기에 불과했다는 예를 들었다.[^marcecoll]
tuxes는 “형식적으로 증명됨”을 신성한 보증으로 보는 것도, 버그가 날 수 있으니
가치가 없다고 보는 것도 오해이며 단위 테스트처럼 필요한 도구라고 했다.[^tuxes4]
Student는 증명과 코드를 기계적으로 잇는 방법이 없다면 증명이 별 의미가 없다고
했고, tuxes는 Lean 프로그램이 코드를 내보낸다고 답했다.[^student][^tuxes5]

## 인사이트

### 신뢰는 명세에 모인다

산출물이 사람에게 읽히지 않아도 되는 대신 명세는 사람이 읽고 검토해야 한다.
Verified Garbage의 발표문도 명세가 신뢰 컴퓨팅 기반이라고 말하며,
이를 공동체가 유지하는 사람이 쓴 명세로 바꾸는 방안을 다음 과제로 든다.[^vg]
자유 소프트웨어의 소스 개념을 지키려면 “무엇을 사람이
읽는가”를 명세 쪽으로 옮기고 그 명세를 누가 유지하는지를 따져야 한다.

### 접근의 격차를 따진다

narrow-adventure는 명세를 고쳐 다시 만드는 일이 비싸지만 풀 수 있는
사람이 막대한 자원을 가진 쪽뿐이라면, 자원이 적은 나라는 지식을 가져와
개선하는 길 없이 GPU를 가진 쪽의 승인을 기다리게 된다고 우려했다.[^narrow]
coby는 이것이 기술적으로 복잡해서 아무도 배우지 않는
지루한 블랙 미러 에피소드 같다고 덧붙였다.[^coby3]
op의 반론대로 LLM 추론 가격이 내려가면 이 격차는 줄 수 있으므로,
가격 추이를 지켜보며 재생성 비용을 따로 재야 한다.

### 라이선스와 출처를 먼저 점검한다

글쓴이가 구현을 갈아타려는 직접 원인이 LLM으로
세탁된 라이선스 문제였다는 점이 실무적인 교훈이다.
증명이 정확성을 보장해도 출처와 라이선스까지 보장하지는 않으므로,
배포판이 기계 산출물을 받을 때는 생성 과정과 입력 명세,
라이선스를 함께 기록하도록 요구하는 편이 안전하다.
LLM으로 어셈블리를 형식 검증하는 흐름은
[별도 문서](../security/llm-formal-verification.md)에서 다룬다.

---

[^vg]: Verified Garbage, [Announcing Verified Garbage: An experimental formally verified cryptography library](https://verified-garbage.dev/posts/announcing-verified-garbage/), 2026-11-28

[^hsivonen]: <https://lobste.rs/s/yqtvak/one_ring#c_segfgt>

[^frogulis]: <https://lobste.rs/s/yqtvak/one_ring#c_ytpxo7>

[^gasche]: <https://lobste.rs/s/yqtvak/one_ring#c_wnwy4v>

[^gasche2]: <https://lobste.rs/s/yqtvak/one_ring#c_ciqhvj>

[^pyfisch]: <https://lobste.rs/s/yqtvak/one_ring#c_iljsty>

[^tuxes]: <https://lobste.rs/s/yqtvak/one_ring#c_vkhrpo>

[^valdemar]: <https://lobste.rs/s/yqtvak/one_ring#c_rzbyib>

[^sdt]: <https://lobste.rs/s/yqtvak/one_ring#c_cere8c>

[^op]: <https://lobste.rs/s/yqtvak/one_ring#c_xgkvwn>

[^lpil]: <https://lobste.rs/s/yqtvak/one_ring#c_1qgzjn>

[^op2]: <https://lobste.rs/s/yqtvak/one_ring#c_hqafeo>

[^tuxes2]: <https://lobste.rs/s/yqtvak/one_ring#c_oabeah>

[^coby]: <https://lobste.rs/s/yqtvak/one_ring#c_oxmdg3>

[^tuxes3]: <https://lobste.rs/s/yqtvak/one_ring#c_kxcsmy>

[^coby2]: <https://lobste.rs/s/yqtvak/one_ring#c_ofbkvk>

[^dseum]: <https://lobste.rs/s/yqtvak/one_ring#c_zk8czw>

[^essen]: <https://lobste.rs/s/yqtvak/one_ring#c_lftvto>

[^marcecoll]: <https://lobste.rs/s/yqtvak/one_ring#c_n3foem>

[^tuxes4]: <https://lobste.rs/s/yqtvak/one_ring#c_bwbqis>

[^student]: <https://lobste.rs/s/yqtvak/one_ring#c_btsi3n>

[^tuxes5]: <https://lobste.rs/s/yqtvak/one_ring#c_xtaxnj>

[^narrow]: <https://lobste.rs/s/yqtvak/one_ring#c_zfnudp>

[^coby3]: <https://lobste.rs/s/yqtvak/one_ring#c_rjooti>
