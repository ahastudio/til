# CodeRabbit Secure의 공급망 보호

영상: [CodeRabbit Secure: Supply Chain Protection](https://www.youtube.com/watch?v=12OlblF9jXs)

## 내용

CodeRabbit이 2026-12-11에 올린 66초 분량의 제품 demo다.
설명 음성 없이 화면으로, 자기 code뿐 아니라 의존하는
open source package의 취약점까지 다루는 흐름을 보여 준다.
회사는 12-15에 이 기능을 Supply Chain Protection으로 발표했고,
Deep Scan을 쓸 수 있는 조직에 scan 비용 외 추가 요금 없이 제공한다.[^blog]

## 데모 흐름

| 단계    | 화면의 내용                                        |
| ------- | -------------------------------------------------- |
| 현황    | repository 235개 중 123개가 map됨                  |
| scan    | full `$11.49`, delta `$9.14`, 표시 결제액 `$0.00`  |
| malware | `litellm`, `agent-framework`의 악성 release 목록   |
| 의존성  | advisory가 있는 package를 severity와 도달성별 표시 |
| 상세    | `minimist@1.2.5`의 호출 경로와 조건                |
| 수정    | Coding Agent가 version을 올리고 pull request 생성  |
| 병합    | 사람이 pull request를 merge                        |

## 두 종류의 탐지

### 알려진 취약점

lockfile의 resolved version을 공개 advisory와 대조하고,
repository의 code가 취약한 부분에 닿는지 분석한다.[^docs]
npm, pnpm, Yarn, Bun, pip, Pipenv, Poetry, uv, Cargo, Go,
Bundler, Composer의 lockfile이나 manifest를 읽는다.[^docs]

| 상태               | 뜻                                     |
| ------------------ | -------------------------------------- |
| Reachable          | 취약한 code까지의 경로 근거가 있음     |
| Not Reachable      | 영향받는 code를 쓰는 곳을 찾지 못함    |
| Needs Verification | 경로가 있다고도 없다고도 판단하지 못함 |

`Reachable`이 악용됐다는 증명은 아니고,
`Not Reachable`이 모든 설정에서 안전하다는 보장도 아니다.[^docs]

### 악성 release

npm과 PyPI에서 각각 10,000개 이상의 package를 감시하고 sandbox로 분석하며,
사람이 악성으로 확인하면 advisory가 없어도 목록에 올린다.[^blog]
확인된 version은 기존 SBOM scan 결과와 대조하므로 새 scan 없이
영향받는 repository를 알 수 있다.[^docs]
회사는 10월의 LiteLLM과 11월의
`agent-framework` 침해를 탐지했다고 밝혔다.[^press]

## 비평

### `No`가 뜻하는 범위

demo의 악성 package 두 행은 `No · 23 of 235 scanned`로 표시된다.
235개 중 23개만 scan한 결과이므로 조직 전체가 안전하다는 뜻이 아니다.
문서도 SBOM scan이 없는 repository는 포함되지 않는다고 적는다.[^docs]

### 도달성과 severity

`minimist` 항목은 `Critical`, `Reachable`이지만
상세 설명에는 해당 `seed` 명령이 개발 전용이며 배포 build에서 빠지고,
`setKey`에 닿는 것만으로 prototype pollution이 성립하지는 않는다고 나온다.
목록의 label만 보고 우선순위를 정하면 실제 위험보다 크게 읽을 수 있다.

### 검증 없이 끝나는 수정

agent는 `minimist`를 화면의 patched version 1.2.6이 아닌 1.2.8로 올렸고,
이미 lockfile에 있던 version에 맞췄다고 설명한다.
그러나 `npm ci`가 `debug@4.4.2` tarball에서
404를 받아 전체 test와 type check는 실행되지 못했다.
pull request 설명에도 test를 실행하지 않았다고 적혀 있는데,
demo는 check가 0개인 상태에서 merge하는 장면으로 이어진다.
agent의 마지막 안내는 배포 전에 전체 검사를 실행하라는 것이었다.
제품 문서도 test를 실행한 뒤 평소의 review 절차로 merge하라고 안내한다.[^docs]

---

[^blog]: [From CVEs to Malware Packages: Meet Supply Chain Protection](https://www.coderabbit.ai/blog/supply-chain-protection-in-coderabbit-secure)

[^docs]: [Supply chain protection](https://docs.coderabbit.ai/security/supply-chain-protection.md)

[^press]: [CodeRabbit launches new initiative to protect open-source software and customers from software supply-chain attacks](https://www.coderabbit.ai/newsroom/coderabbit-initiative-protect-open-source-customers-supply-chain-attacks)
