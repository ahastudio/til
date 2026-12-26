# Git 호환 서버의 재설계

[← 에이전트 규모에 맞춰 다시 설계되는 개발 인프라](index.md)

여러 회사가 비슷한 시기에 Git의 명령과 프로토콜은 그대로 두고
서버의 저장 방식을 바꾸고 있다.
공통된 생각은 하나다.
순서가 필요한 것은 브랜치가 어느 커밋을 가리키는지 바꾸는 순간뿐이고,
나머지 데이터는 순서 없이 쌓아도 된다.

## 순서가 필요한 일을 줄인다

예전의 GitHub는 저장소 사본 여러 대가 함께 확인하는 방식으로 참조를 갱신했고,
한 건에 약 3분의 1초가 걸렸다([Spokes](../../git/stretching-spokes.md)).
사람이 push하던 시절에는 충분한 속도였지만
한 저장소에 에이전트 수천 개가 붙으면 부족하다.

| 회사   | 시스템        | 바꾼 것                                | 공개한 수치                                |
| ------ | ------------- | -------------------------------------- | ------------------------------------------ |
| GitHub | 새 저장 구조  | 객체는 object storage, 참조만 순서대로 | 에이전트 5,000개로 초당 push 7,200건       |
| Cursor | Continuity    | S3의 기록을 기준으로, 로컬은 캐시      | 초당 push 120건, 빠른 저장 등급에서 300건+ |
| OpenAI | Pando         | 브랜치별로만 순서를 정함               | 요청의 99% 이상을 로컬 캐시에서 처리       |
| GitLab | 차세대 저장소 | 공유 저장소 위에 상태 없는 서버        | 내부 시험에서 작업이 최대 50배 빠름        |

GitLab은 Git 호환을 유지하면서 서버만 바꾸는 중이다([GitLab의 차세대 저장소](../../gitlab/next-gen-scm.md)).
표의 수치는 모두 만든 쪽의 자체 측정이고 조건이 달라 서로 비교할 수 없다.
GitHub의 7,200건은 내부 실험이며, 지금 가장 바쁜 저장소도 초당 쓰기가 수십 건
수준이다([GitHub의 Git 저장소](../../git/github-git-storage-rubicon.md)).
Git 호환 서버를 새로 만드는 Aspen의 측정이 구조를 더 잘 보여 준다.
서로 다른 브랜치로 나누면 초당 567건이지만
기본 브랜치 하나에 차례로 넣으면 약 4건에
그쳤다([에이전트 시대의 git push](../../git/git-push-in-the-agent-era.md)).
저장 방식을 바꿔도 한 브랜치로 모이는 지점의 병목은 사라지지 않고,
그 문제는 [병합 정책](ci-and-merge.md)으로 넘어간다.

## 저장소가 값싼 파생물이 된다

기준이 되는 기록이 object storage에 있으면 개별 서버의 저장소는 언제든 다시
만들 수 있는 사본이 된다([Cursor Continuity](../../git/git-at-any-scale.md)).
그러면 작업마다 저장소를 하나씩 떼어 주고 버리는 방식이 가능해진다.
Cloudflare의 Artifacts는 작업마다 fork를 만드는 구조를 제안하고,
이때 중요한 일은 생성이 아니라 여러 결과 중 무엇을 골라 합칠지가 된다고
본다([다음 Git 플랫폼](../../cloudflare/next-git-platform.md)).
다만 실제로 쓰이는 코드의 대부분은 한 사람이
에이전트 한두 개와 만든다는 반론도 같은 노트에 있다.

## 호환이 보장하지 않는 것

명령이 같다고 의미까지 같은 것은 아니다.
Pando와 Aspen은 저장소 전체를 한 시점의 모습으로 읽는 보장을
포기했다([에이전트 시대의 git push](../../git/git-push-in-the-agent-era.md)).
명령은 거부되지 않으므로, 여러 브랜치를 차례로 읽고 비교하는
자동화가 서로 다른 시점의 상태를 보고 조용히 잘못 판단할 수 있다.
저장 엔진 교체를 주장하면서 근거 수치를 내놓지 않은 제품도
있으므로([Git 다음](../../git/what-comes-after-git.md)),
도입 전에 자기 저장소로 직접 재 보아야 한다.

## 이전 비용은 Git 밖에 있다

코드는 Git 덕분에 옮기기 쉽지만 GitHub를 떠나기는 어렵다.
이유로는 세 가지가 꼽히고, 노트마다 강조점이 다르다.

- 자동화: Actions의 YAML과 무료 CI 시간([Cursor Origin](../../cursor/cursor-origin.md))
- 참조 관계: 이슈, pull request, 릴리스가 서로 가리키는 링크([GitHub의 네 층](../../github/github-is-not-just-git.md))
- 사람: 기여자가 이미 가진 계정과 익숙한 관행([대안과 대체재](../../github/github-alternatives-no-replacement.md))

앞의 둘은 노력으로 옮길 수 있지만 마지막은 혼자 결정해서 바꿀 수 없다.
이슈와 pull request까지 저장소 안에 넣어 이 구조를 풀려는
시도가 [Tangled](../../git/tangled-federated-forge.md)와
[GitSocial](../../git/gitsocial.md)이다.
회사 내부 저장소라면 세 번째 이유가 약하므로 이전 비용은 자동화의 양이 정한다.
Cursor와 OpenAI가 직접 저장소 사업에
들어오면서([Pierre 인수](../../ai/openai-acquires-pierre.md)) 코딩 도구와
저장소를 한 회사에 함께 맡기는 새로운 종속도 생긴다.

관련: 특정 회사에 묶이는 위험 전반은
[AI 공급자에게 묶이는 위험과 접근권 통제](../ai-provider-access-control/index.md)에서 다룬다.

## 출처

- [git/stretching-spokes.md](../../git/stretching-spokes.md)
- [git/github-git-storage-rubicon.md](../../git/github-git-storage-rubicon.md)
- [git/git-at-any-scale.md](../../git/git-at-any-scale.md)
- [git/git-push-in-the-agent-era.md](../../git/git-push-in-the-agent-era.md)
- [gitlab/next-gen-scm.md](../../gitlab/next-gen-scm.md)
- [cloudflare/next-git-platform.md](../../cloudflare/next-git-platform.md)
- [git/what-comes-after-git.md](../../git/what-comes-after-git.md)
- [cursor/cursor-origin.md](../../cursor/cursor-origin.md)
- [github/github-is-not-just-git.md](../../github/github-is-not-just-git.md)
- [github/github-alternatives-no-replacement.md](../../github/github-alternatives-no-replacement.md)
- [git/tangled-federated-forge.md](../../git/tangled-federated-forge.md)
- [git/gitsocial.md](../../git/gitsocial.md)
- [ai/openai-acquires-pierre.md](../../ai/openai-acquires-pierre.md)
