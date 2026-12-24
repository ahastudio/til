# 기술 문서 작성을 익히는 방법

원문: [I want to write good documentation, how do I become a better technical writer?](https://lobste.rs/s/ptiq4n/i_want_write_good_documentation_how_do_i)

GN 토론: <https://news.hada.io/topic?id=39464>

## 요약

JulianSildenLanglo가 2026년 12월 21일 Lobste.rs에 올린 질문이다.
자신은 문서를 잘 쓰지 못하고 써 놓은 결과도 만족스럽지 않다며,
글쓰기를 배울 만한 튜토리얼과 책, 강의를 물었다.
2026년 12월 24일 기준 95점을 받았고 댓글은 53개다.

답은 세 갈래로 모인다.
문서의 구조를 잡는 틀, 문장을 다듬는 책, 그리고 읽고 고치는 연습이다.
경력이 긴 사람일수록 책보다 피드백을 앞에 놓았다.

## 추천 자료

| 자료                                                                    | 종류        | 추천한 이유                                            |
| ----------------------------------------------------------------------- | ----------- | ------------------------------------------------------ |
| Diátaxis                                                                | 구조        | 문서마다 독자와 목적을 분명히 함[^mariusor][^twp]      |
| Google Technical Writing One                                            | 강의        | 생각을 빠르고 분명하게 전하는 훈련[^lknuth][^willhbr]  |
| On Writing Well (William Zinsser)                                       | 문장        | 논픽션 글쓰기 전반[^sjamaan]                           |
| Style (Joseph Williams, Gregory Colomb)                                 | 문장        | 어색한 까닭을 짚어 고칠 방법까지 알려 줌[^jschuster]   |
| Write Useful Books                                                      | 피드백      | 글이 제 일을 하는지 독자에게 시험하는 방법[^jvns]      |
| Docs for Developers                                                     | 과정        | 기획부터 유지까지 문서 작업 전체를 다룸[^kaycebasques] |
| Every Page Is Page One                                                  | 웹 문서     | 인쇄 매뉴얼과 다른 웹 문서의 접근법[^kaycebasques]     |
| Learning Technical Writing Using the Engineering Method (Norman Ramsey) | 짧은 안내서 | 공학적 방법으로 배우는 글쓰기[^jschuster-2]            |

본보기로 꼽힌 문서도 있다.
sporiff는 『The Rust Programming Language』, 『The C Programming Language』,
Stripe 문서, 영국 정부의 문서 지침을 들었다.[^sporiff]
slowstatic은 OpenBSD 매뉴얼과 Go 표준 라이브러리 문서를 들었고,[^slowstatic]
jklowden은 Brian Kernighan의 글을 모두 읽으라고 권했다.[^jklowden]

## 연습 방법

### 읽고 분해하기

좋다고 느낀 문서를 골라 무엇이 좋은지 적고, 자기 글에 적용해 본다.
잘 되지 않으면 까닭을 찾아 방법을 바꾼다.[^slowstatic]
giacomo_cavalieri는 평소 문서를 읽을 때 고마웠던 점과 아쉬웠던 점을 적어
두었다가, 미래의 자신이 찾고 싶어 할 문서를 쓴다고 했다.[^giacomo_cavalieri]

### 독자에게 부족한 것부터 정하기

kaycebasques는 Google 강의의 공식을 소개했다.
좋은 문서는 과업에 필요한 지식에서
독자가 이미 아는 것을 뺀 나머지라는 것이다.[^kaycebasques]
cesarandreu는 기능이 무엇을 하는지를 넘어 언제,
왜 쓰는지 알려 주는 문서가 훌륭하다고 했다.
읽고 나면 “이런 문제가 있으면 이 도구”라는
색인이 머리에 남아야 한다.[^cesarandreu]

### 거침없이 쓰고 나중에 고치기

jschuster는 첫 원고에서 문장마다 완벽하려 하지 말고,
생각을 먼저 꺼낸 뒤 줄이라고 권했다.[^jschuster-3]
sporiff는 틀을 처음부터 고르면 자기 목소리를 찾기 어렵다고 했다.
프로그램의 순서를 따라 작은 문서부터 쓰고,
그 문서만 보고 직접 따라 해 보는 것이 먼저다.[^sporiff]

### 소리 내어 읽기

mtlynch는 이 조언을 여러 해 무시하다가 해 보고 곧바로 차이를 느꼈다고 했다.
입이 저절로 하려는 말이 적어 둔 문장보다 거의 언제나 나았다고 한다.[^mtlynch]
david_chisnall은 음성 합성을 쓴다.
기계는 글쓴이가 상상한 억양을 넣지 않아,
뜻을 모르는 사람이 읽는 것처럼 들린다.[^david_chisnall]

### 다른 사람에게 읽히기

jvns는 문서를 읽혀 보는 일을 단위 테스트에 비유했다.
글이 돌아가는 하드웨어는 독자의 머리이므로,
사람에게 읽혀야 작동하는지 알 수 있다.[^jvns]
mro는 사용성 시험처럼 독자가 읽는 모습을 지켜보라고 했다.[^mro]
david_chisnall은 좋은 교열자와 일하는 것보다 나은 배움을 떠올리기 어렵다고
했고, 번역자도 설명의 빈틈을 잘 찾는다고 했다.[^david_chisnall-2]

## 주의할 점

### Diátaxis를 설계도로 쓰는 경우

가장 많은 지지를 받은 답은 Diátaxis였지만, 써 본 사람들은 한계도 말했다.
kaycebasques는 pigweed.dev에서 틀을 그대로
따랐다가 내용이 지나치게 쪼개졌다고 했다.
설명과 튜토리얼이 다른 페이지에 있어 독자가 오가야 했고,
지금은 빠진 종류가 없는지 보는 점검표로만 쓴다.[^kaycebasques]
orib도 큰 구조를 잡을 때는 유용하지만, 문서 하나의
목적이 정해진 뒤에는 도움이 줄어든다고 보았다.[^orib]

### 문서로 가릴 수 없는 복잡함

conartist6는 문서를 쓰다 보면 존재할 까닭이 없는 복잡함을 설명하고
있다는 사실을 깨닫게 된다고 했다.
이때 고쳐야 할 것은 문서가 아니라 제품이다.[^conartist6]

### 아름답지만 답이 없는 문서

BenjaminRi는 잘 쓴 방대한 문서에도 정작 자신이 막힌 문제는 없었던 경험을 들었다.
무엇을 적고 무엇을 뺄지가 가장 큰 영향을 준다는 것이다.[^BenjaminRi]

### AI에 맡기는 범위

adamshaylor는 LLM을 의견을 듣는 상대, 조사 보조,
교정자로는 권하지만 글쓴이로는 권하지 않는다.
덜 다듬어졌더라도 사람들은 쓴 사람의 글을 읽고
싶어 한다는 까닭이다.[^adamshaylor]
slowstatic은 글쓰기에 AI를 쓰지 말아 달라고 거듭 부탁했다.[^slowstatic]

## 비평

### 자료와 연습 사이의 빈틈

질문자는 자료를 물었고 스레드는 풍성한 목록을 주었다.
그러나 어떤 순서로 무엇부터 할지는 거의 말하지 않는다.
『On Writing Well』과 『Style』은 문장을 고치는 책이고,
Diátaxis는 문서의 종류를 나누는 틀이며, 독자 시험은 결과를 확인하는 방법이다.
서로 다른 문제를 푸는 도구라서,
자기 문서가 어디에서 실패하는지 모르면 고를 수 없다.

독자가 원하는 내용을 찾지 못하면 구조를, 찾았는데 이해하지 못하면
문장을, 이해했는데 과업을 끝내지 못하면 빠진 내용을 먼저 보는 것이 맞다.
이 진단은 동료 한 사람에게 문서를 주고 지켜보는 것만으로 할 수 있다.

### 피드백을 얻기 어려워진 환경

경력자들이 배운 길은 지금 좁아졌다.
david_chisnall은 글값을 주고 교열까지 해 주던 매체가 사라졌다고
했고,[^david_chisnall-3] sporiff는 대학 시절에 하던 원고
일이 대부분 LLM으로 넘어갔다고 했다.[^sporiff-2]
교열자를 구하라는 조언은 옳지만 그대로 따르기 어렵다.
남은 방법으로 david_chisnall이 권한 것은 포럼에
꾸준히 긴 글을 쓰는 것이다.[^david_chisnall-3]

## 기억할 원칙

### 문서의 시험은 독자의 다음 행동

여러 답을 하나로 묶으면, 좋은 문서인지는 문장이
아니라 읽은 사람의 다음 행동에서 드러난다.
이번 주에 쓸 문서 하나를 골라 동료에게 주고, 말없이 과업을 시켜 본다.
멈춘 자리를 고친 뒤 다른 동료에게 다시 준다.
책 한 권을 다 읽기 전에 시작할 수 있고,
어떤 책이 필요한지도 이 과정에서 정해진다.

---

[^mariusor]: <https://lobste.rs/s/ptiq4n/i_want_write_good_documentation_how_do_i#c_vpngfn>

[^twp]: <https://lobste.rs/s/ptiq4n/i_want_write_good_documentation_how_do_i#c_dqy9oa>

[^lknuth]: <https://lobste.rs/s/ptiq4n/i_want_write_good_documentation_how_do_i#c_tgqpjj>

[^willhbr]: <https://lobste.rs/s/ptiq4n/i_want_write_good_documentation_how_do_i#c_4418ym>

[^sjamaan]: <https://lobste.rs/s/ptiq4n/i_want_write_good_documentation_how_do_i#c_jqsnmg>

[^jschuster]: <https://lobste.rs/s/ptiq4n/i_want_write_good_documentation_how_do_i#c_lfnkph>

[^jvns]: <https://lobste.rs/s/ptiq4n/i_want_write_good_documentation_how_do_i#c_swrdus>

[^kaycebasques]: <https://lobste.rs/s/ptiq4n/i_want_write_good_documentation_how_do_i#c_jjn0w0>

[^jschuster-2]: <https://lobste.rs/s/ptiq4n/i_want_write_good_documentation_how_do_i#c_nerrtb>

[^sporiff]: <https://lobste.rs/s/ptiq4n/i_want_write_good_documentation_how_do_i#c_yhje4r>

[^slowstatic]: <https://lobste.rs/s/ptiq4n/i_want_write_good_documentation_how_do_i#c_l79xhy>

[^jklowden]: <https://lobste.rs/s/ptiq4n/i_want_write_good_documentation_how_do_i#c_kmnncd>

[^giacomo_cavalieri]: <https://lobste.rs/s/ptiq4n/i_want_write_good_documentation_how_do_i#c_tnt6iv>

[^cesarandreu]: <https://lobste.rs/s/ptiq4n/i_want_write_good_documentation_how_do_i#c_ygmuxv>

[^jschuster-3]: <https://lobste.rs/s/ptiq4n/i_want_write_good_documentation_how_do_i#c_eui9n3>

[^mtlynch]: <https://lobste.rs/s/ptiq4n/i_want_write_good_documentation_how_do_i#c_nu27wn>

[^david_chisnall]: <https://lobste.rs/s/ptiq4n/i_want_write_good_documentation_how_do_i#c_1h4af4>

[^mro]: <https://lobste.rs/s/ptiq4n/i_want_write_good_documentation_how_do_i#c_4urdqd>

[^david_chisnall-2]: <https://lobste.rs/s/ptiq4n/i_want_write_good_documentation_how_do_i#c_m2s8mk>

[^orib]: <https://lobste.rs/s/ptiq4n/i_want_write_good_documentation_how_do_i#c_zku8hp>

[^conartist6]: <https://lobste.rs/s/ptiq4n/i_want_write_good_documentation_how_do_i#c_ag9vxj>

[^BenjaminRi]: <https://lobste.rs/s/ptiq4n/i_want_write_good_documentation_how_do_i#c_emvhbe>

[^adamshaylor]: <https://lobste.rs/s/ptiq4n/i_want_write_good_documentation_how_do_i#c_ut2ms7>

[^david_chisnall-3]: <https://lobste.rs/s/ptiq4n/i_want_write_good_documentation_how_do_i#c_2b7nre>

[^sporiff-2]: <https://lobste.rs/s/ptiq4n/i_want_write_good_documentation_how_do_i#c_s9rkp8>
