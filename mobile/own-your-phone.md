# Own Your Phone 캠페인

<https://www.ownyourphone.org/>

HN 토론: <https://news.ycombinator.com/item?id=50925154> (1005점, 277개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/m1joiz/own_your_phone_initiative>

GN 토론: <https://news.hada.io/topic?id=39139>

## 소개

Own Your Phone은 휴대폰 제조사가 사용자가 폰으로
무엇을 할 수 있는지 정하는 것을 막는 국제적인 법적 보호를 요구하는 모임이다.
사이트는 은행, 공공 서비스, 신원 확인 앱이 공장 출하 시스템이
아닌 환경을 배제하고 있다고 문제를 제기한다.
폰을 샀다면 무엇이든 설치할 수 있어야 한다는 것이 출발점이고,
이런 잠금이 계획적 노후화를 만들고 중고
기기의 소프트웨어 지원이 끊기면 멀쩡한 기기를 버리게 한다고 말한다.

### 세 가지 요구

사이트가 내거는 요구는 세 가지다.
첫째, 모든 하드웨어에서 제조사의 허락이나 보증 상실 없이
부트로더(bootloader)를 무조건 잠금 해제하고 사용자 키로 다시 잠글 수 있게 한다.
둘째, 대체 운영체제와 커스텀 ROM(custom ROM)을 막는 폐쇄형 하드웨어 증명
(hardware attestation), 예를 들어 Play Integrity를 금지한다.
셋째, 제조사와 무관하게 기기를 유지하고
갱신할 수 있는 소프트웨어 수리 가능성을 보장한다.

### 근거로 내세우는 것

사이트는 환경, EU의 디지털 주권과 시장 경쟁, 소비자 권리의 세 가지를 든다.
소프트웨어 지원이 끊긴 기기는 안전하지 않은데 열린 부트로더가 있으면
다른 운영체제로 수명을 늘릴 수 있고, 매년 버려지는
멀쩡한 폰과 태블릿의 전자 폐기물이 줄어든다는 설명이다.
EU 개발자가 대체 운영체제를 내놓으려 해도 미국과
아시아 하드웨어 업체의 잠긴 부트로더와 엄격한 증명이 설치를 막는다고 한다.
수리할 권리 운동이 하드웨어에 집중되어 있으니 열린 부트로더로
소프트웨어까지 넓히자는 주장도 한다.

### 진행 단계

목표는 유럽 시민 발의(European Citizens' Initiative,
ECI)로 구속력 있는 EU 법을 요구하는 것이다.
현재는 기술적 요구와 공식 청원서를 쓰는 초안 단계이고, 이후 유럽 위원회 등록과
심사, 서명 100만 건 수집, 유럽 의회 논의 순으로 이어진다.
초안은 범용 프로세서를 쓰는 모든 기기가 사용자가 접근할 수 있는
부트로더 잠금 해제 수단을 제공해야 하고, 잠금 해제가 제3자 클라우드
계정이나 제조사 허가 목록, 임의의 지연 기간에 의존해서는 안 된다고 적는다.
보안 칩(Secure Element, TPM, StrongBox)이 사용자 루트 키 등록을 허용해야 하며,
잠금 해제나 소프트웨어 변경이 필수 하드웨어 보증을 무효로 해서도 안 된다고 한다.
사이트의 이메일 등록은 공식 청원 서명이 아니라 관심 표시일 뿐이라고 밝힌다.

## 분석

### 문제를 소유권으로 짠다

캠페인은 PC에서는 가능한 일이 폰에서는 안 되는 이유를 묻는 소유권 논리를 세운다.
잠긴 폰은 사용자가 사지 않고 빌리는 것과 같다는 문장이 이 구조의 핵심이다.
요구 세 가지가 부트로더, 증명, 수리 가능성으로 나뉘는 것은 기기 하드웨어,
서비스 측 검사, 소프트웨어 유지 보수라는 서로 다른 층에 각각 닿으려는 설계다.

### 은행 앱이 실제 압박점이다

jsieg는 병목이 잠긴 부트로더 자체보다 Play Integrity 같은 하드웨어 증명이
은행과 교통, 정부 신원 확인에서 필수가 되는 것이라고 짚었다.[^jsieg]
some12는 Google이 개발자 도구에서 앱에 무결성 검사를 켜라고
계속 권한다는 점을 더했다.[^some12]
캠페인이 두 번째 요구에서 증명을 직접 겨냥하는 이유다.

### 유럽의 제도에 맞춘 전략

ECI는 오래된 제도이고 큰 소비자 친화 집단의 지지를
모으는 쉬운 도구라고 snowpid는 설명했다.[^snowpid]
jan_nan은 이 캠페인이 “게임을 죽이지 말라” 운동에서
영감을 받은 것 같다고 썼다.[^jan_nan]
EU 안의 대체 운영체제 개발자와 디지털 주권 논의를
근거로 삼는 것도 같은 선택이다.

## 비평

### “무조건”이라는 표현의 범위

legitster는 무조건 잠금 해제와 보증 유지를 요구하면, 악성 부트로더로
기기를 망가뜨린 경우까지 제조사가 책임지느냐고 물었다.[^legitster]
그는 제조사가 해제 옵션을 제공하고 위험을 명확히 알리게 하는 편이 낫다고 했다.
캠페인 초안은 해제가 보증을 무효로 하지 못한다고 쓰지만,
사용자의 변경 때문에 생긴 고장까지 포함하는지는 정하지 않는다.

### 증명 금지에 대한 보안 우려

charcircuit은 증명이 너무 중요한 보안 기능이라서 입법으로 없앨 수 없고
새 운영체제는 스스로 신뢰를 얻어야 한다고 반박했다.[^charcircuit]
Zak은 조직이 소유한 인프라 사이의 증명은 가치가 있지만
최종 사용자 기기에 대한 증명은 잠금 수단이라고 구분했다.[^zak]
wilg는 증명을 불법으로 만들려면 은행이 기기를 신뢰할 방법을 함께 제시해야 한다고
했고,[^wilg] lucb1e는 서비스 대부분이 사기 방지용이고 증명 없이
은행이나 소비자 친화적 2단계 인증을 쓰기는 어렵다고 보았다.[^lucb1e]
d_whitaker5는 안드로이드 키 증명이 이미 검증된 부트 키를 알려 주므로
규제가 심사를 거친 키의 수용을 요구할 수 있다고 제안했다.[^d_whitaker5]
캠페인 사이트는 이 중재안이나 사기 방지를 어떻게 지킬지 설명하지 않는다.

### 서비스를 쓰는 조건이라는 반론

ktm5j는 “폰을 쓰는 방식을 제한한다”는 문구가 사실은
서비스 제공자가 자기 서비스 이용 조건을 정하는 것이며,
AI가 쏟아내는 취약점을 생각하면 합리적이라고 했다.[^ktm5j]
FabCH는 공공 서비스는 정의상 시민의 것이고
은행은 규제를 받아 누구에게나 기본 서비스를 제공해야 한다고 답했다.[^fabch]
0xbadcafebee는 비증명 기기를 막는 회사도 같은 기기에서 Firefox로
웹사이트 로그인은 허용한다며 보안 논거가 약하다고 보았다.[^0xbad]

### 규제가 답이 아니라는 시각과 현실의 장벽

gonzalohm은 대기업이 법을 무시하거나 형식적으로만 따를
수 있으니 규제 대신 열린 환경을 직접 만들어야 한다고 했다.[^gonzalohm]
t1234s는 대부분의 사람이 통신사 할부 때문에 폰을 완전히 소유하지 않았고 차량
키나 승차 공유 앱이 제3자 안드로이드를 지원할 유인이 없다고 짚었다.[^t1234s]
palata는 공급자가 내 사용 방식을 지원하게 하는 것과 내가 가진 제품으로 하고
싶은 일을 막지 못하게 하는 것은 다르다고 답했다.[^palata]
bitpush는 사이트에 Apple 언급이 없다고 했고,[^bitpush]
dugite-code는 유럽 중심 운동이라 안드로이드를 겨냥한다고 답했다.[^dugite]

## 인사이트

### 요구는 “소유자 선택”과 “서비스 신뢰”로 나눠 읽는다

부트로더 해제와 사용자 키 등록은 소유자의 선택을 보장하는 요구이고,
증명 금지는 서비스 측이 기기를 신뢰하는 방식을 바꾸는 요구다.
앞의 것은 반대가 적지만 뒤의 것은 사기 방지와 부딪친다.
두 요구를 분리해 협상하면 앞의 것부터 입법으로
가져갈 수 있다는 것이 댓글 논쟁의 정리다.

### 지금 쓸 수 있는 선택지

colordrops는 LineageOS와 MicroG, Magisk 조합을 수년째 쓰며 은행을 포함해 거의
문제가 없었지만 부트로더를 다시 잠글 수는 없다고 했다.[^colordrops]
Lobste.rs의 toastal은 커스텀 ROM이나 root가 기기가
위험하다는 지표가 아니고 보안과 프라이버시를 높이려고
쓴다며, 이 내용을 은행 앱에 알려야 한다고 썼다.[^toastal]
캠페인이 법이 되기 전에 가능한 일은
기기를 살 때 해제 가능성과 은행 앱 호환성을 확인하는 것이다.

### 설계 층위를 정하는 문제

ghm2199는 어느 층을 겨냥해야 다른 회사가 시장 점유율을
얻을 수 있는지가 중요하다고 물었다.[^ghm]
Lobste.rs의 lumi는 원격 증명 API 자체를 없애야 하며 앱이 기기의
소프트웨어를 증명할 수 있다는 것 자체가 경계 침범이라고 주장했다.[^lumi]
캠페인 초안이 열린 벤더 중립 보안 표준을 요구하는 방향은 이 두 입장의 중간이다.

---

[^jsieg]: <https://news.ycombinator.com/item?id=50925497>

[^some12]: <https://news.ycombinator.com/item?id=50925989>

[^snowpid]: <https://news.ycombinator.com/item?id=50926804>

[^jan_nan]: <https://news.ycombinator.com/item?id=50926751>

[^legitster]: <https://news.ycombinator.com/item?id=50927509>

[^charcircuit]: <https://news.ycombinator.com/item?id=50925901>

[^zak]: <https://news.ycombinator.com/item?id=50926028>

[^wilg]: <https://news.ycombinator.com/item?id=50925911>

[^lucb1e]: <https://news.ycombinator.com/item?id=50927684>

[^d_whitaker5]: <https://news.ycombinator.com/item?id=50925853>

[^ktm5j]: <https://news.ycombinator.com/item?id=50926200>

[^fabch]: <https://news.ycombinator.com/item?id=50926322>

[^0xbad]: <https://news.ycombinator.com/item?id=50927346>

[^gonzalohm]: <https://news.ycombinator.com/item?id=50925736>

[^t1234s]: <https://news.ycombinator.com/item?id=50926673>

[^palata]: <https://news.ycombinator.com/item?id=50927115>

[^bitpush]: <https://news.ycombinator.com/item?id=50926646>

[^dugite]: <https://news.ycombinator.com/item?id=50927166>

[^colordrops]: <https://news.ycombinator.com/item?id=50926546>

[^toastal]: <https://lobste.rs/s/m1joiz/own_your_phone_initiative#c_tqha5s>

[^ghm]: <https://news.ycombinator.com/item?id=50926777>

[^lumi]: <https://lobste.rs/s/m1joiz/own_your_phone_initiative#c_vhkj2k>
