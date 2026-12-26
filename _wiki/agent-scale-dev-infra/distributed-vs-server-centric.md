# 분산 설계와 서버 중심 설계

[← 에이전트 규모에 맞춰 다시 설계되는 개발 인프라](index.md)

Git은 모든 사본이 전체 이력을 갖도록 만들어졌고,
Perforce와 Lore와 Scion은 서버를 기준으로 삼는다.
둘의 차이는 중앙이 있느냐가 아니라 클라이언트가
서버 없이 무엇을 할 수 있느냐에 있다.
Git을 쓰는 조직도 실제로는 GitHub 같은
중앙 서버 하나를 기준으로 일하기 때문이다.

## 네 시스템의 선택

| 시스템   | 기준이 되는 곳   | 클라이언트에 남는 것            | 동시 수정을 다루는 방식     |
| -------- | ---------------- | ------------------------------- | --------------------------- |
| Git      | 모든 사본이 대등 | 전체 이력과 커밋, 병합          | 나중에 병합                 |
| Perforce | 중앙 depot       | 작업 중인 파일                  | 편집 등록과 독점 lock       |
| Lore     | 중앙 서버        | 로컬 커밋과 브랜치, 필요한 파일 | 병합, lock은 알림 용도      |
| Scion    | 중앙 서버        | 얇은 클라이언트                 | 서버가 병합과 rebase를 수행 |

Perforce는 편집 전에 파일을 등록하고, 병합할 수 없는
파일에는 독점 lock을 건다([Perforce](../../version-control/perforce.md)).
Lore는 중앙 서버를 기준으로 두면서도 커밋과 브랜치는
로컬에서 만들게 한다([Lore](../../version-control/lore.md)).
Scion은 늘 연결된 클라이언트를 전제로 이력 조회, 커밋,
병합까지 서버에서 처리한다([Scion](../../version-control/scion.md)).

## 다른 문제에서 출발해 닮은 구조에 닿았다

Lore가 풀려던 것은 게임의 거대한 바이너리 파일이고,
Scion이 풀려던 것은 변경의 수다.
그런데 두 시스템 모두 내용으로 주소를 매긴 조각을
object storage에 두고, 필요한 파일만 그때그때 받아 온다.
전체를 내려받는 비용이 감당할 수 없게 되면 원인이
파일 크기든 접근 횟수든 같은 해법에 이른다고 해석할 수 있다.

Git 안에서도 같은 방향이 보인다.
다음 10년의 과제로 꼽히는 참조 저장 방식의
교체와 큰 객체의 외부 저장은 전체 사본이라는 전제를 조금씩 푸는
일이다([Git의 다음 10년](../../git/evolving-git-for-the-next-decade.md)).

## 서버 중심 설계가 치르는 값

서버가 멈추면 개발도 멈춘다.
Scion은 오프라인에서 일할 수 있다는 Git의 장점을 포기했고, 이 점은
원문에 대한 반론에서도 지적되었다([Scion](../../version-control/scion.md)).
에이전트에게는 이 비용이 작다.
모델 호출 자체가 네트워크를 필요로 하므로
오프라인 작업의 가치가 애초에 낮기 때문이다.

독점 lock은 충돌을 없애는 대신 동시 작업을 막는다.
사람 수십 명이 큰 그림 파일을 다룰 때는 맞는 교환이지만,
에이전트 수천 개가 텍스트를 고칠 때는 대기 줄이 된다.
Lore가 lock을 강제하지 않고 알림으로만 둔 것은 이 한계를
인정한 선택이다([Lore](../../version-control/lore.md)).

## Git으로는 정말 안 되는가

이 질문에는 합의가 없다.
Anthropic은 Git 서버를 복제해 늘리는 방식이 한계에 닿았다고 설명하지만,
원문을 읽은 개발자 일부는 Git으로 불가능했다는 논증이 충분하지 않다고
보았다([Scion](../../version-control/scion.md)).
OpenAI와 Cursor와 GitHub는 Git 프로토콜을 유지한 채 서버만 바꾸는 길을 택했으며,
이 접근은 [Git 호환 서버의 재설계](git-compatible-servers.md)에서 다룬다.
반대로 GitHub의 실험을 본 한 개발자는 에이전트 수천 개를 한 저장소에
붙이는 일이라면 Perforce가 더 맞을 수 있다고
했다([GitHub의 Git 저장소](../../git/github-git-storage-rubicon.md)).

판단 기준은 무엇을 저장하고 누가 접근하는지다.
병합할 수 없는 큰 파일이 많으면 lock과 부분 내려받기가 있는 시스템이 맞다.
텍스트 중심이고 외부 기여자와 도구 생태계가 중요하면 Git 호환이 먼저다.
한 조직이 거대한 저장소 하나를 쓰고
서버를 직접 운영할 인력이 있을 때만 전용 시스템을 검토할 근거가 생긴다.
Scion은 7명이 다섯 달 만에 만들었지만 이미 갖춰진 분산 데이터베이스와
사실상 제한 없는 모델 사용을 전제로 한 결과다.

## 출처

- [version-control/perforce.md](../../version-control/perforce.md)
- [version-control/lore.md](../../version-control/lore.md)
- [version-control/scion.md](../../version-control/scion.md)
- [git/evolving-git-for-the-next-decade.md](../../git/evolving-git-for-the-next-decade.md)
- [git/github-git-storage-rubicon.md](../../git/github-git-storage-rubicon.md)
