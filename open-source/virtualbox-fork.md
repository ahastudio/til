# VirtualBox 포크 검토

원문: [Former VirtualBox Developers Looking At Creating A Fork So It Won't “Perish”](https://www.phoronix.com/news/VirtualBox-Fork-Likely)

HN 토론: <https://news.ycombinator.com/item?id=50935374> (87점, 17개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/356p4z/former_virtualbox_developers_looking_at>

GN 토론: <https://news.hada.io/topic?id=39225>

## 요약

Phoronix의 Michael Larabel이 2026년 12월 17일에 쓴 짧은 기사다.
며칠 전 같은 매체가 Oracle VirtualBox가
사실상 끝나 가는 것 같다고 쓴 글의 후속이다.
VirtualBox 개발자였던 사람 일부가 소프트웨어를 계속 유지하려고
새 fork를 만드는 방안을 살피고 있다고 전한다.

### 개인 성명

Alexander Eichner가 공개 VirtualBox GitHub에 개인 성명을 올렸고,
Oracle의 공식 입장이 아니라고 먼저 밝힌다.
옛 개발팀 일부가 새 이름으로 VirtualBox를 이어 가는 길을 평가하고
있으나 구체화에는 시간이 걸린다고 한다.
지난 20년 동안 만든 제품이 자랑스럽고 사라지는 것을 보고 싶지 않다는 말도 있다.
거의 모든 사용자에게 필요한 것은 이미 오픈 소스 패키지에 있고,
독점 extension pack은 지금은 Intel PXE ROM과 OCI 연동만 담고
있다고 7.2.6과 7.2.0 변경 기록을 들어 설명한다.
끝으로 `@aleksey-ilyushin`에게 비판이나 혐오를 보내지 말라고 요청하며,
그가 VirtualBox가 지금 상태로 계속 돌아가도록 힘을 다하고 있다고 적는다.
옛 Oracle VirtualBox 개발자 Andreas Loffler와
Klaus Espenlaub도 이 성명에 이미 함께 서명했다.

### 기사의 관점

글쓴이는 이것이 앞선 기사에서 제기한 의문을 간접적으로 확인해 주는 것으로 읽고,
QEMU나 다른 오픈 소스 대안에 만족하지 못하는
사람에게 커뮤니티 fork라는 희망이 생겼다고 평가한다.
2027년 이후에 이 fork가 소프트웨어를
앞으로 이끌 수 있을지 지켜볼 만하다고 마무리한다.

## 분석

### 성명이 확정하는 것과 그렇지 않은 것

성명이 직접 말하는 것은 두 가지다.
옛 팀 일부가 새 이름의 fork를 평가하고 있다는 것과,
사용자 대부분에게 필요한 기능이 이미 오픈 소스 쪽에 있다는 것이다.
fork가 만들어진다는 약속이나 일정, 참여 인원, 저장소는 없다.
기사 제목의 “Looking At”은 이 수준의 표현이다.

### extension pack 설명의 의미

독점 extension pack에 남은 것이 Intel PXE ROM과
OCI 연동뿐이라는 설명은 fork에 걸림돌이 적다는 암시다.
fork가 가져올 소스에 이미 거의 모든 기능이 들어 있기 때문이다.
반대로 PXE 부팅 ROM과 Oracle Cloud 연동은
fork가 따로 대체하거나 포기해야 할 부분이다.

## 비평

### 근거의 범위

기사는 성명 한 건과 서명자 세 명의 이름에 기댄다.
개발자들이 어떤 조직 형태로, 어떤 자원으로 유지할지는 성명에도 기사에도 없다.
“위험하다”거나 “끝났다”는 해석은 앞선 기사의 추측에서
이어진 것이고 이 기사만으로는 Oracle의 입장을 알 수 없다.

### 자원 없이 가능한가

HackerThemAll은 Oracle에게 월급을 받으면서도 최근 몇 해 진전이
없었다면 그 수입 없이 어떻게 개발하겠느냐고 물었고,[^hacker]
spwa4는 Oracle 경영진도 없어질 것이라고 답했다.[^spwa]
bsder는 QEMU가 같은 일을 못 할 근본 이유가 있느냐고
물었고, creesch는 개발과 시험 자원의 차이이거나 과거의
설계 선택 때문일 수 있다고 답했다.[^bsder][^creesch]
caboteria는 Jenkins와 LibreOffice가 죽은 Oracle 프로젝트를
fork해 성공한 길을 따를 것이라고 낙관했다.[^cabo]

### 상표와 수익의 문제

colonelpopcorn은 핵심 팀을 해고한 Oracle이 여전히 이 결과로
수익을 얻을 수 있다는 점이 비윤리적이라고 했다.[^colonel]
성명은 새 이름으로 이어 가겠다고만 하고,
소스와 이름의 권리 관계는 기사에서 다루지 않는다.

### 대안이 있는데도 필요한가

nubinetwork는 VirtualBox가 애초에 대단하지 않았다고 했고,[^nub]
tester756은 WSL2를 쓰기 전까지는 즐겨 썼다고 했다.[^tester]
miah는 KVM과 QEMU가 낫더라도 VirtualBox가 옛 시스템 에뮬레이션과
레트로 컴퓨팅에서 쉬운 사용성이라는 장점이 있다고 반박했다.[^miah]
jdboyd는 Oracle 때문에 쓰지 않게 되었지만 Hyper-V나 KVM과의 공존이
해결되었다면 Oracle 이후 버전을 Mac에서도 써 보고 싶다고 했다.[^jdboyd]

### 해고를 둘러싼 논쟁

Lobste.rs에서는 기사보다 해고의 이유가 더 크게 논의되었다.
dark_grimoire가 경험 많은 개발자를 다른 프로젝트로 옮기지 않고
해고하는 이유를 묻자,[^dark] abnercoimbre는 Cory Doctorow의 글을 인용해 고용주가
말 많은 노동자를 시키는 대로 하는 소프트웨어로 바꾸려 한다고 보았다.[^abner]
trousers는 새 인력이 더 싸다고 보는 단기적 비용 절감이라고
추측했고,[^trousers] vasac은 Oracle이 대규모로 채용하면서 더 많이 해고하며
2018년에는 팀 전체를 한꺼번에 내보냈다고 증언했다.[^vasac]
white-star는 Oracle이 투자와 부채를 갚으려고 해고한다고 짐작했다.[^white]
이 논쟁의 대부분은 추측이고, 이번 사건에서 Oracle이 해고했는지는 기사에 없다.

## 인사이트

### 계획이 아닌 의사 표시로 읽는다

성명은 계획이 아니라 의사 표시다.
VirtualBox에 업무가 걸린 팀이라면 이 단계에서 이전을 결정하기보다, 현재 버전이
동작하는 범위와 대안(기사가 든 QEMU와 KVM 등)을 점검해 두는 편이 안전하다.

### 독점 구성요소 목록을 확인한다

extension pack 의존 기능이 PXE ROM과
OCI 연동뿐이라면 fork가 나왔을 때 영향이 작다.
자신의 가상 머신이 그 두 가지에 의존하는지 먼저 본다.

### 오픈 소스 유지의 지속성을 본다

죽은 프로젝트가 fork로 살아난 사례(Jenkins, LibreOffice)는 있지만,
기사는 이 fork가 같은 길을 갈 근거를 주지 않는다.
공개 저장소, 이름, 후원 구조가 나타나는지가 다음 판단 기준이 된다.

---

[^hacker]: <https://news.ycombinator.com/item?id=50946387>

[^spwa]: <https://news.ycombinator.com/item?id=50957485>

[^bsder]: <https://lobste.rs/s/356p4z/former_virtualbox_developers_looking_at#c_hg4xyv>

[^creesch]: <https://lobste.rs/s/356p4z/former_virtualbox_developers_looking_at#c_eknikx>

[^cabo]: <https://lobste.rs/s/356p4z/former_virtualbox_developers_looking_at#c_nqmahj>

[^colonel]: <https://news.ycombinator.com/item?id=50938109>

[^nub]: <https://news.ycombinator.com/item?id=50943783>

[^tester]: <https://news.ycombinator.com/item?id=50943883>

[^miah]: <https://lobste.rs/s/356p4z/former_virtualbox_developers_looking_at#c_xedcyh>

[^jdboyd]: <https://news.ycombinator.com/item?id=50958646>

[^dark]: <https://lobste.rs/s/356p4z/former_virtualbox_developers_looking_at#c_saxi5a>

[^abner]: <https://lobste.rs/s/356p4z/former_virtualbox_developers_looking_at#c_oyfda5>

[^trousers]: <https://lobste.rs/s/356p4z/former_virtualbox_developers_looking_at#c_lsug2k>

[^vasac]: <https://lobste.rs/s/356p4z/former_virtualbox_developers_looking_at#c_u3j346>

[^white]: <https://lobste.rs/s/356p4z/former_virtualbox_developers_looking_at#c_pzwzkn>
