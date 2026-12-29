# Anarlog: 로컬 우선 회의 노트

<https://anarlog.so/>

<https://github.com/fastrepl/anarlog>

HN 토론: <https://news.ycombinator.com/item?id=50429295> (4점, 0개 댓글)

GN 토론: <https://news.hada.io/topic?id=39823>

## 소개

Fastrepl이 만드는 오픈소스 AI 회의 노트로, 이전 이름은 Hyprnote이다.
회의에 봇을 넣지 않고 기기의 소리를 받아 기록한다.
커뮤니티 앱은 MIT, 기업용 구성 요소는 상용 라이선스이다.

## 사용법

macOS 15 이상에서는 Homebrew로 설치한다.

```bash
brew install --cask anarlog
```

Windows와 Linux 판은 베타이다.

## 아키텍처

| 단계     | 위치                                        |
| -------- | ------------------------------------------- |
| 녹음     | 사용자 기기                                 |
| 받아쓰기 | 기기 내 모델, 로컬 서버, 또는 선택한 공급자 |
| 저장     | 로컬 SQLite와 파일                          |
| 요약     | 로컬 모델, 자기 API 키, 또는 Anarlog Cloud  |
| 동기화   | Pro에서 기본으로 켜지며 끌 수 있다          |

2.0은 Tauri와 WebView를 Rust의 GPUI로 바꿨다.
제작사 측정으로 macOS에서 노트 5,000개의 콜드 실행이 4,404.8ms에서
248.7ms로, 유휴 메모리가 985.1MiB에서 52.2MiB로 줄었다.

`anarlog` 명령은 CLI이자 로컬 MCP 서버여서
에이전트가 회의 기록을 검색해 읽을 수 있다.

## 설치

| 플랫폼                                    | 방법                        | 상태 |
| ----------------------------------------- | --------------------------- | ---- |
| macOS 15 이상 (Apple Silicon, Intel)      | Homebrew 또는 DMG           | 정식 |
| Windows 10·11 (x64)                       | WinGet 또는 Microsoft Store | 베타 |
| Debian 13, Ubuntu 24.04 이상 (x64, ARM64) | 서명된 APT 저장소 또는 deb  | 베타 |
| Arch Linux (x64, ARM64)                   | PKGBUILD                    | 베타 |
| glibc 2.39 이상의 다른 Linux              | Homebrew 또는 AppImage      | 베타 |

Windows는 Microsoft Visual C++ 런타임을 먼저 설치해야 한다.

```powershell
winget install --id Microsoft.VCRedist.2015+.x64 --exact --source winget
winget install --id XPDLN196NKSW10 --source msstore
```

모든 판의 SHA-256 체크섬은 GitHub Releases에 있다.

## 받아쓰기와 요약 모델

| 단계        | Anarlog Cloud                             | 직접 구성                                         |
| ----------- | ----------------------------------------- | ------------------------------------------------- |
| 소리 → 기록 | Soniox 6 우선, 대체는 Deepgram Nova 3 등  | Soniqo·Apple Speech(실시간), Whisper(일괄)        |
| 기록 → 요약 | OpenRouter를 거친 최신 Claude Sonnet 별칭 | 자기 API, Ollama 등 호환 서버, Apple Intelligence |

내장 Whisper는 Apple Silicon, Windows, Linux에서 동작하되 x86-64에서는 AVX2,
FMA, F16C, BMI2를 지원하는 CPU가 필요하다.
Intel Mac에서는 로컬 받아쓰기 서버나 선택한 공급자를 쓴다.
Ollama나 LM Studio 같은 로컬 모델 서버를 쓰면 요약과
대화도 컴퓨터에서 처리되지만, 로그인한 상태의
대화에서 웹 검색을 쓰면 검색어는 Anarlog의 서버로 간다.
실제로 쓰는 공급자와 모델은 설정 화면에 표시된다.

## CLI와 MCP

`anarlog` 실행 파일 하나가 CLI와 로컬 MCP 서버를 겸한다.
데스크톱 앱의 로컬 데이터베이스를 읽으므로
클라우드 계정 없이 에이전트가 회의를 검색할 수 있고,
서버는 포트를 열지 않으며 회의 데이터를 Anarlog 서버로 보내지 않는다.
직접 내려받은 판은 설정의 Integrations에서 설치하고,
Mac App Store 판에는 없어 소스에서 빌드한다.

```bash
cargo install --locked --path apps/cli
anarlog --version
```

```json
{
  "mcpServers": {
    "anarlog": {
      "command": "anarlog",
      "args": ["mcp"]
    }
  }
}
```

## 공유

공유는 사용자가 직접 하거나 새 노트를 공유할 폴더를 정할 때만 일어난다.
노트를 공유하면 제목, 회의 시각, 참석자,
요약이 전달되고 공유하는 동안 요약이 갱신된다.
녹음은 음성 공유를 켤 때만 포함된다.
폴더를 공유하면 폴더의 지시문과 안의 모든 노트가 전달되며 녹음은 빠진다.

## 다른 도구와의 비교

아래는 제작사 README의 비교이며, 경쟁 제품의
내용은 2026년 12월의 공개 문서를 기준으로 한다.

| 항목      | Anarlog                 | Granola                  | Otter                   |
| --------- | ----------------------- | ------------------------ | ----------------------- |
| 회의 봇   | 없음                    | 없음, 녹음 파일 미보관   | 선택, 손님으로 참석     |
| 보관 위치 | 로컬 SQLite             | 미국 AWS 계정, 로컬 캐시 | AWS의 작업 공간         |
| AI 처리   | 로컬, 자기 키, 클라우드 | 자체 클라우드            | 자체 클라우드           |
| 소스 코드 | MIT 공개                | 공개 라이선스 표기 없음  | 공개 라이선스 표기 없음 |

제작사는 Otter의 봇이 내가 빠진 회의에 대신 참석할 수 있고,
Granola는 공유 노트용 관리형 작업 공간을 제공하며, 두 제품은
SOC 2 Type II 보고서가 있다는 점을 자기보다 앞선 부분으로 적는다.

## 저장소와 이름

| 경로             | 내용                                       |
| ---------------- | ------------------------------------------ |
| `apps/desktop`   | GPUI로 만든 Rust 데스크톱 앱               |
| `apps/cli`       | CLI와 MCP 서버                             |
| `apps/api`       | AI, 동기화, 공유의 선택적 호스팅 서비스    |
| `apps/mobile`    | iOS와 Android 클라이언트 소스              |
| `crates/*`       | 녹음, 받아쓰기, 화자 분리, 저장 라이브러리 |
| `skills/anarlog` | CLI와 MCP용 에이전트 스킬                  |
| `enterprise/`    | 소스는 보이지만 상용 라이선스인 구성 요소  |

Hyprnote로 시작해 잠시 char라는 이름을 썼고,
지금의 char는 Fastrepl의 별도 AI 할 일 메모 제품이다.
개발에는 Node.js 22 이상, pnpm 11.1.1, Rust, process-compose 1.122.0 이상이
필요하며, 취약점은 공개 이슈가 아니라 GitHub의 비공개 신고로 받는다.

## 분석

차별점은 요약 품질이 아니라 자료의 위치와 선택권이다.
받아쓰기와 요약 모델을 따로 바꿀 수 있어 민감한 회의는 기기 안에서 끝낼 수 있다.

GPUI로의 전환은 기존 노트의 데이터베이스를 그대로 두고 화면 층만 바꾼 것이다.
웹 화면 기반 셸의 메모리 비용이 큰 상주형 앱에서
네이티브 UI가 주는 이득을 수치로 내세운 사례로 읽을 수 있다.
관리형 요약 경로가 Claude 모델을 쓰므로,
클라우드를 선택한 사용자의 기록은 Anarlog 외의 사업자도 거치게 된다.

## 비평

「로컬」은 설정에 달려 있다.
Pro는 CloudSync가 기본으로 켜지고 클라우드는 미국에서 운영한다.
SOC 2, ISO 27001, HIPAA 인증은 주장하지 않는다.
실시간 기기 내 받아쓰기는 지원되는 Apple Silicon Mac이 필요하다.

참석자 목록에 봇이 없으면 녹음 사실이 드러나지 않을 수 있어,
동의를 구하는 일은 사용자의 몫이다.

비교표는 판매자가 만든 것이어서 경쟁 제품의 강점이 적게 드러날 수 있다.
성능 수치도 macOS의 한 판과 견준 제작사 측정이며,
노트 5,000개라는 시험 조건의 결과이다.

## 인사이트

회의 도구를 고를 때는 녹음, 받아쓰기, 요약,
동기화가 각각 어디서 처리되는지 따로 확인해야 한다.
MCP로 열어 두면 회의 기록이 에이전트의 입력이
되므로 그 접근 범위도 함께 정하는 것이 좋다.

조직에서 쓰려면 개인 설정에 맡기지 말고 동기화를 끌지,
어느 받아쓰기 공급자를 허용할지, 녹음 고지를 어떻게 할지를 먼저 정해야 한다.
로컬 저장은 보관 책임도 사용자 기기로
옮기므로 디스크 암호화와 백업이 함께 필요하다.
