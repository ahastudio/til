# Terminal Graphics Kit(tgk)

<https://www.tgk.dev/>

<https://github.com/terminal-graphics/tgk>

HN 토론: <https://news.ycombinator.com/item?id=51123381> (117점, 60개 댓글)

## 소개

tgk는 terminal 안에 상호작용이 되는
동영상 수준의 graphics를 그리는 Rust framework다.
web page, WebGL, Apache ECharts의 chart,
SVG, 각종 image를 표시하며, mouse와 keyboard 입력을 받는다.
MIT license이고 macOS(Apple silicon,
macOS 15 이상)와 Linux(x86-64)용 package를 제공한다.

## 쓰는 방법

| 형태               | 용도                                           |
| ------------------ | ---------------------------------------------- |
| `tg` CLI           | image, chart, web page를 shell에서 바로 표시   |
| `tgk` library      | 자체 terminal app에 graphics와 web view를 추가 |
| Claude Code plugin | 대화 안에 chart, diagram, site 미리보기를 표시 |

```sh
brew install --cask terminal-graphics/tap/tgk
tg doctor
tg show diagram.svg
tg chart chart.json
tg web example.com
```

## 작동 방식

Terminal Graphics Protocol로 pixel frame을 보내고 입력을 renderer에 돌려준다.
web content는 별도 process의 Ladybird가 그려 shared memory로 전달하며,
GPU rendering은 `tgk-wgpu`를 쓴다.
바뀐 tile만 올리고, SSH에서는 화면 안에서 이동한 내용을
terminal 안에서 복사한 뒤 나머지만 압축해 보낸다.
project는 30Mbit/s 회선의 scroll과 지도, dashboard가 50~60FPS라고 밝힌다.

## 지원 terminal

| terminal | 상태                               |
| -------- | ---------------------------------- |
| Ghostty  | 전체 지원                          |
| kitty    | 전체 지원                          |
| Rex      | 전체 지원, 큰 animation은 약 50FPS |
| iTerm2   | animation image는 첫 frame만       |
| cmux     | animation image는 첫 frame만       |
| Herdr    | animation 제약, image 위치 어긋남  |

시험 장비는 M1 MacBook Pro라고 적혀 있다.

## 분석

### terminal을 표시 면으로 쓰는 이유

SSH로 원격에서 작업하거나 coding agent와 대화하는 흐름을 벗어나지 않고
chart와 화면 미리보기를 보는 것이 쓸모다.
bluejekyll은 처음에는 왜 GUI를 만들지 않느냐고 생각했지만,
호환 terminal만 있으면 host의 의존성 없이 돌아간다고 평가했다.[^bluejekyll]
drewbeck은 GUI가 점점 terminal을 닮아 가니 GUI 같은
terminal도 시험할 만하다고 했다.[^drewbeck]

## 비평

### 이미 있는 해법

matt3210은 GUI와 SSH port forwarding으로 이미 풀리는 문제라고
했고,[^matt3210] jon128은 XPRA와 TigerVNC 같은 원격 화면 기술과
비교해 무엇이 더 나은지 물었다.[^jon128]
IshKebab은 Kitty image protocol로는 PNG를 보낼 뿐이라며
사실상 PNG를 연속 전송하는 방식이 아니냐고 지적했다.[^IshKebab]

### 호환성과 보안

Keyframe은 kitty와 zellij 조합에서 동작하지 않는다고 했다.[^Keyframe]
rvz는 SSH를 통한 새 공격 면이 생길 수 있다고 우려했다.[^rvz]
원격 서버가 보내는 escape sequence와 web content를 함께 다루므로,
신뢰하지 않는 host에서 쓸 때는 주의가 필요하다.

## 인사이트

### 도입 판단

agent 작업 중 chart를 자주 확인한다면 `tg chart`부터 시험하는 것이 가볍다.
먼저 `tg doctor`로 지금 쓰는 terminal과 multiplexer의 지원을 확인한다.
여러 사람이 다른 terminal을 쓰는 도구라면 image를
지원하지 않는 환경의 대체 출력을 함께 두어야 한다.

---

[^bluejekyll]: <https://news.ycombinator.com/item?id=51126708>

[^drewbeck]: <https://news.ycombinator.com/item?id=51127259>

[^matt3210]: <https://news.ycombinator.com/item?id=51125582>

[^jon128]: <https://news.ycombinator.com/item?id=51125753>

[^IshKebab]: <https://news.ycombinator.com/item?id=51125719>

[^Keyframe]: <https://news.ycombinator.com/item?id=51126123>

[^rvz]: <https://news.ycombinator.com/item?id=51124845>
