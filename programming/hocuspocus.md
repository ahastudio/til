# Hocuspocus

<https://tiptap.dev/docs/hocuspocus/getting-started/overview>

<https://github.com/ueberdosis/hocuspocus>

HN 토론: <https://news.ycombinator.com/item?id=48208834> (38점, 8개 댓글)

## 소개

Hocuspocus는 여러 사람이 같은 문서를 동시에
편집하는 기능을 위한 WebSocket 서버다.
[Tiptap](tiptap.md)을 만드는 팀이 개발하며 MIT 라이선스로 공개되어 있다.
변경을 합치는 일은 CRDT(Conflict-free
Replicated Data Type) 라이브러리인 Yjs가 맡는다.
Hocuspocus는 그 주위의 일, 곧 연결과 인증과
저장과 여러 서버 사이의 동기화를 맡는다.

Tiptap 전용은 아니다.
Yjs를 쓰는 클라이언트라면 Slate, Quill, Monaco,
ProseMirror도 연결할 수 있고, 글이 아닌 구조화된 데이터도 동기화할 수 있다.
2026년 5월 8일에 안정판이 된 4.0부터는 Node.js 외에 Bun,
Deno, Cloudflare Workers에서도 실행된다.[^v4]

## 구성 요소

협업 편집기 하나가 동작하려면 네 레이어가 필요하다.

| 레이어        | 패키지                    | 맡은 일                                         |
| ------------- | ------------------------- | ----------------------------------------------- |
| 편집기와 연결 | `@tiptap/y-tiptap`        | 편집기의 상태와 Yjs 데이터를 서로 옮긴다        |
| 브라우저      | `@hocuspocus/provider`    | 서버에 연결하고 변경과 커서 위치를 주고받는다   |
| 서버          | `@hocuspocus/server`      | 문서를 메모리에 열고 변경을 모두에게 전달한다   |
| 서버의 확장   | `@hocuspocus/extension-*` | 저장, Redis 동기화, 접속 제한, webhook을 더한다 |

서버와 브라우저와 확장 패키지는 저장소 하나에서 함께 개발된다.[^deepwiki]

y-tiptap은 Yjs 진영의 y-prosemirror를 Tiptap에 맞게 fork한 것이다.
Tiptap에만 필요한 변경이라 원래 프로젝트에
넣기 어렵거나 그쪽 관리자의 부담이 될 것들을 담았다고 한다.
지금은 별도 저장소를 떠나 Tiptap 저장소의
`packages/y-tiptap`에서 개발된다.[^y-tiptap]
실행 취소의 범위도 이 레이어가 정한다.
각 사용자는 자기가 한 변경만 되돌리고, 다른 사람이 쓴 글은 되돌리지 않는다.

공식 확장은 일곱 가지다.[^dw-extensions]

| 확장     | 맡은 일                                                  |
| -------- | -------------------------------------------------------- |
| Database | 어떤 저장소든 함수 두 개로 연결한다                      |
| SQLite   | 파일 하나에 저장한다. Database 확장을 물려받는다         |
| S3       | S3나 MinIO, R2 같은 호환 저장소에 `.bin` 파일로 저장한다 |
| Redis    | 여러 서버 사이에서 변경과 awareness를 주고받는다         |
| Webhook  | 변경과 접속을 서명한 HTTP 요청으로 외부에 알린다         |
| Throttle | IP마다 접속 횟수를 제한한다                              |
| Logger   | 서버에서 일어난 일을 기록한다                            |

## 시작하기

편집기를 붙이기 전에 서버만 띄워 보려면 명령 하나로 충분하다.

```bash
npx @hocuspocus/cli --port 1234 --sqlite ./hocuspocus.sqlite
```

`--sqlite` 뒤의 파일 경로가 중요하다.
경로 없이 `--sqlite`만 쓰면 기본값이 `:memory:`라서
서버를 다시 시작할 때 문서가 모두 사라진다.[^dw-cli][^cli-source]
서버를 코드로 만들 때는 확장을 배열에 넣는다.
다음은 PostgreSQL에 저장하는 예다.

```ts
import { Server } from "@hocuspocus/server";
import { Database } from "@hocuspocus/extension-database";
import { Pool } from "pg";

const pool = new Pool();

const server = new Server({
  port: 1234,
  async onAuthenticate({ token, documentName }) {
    const user = await verify(token, documentName);
    if (!user) throw new Error("Not authorized");
    return { user };
  },
  extensions: [
    new Database({
      fetch: async ({ documentName }) => {
        const { rows } = await pool.query(
          "SELECT data FROM documents WHERE name = $1",
          [documentName],
        );
        return rows[0]?.data ?? null;
      },
      store: async ({ documentName, state }) => {
        await pool.query(
          `INSERT INTO documents (name, data) VALUES ($1, $2)
           ON CONFLICT (name) DO UPDATE SET data = EXCLUDED.data`,
          [documentName, state],
        );
      },
    }),
  ],
});

server.listen();
```

`verify`는 애플리케이션이 준비할 함수이고, `data` 열은 `bytea`로 만든다.
브라우저에서는 같은 문서 이름으로 연결한다.

```ts
import { HocuspocusProvider } from "@hocuspocus/provider";

const provider = new HocuspocusProvider({
  url: "ws://127.0.0.1:1234",
  name: "page.140",
  token,
});
```

문서 이름은 아무 문자열이나 쓸 수 있다.
공식 문서는 `page.140`처럼 종류와 번호를 함께 적어 서버가
권한을 확인할 때 나누어 쓰기를 권한다.
Tiptap에는 `provider.document`를 Collaboration 확장에
넘기고, 기본 실행 취소 기능은 끈다.

## 연결과 재접속

서버는 연결을 두 단계로 나눈다.
`ClientConnection`은 실제 WebSocket 하나이고,
`Connection`은 그 안에서 문서 하나를 여는 논리적인 연결이다.
그래서 WebSocket 하나로 여러 문서를 열 수 있고, 한 문서의 인증이
실패해도 다른 문서의 연결은 유지된다.[^dw-connection][^dw-hooks]
서버 코드가 WebSocket 없이 문서를 고칠 때는 `DirectConnection`을 쓴다.

브라우저의 provider는 연결이 끊기면 스스로 다시 연결한다.
첫 간격은 1초이고 실패할 때마다 두 배로 늘어 최대 30초가 된다.
간격에 무작위 값을 섞는 jitter가 기본으로 켜져 있어,
서버가 다시 시작될 때 모든 사용자가 같은 순간에 몰리지 않는다.[^dw-provider]

30초 동안 아무 메시지도 받지 못하면 연결이 끊긴 것으로 보고 다시 연결한다.
awareness는 이 시간 안에 신호를 주고받는 역할도 한다.
커서 표시가 필요 없다고 awareness를 끄면 다른 메시지가
그 사이에 오도록 해야 한다.[^dw-awareness]

서버가 아직 확인해 주지 않은 변경의 수는 `unsyncedChanges`로 알 수 있다.
화면에 “저장 중”을 표시할 때 쓰기 좋은 값이지만,
서버가 받았다는 뜻이지 데이터베이스에 저장했다는 뜻은 아니다.[^dw-provider-core]

## 문서의 수명

첫 사용자가 연결하면 서버는 `onLoadDocument`를 불러 저장된 문서를 메모리에 연다.
뒤이어 연결한 사람들은 메모리에 있는 같은 문서를 쓴다.
변경이 생기면 `onChange`가 바로 불리고,
`onStoreDocument`는 debounce를 거쳐 불린다.

기본값은 마지막 변경 뒤 2초다.
쉬지 않고 입력하더라도 최대 10초 안에는 한 번 저장한다.[^config]
마지막 사용자가 나가면 남은 저장을 곧바로 실행하고 문서를 메모리에서 내린다.

hook은 확장의 `priority`가 높은 것부터 차례로 실행된다.
기본값은 100이고, 서버 설정에 직접 적은 hook은 맨 뒤에 붙는다.
한 hook이 오류를 던지면 뒤의 hook은 실행되지 않으며, 오류로 기록하지 않고
멈추려면 `SkipFurtherHooksError`를 던진다.[^dw-hooks]

저장이 실패하면 문서를 메모리에서 내리지 않는다.
데이터를 잃지 않으려는 설계다.
소스 코드에서는 실패한 저장을 따로 기록해 두었다가
다음 변경 때나 서버가 종료될 때 다시 시도한다.[^core]

## Database 확장

[Database 확장](https://tiptap.dev/docs/hocuspocus/server/extensions/database)은
함수 두 개로 어떤 저장소든 연결한다.
`fetch`는 저장된 `Uint8Array`를 돌려주고,
`store`는 `state`로 받은 바이너리를 저장한다.
실제 코드도 짧아서, 불러온 바이너리를 문서에 적용하고
문서 전체를 다시 바이너리로 만드는 것이 거의 전부다.[^db-source]

지켜야 할 규칙은 하나다.
`fetch`는 `store`가 받은 바이너리를 그대로 돌려주어야 한다.
JSON으로 저장했다가 열 때마다 새 Yjs 문서를
만들면 같은 글이라도 다른 이력을 가진 문서가 된다.
Yjs는 둘을 별개의 입력으로 보고 합치므로 내용이 두 번 나타난다.[^persistence]
처음 한 번 기존 글을 옮길 때만 변환기를 쓴다.

## 여러 서버로 늘리기

연결이 많거나 서버 한 대가 멈춰도 서비스를 이어 가야 한다면 Redis 확장을 쓴다.
각 서버가 받은 변경과 awareness를 Redis로 주고받아,
어느 서버에 연결한 사람이든 같은 문서를 본다.
Redis는 전달만 하고 저장하지 않으므로 Database 확장은 그대로 필요하다.

저장은 한 서버만 하도록 Redis 잠금을 쓴다.
이 확장의 priority는 1000이라서 저장 확장보다 먼저 실행된다.
잠금을 얻지 못한 서버는 다시 시도하지 않고 이번 저장을 건너뛴다.
다른 서버가 같은 내용을 저장하고 있다고 보기 때문이다.[^dw-redis][^redis-source]

여기에는 중요한 단서가 붙어 있다.
모든 메시지를 모든 서버가 처리하므로,
CPU 부하를 줄이려는 목적이라면 Redis로 연결하지 말라고 한다.[^redis]
CPU나 메모리가 부족할 때의 권장 방법은 서로 독립된 서버를 여러 대 두고
문서 이름으로 사용자를 나누는 것이다.[^scalability]

## 분석

### Yjs와 Hocuspocus의 역할 분담

Yjs는 변경이 어떤 순서로 도착해도 같은 결과에 이르게 한다.
그 약속은 문서의 사본들 사이에서만 성립한다.
누가 들어올 수 있는지, 언제 저장하는지,
사용자가 모두 나간 뒤 문서를 어떻게 하는지는 답하지 않는다.

Hocuspocus의 구조는 이 빈 곳을 hook으로 채우는 방식이다.
인증, 불러오기, 저장, 연결 종료가 모두 hook이고,
공식 확장도 같은 hook 위에 만들어졌다.
직접 만드는 기능과 공식 기능이 같은 자리를
쓴다는 점이 이 서버를 기존 애플리케이션에 붙이기 쉽게 한다.

### 메모리에 있는 원본

편집이 이어지는 동안 가장 최신인 문서는
데이터베이스가 아니라 서버의 메모리에 있다.
데이터베이스는 몇 초 늦은 사본이다.
저장에 실패한 문서를 메모리에 붙잡아 두고,
종료할 때 밀린 저장을 먼저 끝내는 코드가 이 관계를 보여 준다.

이 선택 덕분에 글자 하나마다 데이터베이스에 쓰지 않아도 된다.
대신 서버는 언제든 바꿔 끼울 수 있는 웹 서버보다 상태를 가진 서버에 가깝다.
배포할 때 프로세스를 갑자기 끝내지 않고 종료 신호를 처리하게 해야 하는 이유다.

### 4.0에서 바뀐 순서 보장

4.0은 연결마다 큐를 두어 변경을 도착한 순서대로 처리한다.
이전에는 비동기 hook이 끼어들면 부하가
높을 때 순서가 바뀔 수 있었다고 한다.[^v4]
브라우저와 서버의 통신 형식은 3.x와 4.x가 서로 호환되어 한쪽씩 올릴 수 있다.

서버 코드에는 고칠 곳이 있다.
Node.js 22 이상이 필요하고, 요청 헤더는 `requestHeaders.get()`으로 읽어야 한다.
`onStoreDocument`의 `context`는 `lastContext`로 바뀌었다.[^upgrade]
저장이 특정 사용자 한 명의 행동이 아니라는 사실이 이름에 드러난 셈이다.

## 비평

### 확장성 안내의 분량

규모를 늘리는 방법은 처음 도입할 때 가장 궁금한 부분이다.
그런데 해당 안내서는 몇 문장으로 끝나며 마지막에 `TODO`가 남아 있다.
문서 이름으로 사용자를 나누는 방법과
서버가 바뀔 때의 처리는 도입하는 쪽이 설계해야 한다.

사용 사례가 짐작에 도움을 준다.
Philip Isik은 서버 한 대가 동시 연결 2만 5천 개 이상을
처리한다고 했다.[^philipisik]
폼 편집기를 운영하는 youngbum은 vCPU 1개와
메모리 1GB로 약 3천 명을 동기화했다고 전했다.[^youngbum]
두 수치 모두 문서의 크기와 편집 빈도는 함께 밝히지 않았다.

### 메모리와 오래된 문서

curtisblaine은 많은 사용자가 많은 문서를 동시에 열면 모두 메모리에
올려야 한다는 점과, 큰 문서를 정리할 때 CPU 부하를
예측하기 어렵다는 점을 물었다.[^curtisblaine]
답변은 글 위주의 문서에서는 문제가 없었다는 경험이었다.[^philipisik]
키와 값이 계속 바뀌는 데이터라면 같은 결과를
기대하기 전에 자기 데이터로 재 볼 필요가 있다.

### CRDT가 필요한지에 대한 반론

Moment 팀은 중앙 서버가 있는 편집기라면 Yjs가 필요하지 않다고 주장한다.
서버가 변경의 순서를 정하고 뒤처진 클라이언트가 자기 변경을 다시 맞추는
방식이 더 단순하며, 스키마 검사와 세밀한 권한도 다루기 쉽다는 것이다.[^moment]

이 지적은 Hocuspocus에도 관련이 있다.
읽기 전용 연결은 설정 하나로 만들 수 있지만, 댓글만 달 수 있는
사용자처럼 변경의 내용을 따져야 하는 권한은 직접 판별해야 한다.
오프라인 편집이 중요하지 않은 제품이라면 비교해 볼 만한 대안이다.
반대로 Tiptap을 이미 쓰고 있다면 확장 하나로 연결된다는 편리함이 크다.

### 인증 전 단계의 취약점

2026년 9월 21일에 심각도가 높은 보안 권고 두 건이 공개되었다.
하나는 4.2.0 이하에서 인증하지 않은 클라이언트가 메시지를
끝없이 쌓아 서버의 메모리를 소진시킬 수 있는 문제다.[^ghsa-queue]
다른 하나는 읽기 전용 사용자도 같은 문서의 모든 사람에게
임의의 알림 메시지를 보낼 수 있는 문제로, 4.1.1에서 고쳐졌다.[^ghsa-stateless]

지금은 인증 전에 쌓을 수 있는 크기와 메시지 수에 기본 한도가 있다.
오래된 판을 운영한다면 올릴 이유가 분명하다.
stateless 메시지를 화면에 보여 주는 제품은 그 내용이
서버에서 온 것이라고 가정하지 않는 편이 안전하다.

### 접속 제한의 기본값

Throttle 확장은 한 IP에서 1분에 15번 넘게 접속하면
5분 동안 막는다.[^dw-throttle]
사무실이나 학교에서는 여러 사람이 IP 하나를 함께 쓴다.
서버를 다시 시작한 직후 20명이 동시에 돌아오면,
공격이 아닌데도 그 사무실 전체가 5분 동안 편집하지 못할 수 있다.

IP를 읽는 방식도 살펴야 한다.
기본 코드는 `x-real-ip`와 `x-forwarded-for` 헤더를
그대로 믿는다.[^throttle-source]
앞단의 reverse proxy가 이 헤더를 새로 써 주지 않으면
접속하는 쪽이 값을 꾸밀 수 있다.
제한값은 한 IP 뒤에 있을 사람 수에 맞춰 올리고,
사용자별 제한은 인증 단계에서 따로 두는 편이 맞다.

## 인사이트

### 저장 함수가 돌려주는 약속

`store`가 끝났다는 신호는 서버에게 이제 메모리에서 지워도 된다는 뜻이다.
쿼리를 보내기만 하고 기다리지 않으면,
데이터베이스가 오류를 내도 서버는 성공으로 안다.
저장 실패에 대비한 보호 장치가 있어도 작동할 기회가 없다.

공식 문서의 SQLite 예제가 바로 이 모양이다.
`store` 안에서 `run`의 완료를 기다리지 않는다.
예제를 자기 데이터베이스로 옮길 때 `await`를 붙이고,
일부러 연결을 끊어 저장이 실패했을 때 로그에 오류가 남는지 확인하면 된다.
협업 편집에서 가장 비싼 버그는 화면에는
멀쩡하게 보이다가 모두가 나간 뒤 사라지는 글이다.

### 합쳐지는 메모리와 덮어쓰는 데이터베이스

CRDT를 쓰면 충돌이 없다는 말은 메모리 안에서만 맞다.
Database 확장은 문서 전체를 한 행에 덮어쓴다.
Redis 없이 서버 두 대가 같은 문서를 열면 각자의 메모리에서는 잘 합쳐지고,
데이터베이스에는 나중에 저장한 쪽만 남는다.

이 상황은 서버를 일부러 늘릴 때만 생기지 않는다.
무중단 배포에서 옛 서버와 새 서버가 잠시 함께 떠 있을 때도 같은 일이 벌어진다.
한 문서는 한 서버에만 가게 하거나, 겹치는 시간 동안 Redis로 이어 두어야 한다.
더 튼튼하게 하려면 저장하기 전에 기존 바이너리를
읽어 한 트랜잭션 안에서 합친 다음 쓴다.
Yjs의 성질을 데이터베이스까지 넓히는 방법이다.

### 가용성과 처리량의 구분

서버를 늘린다는 말에는 두 가지 목적이 섞여 있다.
한 대가 멈춰도 계속 쓰고 싶은 것과, 더 많은 일을 하고 싶은 것이다.
Redis 확장은 앞의 것을 준다.
모든 서버가 모든 변경을 처리하므로 뒤의 것은 주지 않는다.

처리량은 나누어야 늘어난다.
협업 편집은 나누기 좋은 문제다.
서로 다른 문서는 주고받을 것이 없기 때문이다.
문서 이름을 기준으로 서버를 정할 수 있게 연결 주소에 문서나 작업 공간의
식별자를 처음부터 넣어 두면, 나중에 나눌 때 클라이언트를 고치지 않아도 된다.
연결 하나로 여러 문서를 여는 기능을 쓰면 이 구분이 어려워지므로,
함께 여는 문서들은 같은 작업 공간으로 묶는 것이 좋다.

### 바이너리 원본과 읽기용 사본

바이너리로 저장한 문서는 SQL로 검색하거나 목록에 미리 보여 줄 수 없다.
그렇다고 JSON을 원본으로 삼으면 내용이 중복된다.
답은 둘 다 저장하되 역할을 나누는 것이다.
바이너리는 다시 편집하기 위한 원본이고,
JSON과 본문 텍스트는 언제든 다시 만들 수 있는 사본이다.

사본은 `store`에서 함께 쓰면 된다.
Webhook 확장도 변경된 문서를 JSON으로 보내 주지만, 전송에 실패하면
로그만 남기고 다시 보내지 않는다.[^dw-webhook][^webhook-source]
검색 색인처럼 빠지면 안 되는 사본은 webhook에만 맡기지 않는 것이 좋다.

본문 텍스트 열이 생기면 PostgreSQL의
[pg_bigm](../postgresql/pg-bigm.md) 같은 색인으로 한국어 검색도 붙일 수 있다.
사본을 고쳐도 원본은 바뀌지 않는다는 규칙만은 팀이 함께 알고 있어야 한다.
관리자 화면에서 텍스트 열을 직접 고치는 순간 두 저장본은 다른 문서가 된다.

### 배포되는 동안의 옛 편집기

Tiptap은 자기 스키마에 없는 노드를 지운다.
새 버전에서 할 일 목록 기능을 추가하면, 새 화면을 쓰는 사람이 넣은
목록을 옛 화면이 지우고 그 삭제가 모두에게 전달될 수 있다.
공식 안내서도 이 문제를 함정으로 설명한다.[^guide]

협업 편집기에서 스키마는 화면의 설정이
아니라 여러 버전이 함께 쓰는 통신 규약이다.
데이터베이스를 바꿀 때처럼 두 번에 나누어 배포하면 된다.
먼저 새 노드를 이해하지만 만들 수는 없는 버전을 내보내고,
옛 탭이 거의 사라진 뒤 만드는 버튼을 켠다.
연결할 때 스키마 버전을 함께 보내 오래된 클라이언트를
읽기 전용으로 바꾸면 남은 탭도 안전해진다.

### 에이전트라는 공동 편집자

Tiptap은 사람과 AI 에이전트가 같은 문서를
고치는 일에 CRDT가 잘 맞는다고 소개한다.[^v4]
잠그지 않아도 두 입력이 합쳐지기 때문이다.
다만 합쳐진다는 것은 글자가 사라지지 않는다는 뜻이지,
문장이 자연스럽다는 뜻은 아니다.
사람이 고치는 문단을 에이전트가 통째로 다시 쓰면 둘 다 남아 어색한 글이 된다.

에이전트에게는 문서 전체를 바꾸는 권한보다 작은 단위의 수정을 맡기는 편이 낫다.
서버의 `DirectConnection`으로 쓰게 하면 변경의 출처가 사용자 연결과 구분된다.
4.0부터 모든 변경에는 사용자 연결,
Redis, 서버 내부 가운데 어디서 왔는지가 붙는다.[^dw-concepts]
출처를 구분해 두면 에이전트가 한 일만 골라 보여
주거나 되돌리는 기능을 나중에 만들 수 있다.

[^v4]: Tiptap, [Hocuspocus 4 stable release](https://tiptap.dev/blog/release-notes/hocuspocus-4-stable-release), 2026-05-08

[^y-tiptap]: GitHub, [ueberdosis/y-tiptap](https://github.com/ueberdosis/y-tiptap)

[^config]: Tiptap, [Configure Hocuspocus Server](https://tiptap.dev/docs/hocuspocus/server/configuration)

[^core]: GitHub, [Hocuspocus.ts](https://github.com/ueberdosis/hocuspocus/blob/main/packages/server/src/Hocuspocus.ts)

[^db-source]: GitHub, [Database.ts](https://github.com/ueberdosis/hocuspocus/blob/main/packages/extension-database/src/Database.ts)

[^persistence]: Tiptap, [Persistence](https://tiptap.dev/docs/hocuspocus/guides/persistence)

[^redis]: Tiptap, [Redis](https://tiptap.dev/docs/hocuspocus/server/extensions/redis)

[^scalability]: Tiptap, [Scalability](https://tiptap.dev/docs/hocuspocus/guides/scalability)

[^upgrade]: Tiptap, [Upgrade Guide](https://tiptap.dev/docs/hocuspocus/getting-started/upgrade)

[^guide]: Tiptap, [Collaborative editing](https://tiptap.dev/docs/hocuspocus/guides/collaborative-editing)

[^moment]: Moment, [Lies I was Told About Collaborative Editing, Part 2: Why we don't use Yjs](https://www.moment.dev/blog/lies-i-was-told-pt-2)

[^ghsa-queue]: GitHub, [Unbounded Pre-Authentication WebSocket Message Queue DoS in @hocuspocus/server](https://github.com/ueberdosis/hocuspocus/security/advisories/GHSA-xwhh-v746-pj9m), 2026-09-21

[^ghsa-stateless]: GitHub, [BroadcastStateless opcode is reachable from authenticated clients](https://github.com/ueberdosis/hocuspocus/security/advisories/GHSA-8v8m-xjrm-95h6), 2026-09-21

[^philipisik]: <https://news.ycombinator.com/item?id=48219077>

[^youngbum]: <https://news.ycombinator.com/item?id=48216483>

[^curtisblaine]: <https://news.ycombinator.com/item?id=48211735>

[^deepwiki]: DeepWiki, [ueberdosis/hocuspocus](https://deepwiki.com/ueberdosis/hocuspocus)

[^dw-extensions]: DeepWiki, [Extensions](https://deepwiki.com/ueberdosis/hocuspocus/5-extensions)

[^dw-cli]: DeepWiki, [CLI Usage](https://deepwiki.com/ueberdosis/hocuspocus/6.1-cli-usage)

[^dw-connection]: DeepWiki, [Connection Management](https://deepwiki.com/ueberdosis/hocuspocus/2.5-connection-management)

[^dw-hooks]: DeepWiki, [Lifecycle Hooks](https://deepwiki.com/ueberdosis/hocuspocus/2.3-lifecycle-hooks)

[^dw-provider]: DeepWiki, [Configuration](https://deepwiki.com/ueberdosis/hocuspocus/3.2-configuration)

[^dw-provider-core]: DeepWiki, [Core Components](https://deepwiki.com/ueberdosis/hocuspocus/3.1-core-components)

[^dw-awareness]: DeepWiki, [Awareness Management](https://deepwiki.com/ueberdosis/hocuspocus/3.4-awareness-management)

[^dw-redis]: DeepWiki, [Redis Extension](https://deepwiki.com/ueberdosis/hocuspocus/5.2-redis-extension)

[^dw-throttle]: DeepWiki, [Throttle Extension](https://deepwiki.com/ueberdosis/hocuspocus/5.5-throttle-extension)

[^dw-webhook]: DeepWiki, [Webhook Extension](https://deepwiki.com/ueberdosis/hocuspocus/5.4-webhook-extension)

[^dw-concepts]: DeepWiki, [Key Concepts](https://deepwiki.com/ueberdosis/hocuspocus/1.2-key-concepts)

[^cli-source]: GitHub, [index.js](https://github.com/ueberdosis/hocuspocus/blob/main/packages/cli/src/index.js)

[^redis-source]: GitHub, [Redis.ts](https://github.com/ueberdosis/hocuspocus/blob/main/packages/extension-redis/src/Redis.ts)

[^throttle-source]: GitHub, [index.ts](https://github.com/ueberdosis/hocuspocus/blob/main/packages/extension-throttle/src/index.ts)

[^webhook-source]: GitHub, [index.ts](https://github.com/ueberdosis/hocuspocus/blob/main/packages/extension-webhook/src/index.ts)
