# modern-ffmpeg-cpp 예제 모음과 플레이어

<https://seb-works.github.io/modern-ffmpeg-cpp/>

<https://github.com/seb-works/modern-ffmpeg-cpp>

Show GN: [FFmpeg 예제 찾다가 답답해서 직접 만든 Modern C++20 플레이어와 MCP 서버](https://news.hada.io/topic?id=39978)

## 소개

modern-ffmpeg-cpp는 FFmpeg 7,
8 이상과 SDL3로 만든 C++20 framework이자 실습 예제 모음이다.
개발자는 검색되는 FFmpeg C++ 예제가 사라진 API를 쓰고,
demux부터 화면 출력까지 `main()` 하나에 담긴 경우가 많아 만들었다고 한다.
project source의 license는 MIT다.

## 구조

Ports & Adapters 구조를 써서 domain과
application layer에는 FFmpeg와 SDL3 header가 없다.
PNG, WAV, SDL3 같은 출력 대상을 핵심 logic 수정 없이 바꿀 수 있다.

## 주요 기능

| 분류     | 내용                                                       |
| -------- | ---------------------------------------------------------- |
| 기초     | 미디어 정보, frame 추출, hardware decoding, custom AVIO    |
| 재생     | YUV texture, 화면 OSD, audio master clock 동기화, seek     |
| 분석     | `blackdetect`, `silencedetect`, `ebur128`로 PASS/WARN/FAIL |
| 인코딩   | MP4/MKV muxing, hardware encoding, 처리량과 seek benchmark |
| 에이전트 | Python과 Node 없이 도는 단일 binary MCP server             |

MCP server는 `--allow-dir`로 접근할 경로를 제한할 수 있다.
Windows 사용자는 compile 없이 portable zip을 받을 수 있다.

## 로드맵과 배포 조건

v0.5에서는 GPU zero-copy와 shader 처리를,
v0.6에서는 network 진단을, v1.0에서는 안정된 core API를 계획한다.
그 뒤로는 여러 화면의 frame 단위 동기 재생까지 목표로 적었다.

portable zip의 FFmpeg DLL은 LGPL-3.0, SDL3는 zlib license다.
FFmpeg는 동적 link라 사용자가 호환되는 build로 바꿀 수 있다.

## 분석

### 예제와 library의 겸용

단계마다 실행 예제와 재사용 layer를 함께 두면,
읽는 사람은 작은 program으로 흐름을 익힌 뒤 같은 code를 가져갈 수 있다.
layer 분리는 test에도 유리하다.

### QA 도구로의 방향

개발자는 일반 player와 기능 경쟁을 하지 않고,
개발자나 QA가 frame 단위로 영상을 검증하는 도구로 키우려 한다.
판정 결과를 JSON과 CSV로 내는 기능이 이 방향에 맞는다.

## 비평

### 넓은 목표

초보자 안내서, 재생기, 품질 분석,
MCP server, 분산 동기 재생이 한 저장소에 들어 있다.
사용자가 적은 초기 프로젝트가 모두 유지하기는 쉽지 않다.

### 판정 기준의 검증

PASS/WARN/FAIL은 기본 임계값에 달려 있다.
방송이나 배포 규격마다 요구가 다르므로,
기본값이 어떤 규격을 따르는지 확인할 수 있어야 QC에 쓸 수 있다.

## 인사이트

### 배우는 순서

처음이라면 media 정보 조회, frame 추출,
custom AVIO, 동기화 순서로 읽는 것이 좋다.
실무 code에 가져갈 때는 오류 처리와
bundled binary의 license 조건을 따로 점검해야 한다.
