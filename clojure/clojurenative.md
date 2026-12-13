# jank의 ClojureNative 개명

원문: [jank is being renamed to ClojureNative](https://jank-lang.org/blog/2026-12-11-clojurenative/)

HN 토론: <https://news.ycombinator.com/item?id=50857365> (325점, 63개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/dghvwf/jank_is_being_renamed_clojurenative> (93점, 8개 댓글)

GN 토론: <https://news.hada.io/topic?id=38834>

## 요약

Jeaye Wilkerson이 2026년 12월 11일에 쓴 글이다.
Clojure의 네이티브 방언인 jank의 이름을 ClojureNative로 바꾼다는 발표이며,
전환은 몇 주에 걸쳐 진행되고 베타 릴리스 이전에 끝낼 계획이다.

개명의 경위는 Clojure Conj 2026으로 거슬러 올라간다.
Rich Hickey가 Conj에서 Wilkerson에게 다가와
Clojure라는 이름을 jank에 주겠다고 제안했다고 한다.
둘은 ClojureC++, ClojureCPP 같은 이름을 이야기했고,
Hickey는 Clojure 커뮤니티가 Clojure라는 이름 아래서 더 잘 하나가 된다고 전했다.
Wilkerson은 Conj 이후 몇 주 동안 고민했고, Scala Native와 Kotlin Native의
사례를 살핀 뒤 ClojureNative를 제안해 Hickey의 수락을 받았다.

글은 jank가 2022년에 Clojure 방언이 된 뒤 지난 4년간 개발을
모두 공개로 진행했고, 블로그 글을 수십 편 쓰고
강연을 여러 번 했으며 Twitch 방송으로 협업했다고 돌아본다.
그 사이 네 명의 개발자를 멘토링했다고도 적는다.
Wilkerson은 성공하는 오픈소스는 기술 문제보다 사람 문제에 가깝고, 사람들이
기술 쪽을 LLM으로 완전히 자동화하는 지금은 그 성격이 더 강해졌다고 쓴다.

이전 계획은 이용자에게 다음과 같이 보인다.

- 패키지 이름은 Ubuntu, Homebrew, Nix, AUR 등에서 `clojurenative`가 된다.
- `jank` 바이너리는 `cljn`으로 대체되며 사용 중단 대상이 된다.
- `.jank` 확장자는 `.cljn`으로 대체된다.
- `:jank` reader conditional은 `:cljn`으로 대체된다.
- `lein-jank` 등 기존 패키지는 새 clojurenative 조직에서 공개된다.

Wilkerson은 CLJS(JS), CLJR(CLR),
CLJD(Dart)에 이어 CLJN(Native)이 생긴 셈이라고 설명한다.
옛 이름의 `jank` 바이너리 래퍼, `.jank` 확장자,
`:jank` reader conditional은 전환을 돕기 위해 한동안 지원하다가 결국 제거한다.
전환의 세부 단계는 GitHub 이슈 1032에 정리되어 있으며, 이 이슈는 코드,
GitHub 조직, 공개 패키지, 웹사이트, 소셜 플랫폼에 걸친 작업을 목록으로 적는다.
2026년 10월 8일에 열린 이 이슈의 현재 체크리스트에서는 블로그 글,
GitHub 저장소와 프로필, Slack 채널, Discord 서버,
YouTube가 완료로 표시되어 있고, CMake, 컴파일러·런타임 코드, 파일 확장자,
웹사이트, 패키지 배포, 일부 소셜 계정은 미완료로 남아 있다.[^issue]

## 분석

### 개명의 근거는 이름을 통한 커뮤니티 통합이다

Wilkerson이 전하는 Hickey의 논리는 방언을 따로 이름 짓기보다 Clojure라는
이름 아래 모으는 편이 커뮤니티를 하나로 묶는다는 것이다.
Wilkerson은 Scala Native와 Kotlin Native가 이미 있는 환경을 보고
`<언어>Native` 형태를 골랐고, 이는 ClojureScript, ClojureCLR, ClojureDart처럼
Clojure 뒤에 실행 대상을 붙이는 기존 방언들의 이름과 같은 패턴이다.
Lobste.rs에서 mplant는 Clojure 방언이 이렇게 많은데 자바 버전만
접미어 없이 공식 Clojure라고 불리는 점이 이상하다고 적었다.[^mplant]
Wilkerson은 Clojure라는 말이 커뮤니티 안에서 생태계 전체를 가리키게 되었으며,
구분이 필요할 때는 Clojure JVM이라고 부른다고 답했다.[^jeaye-lobsters]

### 이전 계획은 식별자를 층위별로 나눈다

개명이 바꾸는 것은 이름 하나가 아니라 여러 층위의 식별자다.
패키지 이름, 실행 파일 이름, 파일 확장자, reader conditional의 키워드,
배포 조직이 각각 바뀌고, 각 층위마다 옛 이름이 얼마나 오래 남는지가 다르다.
Wilkerson은 `jank` 바이너리 래퍼와 `.jank` 확장자,
`:jank` reader conditional을 한동안 유지하겠다고 하면서도 기간은 밝히지 않았다.
그래서 이용자 쪽에서 해야 할 변경은 날짜가
아니라 이 세 가지 유지 항목의 제거 시점에 달려 있다.

### 이름이 가진 정체성의 비용도 인정한다

글은 이 개명이 Clojure에 더 가까워지고 브랜드에 대한 신뢰를 높이며,
jank가 최고 수준의 Clojure 방언이 되겠다는 뜻을 보여 준다고 평가한다.
동시에 Wilkerson은 11년 동안 jank라고
말하고 써 왔으니 한동안 실수해도 이해해 달라고 적는다.
HN에서 Wilkerson 본인은 이름을 사랑하지만
공식 네이티브 Clojure 방언으로 받아들여지는 영광을 놓칠 수 없었다며
씁쓸하면서도 설레는 마음이라고 썼다.[^Jeaye]
같은 스레드에서 fud101은 jank라는 이름이 자신에게 이 프로젝트의 매력 가운데
90%였다고 적었고,[^fud101] 0cf8612b2e1e는 사라진 굿즈 가능성을 아쉬워하며
채택에는 좋은 결정이라고 했다.[^0cf8612b2e1e]

## 비평

### 개명의 핵심 사실은 한 사람의 서술에 의존한다

개명의 출발점은 Conj에서 있었던 Hickey와의 대화인데,
글에는 이 제안을 확인하는 Clojure 쪽의 별도 진술이 없다.
HN에서 swannodette는 Conj에서 이 이야기를 소문으로 들었다고 적어,
소식이 커뮤니티에 이미 퍼져 있었음을 보여 준다.[^swannodette]
그러나 이는 Wilkerson의 서술이 사실이라는 확인이
아니라 그 서술이 커뮤니티에 일찍 전해졌다는 정황이다.
Clojure라는 이름을 어떤 조건으로 쓸 수 있는지,
이름의 사용에 어떤 제한이 따르는지는 글에 적혀 있지 않다.

### 일정과 종료 시점이 열려 있다

전환이 몇 주에 걸쳐 일어나고 베타 이전에 끝난다는 것은 큰 틀의 일정일 뿐이다.
래퍼와 확장자와 reader conditional을
언제까지 지원하는지는 한동안이라고만 표현된다.
이슈의 체크리스트도 컴파일러·런타임 코드와 패키지 배포 같은
핵심 항목이 아직 미완료이므로, 이용자는 이름이 바뀐 시점과 도구가
완전히 바뀐 시점이 다를 수 있음을 전제로 해야 한다.[^issue]

### 새 이름은 다른 용법과 겹칠 수 있다

네이티브 Clojure라는 말은 GraalVM native-image로
빌드한 Clojure 프로그램을 가리킬 때도 쓰인다.
그 경우의 Clojure는 JVM 위의 Clojure를 네이티브 실행 파일로 만든 것이고,
ClojureNative는 C++과 LLVM 위에서 동작하는 별개의 구현이다.
이름만으로는 둘을 구별하기 어렵고, 검색 결과나 문서가 섞일 가능성이 있다.
HN에서 aannnniiee는 이 발표를 처음 보고 농담인지 아닌지 알 수 없었다고
적었고, 2025년 만우절의 개명 장난 때문에 그렇게 느꼈다고 했다.[^aannnniiee]
Wilkerson은 개명 장난이 반복되어 양치기 소년 같은 면이 있지만
이번 발표는 진짜라고 답했다.[^Jeaye-reply]

## 인사이트

### 이름은 프로젝트의 소속을 바꾼다

개명은 jank가 독립 언어에서 Clojure 가족의 한 방언으로 위치를 옮기는 일이다.
CLJS, CLJR, CLJD에 CLJN이 더해지면서 jank는 같은 접미어 규칙 아래 놓이고,
`.cljc` 같은 공용 코드에서 실행 환경을 고르는
reader conditional에서도 다른 방언들과 나란히 서게 된다.
HN에서 ducktective는 ClojureNative가 길어 입에 붙지 않지만
`cljn`이라는 줄임말이 실용적이라고 평했다.[^ducktective]
이름이 길수록 일상에서는 줄임말이 이름을 대신하므로,
실제 정체성이 되는 쪽은 `cljn`일 수 있다.

### 개명 비용은 라이브러리 작성자에게 오래 남는다

reader conditional에 `:jank` 분기를
적어 둔 공용 라이브러리는 `:cljn`으로 옮겨야 한다.
Wilkerson이 옛 키워드를 한동안 지원하겠다고
한 것은 이 부담을 줄이기 위한 것이다.
하지만 옛 이름이 사라지는 시점에는 두 키워드를 함께 적은 코드가 정리되어야 하고,
이용자 쪽 스크립트에 들어 있는 `jank` 바이너리 호출도 바뀌어야 한다.
개명의 일정이 사용자에게 주는 영향은 발표일이
아니라 래퍼 지원이 끝나는 날에 결정된다.

### 사람 문제라는 주장은 이름이 기술이 아님을 보여 준다

Wilkerson은 기술 쪽이 LLM으로 자동화되는 지금은
오픈소스의 성패가 사람 문제에 더 가깝다고 쓴다.
HN에서 abc_lisper는 LLM 덕분에 Clojure 프로그래머가
훨씬 늘어 이 전환을 쉽게 할 수 있을 것이라고 적었다.[^abc_lisper]
두 말을 이어 보면, 코드를 옮기는 일은 자동화로 싸지지만
어떤 이름 아래 모일지는 자동화되지 않는 결정이다.
Lobste.rs에서 krig는 C++에 대한 선입견 때문에 회의적이었다가 Conj 발표를 보고
설득되었다고 적었고,[^krig] sfp는 Clojure에 관심이 없었지만
C++ 템플릿과의 상호 운용 기능 때문에 jank를 써 보겠다고 했다.[^sfp]
새 이름이 Clojure 쪽 이용자에게는 소속감을, C++ 쪽 이용자에게는 낯선 언어의
이름을 주기 때문에, 두 집단이 이 개명을 받아들이는 방식은 다를 수 있다.

---

[^issue]: jank-lang, [Rename to ClojureNative](https://github.com/jank-lang/jank/issues/1032), 2026-10-08

[^mplant]: <https://lobste.rs/s/dghvwf/jank_is_being_renamed_clojurenative#c_vfv1ew>

[^jeaye-lobsters]: <https://lobste.rs/s/dghvwf/jank_is_being_renamed_clojurenative#c_mltw5q>

[^krig]: <https://lobste.rs/s/dghvwf/jank_is_being_renamed_clojurenative#c_uew9md>

[^sfp]: <https://lobste.rs/s/dghvwf/jank_is_being_renamed_clojurenative#c_hhcd8m>

[^Jeaye]: <https://news.ycombinator.com/item?id=50858393>

[^fud101]: <https://news.ycombinator.com/item?id=50861926>

[^0cf8612b2e1e]: <https://news.ycombinator.com/item?id=50858725>

[^swannodette]: <https://news.ycombinator.com/item?id=50858730>

[^aannnniiee]: <https://news.ycombinator.com/item?id=50861245>

[^Jeaye-reply]: <https://news.ycombinator.com/item?id=50861955>

[^ducktective]: <https://news.ycombinator.com/item?id=50859211>

[^abc_lisper]: <https://news.ycombinator.com/item?id=50860054>
