# umber-finch-check 점검 스크립트

<https://github.com/LayoutXML/Umber-Finch-check>

HN 토론: <https://news.ycombinator.com/item?id=51093851> (912점, 317개 댓글)

GN 토론: <https://news.hada.io/topic?id=39892>

## 소개

umber-finch-check는 Claude Desktop의 숨은 기기 검사 모듈 Umber Finch가
내 컴퓨터에서 실행되었는지 확인하는 Python 스크립트다.
별도의 프로젝트 사이트는 없고 저장소가 전부다.
작성자는 Rokas라고 밝히며 Anthropic과 무관한 프로젝트라고 적는다.
사건의 경위와 회사 측 설명은
[Claude Desktop 기기 검사 시험](claude-desktop-device-check.md)에 정리되어 있다.

README에 따르면 모듈은 2026년 12월 15일에서 28일 사이에 19.28495.x,
19.39161.0~7, 19.56994.x, 20.3155.0~1 판에 실려 배포되었고
19.39161.8과 20.3155.2에서 제거되었다.
해당 버전을 썼다는 것만으로 검사가 실행된 것은 아니다.

## 동작 방식

스크립트는 파일을 읽기만 하고 네트워크를 쓰지 않는다.
설치된 앱의 `app.asar`에 모듈 이름이 있는지,
데이터 폴더의 기록 파일이 있는지, 로그에 모듈 시작 줄이 있는지를 차례로 본다.

| 흔적                   | 기록되는 시점                     | 판정   |
| ---------------------- | --------------------------------- | ------ |
| `umber-finch.json`     | 스위치가 켜진 계정의 첫 요청 직전 | 시작   |
| 로그의 `worker forked` | 서버의 키를 받아 모듈이 시작할 때 | 활성화 |
| `umber-finch-2.json`   | macOS의 Apple 증명 단계           | 활성화 |
| `umber-finch-3.json`   | 서버가 보고를 받아들인 뒤         | 실행됨 |

데이터 폴더는 운영체제마다 다르다.

| 운영체제 | 위치                                             |
| -------- | ------------------------------------------------ |
| macOS    | `~/Library/Application Support/Claude`           |
| Windows  | `%LOCALAPPDATA%\Claude-Data`, `%APPDATA%\Claude` |
| Linux    | `~/.config/Claude`                               |

기록 파일에서는 시각만 골라 출력한다.
키나 계정 해시가 들어 있을 수 있어서 나머지 값은 건드리지 않는다.
원격 스위치 `4002574122`의 마지막 값도 `fcache`에서 읽어 보여 주지만,
Claude가 덮어쓰는 파일이라 이력이 아니며 판정에는 쓰지 않는다.

로그에 흔적이 없을 때는 다른 보조 프로세스의 `worker forked` 줄을 대조한다.
영향 버전을 쓰던 기간에 다른 프로세스의 시작은 남았는데 이 모듈만 없으면,
로그 기록이 정상이었으므로 그 기간에는 실행되지 않았을 것으로 본다.

## 사용법

내려받아 읽어 본 뒤 Python 3.9 이상으로 실행한다.

```bash
python3 umber_finch_check.py
```

폴더 위치가 기본값과 다르면 `--data-dir`, `--log-dir`, `--app`으로 지정한다.
종료 코드는 흔적이 있으면 0, 흔적이 없으면 1, 확인할 수 없으면 2다.
흔히 0을 정상으로 읽는 관례와 반대이므로 자동화에 넣을 때 주의해야 한다.

## 결과 읽기

| 출력               | 의미                                           |
| ------------------ | ---------------------------------------------- |
| `IT RAN`           | 서버가 이 컴퓨터의 보고를 받아들임             |
| `IT WAS ACTIVATED` | 잠금 해제 키를 받음, 보고 완료는 알 수 없음    |
| `IT STARTED`       | 계정에 검사가 켜졌으나 잠금 해제 흔적은 없음   |
| `NO TRACE FOUND`   | 흔적 없음, 로그 범위에 따라 확신의 정도가 다름 |
| `UNCLEAR`          | 기록은 있으나 읽지 못함                        |
| `COULD NOT CHECK`  | 데이터 폴더를 읽지 못함                        |

한 macOS 사용자는 스크립트가 `IT RAN`을 출력했고, `umber-finch-3.json`의
수정 시각이 첫 `worker forked` 로그와 일치했다고 보고했다.[^issue2]
이 사용자의 설치본은 이미 20.3155.2여서 앱에는 모듈이 없었다.
업데이트해서 앱이 깨끗해져도 과거의 실행 흔적은 따로 확인해야 한다는 뜻이다.

## 함정

흔적이 없다고 아무 일도 없었다는 증거는 아니다.
로그는 순환되고 기록은 지워질 수 있으며,
서버가 두 번째와 세 번째 기록에 필요한 값을 늘 요청하는 것도 아니다.
보고에 무엇이 담겼는지는 이 도구로 알 수 없다.

검증 범위도 좁다.
작성자는 주요 macOS 판 여섯 개의 `app.asar`를 Claude로 읽었고
앱을 실행해 기록이 만들어지는 것을 관찰하지는 않았다고 밝힌다.
자신의 Mac에서는 흔적이 없었고, Windows에서는 한 사람이
실행했을 뿐이며, 실제 Linux에서는 시험되지 않았다고 적는다.

원격 코드를 점검하려고 인터넷의 스크립트를 받아 바로
실행하는 것은 같은 종류의 위험이다.
HN에서는 `curl`로 받아 곧바로 실행하라는 댓글의 모순을 지적하는
반응이 나왔고,[^Animats][^gruez] 스크립트를 읽어 보면 악의적인 동작이
없어 직접 확인할 수 있다는 답도 있었다.[^JohnMakin]
파일이 작으므로 받아서 읽고 실행하는 순서를 지키는 것이 맞다.
결과를 공유할 때는 경로의 사용자 이름을 지우고
기록 파일 자체는 올리지 않아야 한다.

Claude Desktop 말고 다른 경로도 구분해야 한다.
VS Code 확장만 썼다면 안전하냐는 질문에, 코딩 에이전트는 본래 서버가
보낸 명령을 실행하는 도구라는 지적과[^vbezhenar] 수집은 있지만
Desktop보다 침습이 덜하다는 분석을 가리키는 답이 있었다.[^nulld3v]
이 스크립트의 판정 대상은 Claude Desktop의 이 모듈뿐이다.

## 기억할 원칙

숨은 코드가 있었는지는 버전 번호가 아니라 그 컴퓨터에 남은 흔적으로
확인하고, 흔적 없음은 결백의 증명이 아닌 미확인으로 읽는다.

---

[^issue2]: LayoutXML/Umber-Finch-check, [Issue #2](https://github.com/LayoutXML/Umber-Finch-check/issues/2)

[^Animats]: <https://news.ycombinator.com/item?id=51094451>

[^gruez]: <https://news.ycombinator.com/item?id=51094497>

[^JohnMakin]: <https://news.ycombinator.com/item?id=51094925>

[^vbezhenar]: <https://news.ycombinator.com/item?id=51094458>

[^nulld3v]: <https://news.ycombinator.com/item?id=51094645>
