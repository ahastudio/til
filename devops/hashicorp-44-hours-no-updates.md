# HashiCorp 사고 44시간째 무소식과 고객 안내 전언

트윗: [As it's been 44 hours with zero updates, here goes on what HashiCorp is telling SOME of its customers](https://twitter.com/GergelyOrosz/status/2131369752366821563)

HN 토론: <https://news.ycombinator.com/item?id=50852885> (409점, 145개 댓글)

GN 토론: <https://news.hada.io/topic?id=38821>

## 요약

Gergely Orosz(@GergelyOrosz)가 2026년 12월 11일에 올린 트윗이다.
HashiCorp 사고에 공개 업데이트가 없는 채로 44시간이 지났다며, 경영진과
통화할 수 있는 일부 고객에게 회사가 전하고 있다는 내용을 여섯 가지로 정리한다.
트윗은 조회수 386.1K, 답글 121, 리포스트 334, 좋아요 2.1K를 보였다.

여섯 가지 내용은 다음과 같다.

1. 회사가 원인을 모르고, 그래서 소통이 없다.
2. 공격자가 아직 시스템 안에 있는지 모른다.
3. 고객은 HashiCorp와 관련된 모든 키와 비밀 값을 교체해야 한다.
4. 내부에서는 인프라 전체를 다시 배포하는 중이다.
5. 모든 인력이 투입되어 있다.
6. 공개 업데이트를 내지 않는 것은 IBM의 지시다.

Orosz는 일하고 있다는 한 줄조차 공개하지 못했다는 것이 믿기지 않아서
자신이 대신 알린다고 쓰고, 틀린 부분은
HashiCorp가 다음 공개 갱신에서 바로잡으라고 덧붙인다.
같은 대화에는 그가 12월 10일에 쓴 글도 이어져 있다.
보안 공지에서 정기 갱신을 약속한 지 19시간이 지났는데
고객이 침묵만 받고 있다며 이를 사고 소통의 반면교사라고 평한 글이다.
이후 12월 11일과 12일의 글에서는 모든 비밀 값을 교체하라는
안내조차 내지 않은 것은 무책임하다고 쓰고 무소식이 이틀을 넘겼다고 적는다.

## 분석

### 전언은 경영진과 통화한 고객을 통해 전해진 것이다

트윗의 여섯 항목은 HashiCorp의 공식 발표가 아니라 통화가
가능한 고객이 전한 내용을 Orosz가 다시 옮긴 것이다.
회사가 직접 한 말이 아니라는 점은 트윗 스스로 밝히고 있다.
틀린 곳이 있으면 HashiCorp가 바로잡으라는
마지막 문장은 이 전언의 성격을 스스로 한정한다.

### 이후의 공식 공지와 겹치는 부분이 있다

12월 15일 HCSEC-2026-64 공지는 HCP Terraform 환경의 모든 클라우드 접근 자격
증명과 서비스 간 자격 증명, 소스 제어 관련 자격 증명, 내부 암호 키를 교체했고,
호스팅 인프라와 배포 인프라를 다시 구축했다고 적는다.[^bulletin]
이는 3번의 교체 권고와 4번의 인프라 재배포에 해당하는 조치다.
같은 공지는 서명 키가 침해되거나 유출된 증거가 없다고
하면서 공격자가 시스템 안에 남아 있었는지는 말하지 않는다.
따라서 2번, 5번, 6번은 공식 공지에서 확인되지 않는다.

### 소통 공백의 피해는 고객이 졌다

InsideOutSanta는 Terraform을 쓰는
회사인데 온라인에서 보지 않았다면 사고를 몰랐을 것이고
회사에서 직접 받은 알림이나 갱신은 전혀 없다고 했다.[^insideoutsanta]
ARandumGuy는 자사 데이터가 노출되었는지 알고 싶고 일단 노출되었다는 답에
대비하고 있으며, HashiCorp가 신뢰와 호의를 많이 잃고 있다고 적었다.[^arandumguy]
kjuulh는 상태 파일의 좋은 백업이 없어서 힘들었고
12월 5일 이후의 Terraform 호출을 모두 감사했으며,
월요일까지 복구되지 않으면 떠날 준비를 마쳤다고 했다.[^kjuulh]
pgt는 48시간 동안 500개가 넘는 저장소에서 HashiCorp와
Terraform 릴리스를 고정하는 일을 했다고 적었다.[^pgt]

## 비평

### 전언의 근거가 제시되지 않았다

트윗은 출처로 일부 고객과 경영진과의
통화를 말할 뿐 그 통화의 증거를 싣지 않는다.
ghusto는 트윗은 봤지만 그 주장을 뒷받침하는 증거가 없다고 지적했다.[^ghusto]
특히 6번의 IBM 지시는 트윗에서 가장 무게가 큰 사실 주장인데,
이 한 줄로만 제시되며 어느 임원이 어떤 방식으로 지시했는지는 없다.
Shank는 이 주장이 사실이라면 대기업에 기회를 주어 온 자신도 실망스럽다고
했지만,[^shank] 이 반응도 주장이 맞다는 전제에 기대고 있다.

### 소통 공백의 원인은 사실과 추측이 섞여 있다

HN에서는 침묵의 이유를 두고 여러 설명이 나왔다.
traceroute66은 HashiCorp가 IBM 안의 작은 사업 단위이고
보도가 전부 HashiCorp만 거론하므로 IBM 자체의 브랜드에는
타격이 적어 긴급성이 낮다고 설명했다.[^traceroute66]
pizzafeelsright는 사내 법무가 침묵을 밀어붙일 것이라고
했다.[^pizzafeelsright-silence]
Shank는 일본에서는 큰 침해에도 주기적인 경과 보고가
따르는 편이라 침묵이 드문 일이라고 했다.[^shank]
이 설명들은 모두 외부에서의 짐작이며 트윗의 6번을 입증하지 않는다.

### 위험 범위에 대한 이해가 갈렸다

침묵이 이어지면서 무엇이 영향을 받았는지에 대한 이해도 갈렸다.
27183은 온프레미스와 OpenTofu를 포함해 Terraform을 쓰는 모든 곳이
HCP의 소스 제어를 통한 모듈 공급망 공격에 노출될 수 있느냐고 물었고,[^27183]
vel0city는 이번 사고가 대체로 클라우드 호스팅 서비스에 한정되고 직접 상태 파일을
운영하며 자체 CI에서 적용한다면 영향이 거의 없다고 답했다.[^vel0city]
ykeren이 옮긴 12월 11일 갱신은 소수의 고객이 영향을 받았다고 밝혔지만,[^ykeren]
JohnMakin은 영향이 소수이고 격리되었다면 서비스가 왜 계속 내려가
있는지 설명이 안 된다고 했고,[^johnmakin-impact] rendaw는 조사가 진행 중이라면서
의존성을 고정하라고 하는 것은 침해 범위를 모른다는 뜻이냐고 물었다.[^rendaw]
트윗 2번의 공격자가 시스템 안에 있는지 모른다는
주장은 이런 의문과 같은 방향이지만 공식적으로 확인되지 않은 채 남는다.

## 인사이트

### 침묵이 길어질수록 고객은 상태를 직접 되찾는다

고객들의 대응은 서비스가 돌아오기를 기다리는
쪽에서 상태를 직접 확보하는 쪽으로 옮겨 갔다.
pjm331은 기다리지 않고 모든 자원을 새로 가져오는
방식으로 상태를 복구하기로 했다.[^pjm331]
kjuulh는 새 상태 파일에 쓸 자원을 모으는 데 LLM이 큰 도움이 된다고
했고,[^kjuulh] JohnMakin은 LLM 이전에는 잃은 상태 파일을
처음부터 되살리는 일이 고통스러웠다고 덧붙였다.[^johnmakin]
dbt00은 상태를 거의 다시 만들고 당분간 직접 운영하는 버킷으로 돌아가며,
다음 단계로 과거 상태 파일에 있던 모든 자격 증명을 교체하겠다고 했다.[^dbt00]
공급사의 소통이 끊기면 고객은 상태 파일의 이동 가능성이라는
평소에 갖춰 둘 일을 가장 비싼 시점에 치르게 된다.

### 의존성을 고정하는 일은 사고가 알려진 뒤에야 의미가 생긴다

oiwdis는 모듈을 범위 대신 정확한 버전이나 커밋 해시로 고정하고
`.terraform.lock.hcl`을 커밋해 초기화 때 provider 체크섬을
검증하라고 권했다.[^oiwdis]
wlonkly는 CI가 `-lockfile=readonly`로 초기화하지 않으면
잠금 파일을 마음대로 갱신해 버린다고 덧붙였다.[^wlonkly]
sausagefeet은 잠금 파일이 있으면 예상치 못한 것이 들어왔을 때 알 수 있지만
새 것을 쓰기로 했다면 도움이 되지 않는다고 했다.[^sausagefeet]
고정은 사고 이전에 해 둔 만큼만 효과가 있고,
이후에는 피해를 줄이는 정도에 그친다.

### 인수된 공급사의 정보는 비대칭으로 흐른다

javaQuill은 경영진은 안내를 받고 나머지는 침묵을
받는다는 점이 지연보다 더 거슬린다고 했다.[^javaquill]
트윗의 제목 자체가 통화할 수 있는
일부 고객에게만 전해진 내용이라는 점을 가리킨다.
cinericius는 핵심 서비스의 공급사가 인수되면 그 공급사가 내년에 문을 닫는다고
알려 온 것처럼 대비한다고 했고,[^cinericius] bastard_op는 한 고객 회사가
Terraform Cloud에 모두 걸어서 사업이 멈췄다고 전했다.[^bastard_op]
공개 갱신이 없으면 정보는 비공식 경로로 흘러가고,
그 경로에 닿지 못하는 고객이 더 늦게 대응하게 된다.

---

[^bulletin]: [HCSEC-2026-64 - Security Update Regarding HashiCorp CI Systems (Updated: December 15, 2026)](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems-updated-december-14-2026/78844)

[^insideoutsanta]: <https://news.ycombinator.com/item?id=50853995>

[^arandumguy]: <https://news.ycombinator.com/item?id=50854290>

[^kjuulh]: <https://news.ycombinator.com/item?id=50856016>

[^pgt]: <https://news.ycombinator.com/item?id=50858905>

[^ghusto]: <https://news.ycombinator.com/item?id=50853866>

[^shank]: <https://news.ycombinator.com/item?id=50853525>

[^traceroute66]: <https://news.ycombinator.com/item?id=50854980>

[^pizzafeelsright-silence]: <https://news.ycombinator.com/item?id=50854990>

[^27183]: <https://news.ycombinator.com/item?id=50853825>

[^vel0city]: <https://news.ycombinator.com/item?id=50854859>

[^ykeren]: <https://news.ycombinator.com/item?id=50858158>

[^johnmakin-impact]: <https://news.ycombinator.com/item?id=50858475>

[^rendaw]: <https://news.ycombinator.com/item?id=50863096>

[^pjm331]: <https://news.ycombinator.com/item?id=50854156>

[^johnmakin]: <https://news.ycombinator.com/item?id=50856380>

[^dbt00]: <https://news.ycombinator.com/item?id=50857233>

[^oiwdis]: <https://news.ycombinator.com/item?id=50856574>

[^wlonkly]: <https://news.ycombinator.com/item?id=50870897>

[^sausagefeet]: <https://news.ycombinator.com/item?id=50854204>

[^javaquill]: <https://news.ycombinator.com/item?id=50853565>

[^cinericius]: <https://news.ycombinator.com/item?id=50853876>

[^bastard_op]: <https://news.ycombinator.com/item?id=50854418>
