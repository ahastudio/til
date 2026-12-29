# Ansible Galaxy 침해 사고

원문: [Lava Research Team Uncovers Major Breach of Ansible’s Official Registry](https://lava.security/blog/ansible-galaxy-compromise)

HN 토론: <https://news.ycombinator.com/item?id=51090466> (544점, 140개 댓글)

GN 토론: <https://news.hada.io/topic?id=39887>

## 요약

Lava의 Shaul Rachmani와 Michael Katchinskiy가 2026년 12월 28일에 쓴 글이다.
12월 26일에 공격자가 zero-day 취약점으로
Ansible Galaxy의 운영 인프라를 침해한 것을 발견했다고 알린다.
Galaxy는 개발자가 자동화 코드를 collection과 role로
공유하는 공개 레지스트리이고, 신뢰받는 collection을
통해 악성 업데이트가 배포될 위험이 생겼다는 것이 핵심이다.

Lava는 같은 날 Red Hat Product Security에 신고했고
Red Hat은 접수해 조사 중이라고 확인했다.
Galaxy는 그 뒤로 중단 상태이며,
28일에 Ansible 커뮤니티 팀이 보안 사고를 공개적으로 확인했다.
공지는 사이트 중단, 자격 증명 교체, 모든 Galaxy 세션 무효화 같은
봉쇄 조치를 했고 조사하는 동안 사이트를 닫아 둔다고 적는다.[^forum]
공격은 12월 7일에 일어났다고 하며, 공격 속도 때문에
AI 도구가 쓰였을 가능성을 제기한다.
취약점의 기술적 세부는 Red Hat과 공개를 조율하는 동안 밝히지 않는다.

### 영향 확인 절차

글이 권하는 순서는 다음과 같다.

| 단계      | 할 일                                                    |
| --------- | -------------------------------------------------------- |
| 대상 식별 | 12월 7일 이후 받은 collection (CI/CD, 사내 저장소, 미러) |
| 증거 보존 | 빌드 로그, 내려받은 아카이브, 캐시                       |
| 대조      | 승인 당시의 SHA-256, 신뢰하는 빌드, 서명 manifest        |
| 차이 발견 | 설명되기 전에는 실행하지 않음                            |
| 설명 불가 | 실행된 시스템의 침해를 가정하고 자격 증명 교체           |

대조에는 처음 빌드에 쓴 파일을 써야 한다.
새로 내려받으면 Galaxy가 지금 제공하는 것만 보이기 때문이다.
체크섬이 다른 것은 재포장 때문일 수도 있지만 설명하기 전에는 의심으로 둔다.
버전을 고정한 조직도 점검하라고 권한다.
버전 고정만으로는 침해된 레지스트리에서 받은 코드가
승인했던 릴리스와 같다고 보장할 수 없기 때문이다.

Galaxy가 닫혀 있는 동안에는 GitHub의 collection과 role을
검사하는 자사의 무료 도구 Ansible Check를 쓸 수 있다고
안내하면서, 무결성 확인을 대신하지는 않는다고 덧붙인다.

## 분석

이 사고의 무게는 자동화 도구의 권한에서 온다.
playbook 하나가 서버의 관리 인터페이스를 설정하고 스위치 포트를 바꾸고
저장소를 연결할 수 있으므로, 그 안에서 도는 collection은 같은 권한을 물려받는다.
레지스트리 하나의 침해가 수천 대의 장비로 번질 수 있는 구조다.

침해 지점이 개별 패키지가 아니라 레지스트리의 운영 인프라라는 점도 다르다.
게시자 계정을 지키는 대책만으로는 막을 수 없고,
받는 쪽이 승인한 산출물을 따로 보관해 대조할 수 있어야 한다.
HN의 edoceo는 여러 상류 저장소의 사본을 직접 운영하면서 읽기만 공개하고
갱신 경로를 엄격히 통제해 감사와 공급망 보호를 함께 얻는다고 말한다.
[^edoceo]
spudlyo는 쓰는 모듈 셋을 저장소에 넣고 linter가 설치 도구를
부르거나 새 버전을 내려받지 않게 했다고 적는다.[^spudlyo]

당장의 우회로도 공유되었다.
커뮤니티 포럼에서는 `requirements.yml`에 Git 저장소를 적고
`--no-deps`로 설치해 Galaxy를 부르지 않는 방법이 제시되었고,
의존성은 직접 풀어야 하며 `main`보다 릴리스 태그를 쓰라는 보충이 붙었다.[^forum]

## 비평

범위를 판단할 정보가 아직 없다.
어느 collection의 어느 버전이 바뀌었는지, 실제로 악성 코드가 배포되었는지,
해시나 지표가 무엇인지 글은 밝히지 않는다.
HN의 skullone은 Red Hat도 범위, 패키지, 버전,
해시를 주지 않아 조직이 위험을 좁힐 수 없다고 비판한다.[^skullone]
dralley는 은행과 대기업은 가능한 한 사내에 두는 편이어서
노출이 다를 수 있다고 답한다.[^dralley]

AI가 쓰였다는 것은 속도에서 끌어낸 추정이며 증거를 제시하지 않는다.
HN에서도 같은 의문이 나왔고, 플랫폼 자체의 품질 저하를
원인에서 빼는 것은 성급하다는 반론이 있었다.[^Humans]
글을 낸 곳이 검사 도구를 함께 안내하는 보안 회사라는 점도 감안해서 읽어야 한다.
그래도 12월 7일 이후 받은 것을 보관본과
대조하라는 권고는 원인과 무관하게 유효하다.

## 인사이트

버전 고정은 무엇을 원하는지를 적을 뿐 무엇을 받았는지를 증명하지 않는다.
승인한 시점의 아카이브와 SHA-256을 남겨 두면 레지스트리가 침해된 뒤에도
판정할 수 있지만, 남기지 않았다면 사고 후에는 만들 수 없다.
자동화 파이프라인에서는 새로 받기보다 승인한 산출물을 내부에서 제공하고,
실행 계정의 권한을 playbook이 필요한 만큼으로 줄이는 것이 피해 범위를 정한다.

---

[^forum]: Ansible Community, [galaxy.ansible.com is currently down](https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041), 2026-12-28

[^edoceo]: <https://news.ycombinator.com/item?id=51092616>

[^spudlyo]: <https://news.ycombinator.com/item?id=51092856>

[^skullone]: <https://news.ycombinator.com/item?id=51098207>

[^dralley]: <https://news.ycombinator.com/item?id=51098269>

[^Humans]: <https://news.ycombinator.com/item?id=51092827>
