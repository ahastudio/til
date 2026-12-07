# 제3의 모바일 OS 필요성

원문: [The need for at least a third option – Gonçalo Valério](https://blog.ovalerio.net/archives/3359)

HN 토론: <https://news.ycombinator.com/item?id=50776982> (382점, 326개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/9oq6fr/need_for_at_least_third_option>

GN 토론: <https://news.hada.io/topic?id=37136>

## 요약

Gonçalo Valério가 2026년 10월 25일에 쓴 글이다.
Ubuntu Touch용으로 개발을 시작했고
앞으로 몇 달 동안 다른 모바일 시스템도 시험하겠다는 말로 시작한다.
지난해 말에 Android와 iOS를 대신할 실용적인 대안이 정말 필요하다고
깨달았다는 것이 글의 출발점이다.

### 대안이 필요한 이유

저자는 그전에는 LineageOS나 GrapheneOS 같은 구글 서비스 없는
ROM에 F-Droid 같은 대체 앱 스토어를 쓰면 충분하다고 믿었다.
최근의 사건과 추세는 반대 방향, 곧 사용자와 개발자가
기기와 앱에 대한 통제를 점점 잃는 쪽으로 간다고 본다.
iOS는 처음부터 닫혀 있었고, 열려 있어야 할 Android도
구글이 그 간극을 점점 좁히고 있다고 쓴다.
기기에서 소프트웨어를 실행하려면 구글의 허락에 돈을 내야 하고,
돈을 내도 설치 절차가 번거로워 24시간이 걸릴 수 있다는 것이다.
이를 막으려는 운동이 시작되었지만 지는 싸움이라고 본다.

컴퓨터에서는 Windows가 깔린 기기를 사서 Linux나 FreeBSD로 바꾸고
원하는 앱을 돌릴 수 있는데, 모바일은 잠겨 있다고 대비한다.
앱 개발자와 회사도 보안을 이유로 두 시스템에만 앱을 묶도록
유인받고, 대체 ROM은 차단된다고 한다.
삶이 모바일 기기에 달려 있어서 스마트폰이 없는 사람이 소외되고, 한 나라의
시민이 되려면 외국 기업 두 곳의 고객이 되어야 하는 상황이 가까워졌다고 쓴다.
디지털 주권 문제는 따로 다루지 않겠다고 한다.

### 대안의 조건

저자는 정확한 모습은 모른다고 인정하고, 핵심이 오픈소스이고
소프트웨어를 얻는 경로가 여럿이며 상호운용성에 초점을 맞춘 시스템을 바란다.
기존 생태계의 복제가 아니어야 하므로 특정 외국 대기업이
소유한 Windows Phone 같은 것은 진짜 대안이 아니다.
작고 서로 다른 시스템이 버섯처럼 늘어나는 것도
관심과 투자를 얻지 못해 대안이 되지 못한다.
맨땅에서 시작하는 일은 어렵고 실패한 시도도 있다.
그래서 이미 있고 공동체가 있고 독립적으로 발전할 수 있는
프로젝트에 불편을 느끼는 사람들의 힘을 모으자는 결론이다.
후보로 SailfishOS, Nura(예전 이름 PostmarketOS), Ubuntu Touch를 들고,
어느 쪽이 이기든 상관없으며 하나가 자리 잡아야 한다고 쓴다.

## 분석

### 문제를 통제권의 상실로 규정한다

글은 모바일 OS의 점유율이 아니라 사용자가 자기 기기에서
소프트웨어를 고를 권리를 문제로 삼는다.
이 틀에서는 대안이 하나 더 생기는 것 자체가 아니라,
구글과 애플의 허락 없이도 쓸 수 있는 경로가 생기는 것이 목표다.
저자가 PC의 자유를 기준점으로 삼는 것도 같은 맥락이다.
HN의 delusional은 SailfishOS 폰을 6개월 쓴 경험에서
대부분의 앱이 그냥 돌아가고, 안 되는 것은
Android 기기 증명(attestation)을 쓰는 앱뿐이라고 했다.[^delusional]
증명을 구글이 독점하는 구조 때문에
모바일 결제용으로 Android 폰을 따로 들고 다닌다는 것이다.

### 대안의 조건을 세 가지 부정으로 좁힌다

글은 대안이 아닌 것을 먼저 정한다.
복제가 아니고, 난립이 아니고, 맨땅에서의 시작이 아니라는 세 가지다.
이 소거법의 끝에 남는 것이 기존의 소규모 공동체 프로젝트 셋이다.
후보를 한 곳으로 모으자는 주장이라서, 결과는 어느 프로젝트가
이기느냐보다 사람들의 관심이 한곳에 모이느냐에 달린다.

HN의 rambambram은 반대로 난립이 문제가 아니라고 했다.
독립 프로젝트들이 같은 열린 프로토콜을 따르면 열린 웹과
이메일처럼 서로 연결될 수 있다는 것이다.[^rambambram]
글이 말하는 상호운용성을 한 시스템의 승리가
아니라 프로토콜의 합의로 이루자는 대안적 해석이다.

## 비평

### 하드웨어와 앱의 장벽을 다루지 않는다

HN에서 가장 많은 반응은 OS가 병목이 아니라는 것이다.
spiralpolitik은 새 모바일 OS가 경쟁력 있는 기기, 소프트웨어 플랫폼,
콘텐츠와 서비스의 생태계를 만들고 충분한 사용자를 옮겨 와야 하며
애플과 구글이 그동안 가만있지 않는다고 정리했다.[^spiralpolitik]
PaulKeeble은 가장 큰 장벽이 하드웨어 드라이버와 지원이며
제조사가 필요하다고 썼다.[^PaulKeeble]
teddyh는 저자가 모바일 OS가 많은 폰에서 돌아야 한다고 생각하는 듯한데 드라이버
지원이 없어 불가능하며 하드웨어 제조사의 협력이 있어야 한다고 했다.[^teddyh]
글은 기존 프로젝트에 힘을 모으자고 하면서 이 하드웨어 문제를 다루지 않는다.

### 이미 있는 대안과 비교하지 않는다

글은 구글 서비스 없는 ROM으로는 부족하다고
보지만, 후보 셋이 GrapheneOS 같은 ROM보다 나은 점은 설명하지 않는다.
Cider9986은 후보 셋이 GrapheneOS보다 앱 지원과 프라이버시가 나쁘다고 반박했다.
은행 앱 약 12곳이 GrapheneOS를 명시적으로 허용했고 은행 앱의 약 90%가 동작하며,
해결책은 반독점 규제와 앱 개발자 설득이라는 것이다.[^Cider9986]
이 수치는 댓글 작성자의 주장이지만,
글이 이 비교를 하지 않아 후보 선정 기준을 판단하기 어렵다.

chithanh는 글이 세계 3위 모바일 OS인 HarmonyOS를 언급하지 않는다고 지적했다.
점유율 5%이고 대부분 중국에 있다는 것이다.[^chithanh]
jubilee33는 HarmonyOS가 Android보다 더 잠겨 있어 좋은
대안이 아니라고 덧붙였다.[^jubilee33]
글이 서구 중심으로 쓰였다는 지적과 함께,
제3의 선택지가 이미 있어도 통제권 문제는 풀리지 않는다는 반례다.

### 앱 차단은 OS의 문제가 아니라 거래의 문제로 보인다

글은 대체 ROM이 차단되는 현상을 문제로 든다.
superkuh는 글이 사실상 애플과 알파벳 기기 외의 접근을 막는 은행과
기업이 허용하도록 바라는 것이며, 기존의 대안에도 문제는 없고
기업의 일방적 지배만 문제라고 썼다.[^superkuh]
새 OS가 생겨도 은행 앱이 새 OS를 막으면 같은 문제가 반복된다.

### 구글의 설치 절차 설명이 부정확하다는 반박

Lobste.rs의 pie_flavor는 글의 설명이 틀렸다고 했다.
개발자가 구글에 비용을 내고 신원을 확인받으면 서명한 앱을 배포할 수 있고,
개발자 모드 절차는 확인받지 않은 앱에만 해당한다는 것이다.
사용자는 비용을 내지 않으며, 24시간은 앱마다가 아니라 미확인 앱 설치
모드를 한 번 켜는 데 걸리고, 직접 컴파일한 소프트웨어에는
adb 사이드로딩이 새 요구 없이 가능하다고 했다.[^pie_flavor]
이 반박이 맞다면 글에서 가장 강한 근거 문장이 과장되어 있다.
pie_flavor는 구글의 의도를 사기 예방으로 풀이했다.
경고 화면과 설정 스위치는 사기꾼의 말솜씨 앞에서 소용이 없고, 재부팅과 24시간
대기라는 냉각 기간이 사기를 끊는 데 효과가 있다는 것이다.[^pie_flavor-scam]
이에 pb-는 숨은 의도 없이 모두가 합리적으로 행동하는
중에도 이런 예외 통로가 시간이 지나며 막힌다고 반박했다.[^pb-]

### 후보 시스템의 사용 보고가 엇갈린다

lproven은 Sailfish를 Sony Xperia 10 III에서 써 보았고
어떤 지도 앱도 위치를 찾지 못한 것이 가장 큰 걸림돌이었다고 했다.[^lproven]
mariusor는 2014년부터 Sailfish OS를 일상에서 써 왔다고 했다.[^mariusor-daily]
다만 이 OS가 Wayland 컴포지터의 일부 구성 요소를
공개하지 않아 오픈소스 순수주의자들이 싫어한다고 말했다.[^mariusor-open]
글이 바라는 오픈소스 핵심이라는 조건에 후보가 얼마나 맞는지가 시험대에 오른다.

### 사용자를 얻는 경로가 빠져 있다

글은 기존 프로젝트에 힘을 모으자고
하지만 그 힘이 어떻게 사용자가 되는지는 말하지 않는다.
jonalmeida는 충분한 사용자를 얻으려면 기기에 처음부터 설치되어 나와야 한다고
썼고, GrapheneOS가 Motorola와 협력하는 것이 그 예라고 했다.[^jonalmeida]
calvin은 Android가 자체 시스템을 만드는 것보다 훨씬 싸서 제조사가
Android를 쓰며, Windows Phone, Ubuntu Phone, webOS,
Firefox OS가 지난 10년의 후보였다가 오픈소스 좀비로 남았다고 했다.[^calvin]
strugee는 Linux가 게임 플랫폼이 된 것을 공동체의 힘으로만 설명할 수 없고, 자금이
풍부한 Valve가 DXVK 같은 초기 작업을 후원했기 때문이라고 짚었다.[^strugee]

## 인사이트

### 병목이 OS에서 증명과 규제로 옮겨 간다

delusional의 경험에서 보듯 앱의 대부분은 대체 OS에서
돌지만 기기 증명을 쓰는 앱이 막힌다.
HN의 yoavm은 PostmarketOS를 AI의 도움으로 여러 미지원 기기에 올렸고
Linux 지원은 거의 해결된 문제라고 했다.
부족한 것은 규제이며, 은행 앱과 디지털 신분증 앱, 대학 시간표 시스템 같은
중요한 앱이 열린 표준을 쓰도록 강제해야 한다는 것이다.[^yoavm]
OS를 새로 만드는 일보다 증명과 앱 접근 조건을 다루는 일이 먼저일 수 있다.

Lobste.rs의 nonagoninf는 GrapheneOS가 Play Integrity의 기본 무결성은 통과하고
기기와 강한 무결성 수준만 통과하지 못하는데, 원격 증명을 쓰기 때문이며
구글이 GrapheneOS의 서명 키를 등록하지 않아서라고 설명했다.[^nonagoninf]
erikn은 스웨덴의 BankID가 STRONG_INTEGRITY 수준을 요구하고, Sailfish 폰에서는
앱이 NFC 칩에 접근하지 못해 신분증을 스캔할 수 없다고 옮겼다.[^erikn]
증명 키의 등록 여부가 OS의 기술적 우열이 아니라 한 회사의
결정에 달려 있다는 점에서 이 문제는 대체 OS의 품질로 풀리지 않는다.

### AI가 앱 생태계의 장벽을 낮춘다는 주장이 나온다

앱이 없다는 것은 새 모바일 OS의 오랜 장벽이었다.
yoavm은 필요한 앱을 AI가 만들어 주므로 이제 장벽이 아니라고 보고
자신이 매일 쓰는 소프트웨어 중 직접 만든 것이 매주 늘고 있다고 썼다.[^yoavm]
이 주장에는 단서가 붙는다.
은행이나 정부 앱처럼 직접 만들 수 없는 앱이 남기 때문이며,
그것이 결국 규제 문제로 돌아간다.

### 웹을 기준 인터페이스로 삼는 길이 반복해서 나온다

PorciiVorbesc는 주요 앱을 웹 앱으로 의무화하면 휴대폰 OS는 브라우저를 띄우는
런처로 충분하고, 경쟁자가 점유율을 얻을 수 있다고 했다.[^PorciiVorbesc]
rambambram도 열린 웹과 이메일에 기댄 기기를 만들고 있다고 했다.[^rambambram]
앱 장벽을 우회하는 이 접근은 은행 앱의 웹 전환이나 규제라는
전제에 의존한다는 점에서 위의 병목과 같은 문제에 부딪힌다.

---

[^delusional]: <https://news.ycombinator.com/item?id=50779128>

[^rambambram]: <https://news.ycombinator.com/item?id=50778933>

[^spiralpolitik]: <https://news.ycombinator.com/item?id=50783219>

[^PaulKeeble]: <https://news.ycombinator.com/item?id=50778160>

[^teddyh]: <https://news.ycombinator.com/item?id=50778574>

[^Cider9986]: <https://news.ycombinator.com/item?id=50779154>

[^chithanh]: <https://news.ycombinator.com/item?id=50778443>

[^jubilee33]: <https://news.ycombinator.com/item?id=50779554>

[^superkuh]: <https://news.ycombinator.com/item?id=50783951>

[^yoavm]: <https://news.ycombinator.com/item?id=50782845>

[^PorciiVorbesc]: <https://news.ycombinator.com/item?id=50778066>

[^pie_flavor]: <https://lobste.rs/s/9oq6fr/need_for_at_least_third_option#c_koq6uh>

[^pie_flavor-scam]: <https://lobste.rs/s/9oq6fr/need_for_at_least_third_option#c_jpuviu>

[^pb-]: <https://lobste.rs/s/9oq6fr/need_for_at_least_third_option#c_f79buw>

[^lproven]: <https://lobste.rs/s/9oq6fr/need_for_at_least_third_option#c_cnrs2m>

[^mariusor-daily]: <https://lobste.rs/s/9oq6fr/need_for_at_least_third_option#c_yldspj>

[^mariusor-open]: <https://lobste.rs/s/9oq6fr/need_for_at_least_third_option#c_m6vtoz>

[^jonalmeida]: <https://lobste.rs/s/9oq6fr/need_for_at_least_third_option#c_nwtsqz>

[^calvin]: <https://lobste.rs/s/9oq6fr/need_for_at_least_third_option#c_ienjuc>

[^strugee]: <https://lobste.rs/s/9oq6fr/need_for_at_least_third_option#c_ja2nve>

[^nonagoninf]: <https://lobste.rs/s/9oq6fr/need_for_at_least_third_option#c_kpemsy>

[^erikn]: <https://lobste.rs/s/9oq6fr/need_for_at_least_third_option#c_ddxh1d>
