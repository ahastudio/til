# 전원 버튼을 놓으라는 Windows 메시지

원문: [This message has been on the screen for almost two hours now](https://unsung.aresluna.org/this-message-has-been-on-the-screen-for-almost-two-hours-now/)

HN 토론: <https://news.ycombinator.com/item?id=50680841> (268점, 165개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/thxyni/this_message_has_been_on_screen_for_almost> (9점, 1개 댓글)

GN 토론: <https://news.hada.io/topic?id=38079>

## 요약

Marcin Wichary의 블로그 Unsung에 2026년 11월 27일에 올라온 글로, 전원 버튼을
누르고 있으면 Windows가 놓아 달라고 요청하는 화면을 계기로 컴퓨터 전원 버튼의
역사를 짚는다.
글은 1970년대 IBM 메인프레임의 눈에 띄는 빨간 전원 버튼에서 시작한다.
당시 컴퓨터는 고진공, 고전압, 수은으로 채운 메모리 탱크, 빠르게 날아다니는 천공
카드처럼 산업 기계에 가까웠고, 기계가 책상 위로 올라오면서 그 전원 스위치는
브랜드를 보여 주는 요소가 되었다고 한다.

물리 스위치는 전원을 즉시 무차별적으로 끊기 때문에 시스템이 정리하고 디스크에
쓰고 드라이브 헤드를 격납할 시간을 주지 못한다.
그래서 컴퓨터는 점차 전원을 신호로 처리하는 방식으로 옮겨 갔고, 전원 버튼은
CPU에 신호만 보내 컴퓨터가 정리를 마친 뒤에야 전원 공급 장치와 교신해 최소 전력
상태로 들어가게 되었다.
종료가 소프트웨어가 된 만큼 안전장치가 필요해져서 버튼을 4초 누르면 메인보드의
소프트웨어가 곧바로 끄는 방식이 생겼고, 저자는 이 시간이 점차 10초쯤으로
늘었다고 기억한다.
그 뒤 새로 나타난 상태가 이 화면이다.
글은 눈에 보이는 문구를 그대로 옮겨 놓고 있다.
전원 버튼을 놓아 달라, 종료까지 몇 초가 더 필요하다는 내용이다.

저자의 이해는 이렇다.
Windows는 사용자가 전원 버튼을 누르고 있다는 신호를 받으며, 10초쯤 뒤 협상 없이
전원이 끊긴다는 것을 알기 때문에 그 안에 작업을 마치지 못할 것 같으면 버튼에서
손을 떼 달라고 간청한다는 것이다.
일부 기기나 개발자용 설정에서만 나타난다는 설명도 보았다고 하지만 확신하지
못한다고 쓴다.
이어서 한 사용자의 질문을 옮긴다.
키보드가 먹지 않아 강제 재시작을 하다가 이 화면이 뜬 뒤 진행률 0%인 채로 두
시간이 지났다는 내용이며, 글은 컴퓨터의 말을 듣지 말고 계속 누르고 있으라는 답을
내놓는다.
저자는 자신이 하려는 요점이 있는지 모르겠으며 한때 단순했던 것이 복잡해지는
사례로서 흥미로웠다고 말한다.
화면에 찍힌 사진들이 섬뜩한 공포물 같은 분위기를 갖는다고도 쓰고, 이런 기능을
넣어야 한다면 아이디어 전체를 다시 생각해 볼 때일지 모른다는 교훈을 제시한 뒤
자신은 기계가 반대 방향으로 가는 것을 선호한다고 끝낸다.

## 분석

### 소프트웨어가 된 전원 버튼의 안전장치

글의 역사 서술은 하나의 구조로 요약된다.
물리 스위치는 안전하지만 정리를 못 하고, 소프트 스위치는 정리를 하지만
소프트웨어가 실패할 수 있다.
그래서 소프트 스위치 위에 길게 누르면 하드웨어에서 끊는 안전장치가 얹혔고, 이
안전장치와 소프트 종료 사이에서 시간을 더 달라는 요청이 새로 생겼다.
HN의 gpvos는 하드 전원 차단이 10초인 줄 알았는데 지금은 12초라며 이 숫자가 계속
늘어날 것 같다고 했다.[^gpvos]
글이 말한 시간이 늘어난 경향과 일치하는 관찰이다.

### 이 메시지의 의도

mzajc는 이 메시지가 Microsoft 엔지니어의 블로그 글과 관련 있을 수 있다고
연결했고, 그 글은 Windows Insider 빌드에서 이런 메시지가 나온다고
설명한다.[^mzajc]
그 글을 인용한 댓글들에 따르면 목적은 커널이 커널 덤프를 마저 저장하게 하는
것이다.
그렇다면 글이 전한 일반 사용자 화면은 개발과 진단을 위한 기능이 사용자에게
노출된 사례일 수 있다.
이 해석은 글의 저자가 확신하지 못한다고 한 설명과 맞는다.

## 비평

### 정당한 목적과 두 시간의 불일치

user_7832는 최신 SSD가 몇 메가바이트를 순식간에 쓰는데 덤프가 왜 그렇게 오래
걸리느냐고 물었고,[^user_7832]
goodmythical도 기계식 하드 디스크도 초당 150MB를 쓰므로 10초 넘게 걸릴 이유가
없다고 짚었다.[^goodmythical]
humblefly는 두 시간 동안 메시지가 떠 있었다는 보고가 있다면 덤프가 정말
중요한지와 별개로 포기하고 메시지를 숨겨야 하며 엉성한 엔지니어링이라고
했다.[^humblefly]
목적이 정당해도 실패했을 때 사용자를 어떻게 풀어 주는지가 설계되지 않았다는 점이
반복해서 지적된 것이다.
nubinetwork는 한 달 전 관련 스레드에서 메인보드가 너무 빨리 꺼져 이 메시지를
표시할 틈조차 없다는 주장이 있었다고 소개했다.[^nubinetwork]

### 문구와 어조

baal80spam은 Windows 메시지의 “우리”가 거슬린다고 했는데 Windows 10부터 시작된
것으로 기억하며 원래 메시지는 비인칭이어야 한다는 것이다.[^baal80spam]
글도 기계가 놓아 달라고 말하는 것을 낯선 사용자 인터페이스 문구로 꼽았고, 댓글은
이 인칭과 어조 문제를 더 넓은 사례로 이었다.
이 논점은 글의 중심 주장이 아니고 인상에 가깝다.

## 인사이트

### 소프트 종료에 대한 신뢰

Night_Thastus는 소프트웨어 관점에서 소프트 종료를 이해하지만 소프트웨어와
펌웨어를 조금도 신뢰할 수 없다는 것을 배웠기에 물리 스위치가 좋다고
썼다.[^Night_Thastus]
mrandish는 고급 Windows 11 노트북이 소프트 버튼을 30초 넘게 눌러야 완전히 꺼지는
상태에 빠진다고 했고,[^mrandish]
moffkalast는 분리되는 배터리가 이런 때 쓸모 있었으며 소프트 종료를 완전히
믿으려면 메인보드 펌웨어가 형편없지 않아야 한다고 보았다.[^moffkalast]
반대 경험도 있다.
TacticalCoder는 수많은 VM과 컨테이너가 도는 Proxmox 장비에서 전원 버튼을 한 번
누르면 약 3초 안에 모두 깔끔히 종료되고 전원이 꺼진다고 했다.[^TacticalCoder]
소프트 종료 자체보다 구현의 품질이 신뢰를 정한다는 대비다.

### 정리 없이 끄면 안 되는가

londons_explore는 저널링 파일 시스템이 25년 전부터 있으므로 점진적으로 종료하지
말고 전원을 뽑는 편이 낫다고 주장했다.[^londons_explore]
wavemode는 저널링은 파일 시스템 자체의 손상을 막을 뿐 개별 프로그램의 파일
손상은 막지 못한다고 반박했고,[^wavemode]
kelnos는 캐시에 남은 데이터가 기록되지 않았을 수 있다고 덧붙였다.[^kelnos]
글이 설명한 정리의 필요는 이 논쟁에서 여전히 유효하지만, 정리가 사용자의
즉각적인 의도보다 우선하는지는 별개의 질문이다.

### 사용자의 의도와 운영체제의 판단

ryandrake는 지난 30년쯤 사이에 사용자가 컴퓨터가 하는 일의 최종 권위여야 한다는
생각이 사라지고 있으며 이제 운영체제 제공자가 의견을 갖고 그것이 다르면 제공자가
이긴다고 썼다.[^ryandrake]
protocolture는 Microsoft가 업데이트를 피하려고 종료 버튼을 누르는 수많은
사용자를 고려한다고 짚었다.[^protocolture]
Lobste.rs의 manfred는 어딘가의 이슈 트래커에 모든 드라이버가 새 종료 인터페이스를 준수하면 이 문제를 고치겠다는 선의의 이슈가 있을 것이고 운이 좋으면 20년 뒤 이 메시지를 없앨 수 있다고 농담했다.[^manfred]
글의 마지막 교훈, 이런 기능을 넣어야 한다면 아이디어를 다시 생각하라는 말은 이
사용자 의도의 문제로 읽힌다.

### 다른 플랫폼의 전원 버튼

kulahan은 Apple이 iPhone을 전원 버튼 길게 누르기로 끌 수 없게 해서 규칙을
어겼다고 했고,[^kulahan]
dfxm12는 Apple이 직접 안내하는 방법이 있어 숨겨진 것은 아니라고
반박했다.[^dfxm12]
전원 버튼의 의미가 플랫폼마다 달라지고 있다는 점은 글의 서술을 데스크톱 밖으로
확장한다.
한편 1970-01-01은 글이 말한 느린 이행이 아니라 Intel의 ATX 규격과 Windows 95의
하드웨어 추상화 계층이 한꺼번에 가져온 변화라고 정정했다.[^1970-01-01]

---

[^gpvos]: <https://news.ycombinator.com/item?id=50682744>

[^mzajc]: <https://news.ycombinator.com/item?id=50682054>

[^user_7832]: <https://news.ycombinator.com/item?id=50682789>

[^goodmythical]: <https://news.ycombinator.com/item?id=50682932>

[^humblefly]: <https://news.ycombinator.com/item?id=50691093>

[^nubinetwork]: <https://news.ycombinator.com/item?id=50684715>

[^baal80spam]: <https://news.ycombinator.com/item?id=50682240>

[^Night_Thastus]: <https://news.ycombinator.com/item?id=50693275>

[^mrandish]: <https://news.ycombinator.com/item?id=50682931>

[^moffkalast]: <https://news.ycombinator.com/item?id=50682982>

[^TacticalCoder]: <https://news.ycombinator.com/item?id=50682820>

[^londons_explore]: <https://news.ycombinator.com/item?id=50682465>

[^wavemode]: <https://news.ycombinator.com/item?id=50682565>

[^kelnos]: <https://news.ycombinator.com/item?id=50682987>

[^ryandrake]: <https://news.ycombinator.com/item?id=50694717>

[^protocolture]: <https://news.ycombinator.com/item?id=50695767>

[^manfred]: <https://lobste.rs/s/thxyni/this_message_has_been_on_screen_for_almost#c_n6dqfj>

[^kulahan]: <https://news.ycombinator.com/item?id=50682089>

[^dfxm12]: <https://news.ycombinator.com/item?id=50682366>

[^1970-01-01]: <https://news.ycombinator.com/item?id=50694503>
