# Ruby 4.1의 주요 변경 사항

원문: [What's new in Ruby 4.1](https://nithinbekal.com/posts/ruby-4-1/)

HN 토론: <https://news.ycombinator.com/item?id=51045612> (276점, 144개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/nzyzma> (22점, 3개 댓글)

GN 토론: <https://news.hada.io/topic?id=39682>

## 요약

Nithin Bekal이 2026년 12월 25일에 쓴 글로,
같은 날 나온 Ruby 4.1.0에서 흥미롭게 본 변화를 골라 정리한다.
ZJIT, Ractor, 시작 시간, 새 문법과 표준 라이브러리 메서드를 다룬다.

## 성능

### ZJIT

Ruby 4.0에서 들어온 ZJIT가 이제 운영에 쓸 수 있는 단계가 되었다.
여러 벤치마크에서 YJIT를 앞서고 나머지에서는 조금 뒤진다.
필자는 자기 작업에서 더 빠른 쪽을 고르라고 권한다.

공식 발표에 따르면 ZJIT는 49개 벤치마크 가운데 30개에서 더 빠르지만,
실제 애플리케이션에 가까운 16개에서는 평균 약 3% 느리다.[^release]
`--zjit`로 켜며, Rails에서는 `config.yjit = false`로 두고
initializer에서 `RubyVM::ZJIT.enable`을 부르라고 안내한다.[^release]

예열은 여전히 차이가 난다.
Shopify의 Storefront Renderer에서 ZJIT의 예열은 35~45분,
YJIT는 5~10분이었고, 차게 시작한 직후 30분 동안 요청이 평균 4.5% 느렸다.[^zjit]
HN의 tvoss9는 배포가 잦으면 이 차이 때문에 옮기기 어렵다고 말한다.[^tvoss9]

### Ractor

Ractor가 각자 자기 힙의 GC를 돌리게 되었다.
필자는 아직 운영 앱을 Ractor에 올리지는 않겠지만,
새로 만든 Rails 앱의 화면을 Ractor로 그릴 수 있을 만큼 가까워졌다고 본다.
공식 발표의 JSON 처리 벤치마크에서는
작업자 16개일 때 Ruby 4.0의 Ractor보다 8.6배 빠르다.[^release]
Ractor는 여전히 실험 기능이다.[^release]

### 시작 시간과 메모리

`error_highlight`, `syntax_suggest`,
`did_you_mean`을 오류를 처음 보여 줄 때 불러온다.
패치를 쓴 hsbt에 따르면 M1 Pro에서 Ruby 스크립트의
시작이 114ms에서 30ms로, 3.8배 빨라졌다.

메모리도 줄었다.
railsbench에서 96MB를 써 Ruby 4.0보다 16% 적으며,
대부분은 명령어 시퀀스를 더 촘촘하게 저장한 데서 온다.[^release]

## 언어와 라이브러리

메서드 정의의 매개변수 끝에 쉼표를 둘 수 있다.

```ruby
def foo(
  first,
  second,
  third,
)
end
```

| 추가·변경                   | 내용                                            |
| --------------------------- | ----------------------------------------------- |
| `AbstractMethodError`       | 하위 클래스가 구현해야 할 메서드에서 발생시킨다 |
| `Enumerator::Lazy#tap_each` | 지연 열거를 지나가는 값을 확인한다              |
| `String#tr`                 | 문자 대응을 해시로 넘길 수 있다                 |
| `Module#descendants`        | 상속하거나 포함한 모듈과 클래스를 돌려준다      |
| `autoload_relative`         | 현재 파일 기준의 경로로 상수를 자동 로드한다    |
| `ENV.fetch_values`          | 여러 환경 변수를 읽고 하나라도 없으면 실패한다  |
| `MatchData#integer_at`      | 중간 문자열 없이 정수를 돌려준다                |
| `def foo(&nil)`             | 블록을 무시하지 않고 거부한다                   |
| `Range#clamp`               | 범위를 정한 경계 안으로 자른다                  |
| `Array#index` 등            | `offset` 키워드 인자를 받는다                   |

`tap_each`는 `each`와 달리 흐름을 통과하는 항목에만 동작해,
무한 열거에서도 `first`와 함께 쓸 수 있다.[^jaynetics]

```ruby
(1..).lazy
  .tap_each { |n| puts "n = #{n}" }
  .select(&:odd?)
  .first(2)
#=> [1, 3]
```

## 올릴 때 확인할 호환성

공식 발표가 적은 호환성 변화 가운데 영향이 큰 것은 다음과 같다.[^release]

| 변화                                     | 영향                                      |
| ---------------------------------------- | ----------------------------------------- |
| `Symbol#to_s`가 frozen 문자열을 돌려준다 | 결과를 제자리에서 고치는 코드가 실패한다  |
| 모든 `Regexp` 인스턴스가 frozen이다      | 정규식 객체에 상태를 더하는 코드를 고친다 |
| `ObjectSpace._id2ref` 제거               | 이를 쓰는 라이브러리를 확인한다           |
| `prism`, `tsort` 등이 bundled gem이 된다 | Bundler에서는 `Gemfile`에 넣는다          |
| `net-ftp`, `net-pop`이 동봉에서 빠진다   | 쓰면 따로 설치한다                        |

Windows에서는 YJIT를 쓸 수 있게 되었고,
x64와 arm64의 공식 바이너리도 배포한다.[^release]

## 비평

필자가 밝히듯 고른 목록이므로 올리기 전 점검표로는 부족하다.
`Regexp` 동결과 bundled gem 이동처럼 기존 코드를
멈추게 할 수 있는 변화는 글에서 거의 다루지 않는다.

성능 수치는 조건과 함께 읽어야 한다.
시작 시간 3.8배는 특정 기기의 짧은 스크립트 값이고,
큰 Rails 앱의 부팅이 그만큼 줄어든다는 뜻은 아니다.
ZJIT가 “운영에 쓸 수 있다”는 것과 YJIT를 대신한다는 것도 다르다.

HN에서는 Ractor가 GVL을 돌아가는 인위적인 방식이라는
의견과,[^shevy-java] 호환성을 깨지 않으면서
병렬 처리를 주는 괜찮은 해법이라는 의견이 갈린다.[^ciconia]
Lobste.rs의 kj는 `FileUtils` 없이 쓰는
`Dir.mkdir(path, parents: true)` 같은 작은 변화를 반긴다.[^kj]

## 기억할 원칙

버전을 올릴 때는 새 기능 목록보다 호환성 절을 먼저 읽는다.
JIT는 평균 속도와 예열 시간을 함께 재서, 배포 주기에 맞는 쪽을 고른다.

---

[^release]: ruby-lang.org, [Ruby 4.1.0 Released](https://www.ruby-lang.org/en/news/2026/12/25/ruby-4-1-0-released/), 2026-12-25

[^zjit]: Rails at Scale, [Is ZJIT as Fast as YJIT Yet?](https://railsatscale.com/2026-12-22-is-zjit-as-fast-as-yjit-yet/), 2026-12-22

[^tvoss9]: <https://news.ycombinator.com/item?id=51051020>

[^jaynetics]: <https://news.ycombinator.com/item?id=51048146>

[^shevy-java]: <https://news.ycombinator.com/item?id=51046102>

[^ciconia]: <https://news.ycombinator.com/item?id=51050265>

[^kj]: <https://lobste.rs/s/nzyzma/ruby_4_1_0_released#c_m6kkpy>
