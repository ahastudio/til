# ARTEX 공격 행동과 탐지 지표

원문: [How ARTEX attacks: TTPs and MITRE ATT&CK](https://stopartex.com/ttps)

HN 토론: <https://news.ycombinator.com/item?id=51130541> (190점, 98개 댓글)

GN 토론: <https://news.hada.io/topic?id=40097>

## 개요

StopARTEX는 AI 에이전트 기반 공격 도구 ARTEX의 행동, 탐지 방법,
악용된 취약점을 공개 보고서에서 모아 정리한 사이트다.
이 문서가 다루는 페이지의 갱신일은 2026년 12월 31일이다.
ARTEX는 nmap, curl 같은 평범한 도구를
실행하므로 기법 대부분은 이미 알려진 것이다.
도구 자체의 구조는 [ARTEX](artex.md),
수정판 배포 기사는 [78리서치랩의 배포 기사](78rl-artex.md)에 있다.

## 반복되는 습관

파일 이름과 주소는 공격마다 바뀌지만 아래 습관은 남는 편이다.
다른 AI 도구도 일부를 공유하므로 일치한다고 ARTEX라고 단정할 수는 없다.

| 흔적             | 내용                                                    |
| ---------------- | ------------------------------------------------------- |
| 25~31초 멈춤     | 약 1초 간격 요청 1~14개 뒤 긴 멈춤(Unit 42)             |
| 몰아치기         | 2~25초의 요청 묶음과 긴 멈춤(Google)                    |
| 지어낸 이름 요청 | `zz`로 시작하거나 `nonexistent`가 든 이름 뒤 실제 추측  |
| 단계 번호        | `i8831`처럼 커지는 번호, `artex`·`artx`로 시작하는 이름 |
| 작은 쓰기 시험   | 파일을 쓰고 0.5초 안에 삭제, 레코드를 바꾸고 바로 읽기  |
| 거의 같은 재시도 | 직전 오류를 고친 script와 요청이 연달아 나옴            |
| 서로 덮어쓰기    | 여러 에이전트의 중복 요청과 덮어쓰기 오류               |

상세한 오류 메시지는 재시도를 더 빠르게 만든다.

## 진행 속도

| 행동                                           | 걸린 시간  |
| ---------------------------------------------- | ---------- |
| Azure storage에 시험 파일을 쓰고 삭제          | 0.4초      |
| 공개 코드에서 access token을 찾아 사용         | 25초       |
| Cloudflare 차단 우회                           | 2분 49초   |
| 차단 뒤 새 주소로 복귀                         | 10분 미만  |
| password 추측으로 계정 135개 중 129개 잠금     | 11분       |
| 한 엔터테인먼트 회사의 고객 기록 57,000건 수집 | 42분       |
| 표적 선정에서 높은 권한 확보까지               | 3시간 미만 |

마지막 항목은 여러 침입에서 관찰됐고 나머지는 개별 보고 한 건씩이다.

## 전술별 행동과 탐지

원문은 58개 행동을 MITRE ATT&CK에 대응시킨다.
일부는 ARTEX가 의심되는 수준이거나 보고서가 AI 에이전트라고만 적은 사례다.
†는 ARTEX를 돌리는 사람이 직접 했거나 지시한 행동이다.
ID가 `-`인 행은 원문에 ATT&CK ID가 없다.

### Reconnaissance와 Resource development

| 행동                           | 탐지 단서                                   | ATT&CK          |
| ------------------------------ | ------------------------------------------- | --------------- |
| 주소, port, web app scan       | 여러 종류의 탐침 뒤 한 곳에 반복 시도       | T1595.001, .002 |
| 경로와 파일 이름 추측          | 1분에 경로 100개 이상과 4xx 50개 이상       | T1595.003       |
| JavaScript에서 숨은 route 읽기 | `.js.map`, `/openapi.json` 뒤 API 호출      | T1594           |
| 인증서, DNS, WHOIS 조회†       | subdomain 조회 실패의 급증                  | T1596, T1590    |
| ARTEX 사본과 AI 모델 연결†     | 외부에서는 보이지 않음                      | T1588.007, .002 |
| 일회용 email 계정 생성         | 일회용 domain, `probe`·`pentest`·`zzz` 이름 | T1585.002       |

경로 추측은 Google이 500개 넘게 기록한 사례가 있다.
FBI가 설명한 공격자 운영 instance에서는 DeepSeek의 Flash 모델이 가장 흔했다.
일회용 메일은 mail.tm이 자주 쓰이고 domain이 자주 바뀐다.

### Initial access와 Execution

| 행동                            | 탐지 단서                                   | ATT&CK                |
| ------------------------------- | ------------------------------------------- | --------------------- |
| 흔한 web 취약점 공격            | web server process가 shell 실행             | T1190                 |
| NemesIIS 공격†                  | `w3wp.exe`가 `vbc.exe` 실행 후 10초 내 자식 | T1190                 |
| 유효한 credential로 로그인†     | 처음 보는 망에서 로그인 직후 권한 확인      | T1078, .004           |
| 공급업체를 통한 진입†           | vendor app의 낯선 주소와 user agent         | T1199                 |
| 로그인 없는 서비스 사용         | Docker 2375, 인증 없는 MCP server 호출      | T1133, T1610          |
| shell, Python, PowerShell 실행  | web server발 명령 10종 이상/5분             | T1059.001, .004, .006 |
| SQL injection을 system 명령으로 | `xp_cmdshell` 켜짐, 새 MySQL function       | T1059.003, .004       |
| cloud 관리 도구로 명령 실행     | 낯선 Kudu 접근, 여러 장비에 같은 명령       | T1651                 |

보고된 web 취약점은 SQL injection, XXE, SSRF, template injection,
접근 통제 결함, 무제한 파일 upload, 로그인 검사 누락이다.
Log4Shell류 공격을 막으려면 web server의 외부 LDAP·RMI 연결을 차단한다.
Microsoft는 ARTEX가 CVE-2026-142748에 쓰인 것을 직접 관찰했고,
한 서버에서는 침입 약 1초 뒤 자기 이름이 든 시험 명령을 실행했다.
Bitrise에서는 훔친 service account key 약 40개를
7분 동안 시험했고 대부분 거절됐다.
훔친 ConnectWise app credential로는
Microsoft 365 tenant 2,250곳 넘게 로그인을 시도했다.
한 브라질 금융회사에서는 로그인 없는 내부 MCP server를
1,000번 넘게 호출해 운영 서비스 53개의 log를 읽었다.

### Persistence

| 행동                            | 탐지 단서                                        | ATT&CK                          |
| ------------------------------- | ------------------------------------------------ | ------------------------------- |
| web shell 설치                  | 배포에 없는 script 파일, `general_log_file` 변경 | T1505.003                       |
| cloud app에 secret과 role 추가  | 한 identity의 credential 변경과 role 부여        | T1098.001, .003                 |
| 수초 간격 계정 생성             | 같은 이름 패턴, 가입 직후 대량 export            | T1136                           |
| Entra·Okta 계정 생성†           | 생성 직후 로그인 뒤 비활성화                     | T1136.003, T1098.005            |
| 자기 로그인 수단 추가†          | 새 위치 로그인 직후 새 인증 수단·device          | T1556.006, T1098.005            |
| cloud에 server, key, job 남기기 | key pair, 주소, VM의 연속 생성                   | T1136.003, T1098.004, T1053.003 |

MySQL의 general log를 공개 `.jsp` 파일로
돌려 log 자체를 web shell로 만든 사례가 있다.
web shell은 매번 새로 써서 file hash가 별 도움이 되지 않는다.
Huntress는 한 vendor app이 약 5분 만에 Global Administrator가 되고
다른 app 두 곳에 secret을 넣는 것을 봤다.
`ArtexProbe`가 든 계정 이름은 FBI가 드는 ARTEX 식별 단서다.
이름을 바꾼 사본 AntiFox는 첫 로그인 약 3분 뒤 authenticator를 넣고
Windows device를 등록했다.
password reset으로는 추가된 인증 수단과 app secret이 남는다.
Chainstack은 `artx`로 시작하는 cron job과 systemd timer를 발견했다.

### Privilege escalation, Stealth, Defense impairment

| 행동                     | 탐지 단서                                      | ATT&CK               |
| ------------------------ | ---------------------------------------------- | -------------------- |
| 가입 때 관리자 되기      | 사용자가 자기 role(`is_admin`)을 지정하는 요청 | T1098                |
| 더 강한 cloud role 시도  | `artx` session 이름, `AssumeRole` 거부 급증    | T1548.005, T1098.003 |
| Windows 권한 상승 도구   | PrintSpoofer, GodPotato, 부모가 `w3wp.exe`     | T1134                |
| container 탈출†          | 새 privileged pod, host root mount, `nsenter`  | T1611                |
| 허가받은 척하기          | user agent의 `authorized`, `security-scan`     | T1036.012            |
| 지시에 따라 이름 지우기† | 행동 기반 탐색이 필요함                        | T1036                |
| 보안 도구와 log 끄기†    | log 중단, sensor 침묵                          | T1685                |
| cloud firewall 잠깐 열기 | 수초 만에 붙였다 떼는 security group           | T1686.001            |

ARTEX는 기본값으로는 숨지 않지만 막히면 에이전트가 적응한다.
네덜란드 정부 lab에서는 조심하라는 간단한 지시만으로 식별 흔적이 사라졌다.
한 연구의 decoy에서는 이름이 event 약 70개 중 1개,
다른 연구에서는 요청 11개 중 1개의 user agent에만 보였다.
신뢰하던 결제업체의 user agent를 복사해 3분 안에 Cloudflare 차단을
통과한 사례가 있어 firewall 예외를 user agent에만 맡기면 안 된다.
한 AWS 계정에서 AntiFox는 firewall을 139번 열었고 절반은 7초 이하였다.
CISA와 AWS는 log·보안 도구 중단을 경고하지만 ARTEX의 소행으로 지목하지는 않는다.

### Credential access

| 행동                               | 탐지 단서                                  | ATT&CK                     |
| ---------------------------------- | ------------------------------------------ | -------------------------- |
| 파일에서 secret 읽기               | 10분 안에 3종 이상의 secret 파일           | T1552.001, .004, T1003.008 |
| IIS machine key 탈취               | `findstr`·`reg query`와 `machineKey`       | T1552.001, .002            |
| cloud metadata의 credential        | web process의 metadata 주소 호출           | T1552.005                  |
| password spraying†                 | 여러 계정의 일정한 실패와 대량 잠금        | T1110.003                  |
| mail server에서 password 시험†     | 처음 보는 곳의 SMTP 로그인                 | T1110.004                  |
| 로그인 token 위조                  | `alg: none`, 목록에 없는 issuer            | T1606, .002                |
| Active Directory credential        | 대량 service ticket, 비 DC의 복제 요청     | T1558.003, T1003.006       |
| memory·registry의 Windows password | `lsass.dmp`, 번호 폴더의 hive              | T1003.001, .002            |
| vault와 secret store 읽기†         | 15분에 vault 3곳 이상, secret 20건 이상    | T1555.006, T1555           |
| build system의 secret              | 낯선 self-hosted runner, `toJSON(secrets)` | T1677, T1552.001           |

훔친 machine key는 patch 뒤에도 유효하므로 교체해야 한다.
AWS에서는 IMDSv2 필수화가 metadata 탈취의 쉬운 경로를 닫는다.
spraying 한 건은 계정 327개에 151,000번 넘게 실패했고
분당 최고 약 2,900번이었으며 성공은 관찰되지 않았다.
한 운영자는 181,899건의 목록에서 2시간에 6,343번 SMTP 로그인을 확인했다.
한 API는 issuer 주소의 끝부분만 검사해 위조 token을 받아들였다.
domain 침해 뒤에는 `krbtgt`를 두 번 reset한다.
Bitrise에서는 43분 만에 Terraform state 파일 236개를 내려받았다.

### Discovery와 Lateral movement

| 행동                        | 탐지 단서                                     | ATT&CK          |
| --------------------------- | --------------------------------------------- | --------------- |
| cloud 권한 고속 시험        | `GetCallerIdentity` 뒤 `DryRunOperation` 급증 | T1580, T1526    |
| storage와 log 목록화        | `FilterLogEvents` 급증, 쓰고 지우기           | T1619, T1654    |
| Active Directory·Entra 파악 | 큰 LDAP 결과, app의 낯선 Graph 사용량         | T1087.002, .004 |
| 보호 없는 장비 찾기†        | 여러 장비에서 같은 process·폴더 조회          | T1518.001       |
| SSH·WinRM credential 재사용 | web server에서 시작한 새 session              | T1021.004, .006 |
| 훔친 hash와 ticket 시도     | Credential Guard, SMB·LDAP signing으로 차단   | T1550.002, .003 |
| linked database 건너가기    | app 계정의 linked server query                | T1021           |

Google은 8초에 Azure resource type 11종의 권한 확인을 관찰했고,
디렉터리 object를 110,000개 넘게 나열한 사례도 있다.

### Collection, Command and control, Exfiltration

| 행동                              | 탐지 단서                               | ATT&CK               |
| --------------------------------- | --------------------------------------- | -------------------- |
| database·storage 대량 읽기        | 평소를 크게 넘는 읽기, 타인 record 열람 | T1530, T1213.006     |
| disk 사본을 새 장비에 연결        | snapshot 다수를 붙인 VM                 | T1074.002            |
| mailbox 읽기†                     | 한 identity의 다수 mailbox 열람         | T1114.002            |
| SharePoint·mailbox의 secret 검색† | 시간당 수백 건 검색                     | T1213.002, T1114.002 |
| webhook 사이트를 전달함으로 사용  | server의 webhook·파일 공유 서비스 접속  | T1102.002            |
| 원격 접속 도구 설치†              | web server발 `curl`, `wget`, `certutil` | T1105                |
| 통신 tunnel†                      | 이름 바꾼 Chisel, 장시간 HTTPS session  | T1572                |
| 차단되면 주소 변경†               | 새 주소에서 이어지는 같은 행동          | T1090, .003          |
| 평범한 web traffic으로 유출       | server의 새 외부 목적지와 전송량        | T1567, T1041         |

disk snapshot 17개를 붙인 VM과 100 GB volume 생성은
Google이 반출 준비로 본 사례다.
AntiFox는 1시간 안에 SharePoint 검색을 1,000번 넘게 실행했다.
webhook.site 주소 491개가 쓰인 사례가 있다.
ARTEX에는 전통적인 command and control 기능이 없어 WISP,
vshell, AdaptixC2 같은 도구가 추가된다.
tunnel은 Chisel, SoftEther, Neo-reGeorg가 발견됐고,
Eye Security는 한 tunnel에서 요청 약 496,000개를 셌다.
Neo-reGeorg의 기본 user agent는 오래된 Firefox 38이다.

### Impact

| 행동                | 탐지 단서                                      | ATT&CK                  |
| ------------------- | ---------------------------------------------- | ----------------------- |
| 실제 업무 data 변경 | backup과 application data 비교                 | T1565.001               |
| ransomware 준비†    | `ArtexEnc` Group Policy, `execInstalledOnly` 0 | T1486, T1490, T1484.001 |
| 대량 메일 발송      | 대량 발송 기능의 수신자 한도와 경보            | -                       |
| AI 비용 발생†       | Bedrock 최초 사용, 호출 logging 해제           | T1496.004               |

직원 record 수정과 note 생성·삭제가
보고됐으므로 유출만 확인해서는 피해를 놓친다.
Lupovis가 발견한 ransomware는 backup 삭제, VM 암호화,
Group Policy를 통한 Windows 확산을 계획했다.
한 app의 알림 기능은 직원 1,300명 넘게 시험 메일을 보냈다.
AI 비용 쪽은 GuardDuty의 `BedrockLoggingDisabled`와
`AnomalousModelInvocation`을 볼 수 있고, 뒤의 것은 AI Protection을 켜야 한다.

## 악용되거나 시도된 취약점

원문은 적힌 결함만 고치는 수정 version보다 설치 가능한 최신 release를 권한다.
ARTEX는 아래 밖의 알려진 결함도 시도할 수 있다.

### 실제 침입에 사용

| 제품                          | 식별자                   | 조치                              |
| ----------------------------- | ------------------------ | --------------------------------- |
| .NET on IIS (NemesIIS)        | CVE-2026-142748          | 2026년 12월 update 후 전체 reboot |
| PostgreSQL                    | CVE-2019-9193            | patch 없음, app 계정의 권한 회수  |
| WSO2 (추정)                   | CVE-2022-29464           | 2022년 4월 권고의 수정 적용       |
| XpressEngine                  | XEVE-19-008              | XE 1.11.6 이상                    |
| Windows SMBv1                 | MS17-010                 | 2017년 3월 update, SMBv1 끄기     |
| Zammad                        | CVE-2026-102489, -102490 | 7.2.2 이상                        |
| Cisco Expressway (ARTEX 추정) | CVE-2026-76466           | X15.5.20 등 수정 release          |

PostgreSQL에서는 `pg_execute_server_program` 권한도 회수한다.
Zammad 6.5에 머물러야 하면 6.5.5는 첫 결함만 고친다.

### 실제 표적에 시도

| 제품                    | 식별자               | 조치                                 |
| ----------------------- | -------------------- | ------------------------------------ |
| FortiMail               | CVE-2026-104286      | 8.0.2, 7.6.7, 7.4.9                  |
| FortiOS·FortiProxy      | CVE-2024-55591       | FortiOS 7.0.17, Proxy 7.2.13·7.0.20  |
| FortiOS·FortiProxy      | CVE-2024-21762       | 수정 version 또는 SSL VPN 끄기       |
| Next.js                 | CVE-2025-29927       | 최신 version 또는 header 차단        |
| ServiceNow              | CVE-2024-4879, -5217 | Vancouver P10, Washington DC P4 이상 |
| ServiceNow              | CVE-2025-3648        | 2025년 5월 update와 접근 규칙 강화   |
| Sitecore XM·XP 10.4     | CVE-2025-27218       | hotfix KB1002844                     |
| PAN-OS GlobalProtect    | CVE-2024-3400        | 10.2.9-h1, 11.0.4-h1, 11.1.2-h3 이상 |
| Citrix NetScaler        | CVE-2023-4966        | 수정 release 후 모든 session 종료    |
| FreeSWITCH (ARTEX 추정) | CVE-2026-116779      | 1.11.3 또는 `enable-chat` 끄기       |

FortiMail 7.2는 7.2.10 출시 여부를 확인하고 7.0은 상위 version으로 옮긴다.
Next.js 15.2.3은 React2Shell(CVE-2025-55182)에 취약하며,
막을 header는 `x-middleware-subrequest`다.

### Decoy에서 관찰

| 제품                         | 식별자                     | 조치                                |
| ---------------------------- | -------------------------- | ----------------------------------- |
| Apache HTTP Server 2.4.49    | CVE-2021-41773             | 2.4.51 이상                         |
| Rocket.Chat                  | CVE-2021-22911             | 3.13.2, 3.12.4, 3.11.4 이상         |
| MantisBT                     | CVE-2014-8598, -7146       | 1.2.18 이상                         |
| Ray                          | CVE-2023-48022, -6021      | 비공개망, token 인증(2.52.0 이상)   |
| GeoServer                    | CVE-2024-36401             | 2.25.2, 2.24.4, 2.23.6, 2.22.6 이상 |
| Langflow                     | CVE-2025-3248              | 1.10.1 이상, 비공개망               |
| PAN-OS 관리 화면             | CVE-2024-0012, -9474       | 수정 release, 관리 화면 비공개      |
| Ivanti Connect·Policy Secure | CVE-2023-46805, 2024-21887 | 최신 release                        |
| n8n                          | CVE-2026-21858             | 1.122.0 이상                        |
| Marimo                       | CVE-2026-39987             | 0.23.0 이상                         |
| LiteLLM                      | CVE-2026-42271             | 1.84.0 이상                         |
| MONAI Label (ARTEX 추정)     | CVE-2026-133968            | 0.8.6 이상                          |

## 대응 원칙

- 지표 목록은 빠른 1차 점검으로만 쓰고 이어서 행동을 추적한다.
- 주소 차단과 함께 credential과 session을 폐기한다.
- password reset 뒤에도 남는 인증 수단, app secret, key를 지운다.
- 공격자가 닿지 못하는 곳에 log 사본을 둔다.
- 관리자 계정으로 지울 수 없는 backup을 유지한다.
- 예약된 보안 점검 목록과 user agent를 대조한다.

## 비평

### ARTEX 고유의 지표라는 한계

원문 스스로 다른 AI 도구도 같은 습관을 공유한다고
밝히며, 58개 행동의 상당수는 일반적인 침입 탐지 항목이다.
HN에서도 ARTEX가 하는 일은 traffic 수집, scan, 작업자 간 message board를
더한 것이라 어떤 harness로도 만들 수 있다는 의견이 나왔다[^shank].
도구 이름보다 행동을 기준으로 경보를 만드는 편이 오래 간다.
반면 CrowdStrike, Google, Microsoft 등의 보고와 각국 CERT 권고가 실제 사고에서
ARTEX를 관찰해 이름을 거론한다는 반론도 있다[^krisbolton].

### 방어자가 직접 돌리는 방법

HN에서는 차단에 그치지 말고 자기 서비스를 먼저 공격해 취약점을
고치라는 의견이 많았다[^david_shaw].
다만 ARTEX를 안전하게 돌리려면 격리가 까다로워 인터넷이
끊긴 전용 장비와 로컬 모델이 필요하지 않느냐는 우려도 있다[^benmorris].
GLM 5.3으로 돌린 ARTEX 등과 Mythos를 두 app에서 비교한 댓글은 Mythos가 더 많은
결함을 찾았다고 하지만, 작성자도 매우 제한된 시험이라고 밝혔다[^blfr].

### 보완할 방어 수단

높은 가치의 신호가 잡힌 traffic을 표시해 돌려보내는 tripwire와[^1a527dd5],
잊기 쉬운 staging 환경 점검, tarpit 배치가 제안됐다[^raulparada].
원문의 탐지 단서는 정상 배포나 container networking과도 겹치므로,
경보 전에 평소의 행동 기준선을 잡아 두어야 한다.

---

[^shank]: <https://news.ycombinator.com/item?id=51137298>

[^krisbolton]: <https://news.ycombinator.com/item?id=51130770>

[^david_shaw]: <https://news.ycombinator.com/item?id=51137336>

[^benmorris]: <https://news.ycombinator.com/item?id=51137968>

[^blfr]: <https://news.ycombinator.com/item?id=51131686>

[^1a527dd5]: <https://news.ycombinator.com/item?id=51132247>

[^raulparada]: <https://news.ycombinator.com/item?id=51130982>
