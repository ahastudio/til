# cargo-msrv-floor

<https://github.com/Imagination12357/msrv-floor>

Show GN: [cargo-msrv-floor - 컴파일 없이 Rust 프로젝트의 MSRV 하한과 그 원인 찾기](https://news.hada.io/topic?id=40069)

## 소개

Rust 프로젝트가 필요로 하는 최소 지원 버전(MSRV)의 하한을
컴파일하지 않고 정적 분석으로 찾는 Cargo 하위 명령이다.
어떤 요소가 하한을 올리는지도 함께 보여 준다.
별도의 프로젝트 사이트는 없다.
라이선스는 MIT 또는 Apache-2.0이다.

개발자는 최신 Rust로만 작업하면 `rust-version`이 틀려도 알아채기 어렵고,
cargo-msrv는 정확하지만 느리고 툴체인이 디스크를 차지해 만들었다고 한다.
AI를 사용해 만들었으며 계획, 명세, 코드 일부를 직접 검토했다고 밝혔다.

## 사용법

```sh
cargo install cargo-msrv-floor
cargo msrv-floor --top 3
```

```text
floor: >= 1.85   (table: Rust 1.101.0)

1.85  edition 2024                     crates/cargo-msrv-floor/Cargo.toml (+2)
1.85  dependency clap 4.6.10 and 14 more                            Cargo.lock
```

Rust 버전 표가 프로그램에 내장되어 있어,
Cargo 1.99 이하에서는 `--force`로 다시 설치해야 최신 표를 쓴다.

## 하한을 정하는 요소

문법, `std`·`core`·`alloc` 경로, edition,
의존성의 `rust-version` 가운데 가장 높은 버전이 하한이다.
의존성은 현재 플랫폼의 기본 기능 빌드에서 쓰는 것만 세고 개발 의존성은 제외한다.
`--relax-deps`는 `Cargo.toml`이 허용하는 더 오래된 버전을
찾아 추정치를 내며, 프로젝트는 바꾸지 않는다.

개발자의 소개 글은 axum-core 0.4.5가 1.57을 선언했지만
실제로는 1.65 이상이 필요했고, 0.5.0에서 고쳐졌다는 사례를 든다.

## 비평

### 검사하지 않는 것

메서드 호출과 연관 함수, CPU 전용 함수, 매크로 안의 코드,
`cfg`나 `rustversion` 속성 뒤의 코드, 테스트·예제·벤치마크는 보지 않는다.
그래서 결과는 하한일 뿐이고 실제 MSRV는 더 높을 수 있다.
CI에서 선언을 보증하려면 그 버전의 툴체인으로 빌드하는 검사가 여전히 필요하다.
