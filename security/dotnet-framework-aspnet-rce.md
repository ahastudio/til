# .NET Framework ASP.NET 원격 코드 실행 취약점

원문: [.NET Framework flaw lets unauthenticated attackers run code through ASP.NET applications](https://radar.cloudflare.com/zero-wire/dotnet-framework-aspnet-iis-rce)

HN 토론: <https://news.ycombinator.com/item?id=50828804> (336점, 135개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/dqqbh4/nemesiis_path_rce_microsoft_iis> (17점, 6개 댓글)

GN 토론: <https://news.hada.io/topic?id=38721>

## 요약

Cloudflare Radar의 Zero Wire가 정리한 CVE-2026-142748 안내다.
.NET Framework의 ASP.NET runtime compilation 파이프라인에 코드 주입 결함이 있어,
인증하지 않은 공격자가 조작한 요청 하나로
웹 애플리케이션의 권한으로 코드를 실행할 수 있다.
Microsoft는 2026년 12월 8일 보안 업데이트로 이를 고쳤고,
심각도를 CVSS 3.1 기준 9.8점의 critical로 매겼다.

공격에는 사용자 상호작용이 필요 없다.
결함이 runtime compilation 파이프라인에 있으므로 Web Forms, MVC, Web Pages
앱만이 아니라 이 파이프라인을 쓰는 서드파티 앱과 프레임워크도 영향을 받는다.
Microsoft는 공지 시점에 실제 악용이나 사전 공개가 없었다고
밝혔고, 완화책이나 우회 방법은 제시하지 않았다.
페이지는 마지막 검토일이 12월 8일이라고 적는다.
12월 9일에는 Cloudflare가 Free와 Managed Ruleset에 두 번째 WAF 규칙을 더하고
첫 규칙의 이름에 CVE 번호를 넣었다고 갱신 기록에 남아 있다.

### 영향 범위

| 항목      | 내용                                                          |
| --------- | ------------------------------------------------------------- |
| 영향 버전 | .NET Framework 3.5, 4.6.2~4.7.2, 4.8, 4.8.1                   |
| 운영체제  | 지원 중인 Windows와 Windows Server 2016, 2019, 2022, 2025     |
| 조건      | runtime compilation을 허용하는 .NET Framework 기반 ASP.NET 앱 |
| 영향 없음 | .NET 5 이상, .NET Core                                        |

Microsoft 공지는 Windows Server 2012와 2012 R2를 목록에 넣지 않았다.

### 권장 조치

1. IIS에서 ASP.NET을 .NET Framework로 돌리는 Windows 서버를 모두 찾는다.
2. 서버마다 Windows 버전과 .NET Framework 버전에 맞는 보안 업데이트를 설치한다.
3. 재시작한 뒤 IIS가 갱신된 Framework로 도는지 확인한다.

찾을 대상은 애플리케이션 풀이 No Managed Code가
아니라 .NET CLR 버전을 쓰는 사이트다.
Exchange Server와 SharePoint Server처럼 ASP.NET 위에 만든 온프레미스 제품도
포함되며, 인터넷에서 접근 가능한 서버부터 시작하라고 권한다.
Windows Server 2025의 업데이트는 KB5137282다.

서버마다 설치할 업데이트는 다음과 같다.

| Windows Server와 .NET Framework 버전                  | 업데이트  |
| ----------------------------------------------------- | --------- |
| Windows Server 2025                                   | KB5137282 |
| Windows Server 2022, .NET Framework 3.5와 4.8.1       | KB5137284 |
| Windows Server 2022, .NET Framework 3.5와 4.8         | KB5137287 |
| Windows Server 2019, .NET Framework 3.5와 4.8         | KB5137289 |
| Windows Server 2019, .NET Framework 3.5와 4.7.2       | KB5137290 |
| Windows Server 2016, .NET Framework 4.8               | KB5137295 |
| Windows Server 2016, .NET Framework 3.5와 4.6.2~4.7.2 | KB5134786 |

Cloudflare는 Free와 Managed Ruleset에 이 CVE를 막는
WAF 규칙 두 개를 기본 차단으로 넣었다.
다만 이 규칙은 보완 통제일 뿐 취약한 .NET Framework를
고치는 것은 아니라고 명시한다.
글에는 권한 있는 서버를 읽기 전용으로
점검하게 하는 에이전트용 프롬프트도 함께 실려 있다.

## 분석

### 발견 경위와 공격 조건

이 취약점을 찾은 쪽은 Searchlight Cyber의
연구자 Adam Kues이고 이름은 NemesIIS다.
연구팀은 OpenAI의 Daybreak 모델의 도움을 받아 한 달 동안 IIS를 검토했다고 한다.
Searchlight Cyber와 OpenAI가 12월 2일 Microsoft에 함께 신고했고
Microsoft는 12월 8일 패치를 냈다.[^nemesiis]
연구팀은 특정 앱이나 비기본 설정이나 사전 접근에 의존하지 않고, 기본 웹 사이트
설정을 바꾸지 않은 새 Windows에 IIS와 ASP.NET을 켠 상태에서도 확인했다고 밝힌다.
메모리 손상이 아닌 논리 결함이며 요청 한 번으로 악용할 수 있고, 이 연구가
확인한 영향 범위에는 Windows Server 2012부터 2025까지가 들어간다.[^nemesiis]
Microsoft 공지가 Windows Server 2012와
2012 R2를 목록에 넣지 않은 것과는 범위가 다르다.

연구팀이 나중에 공개한 기술 글은 세 개의 결함을
연결한 체인이라고 설명한다.[^nemesiis-writeup]
첫째는 ASP.NET의 경로 처리다.
`targetFramework`이 4.6.2 미만이거나 지정되지 않은 설정에서는 옛 경로
정규화가 켜지고, 글은 대부분의 앱이 이 조건에 해당한다고 본다.
둘째는 IIS의 cookieless 세션 토큰을 벗겨 내는 네이티브 필터가 `?` 위치를
기억하는 포인터를 `..` 처리 뒤에 되돌리지 않아 경로와 쿼리가 뒤섞이는 결함이다.
이 필터는 ASP.NET 4가 설치되면 켜지고,
앱이 cookieless 세션을 쓰지 않아도 동작한다.
셋째는 VB.NET 컴파일러가 디버그용 파일명을
소스에 끼워 넣는 방식에서 생기는 코드 주입이다.
`<%@ Page Language %>`를 적지 않은 페이지는 기본적으로
VB.NET으로 컴파일된다고 한다.[^nemesiis-writeup]

글은 이 연구에서 기술 내용이 처음에는 비공개였다고 밝힌다.
다른 곳에서 PoC가 담긴 연구 글이 먼저 나왔고, GreyNoise가 실제 악용을
기록해서 전체 기술 글을 공개했다는 것이다.[^nemesiis-writeup]
Microsoft가 공지 시점에 악용이 없다고 한 것과 시차가 생기는 대목이다.

노출 규모에 대한 질문도 나왔다.
Lobste.rs에서 hoistbypetard는 요즘 열린 인터넷에서 IIS를 보는 일이 드물고 통제된
환경에서만 본다며 얼마나 흔한지 물었고,[^hoistbypetard] bedrovelsen은 Shodan에서
“Microsoft IIS httpd” 제품이 3,660,883건 검색된다고 답했다.[^bedrovelsen]
whjms는 Citrix 환경(Storefront)이 IIS를 쓴다고 보탰다.[^whjms]
Shodan 건수는 이 취약점에 영향을 받는 서버의 수가
아니라 IIS 배너가 보이는 호스트의 수이므로, 그중 ASP.NET을
.NET Framework로 돌리는 서버가 얼마인지는 이 숫자로 알 수 없다.

### 레거시 런타임이 남아 있는 이유

이 취약점은 10년 전에 후속 플랫폼이 나온 .NET Framework에만 해당한다.
그런데도 영향이 큰 것은 옛 Framework에 묶인 앱이 여전히 많기 때문이다.
nozzlegear는 인기 있는 NuGet 패키지를 유지하면서 .NET Framework 지원을
끊으려 할 때마다 메일함이 개발자들의 요청으로 넘쳤다고 전했다.[^nozzlegear]
adzm은 Razor 페이지와 WCF가 Framework에 남는 흔한 이유라고
물었고, jongalloway2는 Razor Pages는 처음부터 .NET Core에서
돌았으니 Web Forms를 말하는 것일 거라고 바로잡았다.[^adzm][^jongalloway2]

### 기본 설정이 공격면을 만든다

polishninja는 자기 회사 앱이 모두 .NET Core인데도
공격을 받았다고 했다.[^polishninja]
IIS의 기본 웹 사이트가 .NET Framework를 기본으로 켜 두었기 때문이다.
EvanAnderson은 지나치게 넓은 기본 기능 선택이 공격을
가능하게 했다는 점에서 2001년 Code Red 웜을 떠올렸다.[^EvanAnderson]
영향 범위 표의 조건만 보면 Core로 옮긴 조직은 안전해 보이지만,
쓰지 않는 기본 사이트 하나가 그 판단을 무너뜨린다.

## 비평

### 악용 여부에 대한 정보가 하루 만에 낡았다

원문은 12월 8일 기준으로 악용이 없다고 적었다.
coolguysailer는 같은 날 영국 NCSC가 실제 악용을 인지했다고
밝혔다고 전했다.[^coolguysailer]
댓글에는 회사가 공격을 받아 서버를 격리하고
복구 중이라는 증언이 이어졌다.[^DrudgeCorporate][^plzrun]
원문에 마지막 검토일이 적혀 있긴 하지만,
위험 단락의 악용 없음은 패치를 미뤄도 된다는 신호로 읽히기 쉽다.

### 후속 IIS 긴급 업데이트가 이어졌다

2026년 12월 10일 Microsoft는 별도의 IIS 취약점
CVE-2026-105519에 대한 긴급(out-of-band) 업데이트를 냈다.
Microsoft는 이 취약점을 critical로 평가하고 이미 악용이 확인되었다고 밝히며,
인증 없는 공격자가 애플리케이션의 접근 제한을 우회해 설정에 따라 정보 노출,
보호된 기능 접근, 서비스 거부, 원격 코드 실행에 이를 수 있다고 설명한다.
인터넷에 노출된 IIS 서버와 민감한 앱을
호스팅하는 서버부터 설치하라고 권한다.[^msrc]
이 취약점은 CVE-2026-142748과 번호가 다르며,
MSRC 글은 두 CVE를 관련 정보로 함께 링크한다.
Windows와 .NET Framework 업데이트를 모두 적용하고
재시작하라는 지침도 같다.[^msrc]

MSRC 글은 침해가 의심되면 ASP.NET machine key가 노출되었는지 조사하고
필요하면 회전하라고 따로 안내한다.
공격자가 훔친 machine key로 업데이트 설치 뒤에도 접근을 유지할 수 있고,
key를 돌려도 공격자의 접근이 없어지거나 업데이트가
대신되지는 않는다는 설명이다.[^msrc]
Radar 페이지의 권장 조치에는 이 단계가 없다.
Microsoft는 임시 완화로 Azure Front Door의 WAF 보호를 쓸 수 있다고
하면서도, 보호막은 업데이트를 대신하지 못하고
Front Door 뒤의 서버도 설치해야 한다고 쓴다.[^msrc]
Cloudflare가 WAF 규칙을 “보완 통제일 뿐”이라고 한 것과 같은 입장이다.

### 관리형 서비스도 안전지대는 아니다

plzrun은 업데이트를 따라갈 자신이 없어 모든 앱을 관리형 서비스로 옮겼다고
했지만, vortegne은 AWS에 있었는데도 공격받았다며
관리형 서비스가 늘 빨리 업데이트하는 것은 아니라고 답했다.[^plzrun][^vortegne]
briHass는 Azure App Service와 Defender for Cloud면 충분하다고
여겼는데, 일부 공개 App Service가 그날 오후까지 취약한 버전에서 돌았고
패치된 호스트로 옮기려 규모를 조정해야 했다고 했다.[^briHass]
원문의 권장 조치는 직접 관리하는 서버를 전제로 하므로,
PaaS 사용자는 공급자의 패치 상태를 따로 확인해야 한다.

## 인사이트

### WAF가 기본값이 되어 가는 흐름

cube00은 업데이트만 잘 따라가면 관리형 WAF 비용을 아낄 수 있다고 생각했는데,
이제는 노출된 웹 서비스의 기본 요건이 된 것 같다고 했다.[^cube00]
패치 공개와 악용 사이의 간격이 하루로 줄면,
패치를 설치하기 전까지 버틸 보완 통제가 필요해진다.
Cloudflare가 공지 다음 날 두 번째 규칙을
추가한 것도 이 간격을 메우려는 대응이다.

### 마이그레이션 비용 계산이 바뀐다

Izikiel43은 .NET Core가 나온 지 10년이 되었고
AI로 이전이 더 쉬워졌으니 Framework를 떠나라고 했다.[^Izikiel43]
지금까지 레거시 런타임 유지 비용은 성능과 개발 생산성으로 계산됐다.
이런 취약점은 그 계산에 긴급 패치와 침해 대응 비용을 더한다.

---

[^nozzlegear]: <https://news.ycombinator.com/item?id=50830458>

[^adzm]: <https://news.ycombinator.com/item?id=50832695>

[^jongalloway2]: <https://news.ycombinator.com/item?id=50833543>

[^polishninja]: <https://news.ycombinator.com/item?id=50833789>

[^EvanAnderson]: <https://news.ycombinator.com/item?id=50835089>

[^coolguysailer]: <https://news.ycombinator.com/item?id=50828927>

[^DrudgeCorporate]: <https://news.ycombinator.com/item?id=50830642>

[^plzrun]: <https://news.ycombinator.com/item?id=50833180>

[^vortegne]: <https://news.ycombinator.com/item?id=50835023>

[^briHass]: <https://news.ycombinator.com/item?id=50831777>

[^cube00]: <https://news.ycombinator.com/item?id=50831162>

[^Izikiel43]: <https://news.ycombinator.com/item?id=50832377>

[^nemesiis]: Searchlight Cyber, [NemesIIS: Pre-Authentication Remote Code Execution in Microsoft IIS and ASP.NET Framework](https://www.slcyber.io/research/nemesiis), 2026-12-08

[^nemesiis-writeup]: Searchlight Cyber, [NemesIIS: The Path to RCE in Microsoft IIS](https://www.slcyber.io/research/nemesiis-writeup), 2026-12-09

[^msrc]: Microsoft Security Response Center, [Customer guidance for the out-of-band IIS security update CVE-2026-105519](https://www.microsoft.com/en-us/msrc/blog/2026/12/customer-guidance-for-the-out-of-band-iis-security-update-cve-2026-105519), 2026-12-10

[^hoistbypetard]: <https://lobste.rs/c/06pbxw>

[^bedrovelsen]: <https://lobste.rs/c/x5ztll>

[^whjms]: <https://lobste.rs/c/dcwrvp>
