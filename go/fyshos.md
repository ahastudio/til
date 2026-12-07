# FyshOS v0.1

원문: [FyshOS v0.1 - the first Fyne desktop distribution makes a splash · Fyne.io](http://fyne.io/blog/2026/12/06/fyshos-0.1/)

HN 토론: <https://news.ycombinator.com/item?id=50789171> (13점, 14개 댓글)

## 요약

Fyne 프로젝트 블로그가 2026년 12월 6일에 올린 글이다.
Fyne으로 만든 데스크톱을 얹은 첫 Linux 배포판 FyshOS의
v0.1 출시와 그 반응을 정리한 글로, 로그인 화면부터 파일 관리자와
게임까지 화면에 보이는 모든 것이 Go와 Fyne 툴킷으로 쓰였다고 한다.
FyshOS가 던진 질문은 현대적인 데스크톱을 하나의
접근하기 쉬운 언어로 처음부터 만들 수 있느냐는 것이고,
v0.1의 답은 부팅되고 설치되며 오늘 써 볼 수 있다는 것이다.

기반은 Debian이고 구성은 다음과 같다.
데스크톱 환경 Tyde(전 FyneDesk, 지난달 0.5에 도달)와 로그인 관리자 Fin이 있고,
Fyles(파일), FyneTerm(터미널), Surfy(웹 브라우저), Slydes(프레젠테이션),
텍스트 편집기, 계산기, 영상 재생기와 Solitaire, Mines 같은 게임이 들어 있다.
Go 툴체인과 Fyne 도구, 앱 편집기 Apptrix도
포함되어 쓰는 시스템이 곧 확장하는 시스템이다.
64비트 시스템에는 Ardan Labs의
Kronk 모델 서버가 미리 설치된 로컬 AI 도구도 있다.
이미지는 64비트 PC, 64비트 Arm, 32비트 PC용이고
모두 설치 전에 써 볼 수 있는 라이브 모드를 갖는다.
아직 Fyne이 아닌 부분은 설치 프로그램 하나다.

글은 DistroWatch가 한 주의 인기 배포판 5위에 올렸다는 점과
Liam Proven이 Tyde를 기능적으로 꽤 완성되었다고 평한 기사,
GNOME이나 KDE나 Xfce 대신 새 데스크톱을 만든 선택을 짚은 다른 기사를 인용한다.
Fyne이 큰 프로젝트에 쓸 준비가 되었다는 것,
하나의 언어로 위에서 아래까지 쓰는 것이 장점이라는 것,
200개가 넘는 오픈소스 Fyne 앱이 새 거처를 얻는다는 것이 글이 정리한 의미다.

## 분석

### 하나의 언어와 툴킷이라는 설계

FyshOS의 설계 주장은 스택 전체를 같은 언어와 툴킷으로 통일한다는 것이다.
글은 창 관리자와 컴포지터, 로그인 관리자, 터미널, 브라우저, 파일 관리자,
설정, 게임이 하나의 툴킷을 공유하며 날마다 함께 동작해야 하므로
전체 운영 체제가 Fyne 이념에 가장 까다로운 시험이라고 말한다.
Fyne 앱을 쓸 수 있는 사람이면 데스크톱의 어느 부분이든 읽고
바꿀 수 있다는 것이 이 설계가 약속하는 이점이다.

### 반응에 대한 서술

글은 새 배포판의 0.1이 보통은 조용히 지나가는데 이번에는 달랐다고 쓴다.
DistroWatch 순위와 두 기사의 인용이 그 근거이고,
소식이 여러 사이트와 여러 언어로 퍼졌다고 덧붙인다.
리뷰어들이 거친 부분이 있는 초기 버전이라고
공정하게 지적했다는 것도 글이 적는다.
글의 결론은 0.1이어서 신나는 시점이라는 것이고, 이슈 트래커에 의견을 남기고
Fyne Discord나 Gophers Slack에서 참여하라고 권한다.

## 비평

### 자기 발표의 성격

글은 프로젝트가 자기 소식을 정리한 글이어서 반응의 선택이 내부에 있다.
DistroWatch의 한 주 순위 5위가 어떤 기준에서 나온 것인지 글은 설명하지 않고,
순위가 사용량이 아니라 관심을 보여 준다는 점도 말하지 않는다.
인용한 두 기사의 평가도 완성도의
증거라기보다 새 데스크톱이 드물다는 점에 대한 것이다.
글이 증명하는 것은 소식이 널리 알려졌다는 점이고
데스크톱이 일상 사용에 견딘다는 점은 아니다.

### 안정성과 소개 방식에 대한 지적

HN에서 yencabulator는 Fyne의 경쟁 상태(race condition) 이슈를 들며
작성자가 경쟁 상태를 피해야 하는 이유를 이해하지 못한다고 적었다.[^yencabulator]
Fyne 쪽 andydotxyz는 스레딩 모델을 1년 전 고쳐 대부분의 경쟁 상태가
사라졌고 이제 마지막 단계라고 답했다.[^andydotxyz-race]
jmghnhm은 저해상도 스크린샷 하나만 보고 시간 낭비라고 판단했고,
화면이 있는 UI인데 스크린샷을 앞에 두지 않는다고 지적했다.[^jmghnhm]
andydotxyz는 홈페이지에만 그림이 세 장 있다고
답하며 안내를 고치겠다고 했다.[^andydotxyz-shots]
jordemort는 LLM이 쓴 글을 읽으라고 하지 말라고 적었다.[^jordemort]

## 인사이트

### 데스크톱이 툴킷의 시험대가 되는 이유

하나의 툴킷으로 데스크톱 전체를 만들면 툴킷의 약점이 곧 사용자의 불편이 된다.
yencabulator가 짚은 경쟁 상태는 앱 하나에서는 드문 문제여도 창 관리자와
로그인 관리자가 같은 스레딩 모델을 공유하면 모든 곳에 나타난다.
andydotxyz는 8년 넘게 프로젝트를 운영하며 배운 것을 고칠 기회가 있었다고
답했는데, 데스크톱이라는 새 사용처가 그 수정을 시험하게 된다.

### 취향의 경쟁에서 보이는 방향

calvinmorrison은 HN에서 GTK의 독점을 밀어내는
것이면 무엇이든 좋다고 적었다.[^calvinmorrison]
이 반응은 FyshOS의 기능보다 선택지가 늘어난다는 사실에 대한 환영이다.
새 데스크톱이 일상 사용자를 얻으려면 이 반응에서 한 걸음 더 나아가 스크린샷과
설치 안내가 첫 화면에서 보이고 설치 프로그램까지 같은 툴킷으로 이어져야 한다.
글이 스스로 밝힌 대로 설치 프로그램이
아직 Fyne이 아닌 점이 첫 번째 남은 부분이다.

---

[^yencabulator]: <https://news.ycombinator.com/item?id=50789376>

[^andydotxyz-race]: <https://news.ycombinator.com/item?id=50789424>

[^jmghnhm]: <https://news.ycombinator.com/item?id=50789318>

[^andydotxyz-shots]: <https://news.ycombinator.com/item?id=50789646>

[^jordemort]: <https://news.ycombinator.com/item?id=50789831>

[^calvinmorrison]: <https://news.ycombinator.com/item?id=50789600>
