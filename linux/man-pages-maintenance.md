# Linux man-pages 유지보수 중단

원문: [Linux man-pages project maintenance](https://lwn.net/ml/all/ay2sbs7hA4yy04_x@devuan/)

HN 토론: <https://news.ycombinator.com/item?id=51093501> (759점, 360개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/my0gqz/linux_man_pages_are_no_longer_maintained> (53점, 11개 댓글)

GN 토론: <https://news.hada.io/topic?id=39909>

## 요약

Linux man-pages 프로젝트를 유지해 온 Alejandro Colomar가
2026년 12월 25일 메일링 리스트에 올린 글이다.
man-pages와 shadow 프로젝트의 작업을 일시적이고 무기한으로 멈춘다고 알린다.

지난 2년은 여러 후원사와의 합의로 급여를 받았다.
후원 금액은 자신이 제안한 범위의 낮은 쪽에서 시작해 늘리기로 했지만
늘지 않았고, 물가는 올랐으며, 후원사는 5곳에서 3곳으로 줄었다.
갱신 절차에 몇 달이 걸리고 해마다 갱신될지도 불확실하다.
shadow의 안전성을 높이는 작업에 대해 Google의 패치 보상 프로그램에서 받던 돈도
끊겼는데, Google이 더는 그 프로젝트를 대상으로 보지 않는다.
Sovereign Tech Agency 등은 후원 요청에 답하지 않았고, Linux Foundation은
후원사 협의를 돕기는 했지만 후원에 참여하지는 않았다고 적는다.
관심 있는 회사의 후원 제안을 받겠다는 말로 끝맺는다.

중단 선언은 처음이 아니다.
2024년에도 후원 없이 여가에 해 온 일을 경제적으로 지속할 수 없다며
같은 문구로 중단을 알렸고, 이번 후원 합의는 그 뒤에 만들어졌다.[^lwn2024]

## 분석

이 글이 보여 주는 문제는 후원이 생긴 뒤에도 남는 구조다.
금액이 고정되면 물가만큼 줄고, 소수 후원사에
기대면 두 곳이 빠지는 것으로 생계 수준 아래로 내려간다.
연 단위 갱신은 다음 해의 소득을 알 수 없게 만든다.
유지보수자에게는 금액만큼 예측 가능성이 필요하다.

man-pages는 커널의 시스템 호출과 C 라이브러리 함수를 설명하는 문서라서,
쓰는 회사는 많아도 각자에게는 남이 내줄 것 같은 비용이 된다.
HN에서도 기업이 가져다 쓰면서 거의 돌려주지 않으니 비용을
내게 해야 한다는 주장이 나왔다.[^doublerabbit]

중심 논쟁은 AI가 이 일을 대신할 수 있느냐였다.
mort96는 좋은 man page는 현재 구현이 우연히 허용하는 것이
아니라 작성자가 약속하려는 동작을 알려 준다며,
코드에서 생성하는 방식으로는 안 된다고 반박한다.[^mort96]
downut는 AI 생성 문서가 API의 사실은 잘 적어도 무엇을 먼저 부르고
어떤 선택에 어떤 대가가 있는지를 잇지 못한다고 말한다.[^downut]
rockskon은 원전 자체가 LLM의 글이면 틀렸을 때 확인할 곳이
소스 코드밖에 남지 않는다고 묻는다.[^rockskon]

Lobste.rs의 simonw는 정확한 동작을 예시와 함께 설명하는 기술 문서에는 쓸 만하고,
특히 기존 문서를 고치게 하면 문체를 맞출 수 있다고 본다.
다만 설득이나 사람의 판단을 담는 글에는 선을 긋는다.[^simonw]
같은 토론에서는 그렇게 잘 된 예를 보지 못했다는 답이 이어졌다.[^michiel]

## 비평

짧은 공지라서 판단에 필요한 정보가 빠져 있다.
후원 금액, 필요한 금액, 작업 시간, 빠진 후원사의 사정은 나오지 않는다.
「무기한 중단」 이후 누가 패치를 검토하는지,
다른 사람에게 넘길 계획이 있는지도 말하지 않는다.
2024년의 첫 중단 때 이미 다른 기여자에게 넘기는 편이 낫지 않느냐는
질문이 있었고, 이번 글만으로는 그 답을 알 수 없다.[^lwn2024]

프로젝트가 당장 사라지는 것은 아니다.
이미 배포된 페이지는 남고,
멈추는 것은 새 인터페이스의 반영과 오류 수정, 기여 검토다.
그 손실은 서서히 드러나므로 후원 논의가 뒤로 밀리기 쉽다.

## 인사이트

문서는 만드는 비용보다 계속 맞게 유지하는 비용이 크다.
초안 생성이 싸져도 이것이 약속된 동작인지 판정하고
책임지는 사람의 일은 줄지 않는다.
의존하는 문서와 도구가 있다면 유지보수자가 몇 명이고 누가 얼마를
내는지 확인해 두는 것이, 코드 의존성의 버전을 확인하는 것만큼 필요하다.

---

[^lwn2024]: LWN.net, [Man pages maintenance suspended](https://lwn.net/Articles/989215/), 2024-09-06

[^doublerabbit]: <https://news.ycombinator.com/item?id=51097210>

[^mort96]: <https://news.ycombinator.com/item?id=51093894>

[^downut]: <https://news.ycombinator.com/item?id=51094677>

[^rockskon]: <https://news.ycombinator.com/item?id=51095794>

[^simonw]: <https://lobste.rs/s/my0gqz/linux_man_pages_are_no_longer_maintained#c_5icvfh>

[^michiel]: <https://lobste.rs/s/my0gqz/linux_man_pages_are_no_longer_maintained#c_yr194n>
