# GPUI 독립 저장소 이전

원문: [GPUI Has Its Own Repository](https://zed.dev/blog/gpui-own-repository)

HN 토론: <https://news.ycombinator.com/item?id=50827147> (294점, 98개 댓글)

GN 토론: <https://news.hada.io/topic?id=38715>

## 요약

Zed의 Nathan Sobo가 2026년 12월 9일 Zed 블로그에 쓴 글이다.
Zed와 Delta를 그리는 Rust UI 프레임워크 GPUI가 Zed 저장소를 떠나 독립 저장소로
옮겼고, Apache 2.0 라이선스로 crates.io에 새 버전이 나왔다.

Sobo는 Atom을 만들며 Electron을 함께 만들었지만,
Electron이 앱의 체감 품질에 천장을 씌웠다고 말한다.
Zed를 만들 때는 모든 키 입력에 한 프레임 안에 반응하는 편집기를 원했고,
게임이 3D 세계를 초당 120프레임으로 그린다면 편집기도
글자와 사각형을 그만큼 빨리 그릴 수 있어야 한다고 봤다.
당시 Rust UI 프레임워크는 모두 새것이라 믿기 어려웠고, 그는 공동 창업자
Antonio와 함께 그래픽 프로그래밍을 독학해 GPUI를 처음부터 만들었다.
GPUI는 게임 엔진처럼 GPU에서 도는 셰이더에
데이터를 넘기는 방식으로 앱을 조직한다.

두 번째 앱 Delta는 GPUI에 더 많은 것을 요구했다.
Delta의 스레드는 링크로 공유하고 받는 사람이 아무것도
설치하지 않고 열 수 있어야 해서, GPUI를 웹으로 포팅했다.
같은 Rust 코드가 데스크톱에서 Delta를 그리고,
WebAssembly로 컴파일되어 브라우저 탭에서도 그린다.

지금 독립시키는 이유로 Sobo는 코딩 에이전트를 든다.
초기 에이전트는 Rust를 쓰면 빌림 검사기(borrow checker) 오류를
고치는 속도보다 만드는 속도가 빨랐는데, Opus 4.5부터 달라졌고
이제는 대부분 처음부터 맞게 쓴다고 한다.
그 덕에 웹 스택을 기본으로 고르던 팀들이 네이티브 앱을 묻기 시작했고,
그중 상당수가 GPUI를 찾아와 독립 저장소를 요청했다는 것이다.

새 체제는 다음과 같다.

- GPUI는 독립 저장소에서 개발하고 Zed와 Delta도 거기서 가져다 쓴다.
- 라이선스는 Apache 2.0이다.
- gpui.rs에 새 문서와 GPUI로 만든 앱 쇼케이스가 생겼다.
- 새 저장소에서 crates.io로 새 버전을 낸다.
- 저장소에 코딩 에이전트용 `AGENTS.md`와 스킬 묶음이 들어 있다.

핵심은 Zed가 유지하고 병합 권한도 Zed가 가진다.
버그 수정, 문서, 예제, 벤치마크가 붙은 성능 개선은 언제든 받지만,
새 핵심 기능은 먼저 논의부터 시작해야 한다.
컴포넌트 킷, 차트, 테마 같은 상위 라이브러리는
각자의 저장소에서 내고 gpui.rs에 소개한다.
Sobo는 Zed가 영원히 유일한 관리자이길 원하지 않으며,
GPUI를 쓰는 회사들과 책임을 나누는 논의를 시작했다고 밝힌다.
글의 마지막 절 「Building in the open」은
GPUI와는 따로 Zed 팀의 작업 방식을 말한다.
Zed 팀은 GPUI를 Delta 안에서 에이전트와 함께, 서로와 함께 만든다고 한다.
지금은 이 협업이 팀 안에서만 일어나므로, 그 뒤의 인프라를 공개 프로젝트를
호스팅할 수 있는 곳으로 바꾸는 작업을 하고 있고 그 곳이 delta.dev라고 밝힌다.
글은 에이전트와 GPUI 같은 프레임워크가 있으면
데스크톱 소프트웨어를 웹 기술로 만들 이유가 거의 남지 않는다는 말로 끝난다.

## 분석

### 오래된 요청에 대한 답이다

독립 저장소를 달라는 요청은 이 글이 처음이 아니다.
글 자신이 링크하는 Zed 저장소의 토론은 2025년 5월 11일에 열렸고,
GPUI를 따로 떼면 이슈가 Zed 저장소를 어지럽히지 않고 별을 받으며
초기 버전도 크레이트로 낼 수 있다고 제안했다.[^discussion]
2026년 3월에는 팀에 GPUI를 Zed의 목적 밖에서 유지할 자원이 없을
것이라는 추측과 함께 커뮤니티 포크 gpui-ce가 소개되었다.[^discussion]
새 저장소는 2026년 11월 23일 HN에 “GPUI is getting its own repository”로
먼저 올라 391점을 받았고, 이 글이 나오기 두 주 전이었다.[^hn-repo]
그 스레드에서 TheCoreh는 이번 조치가 몇 달 전 GPUI를 별도 구성 요소로
두지 않기로 한 결정을 되돌리는 것이라고 답했다.[^thecoreh]

새 저장소의 README는 Apache-2.0 라이선스,
1.0 이전의 호환 변경, 기여 규칙을 안내한다.
글이 말한 “버그 수정, 문서, 예제는 언제든, 새 핵심 기능은 토론부터”가 README에는
이슈와 풀 리퀘스트, GitHub Discussions라는 구체적인 절차로 적혀 있다.[^repo]
저장소와 문서, 생태계 전반은 [GPUI](gpui.md)에 정리했다.

### 두 번째 앱이 프레임워크를 만든다

GPUI는 오랫동안 Zed 안에서 Zed의 필요에 맞춰 Zed의 일정으로 출시됐다.
프레임워크가 한 앱 안에 있으면 그 앱의 가정이 API 곳곳에 스며든다.
Delta라는 두 번째 앱, 그것도 웹에서 돌아야 하는 앱이 생기면서
GPUI는 처음으로 Zed 바깥의 요구를 받았다.

carsonwhite060도 Delta라는 두 번째 실사용 앱이
GPUI가 독립 프레임워크가 되는 데 가장 좋은 일이라고 봤다.[^carsonwhite060]
한 편집기 안에서만 살면 내부 가정이 새어 나오고
출시가 그 앱 일정에 묶이기 쉬운데, Apache 2.0 독립 저장소와
crates.io 출시로 다른 Rust 데스크톱 프로젝트가 기대기 쉬워졌다는 것이다.

### 에이전트가 언어 선택의 비용을 바꿨다는 주장

이 글의 가장 큰 주장은 독립 저장소 자체가 아니라,
에이전트가 Rust의 학습 곡선이라는 비용을 없앴다는 것이다.
Sobo는 초기에 Zed 팀이 JavaScript나 Python
개발자처럼 에이전트에 기댈 수 없었다고 고백한다.
도구를 만드는 사람으로서 자기 경험의 피드백이
중요한데, 그 경험이 막혀 있었다는 것이다.

이 주장은 Zed 자신의 이야기로 뒷받침된다.
Rust를 잘 쓰는 에이전트가 생긴 뒤에야 Delta를 만들 경험을 얻었다고 한다.
다만 다른 팀이 Rust로 옮겨 온다는 부분은
Zed가 받은 요청과 쇼케이스 외에 수치가 없다.

### 관리 구조는 열려 있지만 핵심은 닫혀 있다

새 체제는 기여를 받으면서도 핵심의 결정권은 Zed에 둔다.
Zed와 Delta가 매일 GPUI에 의존하고 회귀가 생기면 가장 먼저 느끼므로
핵심을 일관되게 지킬 맥락과 동기가 있다는 설명이다.
새 핵심 기능을 논의로 먼저 시작하게 한 것은 큰 PR이
거절되는 낭비를 줄이는 장치다.

상위 라이브러리를 각자의 저장소에 두게 한 것도 같은 흐름이다.
핵심을 작게 유지하고 생태계는 바깥에서 자라게 한다.
공동 관리 논의는 그다음 단계로 남겨 뒀다.

## 비평

### “웹 기술로 데스크톱을 만들 이유가 거의 없다”는 결론은 넘친다

Sobo의 결론은 성능만 보고 나머지를 지운다.
zealx는 GPU로 직접 그리는 UI 툴킷의 어려움은 프레임 속도가 아니라,
없을 때만 눈에 띄는 운영체제 통합이라고 지적했다.[^zealx]
CJK 언어의 IME 조합, 시스템 파일 대화상자,
접근성, 일관된 키보드 단축키 같은 것들이다.
nickwanninger도 Mac에서 GPUI가 네이티브 입력을 쓰지 않으면
Flutter처럼 접근성이 운영체제와 어긋날 수 있다고 봤다.[^nickwanninger]

웹 기술은 느리지만, 브라우저가 수십 년 동안 쌓아 온
텍스트 입력과 접근성을 공짜로 준다.
GPUI가 그 몫을 따라잡았는지는 이 글에 나오지 않는다.

### 플랫폼 하나만 노린다면 계산이 다르다

egonschiele는 네이티브 Mac 앱을 만드는 중이라며 언제 Swift와
Mac 컴포넌트 대신 GPUI를 골라야 하는지 물었다.[^egonschiele]
답은 한쪽으로 모이지 않았다.
tensor는 Mac과 Windows를 모두 내야 했고 Flutter 생태계의 잦은
변화에 지쳤으며 백엔드가 이미 Rust여서 GPUI를 골랐지만,
Mac만 노리고 진짜 Mac 경험을 원한다면 Swift를 권했다.[^tensor]
solatic은 데스크톱 앱을 만드는 이유 자체가 웹 API로는 안 되는 플랫폼 통합,
예를 들어 앱이 닫혀 있을 때도 APNs 푸시를 받는 일이라며
SwiftUI가 맞다고 했다.[^solatic]
allthetime은 GPUI가 여러 플랫폼에서 일관된 결과를 내고
깊이 커스텀한 복잡한 UI에 맞지만, 네이티브 컴포넌트로 충분하면
복잡하게 갈 이유가 없다고 정리했다.[^allthetime]

Sobo의 비교 대상은 Electron이다.
하지만 많은 팀이 실제로 고르는 대안은
Electron이 아니라 각 플랫폼의 네이티브 툴킷이다.

### 글의 끝이 GPUI에서 Delta로 옮겨 간다

글의 마지막 절은 GPUI의 독립과는 다른 주제를 꺼낸다.
공개 프로젝트를 호스팅할 장소로 delta.dev를 소개하는 대목이다.
HN에서 xixixao는 Delta의 소개가 혼란스럽다며,
코딩 에이전트 개발 환경인지 GitHub나 GitLab 같은 코드 호스팅인지 둘 다인지 묻고,
주된 홍보 문구가 대화 기록을 잃지 않는다는
것인데 자신은 대화 기록에 크게 관심이 없다고 했다.[^xixixao]
독립 저장소 발표가 제품 소개의 통로를 겸한다는 점은 독자가 알아 둘 만하다.
다만 글이 Delta에 대해 약속하는 것은 공개 프로젝트를
호스팅하는 방향 정도이고, 시기와 조건은 밝히지 않는다.

### 에이전트가 줄이는 것은 작성 비용이지 유지 비용이 아니다

jmartinez_dev는 더 흥미로운 질문은 AI가
Rust 앱의 유지 비용을 정말 줄이느냐라고 짚었다.[^jmartinez_dev]
수명 문제를 디버깅하고, GPU 렌더링 버그를 이해하고,
5년 뒤에도 플랫폼별 동작을 유지하는 일은 어렵다는 것이다.
에이전트가 빌림 검사기를 통과하는 코드를
처음부터 쓴다는 것은 진입 비용 이야기다.
GPU 렌더링 프레임워크 위에서 앱을 오래 유지하는 비용은 아직 측정된 적이 없다.

bobajeff는 Linux에서 Zed를 다시 써 봤는데 글꼴 버그가 여전하고 줄 바꿈을 완전히
끌 수 없었다며, UI 코드에 관해 Zed가 최선의 참고처인지 의문을 던졌다.[^bobajeff]
한 사용자의 경험이지만, 프레임워크의
품질은 결국 그 위에서 만든 앱의 품질로 평가된다는 점을 보여 준다.

## 인사이트

### 프레임워크 독립은 기술보다 관리 구조의 문제다

GPUI의 독립에서 기술적으로 바뀐 것은 많지 않다.
같은 코드가 다른 저장소로 옮겨 갔을 뿐이다.
바뀐 것은 Zed가 GPUI의 유일한 사용자에서
여러 사용자 가운데 하나로 위치를 바꾸겠다는 약속이다.

이 약속이 지켜지는지는 첫 충돌에서 드러난다.
외부 사용자가 원하는 변경이 Zed에 불리할 때,
병합 권한을 가진 Zed가 어떻게 결정하는지가 프레임워크의 성격을 정한다.
Sobo가 공동 관리를 언급한 것은 이 긴장을 알고
있다는 신호지만, 아직은 논의 단계다.

### 문서에 에이전트용 파일을 넣는 것이 표준이 되고 있다

저장소에 `AGENTS.md`와 스킬 묶음을 함께 넣었다는 대목은 짧지만 의미가 크다.
프레임워크의 채택 비용이 사람의 학습 곡선에서
에이전트의 맥락으로 옮겨 가고 있다.
사람을 위한 튜토리얼보다 에이전트가 읽을 규칙 파일이 먼저 정비되는 순서다.

Sobo의 논리대로라면 이것이 Rust 같은
어려운 언어의 채택 장벽을 낮추는 실제 수단이다.
앞으로 프레임워크를 평가할 때 문서의
질만큼 에이전트용 맥락의 질도 따지게 될 것이다.

### 갤러리가 없다는 불평이 말해 주는 것

wewewedxfgdf는 그래픽 UI를 판다면 화면부터 보여 줘야 하는데
갤러리도 스크린숏도 찾지 못했다고 불평했다.[^wewewedxfgdf]
Jean-Papoulos는 GPUI는 컴포넌트 라이브러리가 아니라 프레임워크라서
모양은 전적으로 쓰는 사람에게 달렸다며, 밀을 팔면서
빵 사진을 보여 달라는 것과 같다고 반박했다.[^Jean-Papoulos]

xixixao는 웹에서 돌아가는 프레임워크인데 gpui.rs에는
왜 호스팅된 예제가 없느냐고 물었다.[^xixixao-demo]
지금의 gpui.rs 첫 화면에는 WebAssembly 데모를 실행하는 버튼이 있고,
저장소 문서에는 50여 개의 예제를 분류한 갤러리가 있다.[^gpuirs]
이 짧은 논쟁은 GPUI의 위치를 잘 보여 준다.
기본 컴포넌트가 적은 저수준 프레임워크는 성능과 자유를 주지만,
처음 오는 사람에게는 무엇을 만들 수 있는지가 보이지 않는다.
gpui.rs의 쇼케이스와 외부 컴포넌트 킷이 그 빈자리를
얼마나 빨리 채우는지가 채택 속도를 정할 것이다.

---

[^carsonwhite060]: <https://news.ycombinator.com/item?id=50832183>

[^zealx]: <https://news.ycombinator.com/item?id=50832530>

[^nickwanninger]: <https://news.ycombinator.com/item?id=50828387>

[^egonschiele]: <https://news.ycombinator.com/item?id=50828246>

[^tensor]: <https://news.ycombinator.com/item?id=50834827>

[^solatic]: <https://news.ycombinator.com/item?id=50834545>

[^allthetime]: <https://news.ycombinator.com/item?id=50834465>

[^jmartinez_dev]: <https://news.ycombinator.com/item?id=50829329>

[^bobajeff]: <https://news.ycombinator.com/item?id=50832692>

[^wewewedxfgdf]: <https://news.ycombinator.com/item?id=50833117>

[^Jean-Papoulos]: <https://news.ycombinator.com/item?id=50835100>

[^discussion]: GitHub, [Please extract GPUI (zed-industries/zed Discussion #30515)](https://github.com/zed-industries/zed/discussions/30515), 2025-05-11

[^repo]: GitHub, [zed-industries/gpui](https://github.com/zed-industries/gpui), 2026-12-11

[^gpuirs]: GPUI, [GPUI](https://www.gpui.rs/), 2026-12-11

[^hn-repo]: <https://news.ycombinator.com/item?id=50619103>

[^thecoreh]: <https://news.ycombinator.com/item?id=50637020>

[^xixixao]: <https://news.ycombinator.com/item?id=50828558>

[^xixixao-demo]: <https://news.ycombinator.com/item?id=50828600>
