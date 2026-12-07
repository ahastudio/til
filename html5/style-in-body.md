# body 안의 style 요소

원문: [style in body is now valid HTML](https://olliewilliams.xyz/blog/style-in-body-now-valid/)

HN 토론: <https://news.ycombinator.com/item?id=50766658> (31점, 18개 댓글)

## 요약

Ollie Williams가 2026년 12월 1일에 올린 글이다.
HTML 검증기가 최근 갱신되어 `<style>` 요소를 `<head>`가
아니라 `<body>` 안에 두는 것이 유효해졌다는 소식이다.
브라우저에서는 늘 작동했지만 지금까지는 엄밀히 유효하지 않았다고 한다.
다만 두 가지 조건을 지켜야 한다.

첫째, `<style>` 요소는 부모의 첫 번째 자식이어야 한다.
둘째, `<style>` 안의 모든 규칙은 `@scope` 규칙 안에 있어야 한다.
글은 `<div>` 바로 안쪽 첫 자리에 `<style>`을 두고
`@scope { h1 { ... } }`로 감싼 예를 유효하다고 보여 준다.
반대로 `<h1>` 뒤에 `<style>`을 두고
규칙을 `@scope` 밖에 쓴 예는 여러 이유로 유효하지 않다고 한다.

## 분석

### 조건이 묶인 이유

글은 두 조건의 이유를 따로 풀지 않는다.
`<style>`이 부모의 첫 자식이어야 하는 것은 규칙이 적용되는 범위를 부모 요소로
한정해 읽기 위한 위치 약속으로 볼 수 있고, `@scope` 안에 넣으라는
조건은 규칙이 문서 전체가 아니라 부모 요소 아래에만 적용되게 한다.
HN에서 mkl은 body 안의 `<style>`이 오래전부터 유효했지만
전체 문서에 적용되었다고 짚고, 이전에는 `scoped` 속성이
그 문제를 풀려 했으나 정착하지 못했다고 적었다.[^mkl]
지금의 조건은 `scoped`의 목표를 `@scope`로 이어받은 것이다.

### 유효성과 파싱의 구분

edflsafoiewq는 HN에서 head와 body 바깥에 태그가 나오면 파서가 필요한 만큼 html,
head, body 단계를 진행해 그 태그가 나올 수 있는 첫 문맥으로
가는 것이 파싱의 규칙이라고 적었다.[^edflsafoiewq]
그에 따르면 이 글의 `<style>`은
위치에 따라 적용 대상이 달라진다는 점에서 더 흥미롭다.
tannhaeuser는 html, head, body의 시작·끝 태그가
DOCTYPE(SGML DTD)이 쓰이던 때부터 생략할 수 있었고
파서가 유일하게 추론되는 곳에 태그를 넣어 준다고 설명했다.[^tannhaeuser]

## 비평

### 검증기가 따라잡은 현실

hyperhello는 HN에서 조건을 어기면 작동이 멈추는 것이
아니라 브라우저는 늘 하던 대로 한다고 적었다.[^hyperhello]
socalgal2도 모든 브라우저가 15~20년간 허용했다고 하면서
스펙이 오래 현실을 따라오지 못한 것 같다고 적었다.[^socalgal2]
글의 소식은 검증기의 판정이 바뀐 것이어서 브라우저의 동작은 달라지지 않는다.
그러므로 이 변경이 실제로 바꾸는 것은 검증 도구를 쓰는 팀의 경고 목록이다.

### 조건의 실효성

글이 제시한 두 조건은 검증기가 모두 검사한다는 말이 아니다.
hyperhello는 규칙이 `@scope` 안에 있어야 한다는 조건을
어겨도 브라우저가 막지 않는다고 지적했다.[^hyperhello]
1317은 invalid 예시가 왜 여러 이유로 유효하지 않은지 풀어 달라고 물었다.[^1317]
글이 이유를 나열하지 않아서 독자는 `<style>`의
위치와 `@scope`의 부재를 스스로 대조해야 한다.
유효하다고 하는 조건과 브라우저가 실제로
받아들이는 범위가 다르다는 점은 글에 나오지 않는다.

### 문서 구조에 대한 반응

whycombinetor는 DOCTYPE 뒤에 html, body, head 태그 없이
내용을 바로 써도 Firefox와 Chrome에서 잘 된다고 적었다.[^whycombinetor]
socalgal2는 `<html lang="en">`처럼 언어를
선언하려면 html 태그가 필요하다고 짚었다.[^socalgal2-lang]
Gualdrapo와 newAccount2025는 웹 프런트엔드의
문법이 점점 복잡해지는 것에 불만을 적었다.[^newAccount2025]
유효성의 범위가 넓어진 것이 편의일 수도, 복잡성일 수도
있다는 점은 이 소식이 가리키는 방향에 대한 평가가 갈린다는 뜻이다.

## 인사이트

### 스코프가 위치로 정해지는 CSS

body 안의 `<style>`이 `@scope`와 짝을 이루면 CSS가 컴포넌트 단위로 놓일 수 있다.
규칙을 쓴 자리 바로 옆에 요소가 있어서 지워도 다른 곳이 영향을 받지 않는다.
CSS-in-JS 없이 이 구조를 쓰는 길이 열린 셈이어서, Gualdrapo의 말처럼 관심사
분리가 종이 위에서만 아름다웠다는 반응과 만나는 지점이다.[^Gualdrapo]
선택은 전역 규칙과 지역 규칙을 한 파일에 둘 것인지에 있다.

### 검증 도구가 정하는 관행

규칙이 실제로 강제되지 않아도 검증기가 허용하면
그 구성은 관행이 되고 문서와 교육 자료에 들어간다.
이번 변경으로 이전에는 경고로 걸렸던 패턴이
통과하게 되어 팀의 린트 설정이 현실의 코드에 맞춰질 수 있다.
다음으로 볼 것은 검증기가 `@scope` 안에 있지 않은
규칙을 얼마나 엄격하게 거르는가이다.

---

[^mkl]: <https://news.ycombinator.com/item?id=50789766>

[^edflsafoiewq]: <https://news.ycombinator.com/item?id=50789812>

[^tannhaeuser]: <https://news.ycombinator.com/item?id=50790038>

[^hyperhello]: <https://news.ycombinator.com/item?id=50789770>

[^socalgal2]: <https://news.ycombinator.com/item?id=50789825>

[^1317]: <https://news.ycombinator.com/item?id=50789811>

[^whycombinetor]: <https://news.ycombinator.com/item?id=50789748>

[^socalgal2-lang]: <https://news.ycombinator.com/item?id=50789830>

[^newAccount2025]: <https://news.ycombinator.com/item?id=50790252>

[^Gualdrapo]: <https://news.ycombinator.com/item?id=50789946>
