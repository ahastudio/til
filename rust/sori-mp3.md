# sori-mp3

<https://docs.rs/sori-mp3>

<https://github.com/p14jeffwest/sori-mp3>

Show GN: [sori-mp3 – 순수 Rust로 만든 MP3 인코더/디코더, 브라우저에서 바로 써 보기](https://news.hada.io/topic?id=40074)

## 소개

C와 `unsafe` 없이 Rust로 작성한 MP3 인코더·디코더다.
`no_std`와 wasm을 지원하며 이름의 sori는 한국어 ‘소리’다.
LAME이나 FFmpeg를 FFI로 부를 때 생기는 교차 컴파일과 메모리 안전성 문제,
WebAssembly와 임베디드 환경의 제약을 피하려고 만들었다.

## 설치

```sh
cargo add sori-mp3
cargo add sori-mp3 --features encoder
cargo install sori-mp3-cli && sori encode in.wav out.mp3 --preset standard
pip install sori-mp3
```

## 품질 측정

자유 라이선스의 음악·목소리 24개를 2f(0–100)와 ViSQOL v3(1–5)로 쟀다.
저장소는 이것이 청취 시험이 아니라고 밝힌다.

| 설정       | sori 2f / ViSQOL | LAME 3.100 2f / ViSQOL |
| ---------- | ---------------- | ---------------------- |
| CBR 128    | 91.9 / 4.39      | 91.5 / 4.40            |
| CBR 192    | 98.9 / 4.57      | 100.0 / 4.57           |
| CBR 320    | 99.4 / 4.68      | 100.0 / 4.69           |
| ABR 160    | 98.5 / 4.49      | 97.9 / 4.47            |
| VBR `-V 2` | 99.9 / 4.51      | 100.0 / 4.52           |

다섯 설정 모두 두 지표의 차이 95% 구간이 0을 포함한다.
VBR V2에서는 sori의 파일이 3% 크다.
2 vCPU에서 242초 파일을 CBR 128로 인코딩할 때 실시간의 84배(LAME 80배)였다.
디코더는 ISO/IEC 11172-4 적합성 스트림을 최고 정확도로 통과한다.

## 라이선스

| 구성                       | 라이선스               |
| -------------------------- | ---------------------- |
| 디코더와 core, Symphonia용 | MIT 또는 Apache-2.0    |
| 인코더, CLI, Python 패키지 | GPL-3.0-only 또는 상용 |

`encoder` 기능을 켜면 빌드 결과에 GPL이 적용된다.
저작권자가 코드를 단독 소유하려고 pull request는 받지 않고,
버그 보고와 테스트 사례는 이슈로 받는다.

## 비평

### 측정의 범위

인코더는 표의 24개 가운데 일부를 포함한 음원으로 조정되었다.
개발에 쓰지 않은 27개를 채널별로 재면 LAME의
ViSQOL이 더 높아 동등하다고 말할 수 없다고 저장소도 적는다.
객관 지표의 동등이 귀로 듣는 동등을 뜻하지는 않는다.

### 도입 전 점검

공개 저장소는 비공개 저장소에서 통째로 내보낸 스냅샷이다.
변경 이력을 추적하기 어렵고 외부 기여를 받지 않으므로,
장기간 의존할 때는 유지보수가 한 사람에게 달려 있는지 확인해야 한다.
