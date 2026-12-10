# Cloudflare CLI cf 1.0 정식 출시

원문: [Cloudflare CLI (cf) 1.0 is now generally available · Changelog](https://developers.cloudflare.com/changelog/post/2026-12-08-general-availability/)

HN 토론: <https://news.ycombinator.com/item?id=50814250> (265점, 81개 댓글)

GN 토론: <https://news.hada.io/topic?id=38665>

## 소개

Cloudflare는 2026년 12월 8일에
Cloudflare CLI(`cf`) 1.0을 정식 출시했다고 밝혔다.
`cf`는 새 프로젝트와 기존 프로젝트를 모두 포함한 모든
Cloudflare 프로젝트의 권장 기본 CLI로 소개된다.
Cloudflare API 스키마에서 생성한 2,900개 이상의
명령을 하나의 일관된 CLI로 제공하며,
사람과 코딩 에이전트가 같은 도구로 플랫폼 전체를 쓰게 하는 것이 목표다.

설치와 갱신은 패키지 관리자로 한다.

```bash
npm install --global cf@latest
# 릴리스 후보가 이미 설치되어 있다면 제자리에서 갱신한다.
cf self-update
```

## 주요 기능

### 모든 API 명령이 같은 규약을 따른다

API 명령은 구조화된 JSON을 표준 출력으로 내보내고
프롬프트와 진행 상황과 페이지네이션 메타데이터는 표준 오류로 보낸다.
그래서 대화형 사용, 셸 파이프라인, 코딩 에이전트에서 같은 방식으로 동작한다.
모든 API 명령은 `--dry-run`으로 요청을 보내기 전에 미리 볼 수 있다.

simonw는 제품 담당자가 이 CLI로 Cloudflare 대시보드에 로그인해서 하던 모든 일을
할 수 있어야 한다고 확인했다는 글을 소개하며, 이는 모든 Cloudflare 기능을
Claude Code 같은 에이전트가 설정할 수 있다는 뜻이라고 했다.[^simonw]

명령을 외울 필요가 없도록 로컬에서 찾아 주는 기능이 있다.

```bash
# 평문 작업 설명으로 명령을 찾는다 (로그인 불필요)
cf cli search "create a DNS record"
# 생성된 명령의 API 경로, 매개변수, 본문 필드를 확인한다
cf schema dns records create
# 터미널에서 Cloudflare 문서를 검색한다
cf docs search "proxy a DNS record"
# 구조화된 JSON을 jq로 바로 넘긴다
cf zones list | jq -r '.[].name'
```

### 설정이 TypeScript 파일이 된다

`wrangler.jsonc`나 `wrangler.toml`에서 `cloudflare.config.ts`로
옮기는 것이 저장소에서 가장 큰 변화라고 Cloudflare는 설명한다.
편집기와 코딩 에이전트의 언어 서버가 잘못된 필드와 오타를 배포 전에 잡고,
Worker 진입점을 `with { type: "cf-worker" }`로 불러오면 바인딩 타입이 추론되며,
가져오기와 함수와 환경 변수, 비동기 값 같은 실제 TypeScript 논리를 쓸 수 있다.
환경별 블록을 복제하는 대신 함수 하나에서 `mode`와 `isPreview`로 분기한다.

```ts
import { bindings, defineConfig } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };

export default defineConfig(({ mode, isPreview }) => {
  const isStaging = mode === "staging";
  return {
    worker: {
      name: isStaging ? "api-staging" : "api",
      entrypoint,
      compatibilityDate: "2026-12-08",
      env: {
        DB: bindings.d1({ id: isStaging ? "<STAGING_DB_ID>" : "<PROD_DB_ID>" }),
        LOG_LEVEL: bindings.text(isPreview ? "debug" : "info"),
      },
    },
  };
});
```

### 빌드와 배포를 하나의 흐름으로 묶는다

`cf`는 Cloudflare Vite 플러그인 2.0(함께 정식 출시),
Vite 8과 Rust 기반 Rolldown 번들러를 기본으로 쓴다.
Rolldown이 자체 벤치마크에서 Rollup보다 10~30배 빠르다고
소개되며, 핫 모듈 교체와 자동 타입 생성을 지원하고 Wrangler에 의존하지 않는다.
기존 Worker가 Vite를 쓰지 않으면 Wrangler의 번들러(esbuild)로 빌드한다.
`cf init my-worker`는 Vite+로 Worker를 만들고,
`cf init .`는 기존 앱의 지원 프레임워크를 감지해 설정한다.

CI에서는 한 번 빌드하고 같은 산출물을 배포하는 흐름을 쓴다.
`cf build`가 `.cloudflare/output/v1/`에 표준 빌드 산출물을 쓰고,
`cf deploy`와 `cf previews deploy`, `cf workers versions create`,
`cf workers triggers deploy`가 `--prebuilt`로 이를 소비한다.

```bash
cf init my-worker
cd my-worker
cf dev
# CI: 한 번 빌드하고 자격 증명 없이 검증한 뒤 같은 산출물을 배포한다
cf build
cf deploy --prebuilt --dry-run
cf deploy --prebuilt
```

## Wrangler 프로젝트 옮기기

```bash
cf migrate --dry-run
cf migrate
```

`cf migrate`는 Wrangler 설정 파일을 `cloudflare.config.ts`로 바꾸고
Worker 이름, 바인딩, 리소스 ID, 라우트, 트리거를 유지하며,
프레임워크를 감지하면 프로젝트 설정을 실행하고 남은 단계를 알려 준다.
코딩 에이전트에게 맡기는 프롬프트도 제공된다.
이 프롬프트는 `cf migrate --dry-run`과 `cf migrate`를 실행하고,
출력의 TODO 주석을 해결하고, `wrangler dev`, `wrangler deploy`,
`wrangler types`를 호출하는 `package.json` 스크립트와 CI 워크플로를
`cf`로 바꾸고, `cf build`와 `cf deploy --dry-run`으로 검증하게 한다.
이와 함께 새 Cloudflare API 문서도
공개되어 모든 엔드포인트 옆에 대응하는 `cf` 명령이 적혀 있다.

## 릴리스 후보에서 올릴 때 바뀐 것

1.0.0-rc.1 이하에서 올리는 경우 호환성이 깨지는 변경이 있다.

| 영역              | 변경                                                                                                                                                                                        |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 계정 불일치 보호  | `CLOUDFLARE_ACCOUNT_ID`가 빌드 산출물의 `accountId`와 다르면 배포 계열 명령이 요청을 보내기 전에 실패한다.                                                                                  |
| `cf migrate`      | 기본이 아닌 Wrangler 설정 경로는 위치 인자 대신 `--wrangler-config <PATH>`로 주고, `--bundler`와 `--no-install`은 제거되었다.                                                               |
| `cf init workers` | 제거되었고 `cf init`을 직접 쓴다.                                                                                                                                                           |
| `cf update`       | `cf self-update`로 이름이 바뀌었고 `cf update`는 숨은 호환 별칭으로 남는다.                                                                                                                 |
| 관측              | `cf o11y telemetry live-tail`과 `heartbeat`가 제거되었고 `cf observability tail`을 쓴다.                                                                                                    |
| API 명령 이름     | 동사와 일괄 작업 규약에 맞춰 호환 별칭 없이 이름이 바뀌었다. 예를 들어 `cf dns records batch`는 `cf dns records bulk-apply`가 되고, `cf hyperdrive update`는 `cf hyperdrive edit`가 되었다. |

초기 베타에서 올리는 경우 최신 Node.js LTS 또는 최신 활성 릴리스,
Vite 기반 프로젝트는 `@cloudflare/vite-plugin` 2.0 이상,
Wrangler로 빌드하는 프로젝트는 Wrangler 4.163.0 이상이 필요하다.

릴리스 후보 이후에는 다음이 더해졌다.
`cf deploy`는 활성 Worker의 트래픽 분할을 100% 롤아웃으로
바꾸기 전에 확인을 요구하며 자동화에서는 `--force`로 건너뛴다.
`cf previews deploy --secrets-file`로 Preview 배포와
함께 시크릿을 올릴 수 있고, 배포 명령은 `--mode`가 없으면
빌드 산출물에 기록된 모드의 `.env.<MODE>` 파일을 읽는다.
`cf durable-objects export`는 SQLite 기반 Durable Object의
데이터베이스를 객체를 깨우지 않고 하나의 SQLite 파일로 내려받는다.
`cf d1 insights`는 인덱스 추천을 가져오고, `cf complete <SHELL> --install`은
셸 자동 완성을 설치하며, `cf feedback send`는 CLI에서 바로 버그를 보고한다.
`cf`는 GitHub Copilot CLI, Google Antigravity, Kiro, Junie, Goose, Cline 같은
코딩 에이전트와 `AI_AGENT`를 설정하는 하네스(harness)를 자동으로 감지한다.

## 함정

호환 별칭 없이 이름이 바뀐 API 명령은 기존 스크립트를 조용히 깨뜨린다.
`cf vectorize insert`처럼 하위 그룹이 생긴 이름은
단순 치환으로 옮길 수 없으므로 스크립트를 전부 검색해야 한다.

`CLOUDFLARE_ACCOUNT_ID` 환경 변수가 CI에 남아 있고
빌드 산출물의 계정과 다르면 배포가 시작되기 전에 실패한다.
환경 변수를 지우거나 맞추거나 `cloudflare.config.ts`의
`accountId`를 고쳐 다시 빌드해야 한다.

마이그레이션하지 않은 Wrangler 설정 파일이 있는데 마이그레이션이 실행되지 않으면
`cf init .`, `cf dev`, `cf build`, `cf deploy`는 파일을 바꾸지 않고 멈춘다.
정적 배포 `cf deploy ./dist`는 `.assetsignore`가 없으면 기본 규칙을
적용해 `package.json`과 `tsconfig.json` 같은 프로젝트 파일을 올리지 않는다.

## 체크리스트

- 설치된 `cf`가 1.0이고 릴리스 후보는 갱신했는지
- Node.js, vite-plugin 2.0, Wrangler 4.163.0 요구 조건을 만족하는지
- `cf migrate --dry-run` 출력과 TODO 주석을 검토했는지
- 스크립트와 CI의 `wrangler` 호출이 `cf`로 바뀌었는지
- 이름이 바뀌거나 제거된 명령을 쓰는 스크립트가 없는지
- CI의 `CLOUDFLARE_ACCOUNT_ID`가 빌드 산출물의 계정과 일치하는지
- 자동화에서 100% 롤아웃 확인 프롬프트에 `--force`가 필요한지

## 비평

### 정식 출시와 호환성 변경이 함께 온다

정식 출시 공지가 호환 별칭 없이 이름이 바뀐 여러 API 명령을 한꺼번에 나열한다.
2,900개가 넘는 명령을 API 스키마에서 생성한다는 방식은 일관성을 주는 대신,
일관성을 맞추려는 개편이 이름 변경으로 나타난다는 것을 보여 준다.
1.0이 안정성의 약속이라면 이 규모의 이름 변경이 정식 출시 직전에
이루어진 것이 앞으로의 변경 빈도에 대한 단서가 된다.

### 기본 CLI라는 위치와 Wrangler 의존이 공존한다

공지는 `cf`가 모든 프로젝트의 권장 기본 CLI라고 하면서,
Wrangler로 빌드하는 프로젝트는 Wrangler 4.163.0 이상이 필요하고
Vite가 아닌 기존 Worker는 Wrangler의 번들러로 빌드한다고 적는다.
전환 기간 동안 두 도구가 함께 쓰이므로,
어느 도구가 최종 기준인지가 프로젝트마다 다를 수 있다.

skrebbel은 Cloudflare에 이미 Wrangler라는 CLI가 있다고 알고
있었고, 이 도구가 Wrangler를 완전히 대체하는지,
왜 Wrangler의 갱신이 아닌지 이해하기 어렵다고 했다.
이름을 새로 지은 발표가 마이그레이션 항목에서만 기존 이름을
언급하는 모습이 Google이 새 메일 서비스를 발표하며
Gmail은 이전 절에서만 거론하는 것 같다는 비유도 들었다.[^skrebbel]
ascorbic은 이것이 더 많은 일을 하는 대체재라고 답했다.[^ascorbic]
nikolay는 TypeScript로 만든 이 CLI가 Wrangler가 하는 모든 것을
지원하지는 않는다고 반박했다.[^nikolay]
공지가 권장 기본 CLI라고 하면서 대체 범위와
시점을 명시하지 않은 것이 이런 혼란의 배경이다.

### 속도 수치가 제3자의 자체 벤치마크다

Rolldown이 Rollup보다 10~30배 빠르다는 수치는 Rolldown 쪽의 벤치마크를 가리킨다.
`cf`로 옮겼을 때 빌드와 배포 시간이 얼마나 줄어드는지는 공지에 없다.

### 설치 방식과 런타임 지원 범위

katspaugh는 `npm install -g`를 그대로 안내하는 방식을 비판했다.
수백 개의 낯선 의존성 그래프가 SSH 키와 쿠키, 브라우저 세션, 문서를 가진 같은
사용자 권한으로 실행되므로 샌드박스에서 설치해야 한다는 것이다.[^katspaugh]
newman314는 bun으로 실행하면 `cf migrate`가 되지 않는다고
보고했고,[^newman314] 제품 담당자 MattieTK는 bun은 지원 대상이 아니며
bun과 Node 앱의 호환 문제는 bun 쪽의 문제라고 답했다.[^MattieTK]
공지가 요구하는 런타임은 Node.js의 LTS 또는
최신 활성 릴리스이므로 이 답변은 공지의 요구 사항과 일치한다.

---

[^simonw]: <https://news.ycombinator.com/item?id=50816592>

[^skrebbel]: <https://news.ycombinator.com/item?id=50820101>

[^ascorbic]: <https://news.ycombinator.com/item?id=50821261>

[^nikolay]: <https://news.ycombinator.com/item?id=50817492>

[^katspaugh]: <https://news.ycombinator.com/item?id=50822301>

[^newman314]: <https://news.ycombinator.com/item?id=50816754>

[^MattieTK]: <https://news.ycombinator.com/item?id=50817262>
