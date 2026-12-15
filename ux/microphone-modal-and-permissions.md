# 디자인 앱의 마이크 알림창

원문: [No home. – Ethan Marcotte](https://ethanmarcotte.com/wrote/no-home/)

HN 토론: <https://news.ycombinator.com/item?id=50894248> (374점, 131개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/ov9kqg/no_home>

GN 토론: <https://news.hada.io/topic?id=39004>

## 요약

웹 디자이너 Ethan Marcotte는
2026년 12월 7일 글에서 작업 중에 겪은 일을 이야기한다.
클라이언트의 웹사이트 디자인을 하던 중, 디자인 작업 위로 작은 창이 떴고
그 안에서 파란색 마이크 아이콘이 켜진 채 빛났다.
저자는 그 순간 짧은 시간에 여러 감정을 차례로 거쳤다고 쓴다.

### 감정의 순서

처음에는 원인을 따지는 진단 모드였다.
손이 미끄러졌는지, 잘못된 곳을 눌렀는지, 키를 잘못 눌렀는지 생각했다.
이어서 인터페이스가 작업을 방해한다는 불만이 떠올랐다.
일하던 중에 창이 끼어들었고, 일하는 대신 이 작은 상자에
하려는 일을 쓰거나 무관한 작업 목록을 보라고 한다는 것이다.
저자는 이를 카키색 바지와 플리스 조끼를 입은 Clippy에 빗댄다.
밑바닥에는 전면적인 공포가 깔려 있었다.
소리는 어디에 저장되는지, 누가 접근하는지, 녹음은 어떻게 처리되는지, 목소리가
모델 학습이나 분석, 복제에 쓰이는지, 왜 디자인 앱이 자신을 녹음하는지를 물었다.
저자는 노트북을 덮고 산책을 다녀왔다.

돌아와서 창을 다시 열어 보니 실제로 녹음 중이 아니었다.
마이크 아이콘을 누르면 macOS의 권한 대화상자가 떠서 디자인 앱이
마이크에 접근해도 되는지를 물었고, 저자는 거부하고 일로 돌아갔다.
저자는 해를 입지는 않았다고 인정한다.

### 기능은 조직의 이야기다

저자는 그래도 남는 문제가 있다고 쓴다.
제품의 모든 기능은 그것을 출시한 조직의 이야기이고,
조직이 세운 우선순위와 시간, 돈, 인력을 어떻게 배분했는지를 보여 준다.
이 제품 팀에서 사용자를 감시하는 기능을 만들라는 요청에 이의를 제기한 사람이
있었는지, 그 질문이 논의되거나 들리기는 했는지 궁금하다고 한다.
제품은 누가 질문하고 반대할 수 있는지에 대한 이야기도 한다는 것이다.

### 피로와 바람

저자는 자기 컴퓨터를 안전하게 쓰려고 반복해야 하는 삼각 측량에 지쳤다고 쓴다.
최종 사용자 사용권 계약과 개인정보 처리방침을 읽고,
휴대폰은 다른 나라에 산다고 답해야 인공지능을 끌 수 있고,
모든 앱이 권한을 달라고 조르는 일이 끝없이 이어진다.
지난 수십 년의 컴퓨터 사용이 모르는
사람들이 허락 없이 집에 새 가구를 들여놓는 것을 보는 것 같고,
이제는 의자에 마이크가 숨겨져 있지 않은지 확인해야 한다고 쓴다.
그는 화면에서 사각형을 옮기는 동안 실제 음성 감시를 마주치고 싶지 않고,
더 나아가 그것을 선택지로 고려조차 하지 않는 기술 산업을 바란다고 맺는다.
각주에서 글의 창은 실제 창이 아니라 직접 만든 목업이며
특정 앱을 지목하려는 것이 아니라고 밝힌다.

## 분석

### 공포를 일으킨 것은 녹음이 아니라 표시다

글에서 실제로 일어난 일은 권한 요청 창이 뜬 것뿐이다.
마이크는 켜지지 않았고, 아이콘을 눌렀을 때에야 macOS가 권한을 물었다.
저자의 반응은 파란 마이크 아이콘이 활성 상태처럼 보였다는 인상에서 나왔다.
HN의 fennec-posix는 저자의 요점이 실제로 녹음 중인지가 아니라,
인터페이스가 듣고 있다는 신호를 준다는 점이라고 정리했다.[^fennec]
ozozozd는 사용자가 연 것이 아닌 창이 열린 것에서 문제를 짚었고,
호의적으로 보면 사용자가 상호작용하고 싶을 순간을 감지한 것이지만
현실에서는 임의의 팝업에 가깝다고 보았다.[^ozozozd]
miguel-muniz는 같은 연한 파란색이 받아쓰기 버튼에도, 비활성 아이콘에도,
사이드바의 활성 탭 표시에도 쓰여서 상태를 구분하기 어렵다고 짚었다.[^miguel]

### 사용자의 통제를 빼앗는 알림의 계열

글의 불만은 마이크에 그치지 않고 끼어드는 UI 전반으로 이어진다.
sdoering은 앱이 사용자의 작업 중 포커스를 가져가는 일이 언제부터 용납되었느냐고
물었고, Outlook의 알림 두 방식이 모두 불편하다는 예를 들었다.[^sdoering]
devmor는 Confluence에서 문서 편집이 일 초도 안 걸리던 일이 AI에게 맡기라는
안내로 가로막힌다고 했고,[^devmor] nycticorax는 Clippy가 비난 속에 사라졌는데
지금은 소프트웨어가 먼저 질문하는 일이 널리 퍼졌다고 했다.[^nycticorax]
kotaKat은 Discord가 이날 모든 사용자의
알림음을 겨울 소리로 강제로 바꿨다고 전했다.[^kotakat]
ryandrake는 소프트웨어가 사용자가 쓰는 도구에서 사용자를
지치게 해 원하는 대로 하게 만드는 것으로 언제 바뀌었느냐고 물었다.[^ryandrake]

Lobste.rs의 3digitdev는 디자이너용 앱의 UX가 나빠서
저자가 마이크 버튼이 켜져 있다고 본능적으로 생각한 점이 아이러니하며,
자신도 그렇게 생각했을 것이라고 했다.[^3digitdev]
FreeFull은 권한을 먼저 허용했다면 실제로 자동으로 켜졌을 수도 있고,
앱을 시험해 보지 않으면 알 수 없다고 덧붙였다.[^freefull]
laurentbroy는 Apple 소프트웨어가 아니라 Mac에서 도는 서드파티 앱으로
보이며, 이 사례에서 macOS는 기본으로 청취 권한을 주지 않고
앱을 샌드박스에 가둬 사용자를 보호했다고 평가했다.[^laurentbroy]

## 비평

### 앱을 밝히지 않은 선택

저자는 특정 앱을 지목하지 않는다고 밝히고 목업을 쓴다.
j2kun은 그러면 비판받는 개발 팀이 피드백을 듣지 못하고
바꿀 유인도 없다며 실명 공개가 적절하다고 했다.[^j2kun]
JoshTriplett는 사람들이 잘못된 것을 측정한다고 보았다.
“참여”를 측정하면서 “사라져라”나 “잘못 눌렀다”는
반응이 참여로 집계될 수 있다는 것이다.[^joshtriplett]
antiloper는 그 앱이 Figma라고 밝히며 영상 링크를 달았고,
busymom0는 이런 기능은 공개적으로 지적되어야 한다고 했다.[^antiloper][^busymom0]
이 지목은 저자가 확인한 것이 아니라 댓글 작성자의 주장이다.

### 글의 전제와 사실관계

sneak은 저자가 감시당한 것이 아니고 공포가 오해에서 나왔는데도
그 공포가 정당했던 것처럼 글을 이어 간다고 비판했다.[^sneak]
bonoboTP는 클릭과 승인 없이는 아무 오디오도 녹음되지 않았는데
무엇에 격분하느냐고 물었다.[^bonobotp]
samatman은 macOS가 마이크와 카메라가 켜지면 눈에 띄게 알려 주고
끄기 어렵다는 점을 알려 주며, 그래도 감시를 허용하는
운영체제는 용납하지 말아야 한다고 했다.[^samatman]
nkrisc은 다른 곳을 보고 있을 때 작은 초록 불은 눈에 띄지 않는다고
응수했고,[^nkrisc] righthand는 카메라 소프트웨어를 쓰지 않는데
회사 Mac의 초록 불이 켜진 적이 있다고 했다.[^righthand]
저자 스스로 해를 입지 않았다고 쓰므로, 글의 강점은 사건 자체가
아니라 반복되는 권한 요청과 끼어드는 기능이 쌓이는 피로를 묘사한 데 있다.

### 권한 요청을 비판하는 방식

anonymous908213은 권한 대화상자가 억울하게 비난받는다고 했다.[^anonymous]
앱이 필요 없는 권한을 요구하는 것이 피곤한 것은 맞지만, 대안은 앱이
그냥 남용하는 것이거나 운영체제가 기능을 노출하지 않는 것이라는 주장이다.
hitekker는 권한 피로와 기회주의적 감시에 대한 불만은 공감되지만
도덕적 분개가 구체적인 사건을 앞선다고 했다.[^hitekker]
글은 피로의 원인을 대화상자 자체보다 요청을 쏟아 내는 앱과 산업에 둔다.

rslabbert는 취소 절차를 여러 쪽으로 늘린 사례를 친구와 이야기한 적이 있다며,
구조적 요인과 유인을 이해해도 누군가는 그 흐름을 끝까지 눌러 보고
출시하자고 한 것이라서 그 사고방식이 이해되지 않는다고 했다.[^rslabbert]
berserk는 이런 UX의 가장 얇은 장점은 앱이 자신과 가치관이 양립할 수 없다는
것을 빨리 알려 주어 시간 낭비 없이 떠날 수 있다는 점이라고 했다.[^berserk]

### 앱 이름과 비판의 방식

df는 Figma로 보이며 스크린샷의 마이크 아이콘이 입력 없이 파랗게 빛난다고
지적했고,[^df] johnklos는 앱에 감정이 있느냐며
왜 이름 밝히기를 두려워하느냐고 물었다.[^johnklos]
ploum은 저자가 사용한 소프트웨어를 밝히지 않은 것을 두고
macOS가 당연한 전제로 깔려 있다고 추론했고, 이런 경고는 40년 전부터 있었으며
Snowden 이후에도 놓칠 이유가 없다고 썼다.[^ploum]
3digitdev는 근거 없이 Apple 사용자를 순진하다고 보는 추론은 요점을 벗어나고,
훈계하지 말고 공감하는 편이 낫다고 반박했다.[^3digitdev-wo]
lobstersinabucket는 FOSS 운영체제를 쓰지 않으면 자초하는 일이라고
했고,[^lobstersinabucket] eta는 개인의 조치로 자신을 지키는 데 집중하는
개인정보 커뮤니티의 경향을 비판하며 체계적 접근을 주장했다.[^eta]
Garbi는 공감하려 애쓰는 데 지쳤고
공급자가 오히려 상황을 악화시킨다고 응수했다.[^garbi]

## 인사이트

### 방해하는 기능의 비용은 측정되지 않는다

JoshTriplett의 지적대로 기능의 성과를 참여로 재면 사용자가
닫거나 잘못 누른 것도 성공으로 집계된다.
사용자가 겪는 비용은 집중이 끊기는 것, 의심하고
확인하는 시간, 앱에 대한 신뢰 하락인데 이는 지표에 없다.
저자가 산책을 다녀온 것이 그 비용의 한 예다.

### 사용자는 점검 노동을 떠안는다

jwr은 글의 “삼각 측량” 문장을 인용했고,[^jwr]
kevin_thibedeau는 새 개인정보 침해 설정이 기본으로 켜진 채 나타나므로
이미 잠가 둔 계정에서도 새 설정을 찾아 꺼야 한다고 했다.[^kevin]
zefhous는 iOS 업데이트 뒤 Music의 곡 전환 기능이 기본으로 켜져서
침해당한 느낌을 받았다고 했다.[^zefhous]
기본값이 사용자의 선택을 대신할 때, 점검 노동은 사용자에게 돌아간다.

### 신호의 의미는 일관되어야 한다

macOS는 마이크가 실제로 켜지면 표시를 보여 준다는 것이 samatman의 설명이다.
앱이 마이크 아이콘을 직접 그리면 사용자는 운영체제의
표시와 앱의 그림을 구분하기 어려울 수 있다.
앱이 입력 대기 상태와 실제 녹음 상태를 시각적으로 분명히 구분하고, 권한 요청이
사용자의 행동에서 비롯될 때만 나타나게 하는 것이 이 사례의 실질적 교훈이다.

---

[^fennec]: <https://news.ycombinator.com/item?id=50900256>

[^ozozozd]: <https://news.ycombinator.com/item?id=50899939>

[^miguel]: <https://news.ycombinator.com/item?id=50898257>

[^sdoering]: <https://news.ycombinator.com/item?id=50895158>

[^devmor]: <https://news.ycombinator.com/item?id=50895325>

[^nycticorax]: <https://news.ycombinator.com/item?id=50896034>

[^kotakat]: <https://news.ycombinator.com/item?id=50895767>

[^ryandrake]: <https://news.ycombinator.com/item?id=50897503>

[^j2kun]: <https://news.ycombinator.com/item?id=50895236>

[^joshtriplett]: <https://news.ycombinator.com/item?id=50895589>

[^antiloper]: <https://news.ycombinator.com/item?id=50895864>

[^busymom0]: <https://news.ycombinator.com/item?id=50897519>

[^sneak]: <https://news.ycombinator.com/item?id=50898127>

[^bonobotp]: <https://news.ycombinator.com/item?id=50901002>

[^samatman]: <https://news.ycombinator.com/item?id=50894576>

[^nkrisc]: <https://news.ycombinator.com/item?id=50896268>

[^righthand]: <https://news.ycombinator.com/item?id=50894764>

[^anonymous]: <https://news.ycombinator.com/item?id=50899777>

[^hitekker]: <https://news.ycombinator.com/item?id=50897561>

[^jwr]: <https://news.ycombinator.com/item?id=50894916>

[^kevin]: <https://news.ycombinator.com/item?id=50896363>

[^zefhous]: <https://news.ycombinator.com/item?id=50898501>

[^3digitdev]: <https://lobste.rs/s/ov9kqg/no_home#c_vvhyd2>

[^freefull]: <https://lobste.rs/s/ov9kqg/no_home#c_seh2kc>

[^laurentbroy]: <https://lobste.rs/s/ov9kqg/no_home#c_ikapgy>

[^rslabbert]: <https://lobste.rs/s/ov9kqg/no_home#c_zhgjre>

[^berserk]: <https://lobste.rs/s/ov9kqg/no_home#c_hzcp5z>

[^df]: <https://lobste.rs/s/ov9kqg/no_home#c_bg1zrq>

[^johnklos]: <https://lobste.rs/s/ov9kqg/no_home#c_nbb1fc>

[^3digitdev-wo]: <https://lobste.rs/s/ov9kqg/no_home#c_wo1co6>

[^ploum]: <https://lobste.rs/s/ov9kqg/no_home#c_7i7gdm>

[^lobstersinabucket]: <https://lobste.rs/s/ov9kqg/no_home#c_bj9zfg>

[^eta]: <https://lobste.rs/s/ov9kqg/no_home#c_nbw573>

[^garbi]: <https://lobste.rs/s/ov9kqg/no_home#c_thij9t>
