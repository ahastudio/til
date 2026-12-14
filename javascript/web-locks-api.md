# Web Locks API

<https://developer.mozilla.org/en-US/docs/Web/API/Web_Locks_API>

## 목차

- [소개](#소개)
- [명세와 표준화 상태](#명세와-표준화-상태)
- [브라우저 지원](#브라우저-지원)
- [동작 방식](#동작-방식)
- [명세의 개념 모델](#명세의-개념-모델)
  - [요청과 lock](#요청과-lock)
  - [자원 이름](#자원-이름)
  - [lock manager](#lock-manager)
  - [lock이 가진 것](#lock이-가진-것)
- [스케줄링 규칙](#스케줄링-규칙)
  - [이름별 대기열](#이름별-대기열)
  - [이 규칙이 뜻하는 것](#이-규칙이-뜻하는-것)
  - [lock의 종료](#lock의-종료)
- [lock mode](#lock-mode)
  - [exclusive](#exclusive)
  - [shared](#shared)
  - [두 mode의 관계](#두-mode의-관계)
  - [lock 객체에서 mode 읽기](#lock-객체에서-mode-읽기)
  - [readers-writer 패턴](#readers-writer-패턴)
- [옵션](#옵션)
  - [ifAvailable](#ifavailable)
  - [steal](#steal)
  - [signal](#signal)
  - [옵션 조합의 제약](#옵션-조합의-제약)
- [오류 정리](#오류-정리)
- [상태 조회](#상태-조회)
- [인터페이스](#인터페이스)
- [데드락(deadlock)](#데드락deadlock)
- [활용 사례](#활용-사례)
- [보안과 개인정보](#보안과-개인정보)
- [비평](#비평)
  - [lock은 이름이지 자원의 보호 장치가 아니다](#lock은-이름이지-자원의-보호-장치가-아니다)
  - [steal은 선점일 뿐 중단이 아니다](#steal은-선점일-뿐-중단이-아니다)
  - [대기열 규칙이 개요 문서에서 빠져 있다](#대기열-규칙이-개요-문서에서-빠져-있다)
  - [작업 초안의 지위와 보편적 지원이 어긋난다](#작업-초안의-지위와-보편적-지원이-어긋난다)
  - [기다리는 lock은 사용자에게 멈춤으로 보일 수 있다](#기다리는-lock은-사용자에게-멈춤으로-보일-수-있다)
  - [열려 있는 탭에는 옛 버전의 코드가 있다](#열려-있는-탭에는-옛-버전의-코드가-있다)
  - [데드락 회피책의 무게가 다르다](#데드락-회피책의-무게가-다르다)
- [체크리스트](#체크리스트)
- [기억할 원칙](#기억할-원칙)
  - [lock은 짧게 쥐고 이름으로 규율한다](#lock은-짧게-쥐고-이름으로-규율한다)
  - [mode로 의도를 드러낸다](#mode로-의도를-드러낸다)
  - [이름별 대기열을 머릿속에 둔다](#이름별-대기열을-머릿속에-둔다)

## 소개

Web Locks API는 한 탭이나 워커에서 도는 스크립트가 비동기로 lock을 얻고,
작업하는 동안 쥐고 있다가 풀게 해 주는 브라우저 API다.
MDN은 lock이 잡혀 있는 동안 같은 출처의 다른 스크립트는 같은
lock을 얻을 수 없어서, 여러 탭이나 워커에서 도는 웹 앱이
작업과 자원 사용을 조율할 수 있다고 설명한다.
기능은 Baseline에서 널리 쓸 수 있는 것으로 분류되며 2022년 3월부터 모든 주요
브라우저에서 쓸 수 있고, 보안 컨텍스트(HTTPS)에서만 열린다.
[Web Worker](web-workers-api.md)에서도 쓸 수 있다.[^gn-17727]

HN 스레드에서 chrismorgan은 새 기능이 대개 보안 컨텍스트로 제한되는 이유를,
위험이 없는 경우에도 나쁜 습관을 막으려는 뜻이 있다고
추측했다.[^hn-42101434][^chrismorgan]
berkes는 같은 출처를 경계로 삼는 API는 중간자 공격자가 lock을 잡고 풀고
읽어서 어떤 사이트가 열려 있는지 알아낼 수 있으므로
보안 컨텍스트여야 한다고 보았다.[^berkes]

이 문서는 MDN 개요를 기준으로 하고, 옵션과 예외는
`LockManager.request()` 문서로, 상태 조회는 `LockManager.query()` 문서로,
`Lock.mode`는 `Lock` 인터페이스 문서로 보충한다.
개요 문서의 마지막 수정일은 2025년 4월 3일이다.
스케줄링 규칙과 보안 고려 사항은 W3C 명세로,
브라우저 지원 범위는 Can I use의 자료로 보충한다.

## 명세와 표준화 상태

Web Locks API는 W3C 웹 애플리케이션 작업 그룹이
권고안 트랙으로 발행하는 작업 초안(Working Draft)이다.
현재 판은 2026년 11월 12일 판이며, 직전 판은 2026년 11월 9일이다.[^w3c]
편집자는 Mozilla의 Kagami Rosylight이고
이전 편집자는 Google의 Joshua Bell이다.[^w3c]
명세는 작업 초안이 승인을 뜻하지 않으며,
진행 중인 작업이 아닌 것으로 인용하는 것은 적절하지 않다고 밝힌다.[^w3c]
시험 모음은 web-platform-tests의 `web-locks` 폴더에 있다.[^w3c]

명세의 요약은 이 API를 스크립트가 자원에 대한 lock을 비동기로 얻고,
작업하는 동안 쥐고 있다가 풀게 하는 웹 플랫폼 API로 정의한다.
lock이 잡혀 있는 동안 같은 출처의 다른 스크립트는 같은 자원의
lock을 얻을 수 없어, 창과 워커 같은 컨텍스트가 자원 사용을 조율할 수 있다.[^w3c]

한국어 번역본도 같은 판을 옮긴 것이다.[^w3c-ko]
번역본은 lock을 잠금으로, resource name을 리소스 이름으로,
lock manager를 잠금 관리자로, origin을 오리진으로 옮긴다.[^w3c-ko]
한국어 글에서는 lock과 lock manager를 영어로 쓰고 origin은 출처로 쓴다.

## 브라우저 지원

Can I use는 이 API를 `Locks`라는 이름의 Baseline 기능으로 싣고,
2022년 3월부터 최신 기기와 주요 브라우저 버전에서 동작한다고 적는다.
전체 사용자 기준 지원 비율은 97.23%다.[^caniuse-locks]
같은 자료의 `Lock API` 항목도 지원 비율이 97.23%이고
“널리 쓸 수 있음”으로 분류된다.[^caniuse-lock]

| 브라우저          | 지원 시작 | 지원하지 않는 이전 버전 |
| ----------------- | --------- | ----------------------- |
| Chrome            | 69        | 4부터 68                |
| Edge              | 79        | 12부터 18               |
| Safari            | 15.4      | 3.1부터 15.3            |
| Firefox           | 96        | 2부터 95                |
| Opera             | 56        | 10부터 55               |
| Safari on iOS     | 15.4      | 3.2부터 15.3            |
| Samsung Internet  | 10.1      | 4부터 9.2               |
| Internet Explorer | 없음      | 6부터 11 전체           |

위 표의 값은 두 항목에 공통으로 나오는 데스크톱과 iOS,
Samsung 쪽 시작 버전이다.[^caniuse-locks]
Chrome for Android는 159, UC Browser for Android는 15.5,
Opera Mobile은 80부터 쓸 수 있다.[^caniuse-locks]
Can I use는 이 기능을 여덟 개의 하위 기능으로 나누며
`Lock`, `Lock.mode`, `Lock.name`, `LockManager`,
`LockManager.query()`, `LockManager.request()`, `Navigator.locks`,
`WorkerNavigator.locks`가 모두 97% 이상으로 집계된다.[^caniuse-locks]
`Lock` 항목의 하위 기능은 `mode`와 `name` 둘이며
지원 비율은 97~100%다.[^caniuse-lock]

## 동작 방식

lock은 웹 앱이 고른 이름으로 구분되는,
공유될 수 있는 자원을 나타내는 추상 개념이다.
예를 들어 여러 탭이 네트워크와 IndexedDB 사이의 동기화를 한 탭만 하게
하려면 각 탭이 `my_net_db_sync`라는 lock을 요청하고 한 탭만 성공한다.
MDN은 이를 leader election 패턴이라고 부른다.

mooreds는 이 API를 알게 된 사례로 단일 페이지 앱의 토큰 갱신을 들었다.
일회용 갱신 토큰을 쓰는 앱이 여러 탭에서 열려 있으면 두 탭이 동시에 갱신을
시도해 두 번째가 실패하는데, 이 경쟁이 lock을 쓸 만한 자리라는 것이다.[^mooreds]

사용 흐름은 세 단계다.
먼저 lock을 요청하고, 비동기 작업을 lock을 쥔 채 수행하며,
작업이 끝나면 lock이 자동으로 풀린다.

```js
navigator.locks.request("my_resource", async (lock) => {
  // 여기서는 lock을 쥐고 있다.
  await doSomething();
  await doSomethingElse();
  // 이 함수가 끝나면 lock이 풀린다.
});
```

lock이 잡혀 있는 동안 같은 lock을 요청하면 같은 실행 컨텍스트의
요청이든 다른 탭이나 워커의 요청이든 대기열에 쌓인다.
대기열의 첫 요청은 lock이 풀릴 때 승인된다.
lock의 범위는 출처다.
`https://example.com`의 탭이 얻은 lock은
`https://example.org:8080`의 탭이 얻은 lock에 영향을 주지 않는다.

endgame은 lock 이름이 널리 알려지면 임의의 lock을 쥐고 풀지 않는 식으로
브라우저를 마비시킬 수 있지 않느냐고 물었고, Spivak은 출처에 묶여 있으므로
망가지는 것은 자기 페이지뿐이라고 답했다.[^endgame][^Spivak]
SigmundA는 lock을 쥐고 있으면 탭이 절전 상태로 들어가지 않는다는
점이 이 API를 쓰게 된 유일한 이유라고 적었다.[^SigmundA]

진입점은 `navigator.locks.request()`이며 lock 이름, 선택 옵션, 콜백을 받는다.
콜백은 lock이 승인되면 호출되고, 콜백이 반환되면 lock이 자동으로 풀린다.
그래서 보통 콜백은 `async` 함수이고, 그 함수가 완전히 끝나야 lock이 풀린다.
`request()` 자신은 lock이 풀린 뒤 이행되는 프라미스를
돌려주므로 `await`로 흐름을 직선으로 쓸 수 있다.

```js
await doSomethingWithoutLock();
await navigator.locks.request("my_resource", async (lock) => {
  await doSomethingWithLock();
});
// 이 줄에 오면 lock은 이미 풀려 있다.
await doSomethingElseWithoutLock();
```

콜백이 값을 반환하거나 예외를 던져도 lock은 풀리며,
`request()`의 프라미스는 콜백의 결과로 이행되거나 거부된다.[^request]
명세도 같은 예를 들어, 콜백이 반환한 값이 `await`한 결과로 돌아오고
콜백이 던진 예외는 `catch`에서 잡힌다고 설명한다.[^w3c]

```js
try {
  const result = await navigator.locks.request("resource", async (lock) => {
    await doSomething();
    await doSomethingElse();
    return "ok";
  });
  // result에 콜백의 반환값 "ok"가 들어 있다.
} catch (ex) {
  // 콜백이 예외를 던졌다면 여기서 잡힌다.
}
```

MDN은 필요에 따라 쓰는 선택 기능으로 다섯 가지를 든다.
비동기 작업의 값 반환, shared와 exclusive mode, 조건부 획득,
출처 안의 lock 상태를 살피는 진단, 그리고 데드락(deadlock)을 막기 위한 탈출구다.
탈출구는 아래의 `steal` 옵션을 가리킨다.
명세의 소개도 같은 다섯 가지를 같은 순서로 든다.[^w3c]

## 명세의 개념 모델

### 요청과 lock

명세는 lock 요청과 lock을 구분한다.
스크립트가 특정 자원 이름과 mode로 lock을 요청하면
스케줄링 알고리즘이 현재와 이전 요청의 상태를 보고 요청을 승인한다.
lock은 승인된 요청이며 자원 이름과 mode를 가진 객체로 스크립트에 돌아온다.
lock이 잡혀 있는 동안에는 이름과 mode에 따라 다른 요청의 승인을 막을 수 있고,
lock이 풀리면 대기 중인 요청이 승인될 수 있다.[^w3c]

협력 조율의 범위는 저장소 버킷(storage bucket)을
공유하는 agent들이며 여러 agent cluster에 걸칠 수 있다.
agent는 대략 창(탭), iframe, 워커에 해당하고,
agent cluster는 일부 브라우저 구현에서 독립된 프로세스에 해당한다.[^w3c]

### 자원 이름

자원 이름은 웹 앱이 자원을 나타내려고 고른 JavaScript 문자열이다.
스케줄링 알고리즘 밖에서는 아무 의미도 없지만
저장소 버킷을 공유하는 모든 agent에 걸쳐 전역이다.
이름을 짓는 방식은 앱이 자유롭게 정한다.[^w3c]
명세는 IndexedDB의 이름 붙은 데이터베이스 안의 이름 붙은
저장소에 대한 트랜잭션 lock을 흉내 내는 예로 다음 조합을 든다.[^w3c]

```js
const name = encodeURIComponent(dbName) + "/" + encodeURIComponent(storeName);
```

하이픈(`-`, U+002D)으로 시작하는 이름은
예약되어 있어 요청하면 예외가 난다.[^w3c]

### lock manager

lock manager는 lock과 lock 요청의 상태를 담는다.
저장소 버킷마다 하나씩 있으며, 같은 저장소 버킷을 공유하고
같은 브라우저에서 열린 페이지와 워커는 서로 관련 없는
브라우징 컨텍스트에 있어도 lock manager를 공유한다.[^w3c]
브라우저 안의 별도 사용자 프로필은 별도 브라우저로 보고,
비공개 브라우징(private browsing) 세션 하나하나도 별도 브라우저로 본다.[^w3c]

### lock이 가진 것

lock은 agent, `clientId`(불투명 문자열), lock manager, 자원 이름,
mode, 그리고 두 개의 프라미스를 가진다.[^w3c]
두 프라미스는 서로 다른 일을 한다.

| 프라미스         | 누가 만드는가                               | 언제 정해지는가                          |
| ---------------- | ------------------------------------------- | ---------------------------------------- |
| waiting promise  | 콜백이 돌려주거나 `async` 함수가 암묵적으로 | 정해지면 lock이 풀린다                   |
| released promise | `request()`가 돌려준다                      | lock이 풀리거나 요청이 중단되면 정해진다 |

콜백이 `async`가 아니고 프라미스가 아닌 값을 반환하면
그 값은 곧바로 이행된 프라미스로 감싸진다.
이 경우 lock은 다음 마이크로태스크에서 풀리고
released promise도 그다음 마이크로태스크에서 이행된다.
그래서 동기 콜백이면 lock은 동기 코드가 도는 동안만 유지된다.[^w3c]

```js
// p1이 released promise, p2가 waiting promise다.
const p1 = navigator.locks.request("resource", (lock) => {
  const p2 = new Promise((r) => {
    // lock을 쓰는 로직. 끝나면 r()을 부른다.
  });
  return p2;
});
```

waiting promise가 이행되든 거부되든 lock manager의 작업 대기열에서 lock이
풀리고, released promise는 waiting promise의 결과로 정해진다.[^w3c]

## 스케줄링 규칙

### 이름별 대기열

lock manager는 자원 이름마다 lock 요청 대기열을 하나씩 가진다.
요청이 승인 가능(grantable)한지는 다음 순서로 정해진다.[^w3c]

1. 대기열이 비어 있지 않은데 이 요청이 대기열의 첫 항목이 아니면 승인할 수 없다.
2. mode가 `exclusive`이면 같은 이름의 잡힌 lock이 하나도 없을 때만 승인한다.
3. mode가 `shared`이면 같은 이름의 잡힌 `exclusive` lock이 없을 때만 승인한다.

명세는 대기열에서 승인할 수 있는 것은 첫 항목뿐이므로, 첫 항목이
승인될 수 없으면 뒤의 항목도 자동으로 승인될 수 없다고 덧붙인다.[^w3c]
lock이 풀리면 대기열을 앞에서부터 처리하며
승인할 수 없는 요청을 만나면 멈춘다.[^w3c]

### 이 규칙이 뜻하는 것

MDN 개요는 대기열의 첫 요청이 승인된다고만 적고, shared lock이 잡혀 있을
때 exclusive 요청이 대기 중이면 새 shared 요청이 어떻게 되는지는 밝히지 않는다.
명세의 규칙을 그대로 따르면 대기 중인 exclusive 요청이 대기열의 첫 항목이므로
새 shared 요청은 대기열 뒤에 서고, 그 exclusive 요청이 끝난 뒤에야 승인된다.
이 결론은 명세의 승인 조건에서 이끌어낸 것이며 명세가 따로 서술한 문장은 아니다.
다만 명세는 시간 제한과 공정성 같은 추가 속성이 스케줄링에 영향을
줄 수 있다고도 적고 있어, 구현이 이 규칙 위에 더 얹을 여지는 열려 있다.[^w3c]

| 이미 잡힌 lock | 대기열 상태    | 새 shared 요청 | 새 exclusive 요청 |
| -------------- | -------------- | -------------- | ----------------- |
| 없음           | 비어 있음      | 승인           | 승인              |
| shared         | 비어 있음      | 승인           | 대기              |
| shared         | exclusive 대기 | 대기           | 대기              |
| exclusive      | 아무 상태      | 대기           | 대기              |

### lock의 종료

문서가 언로드되면 그 문서의 agent가 가진 lock과 요청이 종료된다.
agent가 끝날 때도 그 agent의 남은 요청은 중단되고 남은 lock은 풀린다.[^w3c]
명세는 이 종료 규칙이 현재 워커에만 해당하며, 워커가 종료될 때 단계를
실행할 규범적 방법이 없어 정의가 모호하다고 적는다.[^w3c]
탭을 닫거나 이동했을 때 다른 탭이 lock을 이어받는 동작이 여기에 기대고 있다.

## lock mode

`mode` 옵션이 lock mode를 정하며 값은 `"exclusive"`(기본값)와 `"shared"`다.
명세는 이 둘이 흔한 readers-writer lock 패턴을 모델링한다고 설명한다.[^w3c]

### exclusive

한 번에 한 코드 인스턴스만 쥐어야 하는 lock에 쓴다.
탭과 워커 모두에 적용되고, 자원에 대한 상호 배타적 접근을 나타낸다.
어떤 이름의 exclusive lock이 잡혀 있으면
같은 이름의 다른 lock은 하나도 잡을 수 없다.[^request]

### shared

여러 코드 인스턴스가 자원 접근을 나눠 가져도 될 때 쓴다.
어떤 이름의 shared lock이 잡혀 있으면 같은 이름의 다른 shared lock은 승인되지만
exclusive lock은 잡히거나 승인될 수 없다.[^request]
읽는 쪽이 모두 끝나면 exclusive 쓰기 하나가 lock을 얻고,
그다음에는 또 다른 exclusive 쓰기나 shared 읽기 여럿이 이어질 수 있다.[^w3c]

### 두 mode의 관계

같은 이름의 lock이 이미 잡혀 있을 때 새 요청이 어떻게 되는지는 다음과 같다.
대기열이 비어 있다는 전제이며,
대기 중인 요청이 있을 때는 위 스케줄링 규칙의 표를 따른다.

| 이미 잡힌 lock | 새 요청이 exclusive | 새 요청이 shared |
| -------------- | ------------------- | ---------------- |
| 없음           | 승인                | 승인             |
| exclusive      | 대기                | 대기             |
| shared         | 대기                | 승인             |

### lock 객체에서 mode 읽기

`request()`의 콜백이 받는 `Lock` 객체는 lock의
`name`과 `mode`를 읽기 전용으로 제공한다.
`mode`는 `request()`를 부를 때 넘긴 접근 mode이며,
값은 `"exclusive"`(기본값)와 `"shared"` 중 하나다.[^lock-mode]
같은 `Lock` 인터페이스가 `query()`가
돌려주는 잡혀 있거나 대기 중인 lock의 기록도 나타낸다.[^lock]

```js
function showLockProperties(lock) {
  console.log(`lock 이름: ${lock.name}`);
  console.log(`lock mode: ${lock.mode}`);
}

// mode를 생략하면 "exclusive"가 찍힌다.
navigator.locks.request("my_resource", showLockProperties);
// 명시한 값이 그대로 찍힌다.
navigator.locks.request("my_resource", { mode: "exclusive" }, showLockProperties);
navigator.locks.request("my_resource", { mode: "shared" }, showLockProperties);
```

`ifAvailable`로 요청했는데 lock을 얻지 못하면 콜백은 `Lock` 대신 `null`을
받으므로, `mode`를 읽기 전에 `null` 검사를 먼저 해야 한다.

### readers-writer 패턴

이 shared와 exclusive의 짝은 데이터베이스
트랜잭션 구조에서 흔한 readers-writer 패턴이다.
읽는 쪽은 각각 shared lock을 요청해 동시에 읽고,
쓰는 쪽은 exclusive lock 하나만 잡는다.
IndexedDB API에서는 같은 의미가 `"readonly"`와
`"readwrite"` 트랜잭션으로 드러난다.[^request]

```js
async function doRead() {
  await navigator.locks.request("my_resource", { mode: "shared" }, async () => {
    // 읽는 코드. 여러 이벤트 핸들러, 탭, 워커에서 동시에 돌 수 있다.
  });
}

async function doWrite() {
  await navigator.locks.request(
    "my_resource",
    { mode: "exclusive" },
    async () => {
      // 쓰는 코드. 쓰는 동안 doRead()의 요청은 기다린다.
    },
  );
}
```

두 함수가 같은 이름 `my_resource`를 쓰는 것이 핵심이다.
`doWrite()`가 도는 동안에는 `doRead()`의
`request()` 호출이 쓰기가 끝날 때까지 지연된다.[^request]

bitterblotter는 HTTP 클라이언트에서 인증 토큰에
reader-writer lock을 쓴 경험을 적었다.
토큰 갱신 요청이 진행되는 동안에는 새 요청이 모두 갱신이
끝나기를 기다린 뒤 나가게 했다는 것이다.[^bitterblotter]
요청은 shared, 갱신은 exclusive로 잡는 구성이 이 mode 짝의 전형적인 쓰임이다.

## 옵션

`mode` 말고도 세 가지 옵션이 있다.

### ifAvailable

lock을 바로 얻을 수 없으면 기다리지 않고 요청을 실패시킨다.
이때 콜백은 `null`을 받는다.[^request]
명세는 이 경우를 예상된 상황으로 보아 요청을 거부하지 않고
`null`로 콜백을 부른다고 설명한다.
또 이 확인도 동기로 이루어지지 않으며, 많은 브라우저에서
lock을 줄 수 있는지 알아보려면 프로세스 사이의 통신이 필요하다고 덧붙인다.[^w3c]

```js
await navigator.locks.request(
  "my_resource",
  { ifAvailable: true },
  async (lock) => {
    if (!lock) return; // 이미 누가 쥐고 있으니 빠져나간다
    // lock을 얻었다.
  },
);
```

### steal

같은 이름으로 잡혀 있던 lock을 모두 풀고
요청을 승인하며, 대기 중이던 요청보다 먼저 처리한다.
MDN은 조심해서 쓰라고 경고한다.
이전에 lock 안에서 돌던 코드는 계속 돌므로 새로
lock을 쥔 코드와 충돌할 수 있기 때문이다.[^request]

명세는 빼앗긴 lock의 released promise가 `AbortError`로 거부된다고 적는다.
서비스 워커 같은 조율 지점이 lock을 쥔 탭이 응답하지 않는다고 판단하는 식으로
복구할 수 없는 상태를 발견한 앱이 이 옵션을 쓸 수 있다는 것이 명세의 예다.
명세는 이 옵션을 앱이나 브라우저의 결함 때문에
동작을 예측할 수 없는 상황에서 복구를 시도하는 용도라고 설명한다.
이전에 lock을 쥐었던 코드는 자신이 유일한 접근자라는 보장 없이 계속 실행되고,
옵션을 쓴 코드도 다른 컨텍스트가 여전히 자원에
접근하는 듯 실행되지 않으리라고 보장받지 못한다.[^w3c]

HN 스레드에서는 lock보다 시간 제한이 있는
lease가 낫다는 의견이 나왔다.[^rdsubhas]
hn_throwaway_99는 이 API에서 낡은 lock이
생기는 경우는 콜백이 영원히 걸릴 때뿐이고,
웹에서 흔한 `fetch`는 자체 시간 제한이 있다고 반박했다.[^hn_throwaway_99]
sweetjuly는 보유 시간 제한 뒤에 lock을 빼앗는 안전한 일반 방법은 없다고 보았다.
보유자가 아직 자원을 만지고 있거나 일관되지 않은 상태로 두었을 수 있기 때문이다.
대신 대기 시간 제한은 텔레메트리와 함께 쓰는 것이
유용할 수 있다고 했다.[^sweetjuly]
이 논의는 `steal`이 위험하다는 MDN의 경고와 같은 지점을 가리킨다.

### signal

`AbortController`의 `signal`을 넘기면 아직 승인되지 않은
요청을 중단할 수 있어 요청에 시간 제한을 걸 수 있다.
중단되면 `request()`는 `AbortError`로 거부된다.[^request]
명세에 따르면 거부 사유는 신호의 중단 사유(abort reason)이고,
lock이 이미 승인된 뒤에는 신호가 무시된다.[^w3c]

```js
const controller = new AbortController();
setTimeout(() => controller.abort(), 200); // 최대 200ms만 기다린다
try {
  await navigator.locks.request(
    "my_resource",
    { signal: controller.signal },
    async () => {
      // lock을 얻었다.
    },
  );
} catch (e) {
  if (e.name === "AbortError") {
    // 승인되기 전에 중단되었다.
  }
}
```

### 옵션 조합의 제약

`steal`과 `ifAvailable`을 함께 `true`로 줄 수 없고,
`signal`을 줄 때도 둘 중 어느 것도 `true`일 수 없다.
이름이 하이픈(`-`)으로 시작해도 안 된다.
이런 경우 `request()`는 `NotSupportedError`로 거부된다.[^request]
명세는 여기에 한 가지를 더한다.
`steal`이 `true`이면 mode는 `"exclusive"`여야 한다.[^w3c]

## 오류 정리

명세의 `request()` 단계에 따라 요청이 거부되는 경우를 모으면 다음과 같다.
위에서부터 차례로 검사하며 먼저 걸리는 경우가 적용된다.[^w3c]

| 순서 | 조건                                                 | 거부 사유           |
| ---- | ---------------------------------------------------- | ------------------- |
| 1    | 문서가 fully active가 아님                           | `InvalidStateError` |
| 2    | lock manager를 얻지 못함                             | `SecurityError`     |
| 3    | 이름이 `-`로 시작함                                  | `NotSupportedError` |
| 4    | `steal`과 `ifAvailable`이 둘 다 `true`               | `NotSupportedError` |
| 5    | `steal`이 `true`인데 mode가 `"exclusive"`가 아님     | `NotSupportedError` |
| 6    | `signal`이 있는데 `steal`이나 `ifAvailable`이 `true` | `NotSupportedError` |
| 7    | `signal`이 이미 중단되어 있음                        | 신호의 중단 사유    |

승인 전에 신호가 중단되면 요청이 대기열에서 빠지고
프라미스가 같은 사유로 거부된다.[^w3c]
lock이 승인된 시점에 이미 신호가 중단되어 있었다면 lock은 곧바로 풀린다.[^w3c]
`query()`도 1번과 2번의 두 경우에 같은 이유로 거부된다.[^w3c]

## 상태 조회

`navigator.locks.query()`는 출처의 lock 관리자 상태를 스냅샷으로 돌려준다.
왜 lock을 얻지 못하는지 디버깅할 때 쓸 수 있다.
결과 객체의 `held`와 `pending` 배열은 각각 잡힌 lock과 대기 중인 요청을 담고,
항목은 `name`, `mode`, `clientId`를 가진다.
`clientId`는 `request()`를 부른 컨텍스트의 고유 식별자다.[^query]

```js
const state = await navigator.locks.query();
for (const lock of state.held) console.log("held:", lock.name, lock.mode);
for (const req of state.pending) console.log("pending:", req.name, req.mode);
```

스냅샷이므로 찍은 시점 이후에는 달라질 수 있다.
명세는 데이터가 스크립트에
돌아올 즈음 실제 상태가 이미 바뀌었을 수 있다고 적는다.
결과는 JSON 같은 평범한 데이터이며, `clientId`는 프레임이나 워커 하나를 가리키고
서비스 워커의 `Client.id`와 같은 값이다.[^w3c]

```js
// 명세의 결과 예: 두 컨텍스트가 resource2를 shared로 쥐고 있다.
{
  held: [
    { name: "resource1", mode: "exclusive", clientId: "8b1e730c-..." },
    { name: "resource2", mode: "shared", clientId: "8b1e730c-..." },
    { name: "resource2", mode: "shared", clientId: "fad203a5-..." },
  ],
  pending: [
    { name: "resource1", mode: "exclusive", clientId: "fad203a5-..." },
    { name: "resource1", mode: "exclusive", clientId: "d341a5d0-..." },
  ],
}
```

## 인터페이스

Web Locks API의 인터페이스는 둘이다.

| 인터페이스    | 역할                                                                                                  |
| ------------- | ----------------------------------------------------------------------------------------------------- |
| `Lock`        | 이전에 요청한 lock의 이름과 mode를 제공하며, `LockManager.request()`의 콜백이 받는다.                 |
| `LockManager` | 새 `Lock`을 요청하고 기존 `Lock`을 조회하는 메서드를 제공하며, 인스턴스는 `navigator.locks`로 얻는다. |

다른 인터페이스에는 읽기 전용 속성 `locks`가 더해진다.
창에서는 `Navigator.locks`, 워커에서는
`WorkerNavigator.locks`가 각각 `LockManager`를 돌려준다.
그래서 같은 코드를 탭과 워커 어느 쪽에서든
`navigator.locks.request()`로 부를 수 있다.

명세의 IDL로 보면 `NavigatorLocks` 믹스인이 `locks` 속성을 정의하고
`Navigator`와 `WorkerNavigator`가 이를 포함한다.
`LockManager`와 `Lock`은 `Window`와 `Worker`에 노출되며
모두 보안 컨텍스트에서만 쓸 수 있다.[^w3c]
콜백의 시그니처는 `Lock?`를 받는 `LockGrantedCallback`이라
`null`을 받을 수 있다는 점이 형식에 드러난다.[^w3c]

```webidl
enum LockMode { "shared", "exclusive" };

dictionary LockOptions {
  LockMode mode = "exclusive";
  boolean ifAvailable = false;
  boolean steal = false;
  AbortSignal signal;
};

dictionary LockInfo {
  DOMString name;
  LockMode mode;
  DOMString clientId;
};
```

## 데드락(deadlock)

데드락은 각 쪽이 충족될 수 없는 요청을 기다려 더 진행하지 못하는 상태다.
복잡한 사용에서는 lock을 순서 없이 요청하면 생길 수 있다.
탭 1이 lock A를 쥐고 탭 2가 lock B를 쥔 채,
탭 1이 B를, 탭 2가 A를 요청하면 둘 다 승인되지 않는다.

MDN이 드는 회피 전략은 요청을 중첩하지 않거나,
항상 같은 순서로 요청하거나, 시간 제한을 두는 것이다.
데드락은 lock 자체와 그에 의존하는 코드에만 영향을 주고
브라우저, 다른 탭, 페이지의 다른 스크립트는 영향을 받지 않는다고 한다.

명세의 예는 두 스크립트가 중첩 요청의 순서를 거꾸로 쓰는 경우다.
스크립트 1은 A를 요청한 콜백 안에서 B를 요청하고,
스크립트 2는 B를 요청한 콜백 안에서 A를 요청한다.
두 스크립트가 거의 동시에 돌면 각자 하나씩 쥔 채 멈출 수 있다.
명세는 이 일이 브라우저 전체나 탭을 멈추지 않고 그 기능만 막는다고 적는다.[^w3c]
명세가 권하는 방법은 여러 lock을 항상 엄격한 순서로 얻는 것이다.
이를 위해 자원 이름을 정렬해서
재귀로 하나씩 요청하는 도우미 함수를 보여 준다.[^w3c]

```js
async function requestMultiple(resources, callback) {
  const sorted = [...resources].sort(); // 항상 같은 순서로 요청한다.
  async function requestNext(locks) {
    return await navigator.locks.request(sorted.shift(), async (lock) => {
      locks.push(lock);
      if (sorted.length > 0) return await requestNext(locks);
      return await callback(locks); // 콜백이 끝나면 모든 lock이 풀린다.
    });
  }
  return await requestNext([]);
}
```

명세는 실제로는 라이브러리와 도구가 lock 사용을 무심코 가려 여러 lock의
쓰임이 이처럼 단순하지 않은 경우가 많다고 덧붙인다.[^w3c]

lock을 임의의 시간 동안 쥐고
싶다면 콜백이 직접 풀어 줄 프라미스를 돌려주면 된다.

```js
const { promise, resolve, reject } = Promise.withResolvers();
navigator.locks.request("my_resource", () => promise);
// resolve() 또는 reject()를 부를 때까지 lock이 유지된다.
```

tantalor는 lock을 풀 `release()` 함수가 따로 없어 lock을 붙들고
싶을 때 프라미스로 감싸야 하는 점이 어색하다고 지적했다.[^tantalor]
rockwotj는 JavaScript에 RAII 의미가 없으므로 해제를 잊는 일을
막으려는 설계일 것이라고 추측했다.[^rockwotj]

## 활용 사례

명세는 이 API를 만든 동기로 세 가지 사례를 든다.[^w3c]

문서 편집기가 첫째다.
편집기는 상태를 메모리에 두고
변경 기록을 IndexedDB 같은 저장소와 서버에 저장한다.
같은 문서가 두 탭에서 열리면 한 번에 한 탭만 문서를
바꾸거나 동기화하게 해야 한다.
이를 위해 탭들이 어느 탭이 활성인지 합의하고, 활성 탭이
이동하거나 닫히거나 비정상 종료되면 알아채서 다른 탭이 이어받아야 한다.

데이터 동기화 서비스의 대표 탭(primary tab)이 둘째다.
네트워크 동기화나 대기 데이터 정리 같은 일을 하는 탭 하나를
정하고, 그 탭이 lock을 쥐고 풀지 않는다.
다른 탭의 요청은 대기열에 쌓이고, 대표 탭이 죽으면
대기열의 다른 탭이 lock을 얻어 새 대표가 된다.

IndexedDB의 트랜잭션 모델을 원시 기능으로 내놓는 것이 셋째다.
IndexedDB는 한 출처 안에서 이름 붙은 저장소 여러 개에 걸쳐 읽기는 공유하고
쓰기는 독점하는 접근을 정의한다.
이 개념을 독립된 기능으로 열면 다른 저장소(예를 들어 Cache),
저장소 종류를 가로지르는 작업, 심지어 네트워크 요청 같은
저장소가 아닌 API까지 자원 가용성에 맞춰 스케줄링할 수 있다.

MDN의 `my_net_db_sync` 예가 둘째 사례와 같은 구조다.
여기에 mooreds의 토큰 갱신과 bitterblotter의 인증 토큰 lock이 더해진다.

## 보안과 개인정보

명세는 lock manager의 범위가 개인정보의 경계가 된다고 짚는다.
lock은 잠시 상태를 남기는 수단이고 저장소처럼 통신 수단으로도
쓸 수 있으므로 저장소보다 더 많은 권한을 가져서는 안 된다.
브라우저가 저장소를 더 잘게 나누면 lock에도 같은 분할을 적용해야 한다.
예를 들어 개인정보 때문에 최상위 페이지와 같은 출처의 교차 출처 iframe에
서로 다른 저장소 파티션을 주는 브라우저는 lock도 같게 나누어야 한다.[^w3c]
이 원칙은 웹 앱 저자에게도 합리적인 기대를 준다.
저장소 자원에 lock을 걸었다면 같은 출처의 모든 브라우징
컨텍스트가 같은 상태를 보아야 한다는 것이다.[^w3c]

비공개 브라우징 세션은 별도 브라우저로 취급된다.
세션 밖과 안에서 요청하거나 쥔 lock은 서로 영향을 주지 않는다.
이는 사이트가 세션이 비공개인지 알아내는 것을 막고,
두 세션 사이의 통신 수단이 생기는 것도 막는다.[^w3c]
구현은 lock이 출처를 넘지 않도록 해야 한다.
넘으면 두 출처의 스크립트 사이에 통신 부채널이 생기거나, 한 출처의
스크립트가 다른 출처의 동작을 방해하는 서비스 거부가 가능해진다.[^w3c]

W3C TAG의 자체 점검표에 대해 명세는 다음과 같이 답한다.
개인 식별 정보나 가치가 높은 데이터를 다루지 않고,
브라우징 세션을 넘어 지속되는 상태나 교차 출처의 지속 상태를 새로 만들지 않으며,
출처가 지금 접근할 수 없는 데이터를 새로 드러내지도 않는다.
새로운 스크립트 실행·로딩 수단도 열지 않고,
위치·센서·로컬 환경·다른 기기·네이티브 UI에 대한 접근도 주지 않는다.
모든 자원 이름은 웹 앱이 제공하므로 임시 식별자도 노출하지 않으며,
이 API는 기기에 데이터를 저장하지 않는다.[^w3c]

berkes가 보안 컨텍스트가 필요하다고
본 이유와 위의 경계 설명은 같은 문제를 다른 쪽에서 본 것이다.

## 비평

### lock은 이름이지 자원의 보호 장치가 아니다

개요 문서는 lock을 웹 앱이 고른 이름으로 구분되는 추상 개념이라고 설명한다.
명세도 자원 이름이 스케줄링 알고리즘 밖에서는 아무 의미가 없다고 적는다.
이 설명대로라면 lock은 같은 이름을 요청하는 코드끼리만 조율하며,
이름을 요청하지 않고 자원을 직접 건드리는 코드는 막지 못한다.
두 문서 모두 이 점을 경고로 적지 않으므로, 한 자원을 만지는 모든 경로가 같은
이름의 lock을 거치게 하는 규율은 앱이 직접 세워야 한다.

### steal은 선점일 뿐 중단이 아니다

`steal`로 lock을 빼앗겨도 이전에 lock 안에서 돌던 코드는 멈추지 않는다.
MDN의 경고는 이 점을 짚지만 빼앗긴 쪽이 이를 알아차릴 방법은 설명하지 않는다.
명세는 빼앗긴 lock의 released promise가 `AbortError`로 거부된다고 적는다.
그런데 이 프라미스는 `request()`를 부른 쪽이 받는 값이다.
콜백 안에서 돌고 있는 코드가 직접 이 신호를 받는지는 서술되지 않으므로 `steal`을
쓰는 설계에서는 lock 안의 코드가 중단 신호를 스스로 확인하는 구조가 필요하다.

### 대기열 규칙이 개요 문서에서 빠져 있다

개요는 대기열의 첫 요청이 lock이 풀릴 때 승인되고
shared lock이 잡혀 있으면 다른 shared lock이 승인된다고만 적는다.
읽기가 끊이지 않는 환경에서 쓰기가
오래 기다릴 수 있는지는 이 두 문장만으로 알 수 없다.
명세의 승인 조건은 첫 항목만 승인할 수 있다고
정하므로 대기 중인 쓰기 뒤에 온 읽기는 기다린다고 읽힌다.
그러나 이는 조건에서 끌어낸 해석이고, 명세가 시간 제한과 공정성 같은 추가
속성이 스케줄링에 영향을 줄 수 있다고 열어 두었으므로 쓰기 지연이
중요한 앱은 대상 브라우저에서 이 동작을 따로 재어 봐야 한다.

### 작업 초안의 지위와 보편적 지원이 어긋난다

명세는 작업 초안이며 언제든 바뀌거나 대체될 수 있다고 스스로 밝힌다.
같은 시기에 Can I use는 이 기능이 주요 브라우저 전부에서
2022년 3월부터 동작하고 지원 비율이 97%를 넘는다고 적는다.
구현이 명세의 확정보다 앞서 퍼져 있으므로, 기능 자체를 쓰는 데는 위험이 작더라도
명세가 아직 손대고 있는 부분에 기대는 설계는 달라질 여지를 감안해야 한다.
명세가 이후 다듬겠다고 표시해 둔 곳은 lock manager를
저장소 버킷에서 얻는 통합 부분과 워커 종료 시 lock을 거두는 규칙이다.[^w3c]

### 기다리는 lock은 사용자에게 멈춤으로 보일 수 있다

bryanrasmussen은 한 탭이 lock을 쥐고 있어 다른 탭이 갱신하지 못하면
사용자는 앱이 고장 났다고 느끼지 않겠느냐고 물었다.[^bryanrasmussen]
MDN은 이 현상을 다루지 않고 `ifAvailable`과 `query()`를 도구로 줄 뿐이다.
기다리는 쪽이 사용자에게 상태를 알리는 방식은 앱이 정해야 한다.

### 열려 있는 탭에는 옛 버전의 코드가 있다

mmazing은 lock 관련 버그를 고친 뒤에도 옛 버전 코드로 열려 있는 탭이
lock을 잘못 쓸 수 있는데, 그런 탭을 어떻게 다루느냐고 물었다.
lock 이름을 바꾸는 것이 한 방법일 수 있다고 덧붙였다.[^mmazing]
lock은 코드 버전이 아니라 이름만 공유하므로,
배포할 때 두 버전이 동시에 떠 있는 상황을 시험해야 한다.

### 데드락 회피책의 무게가 다르다

MDN이 드는 세 전략은 요청을 중첩하지 않거나,
순서를 정하거나, 시간 제한을 두는 것이다.
`signal`로 시간 제한을 거는 방법은 코드로 보여 주지만,
순서를 정하는 규칙은 MDN에 예시가 없다.
명세가 이름을 정렬해 차례로 요청하는 도우미를 보여 주므로 이 빈자리는 메워진다.
다만 명세도 라이브러리가 lock 사용을 가리면 이 규칙을 지키기 어렵다고
인정하므로, 여러 lock을 함께 쥐는 설계에서는 이 규칙을 문서화해 두는 것이 좋다.

## 체크리스트

- 같은 자원을 만지는 모든 코드 경로가 같은 이름의 lock을 요청하는가.
- 읽기만 하는 코드는 `shared`, 쓰는 코드는 `exclusive`로 요청하는가.
- 기다릴 수 없는 작업에는 `ifAvailable`을 쓰고 `null` 콜백을 처리하는가.
- 오래 기다릴 수 있는 요청에 `signal`로 시간 제한을 걸었는가.
- `AbortError`를 잡아 처리하는가.
- 여러 lock을 쥔다면 요청 순서가 항상 같은가.
- `steal`을 쓴다면 빼앗긴 쪽 코드가 계속 도는 상황을 다뤘는가.
- 이름이 `-`로 시작하지 않는가.
- 콜백이 동기 함수라서 lock이 곧바로 풀리는 일은 없는가.
- 지원 브라우저 하한(Chrome 69, Edge 79,
  Safari 15.4, Firefox 96)이 대상에 들어 있는가.

## 기억할 원칙

### lock은 짧게 쥐고 이름으로 규율한다

lock은 콜백이 끝나야 풀리므로 그 안에서
기다리는 시간이 곧 다른 탭이 막히는 시간이다.
오래 걸리는 외부 대기를 lock 안에 넣지 않는 것이 첫 원칙이다.
자원마다 이름을 하나로 정하고 모든 접근 경로가 그 이름을 쓰게 한다.

### mode로 의도를 드러낸다

읽기 경로는 `shared`, 쓰기 경로는 `exclusive`로 요청하면
코드를 읽는 사람이 어떤 접근이 겹쳐도 되는지 알 수 있다.
기본값이 `exclusive`이므로, 아무것도 적지 않은 요청은 가장 보수적인 쪽이 된다.

### 이름별 대기열을 머릿속에 둔다

모든 요청은 자원 이름마다 하나뿐인 대기열의 첫 항목이 되어야 승인된다.
그래서 대기 중인 요청 하나가 그 뒤의 요청을 모두 막을 수 있다.
오래 기다릴 수 있는 요청에는
`signal`을 달아 대기열에서 스스로 빠져나올 길을 둔다.

---

[^request]: MDN, [LockManager: request() method](https://developer.mozilla.org/en-US/docs/Web/API/LockManager/request), 2025-11-03

[^query]: MDN, [LockManager: query() method](https://developer.mozilla.org/en-US/docs/Web/API/LockManager/query), 2024-03-06

[^lock-mode]: MDN, [Lock: mode property](https://developer.mozilla.org/en-US/docs/Web/API/Lock/mode), 2025-11-03

[^lock]: MDN, [Lock](https://developer.mozilla.org/en-US/docs/Web/API/Lock), 2025-11-03

[^w3c]: W3C, [Web Locks API](https://www.w3.org/TR/2026/WD-web-locks-20261112/), 2026-11-12

[^w3c-ko]: htmlspecs, [Web Locks API (한국어 번역)](https://ko.htmlspecs.com/web-locks/), 2026-11-12

[^caniuse-locks]: Can I use, [Locks](https://caniuse.com/?search=web-locks)

[^caniuse-lock]: Can I use, [Lock API](https://caniuse.com/mdn-api_lock)

[^hn-42101434]: <https://news.ycombinator.com/item?id=42101434>

[^gn-17727]: <https://news.hada.io/topic?id=17727>

[^chrismorgan]: <https://news.ycombinator.com/item?id=42105155>

[^berkes]: <https://news.ycombinator.com/item?id=42105964>

[^mooreds]: <https://news.ycombinator.com/item?id=42102871>

[^endgame]: <https://news.ycombinator.com/item?id=42104471>

[^Spivak]: <https://news.ycombinator.com/item?id=42104594>

[^SigmundA]: <https://news.ycombinator.com/item?id=42103882>

[^bitterblotter]: <https://news.ycombinator.com/item?id=42111461>

[^rdsubhas]: <https://news.ycombinator.com/item?id=42102825>

[^hn_throwaway_99]: <https://news.ycombinator.com/item?id=42102940>

[^sweetjuly]: <https://news.ycombinator.com/item?id=42103693>

[^tantalor]: <https://news.ycombinator.com/item?id=42102123>

[^rockwotj]: <https://news.ycombinator.com/item?id=42102185>

[^bryanrasmussen]: <https://news.ycombinator.com/item?id=42105251>

[^mmazing]: <https://news.ycombinator.com/item?id=42104601>
