# Go와 Rust의 내부 동작 비교

원문: [Go vs Rust: What happens under the hood](https://planetscale.com/blog/go-vs-rust)

HN 토론: <https://news.ycombinator.com/item?id=50933318> (3점, 2개 댓글)

GN 토론: <https://news.hada.io/topic?id=39392>

## 요약

PlanetScale의 Ahmed Darwich가 2026년 12월 16일에 쓴 글이다.
Go와 Rust가 컴파일, 메모리 관리, 동시성에서 무엇을 다르게 하는지 설명한다.

두 언어는 native code로 컴파일되고 정적 타입이라는 점이 같다.
원문은 Anthropic이 Messages API를 Python에서 Rust로 옮겨 요청당 CPU를 약 70%,
메모리를 80% 넘게 줄였다고 인용한다.
Laravel Cloud benchmark에서는 초당 요청 수가 PHP 97, Go 1,294, Rust 1,774였다.

## 컴파일

| 항목          | Rust                    | Go                        |
| ------------- | ----------------------- | ------------------------- |
| 컴파일러      | rustc와 LLVM            | 자체 컴파일러 cmd/compile |
| 최적화        | 여러 pass의 강한 최적화 | 빌드 속도를 위해 가볍게   |
| runtime       | 없음                    | binary에 포함             |
| cold build 예 | 3분 1초 (Laravel Cloud) | 1분 4초                   |

Go runtime은 GC와 goroutine 스케줄링, signal 처리를 맡는다.
Go가 프로세스를 혼자 쓸 때는 잘 맞지만,
Postgres처럼 다른 프로그램이 소유한 프로세스에서는 문제가 된다.
Postgres는 연결마다 fork하는데 fork는 호출한 thread만 복사하므로
runtime의 배경 thread가 빠진 상태가 된다.
Rust는 runtime이 없어 shared library로 만들어 넣기 쉽고, pgrx가 그 예다.

## 메모리 관리

Rust는 값마다 owner가 하나이고, owner의 범위가
끝나면 컴파일러가 넣은 정리 코드가 메모리를 해제한다.
빌림 검사기(borrow checker)는 지역 변수의 참조를
반환하는 코드를 `error[E0515]`로 거부한다.

Go는 같은 코드를 컴파일한다.
escape analysis가 함수 밖으로 나가는 변수를 heap으로 옮기고,
concurrent mark-and-sweep GC가 나중에 회수한다.
멈춤은 보통 1밀리초 미만이고, 기본 설정에서
heap은 살아 있는 데이터의 약 2배까지 자란다.
이 한도는 `GOGC`로 조정한다.

```bash
go build -gcflags=-m .   # heap으로 옮긴 변수를 출력
```

원문은 Discord의 2020년 사례를 든다.
Go 1.9.2의 Read States 서비스가 수백만 항목의 cache를 두었는데,
GC가 2분마다 강제로 실행되어 지연과 CPU가 주기적으로 치솟았다.

## 동시성

OS thread는 보통 1~8MB를 예약한다.
Rust의 `std::thread::spawn` 기본 stack은
2MB라 1만 thread는 20GB의 가상 stack을 요구한다.
그래서 Tokio 같은 async runtime crate를 쓴다.
Go의 goroutine은 2KB stack으로 시작해 필요에 따라 자라고,
runtime scheduler가 적은 수의 OS thread에 배치한다.

data race의 처리도 다르다.
Rust는 같은 값을 두 thread가 가변으로 빌리면 `error[E0499]`로 빌드를 거부한다.
Go는 컴파일하고 실행하며, `go test -race`의 실행 시점 검사로 찾아야 한다.

## 선택 기준

| 언어 | 맞는 경우                                                   |
| ---- | ----------------------------------------------------------- |
| Rust | 엄격한 p99 지연, 빠듯한 RAM, 큰 CPU 부하, C 프로그램에 내장 |
| Go   | 네트워크 서비스, API, CLI, proxy, 분산 시스템               |

PlanetScale은 둘 다 쓴다.
Neki와 Vitess는 Go, 전문 검색 확장 TIN은 Rust다.

## 함정

### heap 할당 비용은 Rust에도 있다

click은 Rust가 메모리 해제를 컴파일 시점에 정하니 runtime 부담이 없다고
오해하는 경우를 짚으며, heap에 큰 메모리를 잡으면
할당과 해제에 시간이 드는 것은 같고 arena를 고려해야 한다고 적었다.[^click]

### goroutine stack은 옮겨진다

romania1은 goroutine이 함수마다 남은 stack을 검사하고,
부족하면 두 배 크기의 stack을 새로 잡아 복사한 뒤 이전 stack을
가리키던 pointer를 모두 고친다고 설명했다.[^romania1]
2KB에서 시작한다는 장점에는 성장할 때의 복사 비용이 따른다.

## 비평

### 사례의 시점

GC 지연의 근거는 Go 1.9.2의 2020년 사례다.
그 뒤 GC가 개선된 만큼 현재의 지연을 말해 주지는 않는다.
rafina도 Go의 GC가 많이 좋아졌지만
Discord 같은 서비스라면 Rust가 맞을 것이라고 보았다.[^rafina]

### 성능 수치의 비교 조건

도입의 수치는 언어를 바꾼 재작성이나 framework 비교다.
재작성에는 설계 개선이 섞이므로 언어만의 효과로 읽을 수 없다.

---

[^click]: <https://news.hada.io/topic?id=39392#cid72057>

[^romania1]: <https://news.ycombinator.com/item?id=50933375>

[^rafina]: <https://news.hada.io/topic?id=39392#cid72106>
