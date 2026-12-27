# Bookworm: 3D 전자책 리더

<https://resarytrew.github.io/bookworm/>

<https://github.com/resarytrew/bookworm>

HN 토론: <https://news.ycombinator.com/item?id=51058093> (55점, 19개 댓글)

## 소개

Bookworm은 PDF, EPUB, FB2, TXT, CBZ 파일을 넘기고
표시할 수 있는 3차원 책으로 보여 주는 웹 리더이다.
WebGL 2가 필요하고 기본 언어는 러시아어이며 영어를 고를 수 있다.
책 한 권의 크기 한도는 120MB이다.

## 사용법

1. 웹 리더를 열고 파일을 책장에 끌어다 놓는다.
2. Open book을 누르고 모서리를 끌거나 화살표 키로 넘긴다.
3. H, U, P, E 키로 형광펜, 밑줄, 펜, 지우개를 고른다.
4. T 키로 글자 크기를 바꿀 수 있는 재배치 보기로 전환한다.

책과 주석은 기본으로 브라우저에 저장된다.
동기화를 켜면 브라우저에서 AES-GCM으로 암호화해 Firestore에 보낸다.

## 아키텍처

PDF.js가 PDF 쪽과 글자 좌표를 제공하고,
자체 배치 엔진이 EPUB, FB2, TXT를 쪽으로 나눈다.
모든 형식은 같은 쪽 저장소와 Three.js 장면을 쓴다.
자체 서버는 PostgreSQL을 쓴다.

## 분석

정적 페이지와 자체 서버 두 가지를 같은 읽기 화면으로 제공한다.
계정 없이 긴 코드 하나로 기기를 잇는 방식은
가입을 없애는 대신 코드 관리를 사용자에게 맡긴다.

## 비평

동기화 코드를 잃으면 복구할 수 없고, 코드를 가진 사람은 삭제까지 할 수 있다.
원본 파일과 백업을 따로 두어야 한다.

HN의 thih9는 2차원 리더가 더 실용적이라며 이유를 묻고, 개발자 resarytrew는
효율보다 읽는 분위기와 즐거움을 위한 것이라고 답한다.[^thih9][^resarytrew]
glimshe는 책장 넘김과 휘어짐 같은 물리적 성질은
장점이 아니라 결함이라고 말한다.[^glimshe]

## 인사이트

전자책 도구는 읽기의 효율과 책을 만지는 감각 가운데 무엇을 살지 정해야 한다.
boltzmann64는 눈속임일 것으로 예상했지만 읽기 좋고
쾌적했다고 평한다.[^boltzmann64]
두 모드를 함께 둔 것이 그 절충이다.

---

[^thih9]: <https://news.ycombinator.com/item?id=51059919>

[^resarytrew]: <https://news.ycombinator.com/item?id=51060782>

[^glimshe]: <https://news.ycombinator.com/item?id=51060468>

[^boltzmann64]: <https://news.ycombinator.com/item?id=51060845>
