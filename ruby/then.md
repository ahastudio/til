# Ruby의 then 메서드

원문: [Beautify Ruby code with #then](https://medium.com/coverwallet-engineering/f1d8419f4fd1)

원문: [The 'then' Ruby Keyword - What is it?](https://benkoshy.github.io/2024/12/09/then-ruby-keyword.html)

HN 토론: <https://news.ycombinator.com/item?id=44465732> (2점, 3개 댓글)

## 개요

`then`은 Ruby의 `Kernel` 모듈에 있는 메서드다.
자기 자신(`self`)을 블록에 넘기고 블록의 결과를 돌려준다.[^then-doc]
`yield_self`는 `then`의 별칭이다.[^yield-doc]

이 문서는 `then`을 다룬 두 글을 함께 읽는다.
하나는 Coverwallet Engineering 블로그에
Mike Andrianov가 2020년 10월 16일에 올린 2분짜리 글이다.
다른 하나는 Ben Koshy가 2024년 12월 9일에 쓴 블로그 글이다.
두 글은 같은 문제에서 출발한다.
한 단계의 출력이 다음 단계의 입력이 되는
코드를 중간 변수와 중첩 호출 없이 어떻게 쓸 것인가라는 문제다.

### 도입된 때

Andrianov는 Ruby 2.5부터 `yield_self`가 들어왔고
나중에 `then`이 더해졌다고 쓴다.
HN에서 vidarh는 `yield_self`가 2.5에,
`then`이 별칭으로 2.6에 들어왔다고 정리했다.[^vidarh]
Koshy는 글 끝에서 `then`이 `yield_self`와 같아 보인다고 적는다.

## 풀려는 문제

### 변수를 쓰는 방식과 중첩 호출

Koshy의 첫 예는 문자열을 정수로 바꾸고 1을 더한 뒤 세제곱해 돌려주는 함수다.
각 단계가 변수에 담겨 있어 동작은 분명하지만, 한 단계의
출력이 다음 단계의 입력이라는 구조가 코드에서 바로 드러나지 않는다.

```ruby
def operation_1(a)
  a_int = a.to_i
  sum = a_int + 1
  cube = sum ** 3
  return cube
end
```

한 줄로 압축하면 더 짧아진다.
Koshy는 이쪽이 간결하지만 읽고 이해하는 데 여전히 머릿속 부담이 든다고 평가한다.

```ruby
def operation_2_dense(a)
  (a.to_i + 1) ** 3
end
```

Andrianov는 Elixir에서 이 문제를 어떻게 푸는지에서 시작한다.
함수 호출을 중첩하면 읽기 어렵고, 파이프 연산자 `|>`가 앞 식의
결과를 다음 호출에 넘겨 같은 코드를 명확하게 만든다는 것이다.

```elixir
def list_teams(user) do
  user
  |> Accounts.access_token()
  |> Client.get_teams()
  |> fetch_apps_for_teams()
end
```

## then으로 쓰기

### 체인으로 바꾸기

Koshy는 같은 함수를 `then` 체인으로 쓴다.
각 단계가 이전 단계의 결과를 블록 인자로 받는다.

```ruby
def curry(a)
  a.then { |i| i.to_i }
   .then { |i| i + 1 }
   .then { |i| i ** 3 }
end
```

여기서 한 걸음 더 나아가, 블록 안에서 이름 있는 메서드를 부른다.
각 단계의 구현이 `add_one`과 `cube`라는 이름 뒤로 숨고,
체인은 무엇을 하는지만 표현한다.
Koshy는 이 메서드들을 mixin으로 옮길 수도 있다고 덧붙인다.

```ruby
def curry_2(a)
  a.then { |i| i.to_i }
   .then { |i| add_one(i) }
   .then { |i| cube(i) }
end
```

Andrianov의 예는 실무 코드에 가깝다.
통합 팀에서 API 응답을 자주 다루는데, 다중 파트(multipart) 응답 본문에서
PDF를 꺼내 업로드하고 그 URL로 후속 처리를 하는 코드다.
Ruby 2.5 이전에는 중간 결과를 변수에 계속 담아야 했다.

```ruby
def handle_response(response)
  multipart_parts = response.body.split(delimiter)
  quote_pdf_part = multipart_parts.find { |part| part.include?(quote_filename) }
  pdf = quote_pdf_part.split(pdf_content_type).last
  url = UploadService.new.upload(pdf, doc_bucket_key)
  policy_binding.add_cover_and_notify(url)
end
```

`then`을 쓰면 변수 없이 한 줄에 한 단계씩 이어진다.

```ruby
def handle_response(response)
  response
    .body
    .then { |body| body.split(delimiter) }
    .then { |parts| parts.find { |part| part.include?(quote_filename) } }
    .then { |part| part.split(pdf_content_type).last }
    .then { |pdf| UploadService.new.upload(pdf, doc_bucket_key) }
    .then { |url| policy_binding.add_cover_and_notify(url) }
end
```

Ruby 공식 문서도 `then`의 좋은 용도로
메서드 체인 안의 값 파이핑을 든다.[^then-doc]

### 조건이 들어갈 때

Andrianov는 조건에 따라 단계를 건너뛰는 경우도 체인으로 쓸 수 있다고 보인다.
쿼리 객체에 파라미터가 있을 때만 조건을 덧붙이는 코드는 보통 변수를 재할당한다.

```ruby
def subscriptions
  subscriptions = Subscription.premium
  subscriptions = subscriptions.limit(params[:limit]) if params[:limit]
  subscriptions = subscriptions.where(status: params[:status]) if params[:status]
  subscriptions
end
```

`then`과 삼항 연산자로 바꾸면 조건에
해당하지 않을 때 받은 객체를 그대로 돌려준다.

```ruby
def subscriptions
  Subscription
    .premium
    .then { |subs| params[:limit] ? subs.limit(params[:limit]) : subs }
    .then { |subs| params[:status] ? subs.where(status: params[:status]) : subs }
end
```

Andrianov는 이 요령이 코드를 더 일관되고
명확하게 하고 불필요한 할당을 막아 준다고 맺는다.

## 실제 코드에 대 보기

Koshy는 배운 것을 직접 코드에 대 보라고 권한다.
읽고 나면 잊어버리기 쉬워서, 읽고 있는 코드베이스에서
직접 고쳐 써 보는 것이 도구를 레퍼토리에 더하는 길이라는 이유다.
그는 두 곳을 예로 든다.

### tap을 then으로 바꿀 수 있는가

37signals의 Writebook(Once 제품군)의 `first_run.rb`에는
관리자 사용자를 만든 뒤 `tap`으로 데모 콘텐츠를 만드는 코드가 있었다.
Koshy는 이를 `then`으로 고쳐 쓸 수 있는지 묻고, 자기 답으로 아래 코드를 든다.

```ruby
User.create_admin(user_params).then do |user|
  DemoContent.create_manual(user)
end
```

Andrianov도 `then`을 `tap`과 혼동하지 말라고 짚는다.
`tap`은 `self`를 블록에 넘기지만 블록의 결과가 아니라 `self`를 돌려준다.
Ruby 공식 문서도 `tap`을 “`self`를 블록에 넘기고
`self`를 돌려준다”고 설명한다.[^tap-doc]

### 체인으로 쓴 쪽과 변수로 쓴 쪽

pagy의 `next_cursor`는 키셋 속성을 해시로 만들고,
JSON으로 바꾸고, Base64로 인코딩한다.
원래 코드는 `hash`와 `json` 변수를 쓴다.
Koshy는 이를 `then` 체인으로 쓴 버전과 나란히 놓고,
어느 쪽을 택할지는 선호하는 스타일에 달렸다고 말한다.

```ruby
def next_cursor
  keyset_attributes_from(@records.last)
    .then { |attributes| @vars[:jsonify_keyset_attributes]&.(attributes) || attributes.to_json }
    .then { |json| B64.urlsafe_encode(json) }
end
```

## 네 가지 쓰는 법 비교

두 글이 보여 준 방식을 한 표로 모으면 다음과 같다.

| 방식                      | 모양                          | 글이 보는 장단점                                                          |
| ------------------------- | ----------------------------- | ------------------------------------------------------------------------- |
| 중간 변수                 | 단계마다 변수에 담는다        | 동작은 분명하지만 한 단계의 출력이 다음 입력이라는 구조가 드러나지 않는다 |
| 중첩 호출                 | 한 줄에 안쪽부터 감싼다       | 짧지만 읽기 어렵다                                                        |
| `then` 체인               | 단계마다 블록에서 값을 받는다 | 변수가 사라지고 순서가 위에서 아래로 읽힌다                               |
| `then`과 이름 있는 메서드 | 블록 안에서 메서드를 부른다   | 구현이 이름 뒤로 숨고 체인이 의도만 표현한다                              |

## 비평

### then은 currying이 아니다

Koshy는 `then`을 쓰는 것을 currying으로 부른다.
currying은 여러 인자를 받는 함수를 인자를
하나씩 받는 함수들의 연쇄로 바꾸는 일이다.
Ruby에서 이것은 `Proc#curry`가 하는 일이고, 충분한 인자가
들어오기 전에는 나머지 인자를 받는 새 proc을 돌려준다.[^curry-doc]
`then`은 값을 블록에 넘기고 결과를 돌려줄 뿐 함수를 부분 적용하지 않으므로,
이 글의 `curry`라는 메서드 이름은 오해를 부른다.
HN에서 vidarh도 같은 점을 지적했다.[^vidarh]

### keyword가 아니라 메서드다

글의 제목은 `then`을 키워드(keyword)라고 부르지만, 본문 첫 줄은 메서드라고 한다.
HN의 vidarh는 이 글이 다루는 것이 `Kernel` 모듈의 메서드이고,
키워드 `then`과는 전혀 다르다고 짚었다.[^vidarh]

### 예제 코드의 가독성

HN에서 aeonflux는 코드 샘플의 서식에 더 신경 써야 한다고 적었다.[^aeonflux]
답글에서 graypegg는 글쓴이에게 알리려면 글의 댓글란에 써야 한다고 일러 주었다.

### tap을 then으로 바꾸면 반환값이 달라진다

Koshy의 `tap`에서 `then`으로의 치환은 코드의 반환값을 바꾼다.
`tap`은 사용자 객체를 돌려주지만,
`then`은 블록의 결과(`create_manual`의 반환값)를 돌려준다.
Writebook의 현재 `first_run.rb`는 `administrator.tap do |user| ... end`로
`create!`가 관리자를 돌려주게 하고 있다.[^writebook]
이 코드가 사용자를 돌려주는 것에 기대고
있다면 `then`으로의 치환은 동작을 바꾼다.
Koshy는 이 차이를 다루지 않는다.

### 항상 더 읽기 쉬운 것은 아니다

두 글 모두 변수를 없앤 쪽이 낫다고 보지만,
이름 붙은 중간 변수는 각 단계가 무엇을 만드는지 설명하는 역할도 한다.
`then` 체인에서는 블록 인자 이름이 그 역할을 대신하는데,
단계가 길어지면 이름이 블록마다 새로 나와 읽는 수고가 늘 수 있다.
Koshy가 pagy 예에서 “스타일에 달렸다”고 한 것처럼,
어느 길이까지 체인이 유리한지는 두 글 모두 기준을 주지 않는다.

### Elixir의 파이프와 같지 않다

Elixir의 `|>`는 앞 식의 결과를 다음 함수의 첫 인자로 넘기는 문법이다.
Ruby의 `then`은 블록을 쓰므로, 단계마다 블록 표기가 붙고
메서드를 이어 붙이는 것보다 장황하다.
Andrianov는 이 차이를 다루지 않고 비슷한 것으로만 소개한다.

### 조건 예제의 반복

Andrianov의 두 번째 예는 단계마다 같은 모양의 삼항 연산자가 반복된다.
쿼리 객체에 조건을 덧붙이는 일은 다른 방식으로도 쓸 수 있고,
`then`이 유일한 대안은 아니다.
글은 대안과 비교하지 않는다.

## 기억할 원칙

### 중간 변수가 입력과 출력을 잇는 통로일 뿐이라면 체인으로 바꾼다

변수 이름이 정보를 주지 않고 앞 결과를 다음 단계로 넘기는 역할만 한다면,
`then`으로 이어 붙여 할당을 없앨 수 있다.
변수 이름이 단계의 의미를 설명하고 있다면 그대로 두는 편이 낫다.

### 블록이 길어지면 이름 있는 메서드를 부른다

`curry_2`처럼 블록 안에서 `add_one(i)`,
`cube(i)`를 부르면 체인은 의도만 말하고 구현은 이름 뒤로 숨는다.
블록 안의 식이 한 줄을 넘기 시작하면 메서드로 빼는 편이 읽기 쉽다.

### 값을 변환할 때는 then, 부수 효과만 낼 때는 tap

`then`은 블록의 결과를 돌려주고, `tap`은 `self`를 돌려준다.
값을 변환해 다음 단계로 넘길 때는 `then`을,
부수 효과를 일으키고 원래 객체를 계속 쓸 때는 `tap`을 쓴다.
`tap`을 `then`으로 바꿀 때는 반환값이 달라지는지 먼저 본다.

### 조건부 단계는 받은 객체를 그대로 돌려주는 분기로 쓴다

조건이 맞지 않을 때 체인이 끊기지 않으려면 각 `then` 블록이 같은
종류의 객체를 항상 돌려주어야 한다.

### 용어를 정확히 쓴다

`then`은 `Kernel`의 메서드이고 키워드가 아니며, `yield_self`의 별칭이다.
`then`을 부분 적용과 섞어 currying이라고 부르지 않는다.

---

[^then-doc]: Ruby, [Kernel#then](https://docs.ruby-lang.org/en/master/Kernel.html#method-i-then), 2026-12-07

[^yield-doc]: Ruby, [Kernel#yield_self](https://docs.ruby-lang.org/en/master/Kernel.html#method-i-yield_self), 2026-12-07

[^tap-doc]: Ruby, [Kernel#tap](https://docs.ruby-lang.org/en/master/Kernel.html#method-i-tap), 2026-12-07

[^curry-doc]: Ruby, [Proc#curry](https://docs.ruby-lang.org/en/master/Proc.html#method-i-curry), 2026-12-07

[^writebook]: GitHub, [basecamp/writebook first_run.rb](https://github.com/basecamp/writebook/blob/main/app/models/first_run.rb), 2026-12-07

[^vidarh]: <https://news.ycombinator.com/item?id=44469344>

[^aeonflux]: <https://news.ycombinator.com/item?id=44465820>
