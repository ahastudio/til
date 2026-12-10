# OpenTofu

<https://opentofu.org/>

<https://github.com/opentofu/opentofu>

HN 토론: <https://news.ycombinator.com/item?id=37581132> (438점, 246개 댓글)

HN 토론: <https://news.ycombinator.com/item?id=37590790> (74점, 2개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/z7wuy3/opentofu>

## 소개

OpenTofu는 HashiCorp Terraform의 오픈소스 포크다.
2023년 HashiCorp가 Terraform의 라이선스를 BUSL(Business Source License)로
변경하자, 커뮤니티가 기존 MPL 2.0 기반 코드를 포크해 독립 프로젝트로 출발시켰다.
Linux Foundation 산하 OpenTF Foundation이 관리하며,
CNCF(Cloud Native Computing Foundation) 프로젝트로 편입되었다.[^cube2222]

프로젝트 사이트는 OpenTofu를 Linux Foundation의 관리 아래 있는
커뮤니티 주도 인프라 코드(IaC) 도구이자 Terraform의 대체품이라고 소개한다.
Terraform 포크는 Gruntwork, Spacelift, Harness, env0,
Scalr 등이 시작했고, HashiCorp가 오픈소스 라이선스에서
BUSL로 옮긴 데 대한 대응이라고 FAQ에 적혀 있다.
사이트는 공식 레지스트리(search.opentofu.org)에 provider가 3,900개 넘게,
모듈이 2만 3,600개 넘게 있다고 하며, 기능 범위는 커뮤니티가 정하고
빠진 기능은 이슈로 요청하면 된다고 안내한다.
저장소 설명은 클라우드 인프라를 선언적으로 관리하게 해 준다는 한 문장이다.

2026년 12월 10일 기준 저장소는 별 3만 1,143개, 포크 1,468개, 열린 이슈 388개이고
MPL-2.0 라이선스에 Go로 쓰였으며 2023년 8월 16일에 만들어졌다.
최신 릴리스는 v1.13.11(2026년 11월 30일)이고,
사이트는 1.13.0 출시를 알리는 배너를 단다.
엔지니어링 기여자로 Harness, Gruntwork, Spacelift, env0,
Scalr와 커뮤니티 기여자 180명 이상이, 서비스 후원자로 Buildkite(패키지 호스팅),
Cloudflare(웹사이트 호스팅), Datadog(모니터링)이 소개된다.

## 핵심 개념

**Provider** — AWS, GCP, Azure 등 클라우드나 서비스와 통신하는 플러그인이다.
각 Provider는 사용할 수 있는 리소스(Resource)와
데이터 소스(Data Source)를 정의한다.

**Resource** — 실제로 생성·관리할 인프라 구성 요소다.
EC2 인스턴스, S3 버킷, DNS 레코드 등이 Resource에 해당한다.

**State** — OpenTofu가 관리하는 인프라의 현재 상태를 기록하는 파일이다.
`.tfstate` 파일로 저장되며, 원격 백엔드(S3, GCS 등)에 두는 것이 권장된다.

**Module** — 재사용 가능한 구성 단위다.
관련 Resource를 묶어 하나의 모듈로 만들면 여러 환경에서 일관되게 쓸 수 있다.

**Plan / Apply** — `tofu plan`은 변경 사항을 미리 확인하고,
`tofu apply`는 실제로 인프라에 반영한다.

## 기본 사용법

### 설치

```bash
brew install opentofu
```

### 프로젝트 초기화

```bash
tofu init
```

Provider 플러그인을 내려받고 백엔드를 초기화한다.

### 구성 파일 예시

```hcl
terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = "ap-northeast-2"
}

resource "aws_s3_bucket" "example" {
  bucket = "my-example-bucket"
}
```

OpenTofu는 Terraform과 HCL 구문 호환성을 유지한다.
기존 `.tf` 파일을 그대로 사용할 수 있다.

### 워크플로

```bash
tofu init     # 초기화
tofu plan     # 변경 사항 확인
tofu apply    # 적용
tofu destroy  # 인프라 삭제
```

## OpenTofu 고유 기능

사이트가 “OpenTofu에만 있는 기능”으로 내세우는 것은 네 가지다.

| 버전 | 기능                    | 설명                                                                                                    |
| ---- | ----------------------- | ------------------------------------------------------------------------------------------------------- |
| 1.7  | State 암호화            | 저장 시점의 State를 클라이언트 쪽에서 암호화한다. 키 제공자로 PBKDF2, AWS KMS, GCP KMS, OpenBao를 쓴다. |
| 1.8  | 변수와 로컬의 조기 평가 | 모듈의 `source`와 `version` 필드에 변수를 쓸 수 있다.                                                   |
| 1.9  | `-exclude` 플래그       | plan이나 apply에서 특정 리소스를 제외한다.                                                              |
| 1.9  | provider의 `for_each`   | provider 구성을 동적으로 만든다.                                                                        |

다음 마이너 버전 v1.14는 아직 출시 전이며 변경 기록의 업그레이드 노트에
따르면 32비트 CPU(`*_386`, `*_arm`)용 공식 빌드를 더 만들지 않고,
Intel 맥용 공식 빌드는 v1.14 계열이 마지막이다.
`provider_meta` 블록은 선언하지 않은 것처럼 조용히 무시된다.
공식 빌드에서 빠지는 플랫폼은 제3자가 직접 빌드해 쓸 수 있다.

## Terraform과의 차이

OpenTofu는 Terraform 1.5 기준으로 포크됐다.
이후 독자적인 기능을 추가하고 있다.

주요 차이점:

- **라이선스** — OpenTofu는 MPL 2.0, Terraform은 BUSL 1.1이다.[^edwintorok]
- **State 암호화** — 1.7부터 State를 직접 암호화한다.
- **Provider 함수** — Provider가 함수를 제공하는 기능이다.
- **`tofu` CLI** — `terraform` 명령어 대신 `tofu`를 사용한다.

이름에 관해서는 재미있는 이야기가 있다.
Unicode에서 시스템이 문자를 렌더링하지 못할 때
나타나는 빈 사각형도 “tofu”라 불린다.[^msoad]
또한 보안 분야의 “Trust On First Use(TOFU)” 약어와도 겹친다.[^colindean]
`hk__2`는 OpenJDK나 OpenTTD처럼 “Open” 접두어가 붙으면
기존 프로젝트의 오픈소스 버전을 기대하게 되는데,
OpenTofu는 그런 경우가 아니라 혼동될 수 있다고 지적했다.[^hk__2]

## 인사이트

HashiCorp의 라이선스 변경은 오픈소스 커뮤니티가
얼마나 빠르게 대응할 수 있는지 보여준 사례다.
OpenTofu는 포크 시작 몇 달 만에 CNCF 프로젝트로 편입되며
생태계의 신뢰를 빠르게 쌓았다.
State 암호화처럼 보안 관점에서 유의미한 기능을 선제적으로 내놓으면서,
단순한 복제품이 아닌 독립적인 방향을 잡아가고 있다.

커뮤니티 신뢰 문제도 주목할 부분이다.
OpenTofu 팀은 BUSL 전환 이전부터 HashiCorp에
Terraform 지원 의사를 밝혔으나 거절당했다.[^hjr3]
`sverhagen`이 지적했듯, HashiCorp가 다시 오픈소스 라이선스로
돌아온다 해도 이미 잃어버린 신뢰를 회복할 수 있을지는 불분명하다.[^sverhagen]
`jzb`는 오픈소스 도구를 선택할 때 포크 권리가 신뢰의
실질적 근거임을 이번 사태가 보여줬다고 봤다.[^jzb]
역사적으로 더 열린 쪽이 결국 우위를 점해온 경향이 있다.[^sjamaan]

컨설턴트 입장에서는 여전히 이름 자체가 경영진 설득을
어렵게 만든다는 현실적인 지적도 있다.[^bshacklett]
인프라 코드 도구를 선택할 때 라이선스와 거버넌스 구조를
함께 고려해야 한다는 점을 이번 사태가 뚜렷하게 보여줬다.

---

[^cube2222]: <https://news.ycombinator.com/item?id=37581424>

[^edwintorok]: <https://lobste.rs/s/z7wuy3/opentofu#cxfcpf>

[^msoad]: <https://news.ycombinator.com/item?id=37581716>

[^colindean]: <https://lobste.rs/s/z7wuy3/opentofu#fjamqv>

[^hk__2]: <https://news.ycombinator.com/item?id=37582576>

[^hjr3]: <https://lobste.rs/s/z7wuy3/opentofu#gxpi6s>

[^sverhagen]: <https://news.ycombinator.com/item?id=37582456>

[^jzb]: <https://lobste.rs/s/z7wuy3/opentofu#mh2vjb>

[^sjamaan]: <https://lobste.rs/s/z7wuy3/opentofu#2qdfzt>

[^bshacklett]: <https://news.ycombinator.com/item?id=37585878>
