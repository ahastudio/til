# Rattle 커뮤니티 프로젝트

<https://rattlebyexample.com/>

<https://github.com/GavinRay97/cargo-antt>

<https://github.com/maxjski/rattle-utf8>

<https://github.com/saadfikri/rattle-mac>

## 소개

공개 며칠 만에 학습 자료, 검증 라이브러리, 이식 도구가 나왔다.
아래 항목은 모두 Anthropic 밖의 사람이 만든 것이며,
수치와 설명은 각 작성자의 것이다.

| 프로젝트          | 내용                                 |
| ----------------- | ------------------------------------ |
| Rattle by Example | 78개 예제로 배우는 입문 사이트       |
| `cargo-antt`      | 안전한 Rust를 Aeneas와 AnTT로 검증   |
| `rattle-utf8`     | 증명된 AVX2 UTF-8 검사기             |
| `rattle-mac`      | Apple Silicon에서 Rattle 빌드와 실행 |

## Rattle by Example

AI가 밤새 만든 변경을 검토하는 상황에서 시작해,
동전 일곱 개를 공평히 나누는 함수에 어떤 약속이 필요한지 묻는다.
78개 가운데 64개 수업은 자체 project가 있고 14개는 큰 프로그램의 발췌다.
연구 프리뷰이므로 실험용으로 쓰라고 안내한다.

## cargo-antt

Rust 코드에 contract 속성을 달고 `cargo antt`로 검증한다.
Charon이 LLBC를 뽑고, Aeneas가 mutable borrow를 순수 함수로 바꾸고,
AnTT가 증명 항을 검사한다.
일반 `cargo build`에서는 모든 주석이 지워진다.

```rust
#[verify]
#[requires(m.used < m.capacity)]
#[ensures(result.used == old(m).used + 1)]
pub fn charge(m: &mut Meter) {
    m.used += 1;
}
```

`#[linear]` 타입은 검증 코드에서 버리거나 `forget`할 수 없다.
README는 AI가 썼다고 적고 신뢰 경계와 한계 절을 둔다.
Gavin Ray의 글은 Aeneas의 Pure IR을 JSON으로
내보내는 패치를 부산물로 소개한다.[^gavin]

## rattle-utf8

Rattle 함수와 AVX2 어셈블리를 증명한 UTF-8 검사기다.

```rattle
#[total]
pub fn validate(bytes: &[u8]) -> bool
    ensures { (result ≡ true) ↔ IsUtf8 bytes.now }
```

`IsUtf8`은 입력이 Unicode scalar 목록의 UTF-8 인코딩과
정확히 같다는 뜻이고, 증명은 양방향이다.
AMD EPYC Milan KVM에서 잰 값으로 28개 unicode_lipsum 파일의
기하 평균이 simdutf 9.6.0(AVX2)의 1.305배다.
ASCII에서는 1.01배, 일부 희소 입력과 잘못된 입력에서는 뒤진다.
베어메탈(bare metal) 결과는 아직 없다고 스스로 밝힌다.

## rattle-mac

공식 지원은 x86-64 Linux뿐인데,
이 도구는 Apple Silicon에서 native ARM64로 돌린다.

```sh
brew install saadfikri/tap/rattle-mac
rattle-mac run hello.rt
```

미리 컴파일한 표준 library를 함께 주어 첫 빌드 2.6초, 이후 1.1초라고 한다.
공식 backend의 증명은 x86-64를 대상으로 하므로,
다른 대상의 실행 파일에는 그 정리가 그대로 적용되지 않는다.

## 그 밖의 반응

Twitter에서는 Rattle로 쓴 1.35 MB 3D engine이
script 모델링에서 Blender보다 빠르다는 주장이 올라왔다.[^bob]
GitHub issue 1307은 Anthropic의 AI 연구 위험 글을 빌려 Rattle 저장소를
비공개로 하라고 요청하는 형식의 풍자다.[^issue]
HN에서는 108점을 받았고, 댓글에서 blinded가 농담이냐고
묻는 등 풍자로 읽혔다.[^blinded]

## 비평

공개 직후의 프로젝트들은 대부분 AI의
도움으로 빠르게 만들어졌고 검토 기간이 짧다.
“증명됨”이라는 말은 각 프로젝트의 contract 범위만 가리키므로,
쓰기 전에 그 contract와 신뢰 경계를 읽어야 한다.

---

[^gavin]: Gavin Ray, [Bringing Anthropic's Rattle proof checker to Rust](https://gavinray97.github.io/blog/bringing-anthropics-rattle-proof-checker-rust), 2026-12-20

[^bob]: Andrew, [We just killed Blender](https://twitter.com/bndrw88/status/2134160684900602063), 2026-12-19

[^issue]: GitHub, [Please consider making Rattle private](https://github.com/anthropics/rattle/issues/1307), 2026-12-20

[^blinded]: <https://news.ycombinator.com/item?id=50979581>
