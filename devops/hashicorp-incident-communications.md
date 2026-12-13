# IBM의 HashiCorp 사고 소통 통제 주장

트윗: [Well, if you want to know why HashiCorp is issuing zero public updates 52 hours into this incident, I have the details:](https://twitter.com/GergelyOrosz/status/2131474363119800642)

HN 토론: <https://news.ycombinator.com/item?id=50858627> (367점, 95개 댓글)

GN 토론: <https://news.hada.io/topic?id=38833>

## 요약

Gergely Orosz(@GergelyOrosz)가 2026년 12월 12일에 올린 트윗이다.
HashiCorp가 사고 52시간이 지나도록 공개 업데이트를 내지 않는 이유를 자신이
안다고 말하며, IBM의 CEO Arvind Krishna가 소통을 직접 거부했다고 적는다.
HashiCorp 직원들은 분노하고 있으며 소통하고
업데이트를 올리고 싶어 하지만 그럴 수 없다는 것이다.
트윗은 조회수 301.4K, 답글 100개, 리포스트 308, 좋아요 3K를 보였다.

같은 스레드의 후속 트윗에서 Orosz는 자신의 DM에
실망한 HashiCorp Terraform Cloud 고객이 매우 많다고 적는다.
이틀 넘는 장애도 나쁘지만 대부분의 고객이 공식 소통 없이
자신이나 Mitchell Hashimoto에게서 새 정보를 듣는다는 것이다.
한 고객이 IBM이 자신을 지탱하는 기업 대부분이 지금 시점에서
충분히 쓸 만한 대안을 만들 수 있다는 점을 모르는 것 같다고 했다고 전하고,
AI 덕분에 Terraform에서 옮겨 가는 일이 예전만큼 어렵지 않다고 덧붙인다.
또 이 사고는 평범한 소통이 있었더라도 HashiCorp에 나쁜 일이었겠지만,
소통 차단이 사고를 더 나쁘고 널리 퍼지게 만들었다고 쓴다.

트윗은 Mitchell Hashimoto의 같은 날 글을 인용한다.
Hashimoto는 이 글에서 고객들에게 소통 부족이 끔찍하다고
사과하며, 자신은 회사를 나온 지 약 4년,
경영에서 물러난 지 6년이 넘었고 공개된 것 이상은 모른다고 적는다.
그가 일했던 HashiCorp라면 이렇게 행동하지 않았을 것이므로 IBM 경영진에게 책임이
있다고 짐작하며, 이후의 정보 갱신은 Orosz에게 맡긴다고 밝힌다.[^mitchell]

## 분석

### 사고의 경과는 HashiCorp의 보안 공지에 있다

HashiCorp의 보안 공지 HCSEC-2026-64에 따르면 회사는 12월 5일에
CI 시스템에서 악의적일 수 있는 활동을 확인했다.[^bulletin]
12월 8일 갱신은 서명 키 Signore1이 침해되거나 유출된 증거가 없고,
12월 4일부터 8일까지 승인되지 않은 릴리스 서명이 없었으며, 공개된 커뮤니티판과
엔터프라이즈판 릴리스가 손상된 증거는 확인되지 않았다고 밝힌다.[^bulletin]
12월 9일 갱신은 HCP Terraform 환경(이전 이름 Terraform Cloud)에서
승인되지 않은 접근을 확인했다고 알리고,
이를 차단하기 위해 HCP Terraform 서비스를 중단했다고 적는다.[^bulletin]
Vault, Terraform, Packer, Boundary, Consul,
Nomad 같은 자체 관리형 제품은 영향을 받지 않았다고 한다.[^bulletin]
12월 11일 18시 25분(UTC) 갱신은 소수의 고객이 영향을 받았고
해당 고객에게는 직접 알렸으며, 서비스 복구를 위한 보안 강화 작업이
진행되는 동안 HCP Terraform은 계속 중단 상태라고 적는다.[^bulletin]

### 소통 공백의 대가는 서비스를 쓰던 고객이 치른다

HCP Terraform의 중단이 이틀 넘게 이어지면서
이 서비스에 인프라 상태를 맡긴 고객이 피해를 입었다.
HN에서 whalesalad는 핵심 네트워크의 상태를 아직 Terraform Cloud에 두고
있어서, 강제로 중단된 사이에 인질로 잡혀 있는 것 같으며
API가 돌아오는 순간 state file을 꺼내려고 기다린다고 적었다.[^whalesalad]
ramesh31은 4개의 9를 약속하는 서비스에서 Terraform Enterprise 클라우드가
유일한 단일 장애점이었다고 적었다.[^ramesh31]
트윗이 말하는 소통 부재는 이런 고객들이 복구 시점이나 영향 범위를
추정할 근거를 갖지 못하게 만드는 문제로 구체화된다.

### 트윗의 구조는 주장과 감정으로 이루어져 있다

트윗은 하나의 사실 주장과 그것을 둘러싼 평가로 이루어진다.
사실 주장은 IBM CEO가 소통을 직접 거부했다는 것과
직원들이 말하고 싶어 하지만 그럴 수 없다는 것이다.
평가는 이것이 IBM의 방식이라는 비판이며,
후속 트윗들은 이 평가를 고객 이탈이라는 결과로 확장한다.

## 비평

### 핵심 사실 주장에 출처가 없다

트윗은 자신이 세부 내용을 안다고 말하지만 정보의 출처를 밝히지 않는다.
IBM의 CEO가 직접 소통을 거부했다는 문장은 특정인의 행위를 사실로 서술하는데,
트윗에도 인용된 Hashimoto의 글에도 이를 뒷받침하는 기록이 없다.
Hashimoto는 내부 사정을 모른다고 분명히 적고 IBM 경영진에게 책임이 있다고
짐작한다고 말해, 두 글은 서로 다른 수준의 확신을 보인다.
HN에서 JohnMakin은 이런 장애와 오랜 침묵이
함께 나타나는 경우를 두 가지로 보았다.
무슨 일이 일어났는지 몰라 알릴 수 없거나,
알지만 너무 심각해서 알리면 혼란만 생기는 경우다.[^JohnMakin]
this_user는 여기에 법무팀이 즉시 입을 닫으라고 한 경우를 더했다.[^this_user]
CEO의 거부가 아니어도 같은 침묵이 생길 수 있다는 뜻이다.

### 공개 업데이트가 없다는 표현은 보안 공지의 갱신과 어긋난다

트윗은 사고 52시간이 지나도록 공개 업데이트가 0건이라고 쓴다.
그런데 HashiCorp의 보안 공지에는 12월 7일, 8일, 9일, 11일자 갱신이 있고,
마지막 갱신은 12월 11일 18시 25분(UTC)이다.[^bulletin]
이 갱신들이 고객이 알고 싶은 정보, 곧 복구 시점과 영향 범위를
담지 못했다는 뜻으로 읽으면 트윗의 불만은 이해할 수 있다.
다만 그렇다면 맞는 표현은 공개 업데이트가 없다가 아니라 공개 업데이트가
충분한 정보를 주지 않는다이고, 두 주장은 반박하는 방식이 서로 다르다.

### 기술 사고와 소통 문제의 크기를 비교하는 근거가 없다

Hashimoto는 소통 부족이 사고를 100배 악화시켰다고 쓰고,
Orosz는 소통 차단이 사고를 더 나쁘고 널리 퍼지게 만들었다고 쓴다.
두 문장 모두 소통이 없었을 때와 있었을 때의
결과를 비교한 자료 없이 평가를 서술한다.
공지가 밝히는 사실, 곧 CI 시스템 침해와 서명 키 노출 조사,
HCP Terraform 중단은 소통의 방식과 별개로 고객에게 영향을 준다.
그래서 평판 피해 가운데 소통의 몫과 사고
자체의 몫을 구분하려면 별도의 근거가 필요하다.

## 인사이트

### 사고 소통은 법무 판단과 고객의 정보 요구 사이의 조정 문제다

보안 사고를 겪은 회사는 조사가 끝나기 전에 사실을
정확히 말하기 어렵고, 잘못 말하면 법적 책임이 생길 수 있다.
HN에서 JumpCrisscross는 이런 침묵이 국가 안보 문제, IBM의 중요 증권 공시 사안,
중대한 과실 가운데 하나를 시사한다고 적었다.[^JumpCrisscross]
wmf는 증권법이 지연이나 은폐보다 공시를
장려하는 방향으로 가 왔다고 반박했다.[^wmf]
어느 쪽이 맞든, 고객이 필요로 하는 것은 원인의 전모가
아니라 서비스 복구 시점과 자신이 해야 할 조치이며,
이 두 가지는 조사 결과를 확정하지 않고도 말할 수 있는 정보다.
소통 정책이 이 둘을 구분하지 못하면 침묵이 안전한 선택처럼 보이지만
고객은 외부 소문에서 정보를 얻게 된다.

### 인수한 회사의 대외 소통 권한은 모회사로 올라간다

IBM은 2025년 2월 27일에 HashiCorp 인수를 마쳤다고
HN에서 jmclnx가 위키백과를 인용해 적었다.[^jmclnx]
jmclnx는 IBM이 보통 큰 인수를 5년쯤 뒤에 통합한다고 기억한다며
그 관행이 바뀐 것이 아닌지 물었고, jen20은 Red Hat이 특별한 경우였고
대부분의 인수는 훨씬 빨리 흡수된다고 답했다.[^jen20]
이 사건을 이 틀로 보면, 사고라는 비상 상황에서 대외 소통의
결정이 어디에 있는지가 인수 후 통합의 정도를 드러낸다.
인수한 회사가 독립적일 때는 실무진이 빨리 쓰던 공지가,
결정이 위로 올라가면 승인 단계가 늘어 느려질 수 있다.
다만 이 해석이 맞다는 근거는 트윗에도 공지에도 없으며,
위의 구조가 실제로 작동했는지는 알 수 없다.

### 인프라 상태를 외부 서비스에 둔 위험이 대안 이전의 동기가 된다

HN에서는 OpenTofu로의 이전을 최우선 과제로 삼겠다는 글이 나왔다.[^sda2]
dbt00은 OpenTofu의 대부분이 HashiCorp가 만든 프로바이더 구현을
쓰므로 이전만으로 해결되지 않는다고 지적했다.[^dbt00]
rdl은 Vault의 대안으로 OpenBao를 꼽았다.[^rdl]
상태를 직접 관리하는 쪽으로 옮기는 비용에 대해서는 domlebo70이
LLM으로 상태를 재구성해 약 10분 만에 끝냈다고 적었다.[^domlebo70]
Orosz가 후속 트윗에서 말하듯 AI가 이전 비용을 낮춘 환경에서는
서비스 장애와 불투명한 소통이 고객이 이전을 결심하는 계기가 된다.
고객이 지키려는 것이 서비스가 아니라 자신의 인프라 상태에 대한 통제라면,
상태를 가져갈 수 있는 경로가 열려 있는지가 선택 기준이 된다.

---

[^mitchell]: Mitchell Hashimoto, [I've been getting asked a lot about HashiCorps ongoing issues.](https://twitter.com/mitchellh/status/2131409696053461387), 2026-12-12

[^bulletin]: HashiCorp, [HCSEC-2026-64 - Security Update Regarding HashiCorp CI Systems (Updated: December 11, 2026)](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems-updated-december-11-2026/78844), 2026-12-11

[^whalesalad]: <https://news.ycombinator.com/item?id=50859229>

[^ramesh31]: <https://news.ycombinator.com/item?id=50860065>

[^JohnMakin]: <https://news.ycombinator.com/item?id=50859778>

[^this_user]: <https://news.ycombinator.com/item?id=50859899>

[^JumpCrisscross]: <https://news.ycombinator.com/item?id=50861604>

[^wmf]: <https://news.ycombinator.com/item?id=50862170>

[^jmclnx]: <https://news.ycombinator.com/item?id=50859014>

[^jen20]: <https://news.ycombinator.com/item?id=50859213>

[^sda2]: <https://news.ycombinator.com/item?id=50859152>

[^dbt00]: <https://news.ycombinator.com/item?id=50859364>

[^rdl]: <https://news.ycombinator.com/item?id=50859172>

[^domlebo70]: <https://news.ycombinator.com/item?id=50861005>
