# fframes 영상 렌더링 프레임워크

<https://fframes.studio/>

<https://github.com/dmtrKovalenko/fframes>

HN 토론: <https://news.ycombinator.com/item?id=50767258> (8점, 0개 댓글)

GN 토론: <https://news.hada.io/topic?id=39904>

## 소개

fframes는 코드로 영상을 렌더링하는 Rust 프레임워크다.
Dmitriy Kovalenko가 만들었고 MIT 라이선스다.
스스로를 빠른 video vibe coding 프레임워크라고 소개한다.
AI 에이전트와 함께 만들고, 실시간으로 미리 보고,
완성본을 GPU에서 내보내는 흐름을 내세운다.

## 동작 방식

프레임 하나는 Rust 함수가 `svgr!` 매크로로 돌려주는 SVG 트리다.
`Video` 트레이트에 FPS, 해상도, 길이, 오디오를 정하고
`render_frame`에서 현재 프레임에 맞는 SVG를 만든다.
움직임은 `timeline!`으로 시각 구간과 easing을 적어 지정한다.

렌더링 백엔드는 두 가지 흐름이 있다.
GPU 미리 보기는 Skia로 창에 직접 그리고,
`--backend cpu`로 만든 프로젝트는 tiny-skia를 쓰며 Skia를 건너뛴다.
대신 `preview` 명령이 없다.
ffmpeg의 libav 라이브러리를 정적으로 연결해 인코딩한다.

## 사용법

에이전트에게 맡길 때는 스킬을 설치한다.

```bash
npx skills add https://fframes.studio
```

직접 시작할 때는 CLI를 설치한다.

```bash
cargo install --locked cargo-fframes
cargo fframes new my-video
cd my-video
cargo run --release -- preview
cargo run --release -- render
```

`new`는 `--template`, `--format`, `--fps`, `--title`, `--backend`를 받는다.
macOS와 Linux(arm64, x86_64)에서는 미리 빌드한 Skia와 ffmpeg를 내려받아 첫
빌드가 1분 안에 끝나고, 다른 대상은 소스에서 컴파일해 최대 20분쯤 걸린다.

미리 보기에서는 `,`와 `.`로 한 프레임씩 넘긴다.
`preview --json`은 화면에 남긴 주석을 JSON 한 줄씩 내보내므로,
에이전트가 프레임 번호와 좌표, 저장된 PNG 경로를 받아 수정할 수 있다.

## 성능 수치 읽기

프로젝트는 Apple M4 Max(64GB)에서
4K 30fps 10초 SVG 애니메이션을 한 번씩 내보낸 결과를 공개한다.

| 렌더러              | 시간     | 파일 크기 |
| ------------------- | -------- | --------- |
| fframes Skia GPU    | 4.07초   | 75.60MB   |
| fframes CPU         | 81.14초  | 31.44MB   |
| Remotion FFmpeg     | 118.68초 | 73.29MB   |
| Remotion MediaBunny | 131.64초 | 66.63MB   |

장면은 프레임마다 움직이는 원 99,000개와 바뀌는 숫자 1,000개다.
프로젝트 스스로 이 시험은 빠른 그래픽 렌더링에 유리하며,
촬영 영상이나 오디오가 대부분인 영상은 다른 부담이 걸린다고 밝힌다.
컴파일, 미디어 준비, 번들링, 브라우저 기동 시간은 뺐고 설정당 한 번만 쟀다.
Rust 프로젝트는 컴파일 시간이 별도로 들기 때문에,
짧은 영상 한 편의 전체 대기 시간은 이 표보다 길 수 있다.

## 함정

코덱과 하드웨어 가속은 Cargo feature로 고른다.
`h264`처럼 x264를 쓰는 기능은 `libav-agree-gpl`을
함께 켜야 하므로 배포물의 라이선스를 확인해야 한다.
Windows에서는 다른 코덱·하드웨어 기능의 미리 빌드한 바이너리가 없고
FFmpeg 소스 컴파일도 지원하지 않는다.
`build-portable` 없이 소스로 빌드하면 `-march=native`가 적용되어,
빌드 캐시를 다른 CPU의 러너에서 복원할 때 `SIGILL`이 날 수 있다.
글꼴이 다르게 나오면 `inspect`로 확인하고
글꼴 파일을 `media/`에 넣어 정확한 family 이름을 쓴다.

## 비평

코드로 영상을 만드는 방식은 수정이 정확하고
반복 가능하지만, 모션 감각은 여전히 화면을 보며 잡아야 한다.
주석을 좌표와 함께 에이전트에게 돌려주는 기능은 이 간극을 줄이려는 장치다.
Remotion처럼 웹 기술을 쓰는 도구와 비교하면 Rust와 SVG를 알아야 한다는
진입 비용이 있고, 위의 속도 차이가 그 비용을 갚는지는 장면의 성격에 달려 있다.

## 기억할 원칙

렌더링 벤치마크는 내 장면과 비슷한 장면으로
컴파일 시간까지 포함해 다시 재야 도구 선택의 근거가 된다.
