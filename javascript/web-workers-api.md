# Web Workers API

<https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API>

## 목차

- [소개](#소개)
- [Web Worker의 종류](#web-worker의-종류)
  - [개요가 나열하는 인터페이스](#개요가-나열하는-인터페이스)
- [동작 방식](#동작-방식)
- [워커 만들기](#워커-만들기)
  - [생성자와 옵션](#생성자와-옵션)
  - [클래식 워커와 모듈 워커](#클래식-워커와-모듈-워커)
  - [blob과 data URL](#blob과-data-url)
  - [번들러와 경로](#번들러와-경로)
  - [보안: 사용자가 준 URL](#보안-사용자가-준-url)
- [시작하기](#시작하기)
  - [지원 검사](#지원-검사)
  - [메시지 핸들러의 위치](#메시지-핸들러의-위치)
  - [postMessage의 형태](#postmessage의-형태)
  - [종료와 오류](#종료와-오류)
  - [스크립트 불러오기](#스크립트-불러오기)
- [워커 안에서 쓸 수 있는 것](#워커-안에서-쓸-수-있는-것)
  - [함수](#함수)
  - [Web API](#web-api)
- [데이터 전달](#데이터-전달)
  - [구조화 복제](#구조화-복제)
  - [소유권 넘기기](#소유권-넘기기)
  - [메모리 공유](#메모리-공유)
  - [메시지를 분류하는 패턴](#메시지를-분류하는-패턴)
- [실전 예](#실전-예)
  - [배경에서 계산하기](#배경에서-계산하기)
  - [여러 워커로 나누기](#여러-워커로-나누기)
  - [문서 안에 워커를 넣기](#문서-안에-워커를-넣기)
- [shared worker](#shared-worker)
  - [같은 워커의 재사용](#같은-워커의-재사용)
  - [수명](#수명)
  - [쿠키 옵션](#쿠키-옵션)
- [보안과 디버깅](#보안과-디버깅)
- [비평](#비평)
  - [스레드 안전성 설명은 `SharedArrayBuffer` 앞에서 조건부가 된다](#스레드-안전성-설명은-sharedarraybuffer-앞에서-조건부가-된다)
  - [비용을 가늠할 수치가 없다](#비용을-가늠할-수치가-없다)
  - [워커 풀과 스케줄링은 API 밖에 있다](#워커-풀과-스케줄링은-api-밖에-있다)
  - [한 문서에 서로 다른 목적의 워커가 함께 놓인다](#한-문서에-서로-다른-목적의-워커가-함께-놓인다)
  - [같은 `Worker` 문서 안에서도 서술이 갈린다](#같은-worker-문서-안에서도-서술이-갈린다)
- [체크리스트](#체크리스트)
- [기억할 원칙](#기억할-원칙)
  - [워커와의 경계는 메시지로만 넘나든다](#워커와의-경계는-메시지로만-넘나든다)
  - [복사 비용이 큰 데이터는 소유권을 넘긴다](#복사-비용이-큰-데이터는-소유권을-넘긴다)
  - [워커 스크립트의 출처가 곧 신뢰의 경계다](#워커-스크립트의-출처가-곧-신뢰의-경계다)

## 소개

Web Worker(Web Workers API)는 웹 애플리케이션의 메인 실행 스레드와
분리된 백그라운드 스레드에서 스크립트를 돌리는 브라우저 API다.
MDN은 오래 걸리는 처리를 별도 스레드에서 하게 해 주로 UI를 맡는
메인 스레드(main thread)가 막히거나 느려지지 않게 하는 것이 장점이라고 설명한다.
Web Worker는 `Worker()` 같은 생성자로 만든 객체이며,
지정한 JavaScript 파일이 그 스레드에서 실행된다.
워커는 `fetch()`나 `XMLHttpRequest`로 네트워크 요청도 보낼 수 있다.[^overview]
`Worker()` 생성자와 `postMessage()`는 Baseline에서 널리 쓸 수 있는 기능으로,
2015년 7월부터 여러 브라우저에서 쓸 수 있다.[^ctor][^post]

이 문서는 MDN의 개요 문서를 기준으로 하고,
코드와 세부 동작은 같은 API 묶음의 가이드인 Using Web Workers로 보충한다.
생성자의 옵션과 예외는 `Worker()`와 `SharedWorker()` 문서로,
복제할 수 있는 값은 structured clone 문서로, 워커 안에서 쓸 수 있는
API는 Functions and classes available to Web Workers로 보충한다.
개요 문서의 마지막 수정일은 2025년 4월 3일이다.
같은 출처의 탭과 워커가 자원을 두고 부딪치지 않게 조율하는 일은
[Web Locks API](web-locks-api.md) 문서에서 따로 다룬다.

## Web Worker의 종류

MDN 개요는 워커를 세 종류로 나눈다.

| 종류             | 누가 쓰는가                             | 전역 객체                    | 통신 방식                     |
| ---------------- | --------------------------------------- | ---------------------------- | ----------------------------- |
| dedicated worker | 만든 스크립트 하나                      | `DedicatedWorkerGlobalScope` | `postMessage()` 직접 호출     |
| shared worker    | 같은 출처의 여러 창·iframe·워커         | `SharedWorkerGlobalScope`    | 포트를 거친 메시지            |
| 서비스 워커      | 웹 앱과 브라우저·네트워크 사이의 프록시 | `ServiceWorkerGlobalScope`   | 오프라인 지원과 요청 가로채기 |

서비스 워커는 오프라인 경험, 네트워크 요청 가로채기, 푸시 알림과
백그라운드 동기화 접근을 위한 것이라 계산을 분리하려는 용도와 목적이 다르다.
서비스 워커의 쓰임과 한계는
[서비스 워커를 쓰지 않는 이유 문서](../frontend/why-not-service-workers.md)에
정리해 두었다.
메인 스레드가 왜 비싼 자원인지는
[브라우저의 메인 스레드는 비싸다](../frontend/main-thread-is-expensive.md)에서
다룬다.

Using Web Workers는 이 밖에 Audio Worklet을 다른 종류로 든다.
Audio Worklet은 워커의 가벼운 형태인 worklet 컨텍스트에서
스크립트로 직접 오디오를 처리하게 해 준다.[^using]
세 종류의 전역 객체는 모두 `WorkerGlobalScope`에서 갈라져 나온다.
`Window`는 워커에서 직접 쓸 수 없지만
같은 메서드 다수가 `WindowOrWorkerGlobalScope` 믹스인에
정의되어 있어 워커의 전역에도 있다.[^overview]

### 개요가 나열하는 인터페이스

| 인터페이스                   | 역할                                                 |
| ---------------------------- | ---------------------------------------------------- |
| `Worker`                     | 돌고 있는 워커 스레드를 나타내며 메시지를 보낸다     |
| `SharedWorker`               | 여러 브라우징 컨텍스트나 다른 워커가 쓸 수 있는 워커 |
| `WorkerGlobalScope`          | 모든 워커의 공통 스코프로 `Window`가 하는 일을 한다  |
| `DedicatedWorkerGlobalScope` | dedicated worker의 스코프                            |
| `SharedWorkerGlobalScope`    | shared worker의 스코프                               |
| `WorkerLocation`             | 워커가 실행하는 스크립트의 절대 위치                 |
| `WorkerNavigator`            | 사용자 에이전트(브라우저)의 정체와 상태              |

개요 문서는 데모로 기본 dedicated worker, 기본 shared worker,
`OffscreenCanvas` 워커 예제를 든다.[^overview]

## 동작 방식

워커는 현재 창과 다른 전역 컨텍스트에서 돈다.
그래서 워커 안에서 `window`로 전역을 가리키면 오류가 나고,
`self`를 써야 한다.[^using]
`Window`는 직접 쓸 수 없지만 같은 메서드 다수가 `WindowOrWorkerGlobalScope`
믹스인에 정의되어 있어 워커의 전역 객체에도 들어 있다.

워커 안에서는 `String`, `Array`, `Object`,
`JSON` 같은 표준 기능과 `fetch()`, `XMLHttpRequest`를 쓸 수 있다.
다만 DOM을 직접 건드릴 수 없고 `Window`의 일부 기본 메서드와 속성도 쓸 수 없다.
`XMLHttpRequest`의 `responseXML`은 언제나 `null`이다.
워커가 부모 페이지를 바꾸려면 `postMessage()`로 메인 스크립트에
메시지를 보내고, 메인 쪽 이벤트 핸들러가 변경을 해야 한다.[^using]

워커는 다시 워커를 만들 수 있으나 부모 페이지와 같은 출처에서 호스팅되어야 한다.
하위 워커의 URI는 페이지가 아니라 부모 워커의 위치를 기준으로 풀린다.
MDN은 이렇게 해야 워커가 자신의
의존성이 어디 있는지 추적하기 쉽다고 설명한다.[^using]

데이터는 메시지로만 오간다.
양쪽 모두 `postMessage()`로 보내고 `onmessage` 핸들러로 받으며,
메시지는 이벤트의 `data` 속성에 담긴다.
이때 데이터는 공유되지 않고 복사된다.

## 워커 만들기

### 생성자와 옵션

`new Worker(url)`과 `new Worker(url, options)`가 dedicated worker를 만든다.
`url`은 `TrustedScriptURL` 객체이거나 실행할 스크립트나 모듈의 URL 문자열이며,
호출한 문서와 같은 출처이거나 `blob:`, `data:` URL이어야 하고
현재 HTML 페이지의 위치를 기준으로 풀린다.[^ctor]

| 옵션          | 값                               | 기본값        | 뜻                                                             |
| ------------- | -------------------------------- | ------------- | -------------------------------------------------------------- |
| `type`        | `classic`, `module`              | `classic`     | 만들 워커의 종류                                               |
| `credentials` | `omit`, `same-origin`, `include` | `same-origin` | 모듈 워커가 모듈을 가져올 때 자격 증명을 보낼지. 클래식은 무시 |
| `name`        | 문자열                           | 없음          | `DedicatedWorkerGlobalScope`의 식별 이름. 주로 디버깅용        |

`credentials`의 값은 `fetch()` 요청에 쓰는 값과 같다.[^ctor]
`SharedWorker()`는 `(url)`, `(url, name)`,
`(url, options)` 세 형태를 받고, 여기에는 뒤에서 다룰 `extendedLifetime`과
`sameSiteCookies` 옵션이 더해진다.[^shared-ctor]

생성자는 상황에 따라 예외를 던진다.

| 예외            | 던지는 경우                                                                       |
| --------------- | --------------------------------------------------------------------------------- |
| `NetworkError`  | 워커 스크립트의 MIME 타입이 맞지 않을 때. 항상 `text/javascript`여야 한다         |
| `SecurityError` | 문서가 워커를 시작할 수 없을 때. URL 문법이 잘못됐거나 동일 출처 정책을 어겼을 때 |
| `SyntaxError`   | `url`을 해석할 수 없을 때                                                         |
| `TypeError`     | Trusted Types가 강제되는데 `url`이 문자열이고 기본 정책이 없을 때                 |

MIME 타입은 역사적인 이유로 다른 JavaScript MIME 타입도
받아들여질 수 있다고 한다.[^ctor]

### 클래식 워커와 모듈 워커

클래식 워커는 클래식 스크립트로, 모듈 워커는 ECMAScript 모듈로 만든다.
종류에 따라 옵션, 스크립트를 가져오는 방식, 실행 방식이 달라진다.[^ctor]

```js
// 클래식 워커
const worker1 = new Worker("worker_classic.js");
const worker2 = new Worker("worker_classic.js", { type: "classic" });

// 모듈 워커
const worker3 = new Worker("worker_module.js", { type: "module" });
```

| 구분                | 클래식 워커                          | 모듈 워커                                |
| ------------------- | ------------------------------------ | ---------------------------------------- |
| 의존성 가져오기     | `importScripts()`                    | 정적 `import` 문                         |
| 가져오는 방식       | 동기, `no-cors` 모드                 | 비동기, CORS                             |
| 실행 시점           | 불러온 스크립트를 순서대로 동기 실행 | 모든 모듈을 해석한 뒤에 코드를 실행      |
| 서빙 시 미디어 타입 | 제한 없음(스크립트)                  | `Content-Type: text/javascript`여야 한다 |
| 엄격 모드           | 스크립트 기본                        | 항상 엄격 모드                           |

모듈은 CORS로 가져오므로 교차 출처 모듈은
`Access-Control-Allow-Origin` 헤더로 서빙해야 한다.
교차 출처 가져오기에 자격 증명을 보낼지는 `credentials`로 정한다.
클래식 스크립트는 `no-cors`로 가져와 서버가
CORS 헤더를 주지 않아도 교차 출처로 요청할 수 있고,
자격 증명은 같은 출처에는 보내지만 보통 교차 출처에는 보내지 않는다.
문서에 CSP가 있으면 가져올 출처를 허용해야 하며,
모듈은 `worker-src`(없으면 `script-src`, `default-src`)를,
클래식 스크립트는 `script-src`(없으면 `default-src`)를 따른다.[^ctor]

### blob과 data URL

`data:` URL은 `url`에 넘길 수 있지만 불투명 출처(opaque origin)가
되어 자기 소유자를 포함한 모든 출처에 대해 교차 출처가 된다.
워커는 여전히 `postMessage()`로 소유자와 통신할 수 있지만
외부 자원에 대한 접근은 크게 제한된다.
예를 들어 워커의 `fetch()` 요청은 자기 사이트에
대해서도 교차 출처가 되어 모든 요청에 CORS 허가가 필요하다.
그래서 가능하면 `blob:` URL을 쓰라고 MDN은 권한다.
`blob:` URL은 만든 문서의 출처를 물려받으므로 워커가 문서와 같은 출처가 된다.
CSP로 워커에 불러올 자원을 제한한다면 `blob:` 출처를 허용해야 한다.[^ctor]

스크립트는 문서와 같은 출처여야 하지만 자신이 불러오는
스크립트나 모듈은 (CORS 등이 허락한다면) 교차 출처여도 된다.
교차 출처 워커가 꼭 필요하면 같은 출처의 중간 워커나 blob을 거쳐야 한다.
MDN의 예는 다른 출처의 모듈 워커 스크립트를 CORS로 가져와
blob으로 만들고 `{ type: "module" }`로 띄운다.[^ctor]

```js
async function loadWorker() {
  const response = await fetch("https://other_origin.com/worker.js");
  const script = await response.text();
  const blob = new Blob([script], { type: "application/javascript" });
  const workerUrl = URL.createObjectURL(blob);
  try {
    const worker = new Worker(workerUrl, { type: "module" });
  } catch (e) {
    console.error(`교차 출처 워커 모듈을 불러오지 못했다: ${e}`);
  }
}
```

이때 응답에는 `Access-Control-Allow-Origin`이 있어야 하고,
CSP를 쓴다면 `worker-src`에 `blob:`과 대상 출처를 넣어야 한다.[^ctor]

### 번들러와 경로

번들러(webpack, Vite, Parcel)는 `import.meta.url`을
기준으로 푼 URL을 `Worker()`에 넘기라고 권한다.
경로가 HTML 페이지가 아니라 현재 스크립트를 기준으로 풀려서
번들러가 이름 바꾸기 같은 최적화를 안전하게 할 수 있기 때문이다.
그렇지 않으면 `worker.js` URL이 번들러가 관리하지 않는 파일을
가리킬 수 있어 번들러가 아무 가정도 할 수 없다.[^using][^ctor]

```js
const myWorker = new Worker(new URL("worker.js", import.meta.url));
```

HN 스레드의 kebsup은 모션 트래커에 워커를 쓰면서
webpack과 맞추는 일이 고통스러웠다고 적었다.[^hn-29427959][^kebsup]

### 보안: 사용자가 준 URL

생성자에 넘긴 스크립트는 워커 컨텍스트에서 실행되므로,
`url`을 사용자가 정할 수 있다면 교차 사이트 스크립팅(XSS)의 통로가 된다.
워커는 소유한 문서나 창에 직접 접근하지 못하지만, 신뢰할 수 없는
출처의 임의 URL을 받아 실행하는 것은 매우 위험하다고 MDN은 경고한다.[^ctor]
완화책은 CSP의 `worker-src` 지시자(없으면 `child-src`,
`script-src`, `default-src`)로 허용 출처를 제한하고,
Trusted Types를 강제해 문자열 대신 `TrustedScriptURL`만 넘기는 것이다.[^ctor]

```js
const policy = trustedTypes.createPolicy("worker-url-policy", {
  createScriptURL(input) {
    if (workerScriptAllowList.includes(input)) return input; // 허용
    console.log(`허용 목록에 없는 스크립트: ${input}`);
    return ""; // 차단
  },
});
const myWorker = new Worker(policy.createScriptURL(untrustedScriptURL));
```

Trusted Types는 모든 브라우저가 지원하지 않으므로 MDN은
`trustedTypes`가 없을 때를 위한 작은 대체 구현(tinyfill)을 먼저 둔다.[^ctor]

## 시작하기

가장 작은 예는 계산을 워커에 맡기고 결과만 돌려받는 것이다.
메인 쪽 코드는 다음과 같다.

```js
// main.js
if (window.Worker) {
  const worker = new Worker(new URL("worker.js", import.meta.url));
  worker.onmessage = (e) => console.log("결과:", e.data);
  worker.onerror = (e) => console.log("워커 오류:", e.message);
  worker.postMessage([6, 7]);
}
```

워커 쪽 코드는 다음과 같다.

```js
// worker.js
onmessage = (e) => {
  postMessage(e.data[0] * e.data[1]);
};
```

### 지원 검사

`window.Worker`로 지원 여부를 먼저
검사해 두면 오류 처리를 조금 더 통제할 수 있다.
MDN은 이를 오류 처리와 하위 호환성을 위한 방법이라고 설명한다.[^using]

### 메시지 핸들러의 위치

`onmessage`와 `postMessage()`는 메인 스레드에서는
`Worker` 객체에 붙이고, 워커 안에서는 전역에 바로 쓴다.
워커 안에서는 워커 자신이 전역 스코프이기 때문이다.[^using]

### postMessage의 형태

`Worker.postMessage()`는 `(message)`,
`(message, transfer)`, `(message, options)` 세 형태가 있다.
`message`는 필수이며 structured clone 알고리즘이
다룰 수 있는 어떤 값이든 되고 순환 참조도 된다.
보낼 값이 중요하지 않아도 `null`이나 `undefined`를 명시해서 넘겨야 한다.
한 번에 객체 하나만 보낼 수 있으므로 값이 여럿이면 배열에 담는다.[^post]
`transfer`는 소유권을 넘길 transferable object의 배열이며, 받는 쪽에서 쓸 수
있게 메시지에 포함되어 있거나 `MessagePort`처럼 다른 경로로 닿을 수 있어야 한다.
`options`는 `transfer`와 같은 뜻의 속성을 가진다.[^post]
`Worker`의 `postMessage()`는 `MessagePort`의 `postMessage()`에
위임되어 받는 `MessagePort`에 해당하는 이벤트 루프에 작업을 추가한다.[^post]

### 종료와 오류

실행 중인 워커를 메인 스레드에서 즉시 끝내려면 `worker.terminate()`를
부르며, 이때 워커 스레드는 즉시 종료된다.[^using]
워커의 런타임 오류는 `onerror`로 전달되고,
이벤트는 `message`, `filename`, `lineno` 필드를 가진다.
이 이벤트는 버블링되지 않고 취소할 수 있다.[^using]
오류 이벤트의 기본 동작을 막으려면 워커가 `preventDefault()`를 부른다.[^using]

2021년 HN 스레드의 fabiospampinato는
워커가 동기 작업을 멈추는 수단이 된다고 소개했다.
사용자가 준 정규식이 치명적 역추적에 빠질 수 있을 때 워커에서 돌리고
정해진 시간 안에 응답이 없으면 워커를 죽이면 된다는 것이다.[^fabiospampinato]
chrismorgan은 네이티브 코드에서 도는 정규식 매칭은 중단되지 않아 반환될
때까지 CPU를 쓰다가 그 뒤에야 종료될 가능성이 크다고 의심했다.[^chrismorgan]
스레드에서 이 쟁점은 시험으로 확정되지 않았으므로,
`terminate()`를 안전 장치로 쓰려면 사용하는 엔진에서 직접 확인해야 한다.

### 스크립트 불러오기

워커에서 스크립트를 불러올 때는 전역 함수 `importScripts()`를 쓴다.
인자는 0개 이상의 URI이며 다른 출처의 스크립트도 불러올 수 있다.
불러오기에 실패하면 `NETWORK_ERROR`가 던져져 뒤의 코드가 실행되지 않는다.
이전에 실행된 코드(`setTimeout()`으로 미룬 코드 포함)는 계속 동작하고,
`importScripts()` 뒤의 함수 선언도 다른 코드보다 먼저 평가되므로 유지된다.
여러 스크립트는 어떤 순서로 내려받아도 넘긴 순서대로 동기 실행되며,
`importScripts()`는 모두 불러와 실행할 때까지 반환하지 않는다.[^using]

```js
importScripts(); // 아무것도 불러오지 않는다
importScripts("foo.js"); // foo.js만 불러온다
importScripts("foo.js", "bar.js"); // 둘을 불러온다
importScripts("//example.com/hello.js"); // 다른 출처도 된다
```

## 워커 안에서 쓸 수 있는 것

### 함수

Functions and classes available to Web Workers는 워커에서 쓸 수 있는
함수로 `atob()`, `btoa()`, `clearInterval()`, `clearTimeout()`,
`createImageBitmap()`, `fetch()`, `queueMicrotask()`, `reportError()`,
`setInterval()`, `setTimeout()`, `structuredClone()`을 든다.
`WorkerGlobalScope`가 갖는 함수들이다.
dedicated worker에만 있는 것은 `postMessage()`,
`requestAnimationFrame()`, `cancelAnimationFrame()`이고,
워커에서만 쓸 수 있는 함수는 `importScripts()`다.[^funcs]

### Web API

같은 문서는 플랫폼이 지원하는 API는 대체로 워커에서도 쓸 수 있다고
보아도 된다고 적고, 다음 API들을 든다.[^funcs]

| 갈래          | API                                                                                                        |
| ------------- | ---------------------------------------------------------------------------------------------------------- |
| 네트워크      | Fetch, XMLHttpRequest, WebSockets, Server-Sent Events, Broadcast Channel, Channel Messaging                |
| 저장          | IndexedDB, File, File System, Cookie Store(서비스 워커만)                                                  |
| 그래픽·미디어 | Canvas, WebGL, WebGPU, WebCodecs, Media Source Extensions(dedicated만), Compression Streams                |
| 암호·보안     | Web Crypto, Trusted Types, Permissions                                                                     |
| 조율·성능     | Web Locks, Performance, Prioritized Task Scheduling, Streams                                               |
| 장치          | Web Serial, WebUSB, WebHID(dedicated와 서비스 워커만), Barcode Detection                                   |
| 백그라운드    | Background Fetch, Background Synchronization, Web Periodic Background Synchronization, Push, Notifications |

이 밖에 Console, Encoding, URL, URL Pattern, Reporting, Idle Detection,
Network Information, Compute Pressure, Content Index, CSS Font Loading,
CSS Typed OM(`StylePropertyMap` 제외), Media Capabilities, Payment Handler,
User-Agent Client Hints, Service Worker API도 목록에 있다.
워커가 다시 워커를 만들 수 있으므로 `Worker`, `WorkerGlobalScope`,
`WorkerLocation`, `WorkerNavigator`도 쓸 수 있다.[^funcs]
이 중 Web Locks는 `WorkerNavigator.locks`로 열리며
탭과 워커가 같은 lock을 두고 경쟁한다.
자세한 동작은 [Web Locks API](web-locks-api.md) 문서에서 다룬다.

## 데이터 전달

### 구조화 복제

주고받는 데이터는 워커로 넘어갈 때 직렬화되고
반대편에서 역직렬화되어 양쪽에 복제본이 생긴다.
대부분의 브라우저는 이를 structured clone으로 구현한다.
JSON이 못 다루는 순환 참조 같은 것도 받는다.[^using]

structured clone은 방문한 참조의 지도를 유지하며
재귀로 복제해 순환을 무한히 따라가지 않는다.
이 알고리즘은 `structuredClone()`, 워커 사이의 `postMessage()`,
IndexedDB에 객체를 저장할 때 쓰인다.[^clone]

복제할 수 있는 값은 다음과 같다.[^clone]

| 갈래       | 값                                                                                                                                                                                |
| ---------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| JavaScript | `Array`, `ArrayBuffer`, `Boolean`, `DataView`, `Date`, `Map`, `Number`, `String`, `Set`, `RegExp`, `TypedArray`, 오류 타입, 일반 객체, `symbol`을 뺀 원시 값                      |
| Web API    | `Blob`, `File`, `FileList`, `ImageBitmap`, `ImageData`, `CryptoKey`, `DOMException`, `DOMRect`, `DOMMatrix`, `DOMPoint`, `DOMQuad`, `VideoFrame`, `AudioData`, FileSystem 핸들 등 |

복제되지 않거나 달라지는 것도 있다.
함수 객체는 복제할 수 없어 `DataCloneError`가 난다.
DOM 노드도 `DataCloneError`가 난다.
`RegExp`의 `lastIndex`는 보존되지 않는다.
프로퍼티 설명자, setter, getter 같은 메타 정보는
복제되지 않아 읽기 전용 프로퍼티가 복제본에서는 읽고 쓰기가 된다.
프로토타입 체인은 따라가거나 복제하지 않고,
클래스의 private 요소도 복제되지 않는다.
오류 타입은 이름이 `Error`, `EvalError`, `RangeError`, `ReferenceError`,
`SyntaxError`, `TypeError`, `URIError` 중 하나여야 하고 아니면 `"Error"`가 된다.
`name`과 `message`는 반드시 직렬화되고 `stack`,
`cause` 같은 속성도 직렬화할 것으로 기대된다.[^clone]
일반 객체만 복제되므로 클래스 인스턴스는 일반 객체로 도착한다.

richardanaya는 큰 데이터를 `postMessage()`로 넘기면 브라우저가 객체를
내부 이진 형식으로 바꾸느라 보내는 스레드가 느려진다고 적었다.[^richardanaya]
reginaldo는 2011년부터 `ArrayBuffer`, `MessagePort`,
`ImageBitmap` 같은 객체는 낮은 비용으로 넘길 수 있지만
임의의 객체 그래프는 방법이 없다고 답했다.[^reginaldo]

### 소유권 넘기기

큰 데이터는 복사 비용이 문제이므로 transferable object로 소유권을 넘길 수 있다.
복사가 없는 zero-copy 연산이라 큰 데이터를 보낼 때 성능이 크게 좋아진다.
`ArrayBuffer`를 워커에 넘기면 원래 버퍼는 비워져 더 이상 쓸 수 없다.[^using]

```js
// 32MB 버퍼를 복사 없이 워커로 넘긴다
const bytes = new Uint8Array(1024 * 1024 * 32).map((v, i) => i);
worker.postMessage(bytes.buffer, [bytes.buffer]);
// 이 시점부터 bytes.buffer는 비어 있다
```

MDN의 `postMessage()` 문서는 8바이트 `ArrayBuffer`를 메인에서 워커로,
다시 워커에서 메인으로 넘기며 `byteLength`를 찍는 예를 든다.
보내기 전 8이던 길이가 보낸 직후 0이 되고, 되돌려 받은 뒤 다시 8이 된다.
소유권은 오가지만 같은 시점에 양쪽이 쓸 수는 없다.[^post]

### 메모리 공유

`SharedArrayBuffer`는 워커와 메인 스레드가 같은 메모리 구간을
동시에 다루게 해 주며 메시지 경로를 거치지 않는다.
다만 결정성, 보안, 성능 면에서 상당한 우려가 따른다고 MDN은 경고한다.[^using]

같은 스레드에서 domenicd는 `Atomics.wait()`를 전역이 `Window`인 메인
스레드에서는 부를 수 없다고 밝혔고, no_way는 메인 스레드에서는 프라미스를
돌려주는 `Atomics.waitAsync`를 쓸 수 있다고 알렸다.[^domenicd][^no_way]

### 메시지를 분류하는 패턴

메시지 종류가 많아지면 어느 함수를 부를지 알리는 규약이 필요하다.
MDN은 `QueryableWorker` 예를 든다.
메인 쪽 클래스가 워커 URL, 기본 리스너,
오류 핸들러를 받고, `sendQuery(이름, ...인자)`로
`{ queryMethod, queryMethodArguments }` 형태의 메시지를 보낸다.
워커는 `queryableFunctions` 객체에서 해당 이름의
함수를 찾아 실행하고, `reply(리스너이름, ...인자)`로
`{ queryMethodListener, queryMethodArguments }`를 돌려준다.
메인은 이름에 맞는 리스너를 찾아 부르고,
규약에 맞지 않는 메시지는 기본 리스너가 받는다.[^using]
속성 이름은 양쪽이 일치하기만 하면 아무거나 써도 된다고 MDN은 적는다.[^using]

```js
// 워커 쪽
const queryableFunctions = {
  getDifference(a, b) {
    reply("printStuff", a - b);
  },
};
function reply(listener, ...args) {
  postMessage({ queryMethodListener: listener, queryMethodArguments: args });
}
onmessage = (event) => {
  const { queryMethod, queryMethodArguments } = event.data;
  queryableFunctions[queryMethod]?.apply(self, queryMethodArguments);
};
```

## 실전 예

### 배경에서 계산하기

워커는 주로 프로세서를 많이 쓰는 계산이
사용자 인터페이스 스레드를 막지 않게 하려고 쓴다.
MDN의 예는 피보나치 수를 워커에서 계산한다.
워커의 `onmessage`가 숫자를 받아 계산한 결과를 `postMessage()`로 돌려주고,
메인은 `onmessage`로 결과를 화면에 쓰며
`onerror`로 오류 메시지를 콘솔에 기록한다.[^using]

```js
// fibonacci.js
self.onmessage = (event) => {
  self.postMessage(fibonacci(Number(event.data)));
};
function fibonacci(num) {
  let a = 1;
  let b = 0;
  while (num > 0) {
    [a, b] = [a + b, a];
    num--;
  }
  return b;
}
```

### 여러 워커로 나누기

다중 코어 컴퓨터가 흔해져서 계산이 무거운 작업을 여러 워커로 나누어 여러
프로세서 코어에서 돌리는 것이 유용한 경우가 많다고 MDN은 적는다.[^using]
MDN은 이 절에서 예제 코드를 싣지 않고 방향만 제시한다.
실제로 작업을 어떻게 쪼개고
나누어 줄지는 비평에서 다루는 것처럼 앱이 정해야 한다.

### 문서 안에 워커를 넣기

`<script>` 요소처럼 워커 코드를 페이지 안에 넣는 공식적인 방법은 없다.
다만 `src`가 없고 `type`이 실행 가능한 MIME 타입이 아닌 `<script>`는
데이터 블록으로 취급되므로 이를 이용할 수 있다.
`type="text/js-worker"` 같은 스크립트들의 `textContent`를 모아 `Blob`을 만들고,
`URL.createObjectURL()`로 얻은 URL을 `Worker()`에 넘기는 방식이다.[^using]
함수를 문자열로 바꿔 `Blob`으로 만드는 방법도 있다.[^using]

```js
function fn2workerURL(fn) {
  const blob = new Blob([`(${fn.toString()})()`], { type: "text/javascript" });
  return URL.createObjectURL(blob);
}
```

이 방식에서는 워커 URL이 `blob:`이므로 만든 쪽의 CSP를 물려받는다.

yutijke는 워커를 만들 때 파일 이름을 넘겨야 하는 점이 불편하다고 했고
IshKebab은 `Blob`으로 우회할 수 있다고 맞섰다.[^yutijke][^IshKebab]
위의 방식이 바로 그 우회로다.

## shared worker

shared worker는 여러 스크립트가 쓸 수 있으며 창, iframe, 워커가 달라도 된다.
접근하는 모든 브라우징 컨텍스트는 프로토콜,
호스트, 포트까지 같은 출처여야 한다.[^using]
Firefox에서는 비공개 창과 일반 창에서 불러온 문서 사이에
shared worker를 공유할 수 없다고 MDN은 알려 준다.[^using]

생성은 `new SharedWorker("worker.js")`이며
dedicated worker와 달리 명시적 포트로 통신한다.
포트 연결은 `onmessage` 핸들러를 쓰면 암묵적으로,
`addEventListener()`로 연결했다면 `start()`로 명시적으로 시작해야 한다.
양방향 통신에 `start()`를 쓴다면 부모 스레드와
워커 스레드 양쪽에서 불러야 한다.[^using]

```js
// worker.js (shared worker)
onconnect = (e) => {
  const port = e.ports[0];
  port.onmessage = (e) => port.postMessage(e.data[0] * e.data[1]);
};
```

```js
// 각 페이지의 스크립트
const worker = new SharedWorker("worker.js");
worker.port.onmessage = (e) => console.log(e.data);
worker.port.postMessage([3, 4]);
```

워커 쪽에서는 `onconnect` 핸들러가 포트 연결 때 불리고
이벤트의 `ports` 속성에서 포트를 꺼낸다.
이 포트에 `onmessage`를 달면 부모로 향하는 포트 연결도
암묵적으로 열려 `port.start()`가 따로 필요 없다.[^using]

### 같은 워커의 재사용

같은 옵션으로 이미 돌고 있는 shared worker를 다시 만들면 새로
만들지 않고 기존 워커를 재사용한다.[^shared-ctor]
옵션이 다르면 사정이 달라진다.
`type`, `credentials`, `extendedLifetime`은 같은 스크립트와 이름으로 워커가 돌기
시작하면 고정되고, 같은 스크립트와 이름에 다른 값을 주고 만들면 오류가 난다.
같은 스크립트에 다른 옵션이 필요하면
`name`을 달리해 워커를 둘 띄워야 한다.[^shared-ctor]

```js
const worker = new SharedWorker("worker.js", { extendedLifetime: true });
// 같은 스크립트와 이름에 옵션이 다르므로 생성 시점에 오류가 난다.
const worker2 = new SharedWorker("worker.js");
worker2.addEventListener("error", (e) => console.log(`worker2 오류: ${e}`));
```

### 수명

shared worker는 참조하는 창, iframe, 워커가 모두 사라지면 종료된다.
다만 브라우저가 같은 출처 안의 이동 사이에 워커를 살려 둘 수 있다.
`extendedLifetime: true` 옵션은 모든 참조가 닫힌 뒤에도 잠시 워커를
유지해 상태를 저장소에 쓰거나 분석 데이터를 보내는 일을 하게 하며,
MDN은 이 용도에서 서비스 워커보다 쓰기 편하다고 말한다.[^using]
유지 시간은 브라우저마다 달라 10초에서 5분 사이일 수 있고
Chrome은 30초를 쓴다.[^shared-ctor]

### 쿠키 옵션

`sameSiteCookies`는 워커가 볼 수 있는 SameSite 쿠키를 정한다.
값 `'all'`은 `Strict`, `Lax`, `None` 쿠키를 모두 허용하며
first-party 컨텍스트에서만 지원되고 그 컨텍스트의 기본값이다.
값 `'none'`은 `SameSite=None` 쿠키만 허용하며 first-party와
third-party 컨텍스트 모두에서 지원되고 third-party 컨텍스트의 기본값이다.
지원하지 않는 컨텍스트에서 이 값을 쓰면 `SecurityError`가 난다.[^shared-ctor]

## 보안과 디버깅

워커는 자신을 만든 문서와 별개의 실행 컨텍스트로
취급되어 일반적으로 그 문서의 콘텐츠 보안 정책(CSP)을 따르지 않는다.
문서가 `script-src 'self'`로 `eval()`을
막아도 그 문서가 만든 워커 안에서는 `eval()`이 허용된다.
워커에 CSP를 걸려면 워커 스크립트를 내려보내는 응답에
`Content-Security-Policy` 헤더를 설정해야 한다.
워커 스크립트의 출처가 전역 고유 식별자인 경우(`data:`,
`blob:` 스킴)에만 만든 쪽의 CSP를 물려받는다.[^using]

디버깅은 메인 스레드와 같은 방식으로 된다.
Chrome과 Firefox는 메인 스레드와 활성 워커의 소스 파일을 함께 나열하며
중단점과 로그포인트를 걸 수 있다.
워커용 개발자 도구는 Chrome에서는 `chrome://inspect/`,
Edge에서는 `edge://inspect/`,
Firefox에서는 `about:debugging#/runtime/this-firefox`에서 연다.
이 페이지들은 활성 워커의 개요를 보여 주므로 URL로 원하는
워커를 찾아 inspect를 눌러야 콘솔과 디버거를 쓸 수 있다.[^using]
워커에서 어떤 메서드나 인터페이스를 쓸 수 있는지는
Worker Playground로 시험해 볼 수 있다고 MDN은 안내한다.[^using]

## 비평

### 스레드 안전성 설명은 `SharedArrayBuffer` 앞에서 조건부가 된다

Using Web Workers는 워커가 통신 지점이
엄격히 통제되어 동시성 문제를 일으키기가 오히려 어렵다고 설명한다.
같은 문서가 `SharedArrayBuffer`를 소개하면서
결정성과 보안 우려를 인정하므로 그 낙관은 메시지로만 통신할 때에 한정된다.
개요 문서는 이 구분을 짚지 않으므로, 공유 메모리를 쓰는 순간 위의
안전성 설명이 더는 그대로 성립하지 않는다는 점을 독자가 스스로 이어 읽어야 한다.

### 비용을 가늠할 수치가 없다

개요 문서는 워커가 무거운 처리를 옮겨 준다고 말하지만 워커를 띄우는 비용,
메시지 복사 비용, 메모리 사용량은 수치로 제시하지 않는다.
복사가 기본이고 소유권 이동은 일부 객체에서만 가능하므로,
작은 작업을 자주 주고받는 구조는 이득이 크지 않을 수 있다.
언제 워커로 옮길지는 자신의 작업으로 재어 판단해야 한다.

Klaster_1은 대시보드에서 성능 문제를 일으킨 것은 대개 최적화되지 않은
UI 렌더링이었고 워커가 필요했던 적은 없었다고 적었다.[^Klaster_1]
워커가 차트를 메인 스레드 밖에서 그리게 도울 수는 있지만
그런 라이브러리는 대개 워커를 API 뒤에 숨긴다고 덧붙였다.

### 워커 풀과 스케줄링은 API 밖에 있다

yutijke는 워커를 만들 때 모듈(파일) 이름을 넘겨야 해서 쓰기가 불편하고,
그래서 널리 쓰이는 스레드 풀 라이브러리가 없다고 지적했다.
Blob URL로 우회할 수는 있지만 라이브러리가 그렇게 하면
사용하는 쪽 브라우저의 CSP에 걸릴 수 있다고도 했다.[^yutijke]
IshKebab은 Blob API가 있으므로 파일 이름이
꼭 필요하지는 않다고 반박했다.[^IshKebab]
MDN이 `blob:` 스킴 워커는 만든 쪽의 CSP를
물려받는다고 한 대목과 맞닿는 지적이다.
`Worker()` 문서도 `blob:` URL을 쓰려면 CSP에서 `blob:` 출처를
허용해야 한다고 적어 이 걸림을 확인해 준다.[^ctor]

Jasper_는 더 근본적인 문제를 짚었다.
메시지 루프를 브라우저가 돌리기 때문에 대기열 길이를 알 수 없고,
우선순위 메시지를 끼워 넣거나 대기열을 다시 정렬할 수 없으며,
워커들이 일감을 나눠 갖는 풀을 만들 수 없다는 것이다.
그는 낮은 우선순위 작업 중인 워커를 죽이고 다시 띄우는
우회로를 썼다가 결국 워커 코드를 걷어 냈다고 적었다.[^Jasper_]
그는 `SharedArrayBuffer`와 atomics가 저수준 기능을 더해 주지만, 2021년 당시 널리
배포된 플랫폼에서 지원이 약했고 직렬화는 여전히 직접 해야 한다고 덧붙였다.
MDN이 설명하는 기본 모델에는 대기열 접근과 우선순위가
없으므로 작업 스케줄링은 앱이 직접 만들어야 한다.
여러 워커로 작업을 나누라는 MDN의 한 줄도 나누는 방법은 알려 주지 않는다.

### 한 문서에 서로 다른 목적의 워커가 함께 놓인다

서비스 워커는 계산 분리가 아니라 네트워크 가로채기와
오프라인 지원을 위한 것이다.
개요가 셋을 같은 목록에 두면 이름만 보고
서비스 워커로 계산을 분리하려는 오해가 생길 수 있다.
이 문서의 표에서 목적을 따로 적은 것도 그 때문이다.

### 같은 `Worker` 문서 안에서도 서술이 갈린다

`Worker()` 문서는 이 기능이 서비스 워커를
뺀 Web Workers에서 쓸 수 있다고 적는다.
반면 워커 안에서 쓸 수 있는 API 목록은 서비스 워커에만, 또는 dedicated
worker에만 해당하는 항목을 괄호로 섞어 한 목록에 나열한다.[^ctor][^funcs]
어느 API가 어느 종류의 워커에서 열리는지를 한눈에 보려면 종류별로 나눈 표가
필요하며, 표에 없는 항목은 대상 브라우저에서 직접 시험해야 한다.

## 체크리스트

- 옮길 작업이 DOM을 직접 만지지 않는가.
- DOM을 바꿔야 한다면 결과를 메시지로 돌려보내 메인에서 바꾸는가.
- 큰 `ArrayBuffer`는 소유권을 넘기고 이후에 원래 버퍼를 쓰지 않는가.
- 보내는 값이 함수나 DOM 노드를 담고 있지 않은가.
- 번들러를 쓴다면 `new URL("worker.js", import.meta.url)`로 경로를 넘기는가.
- 모듈 워커가 필요한지, 클래식 워커의 `importScripts()`로 충분한지 정했는가.
- 워커의 `onerror`를 연결해 두었는가.
- 필요 없어진 워커에 `terminate()`를 부르는가.
- 워커 스크립트 응답에 필요한 CSP 헤더를 따로 붙였는가.
- 워커 URL을 사용자 입력에서 받지 않는가.
- shared worker의 모든 사용처가 프로토콜, 호스트, 포트까지 같은 출처인가.
- 같은 shared worker를 다른 옵션으로 만들 때 `name`을 달리했는가.

## 기억할 원칙

### 워커와의 경계는 메시지로만 넘나든다

워커는 DOM과 페이지 객체를 공유하지 않고,
데이터는 복사하거나 소유권을 넘길 뿐이다.
이 경계가 스레드 안전성을 주지만 동시에 설계를 제약한다.
작업을 나눌 때는 어떤 데이터가 경계를 몇 번 넘는지부터 센다.

### 복사 비용이 큰 데이터는 소유권을 넘긴다

기본 동작은 복사이므로 큰 바이너리를 자주 오가게 하면
메인 스레드를 풀어 주려던 이득이 복사에서 사라진다.
소유권 이동은 보낸 쪽이 그 데이터를 잃는다는 대가를 치르고 복사를 없앤다.

### 워커 스크립트의 출처가 곧 신뢰의 경계다

워커에 넘기는 URL은 실행되는 코드의 출처를 정한다.
사용자 입력으로 URL을 만들지 않고,
CSP의 `worker-src`와 Trusted Types로 허용 범위를 좁힌다.
`blob:`과 `data:`는 CSP와 출처 규칙이 서로 달라 의도하지 않은
상속이나 제한이 생기므로 쓰는 이유를 분명히 한다.

---

[^overview]: MDN, [Web Workers API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API), 2025-04-03

[^using]: MDN, [Using Web Workers](https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Using_web_workers), 2026-08-27

[^ctor]: MDN, [Worker: Worker() constructor](https://developer.mozilla.org/en-US/docs/Web/API/Worker/Worker), 2026-10-12

[^shared-ctor]: MDN, [SharedWorker: SharedWorker() constructor](https://developer.mozilla.org/en-US/docs/Web/API/SharedWorker/SharedWorker), 2026-10-12

[^post]: MDN, [Worker: postMessage() method](https://developer.mozilla.org/en-US/docs/Web/API/Worker/postMessage), 2026-04-13

[^funcs]: MDN, [Functions and classes available to Web Workers](https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Functions_and_classes_available_to_workers), 2026-08-04

[^clone]: MDN, [The structured clone algorithm](https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Structured_clone_algorithm), 2025-06-29

[^hn-29427959]: <https://news.ycombinator.com/item?id=29427959>

[^kebsup]: <https://news.ycombinator.com/item?id=29448788>

[^fabiospampinato]: <https://news.ycombinator.com/item?id=29441132>

[^chrismorgan]: <https://news.ycombinator.com/item?id=29441195>

[^richardanaya]: <https://news.ycombinator.com/item?id=29442173>

[^reginaldo]: <https://news.ycombinator.com/item?id=29442468>

[^domenicd]: <https://news.ycombinator.com/item?id=29441177>

[^no_way]: <https://news.ycombinator.com/item?id=29441317>

[^Klaster_1]: <https://news.ycombinator.com/item?id=29441769>

[^yutijke]: <https://news.ycombinator.com/item?id=29442058>

[^IshKebab]: <https://news.ycombinator.com/item?id=29448201>

[^Jasper_]: <https://news.ycombinator.com/item?id=29444626>
