# GNU Octave: Matlab 호환 과학 계산 언어

<https://octave.org/>

HN 토론: <https://news.ycombinator.com/item?id=34464512> (313점, 195개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/7dbawc/gnu_octave_scientific_programming> (15점, 5개 댓글)

## 소개

GNU Octave는 수치 계산을 주된 목적으로 하는 고수준 언어이며, 사이트는 강력한
수학 중심 문법과 내장 2D와 3D 그래프 도구를 갖춘 과학 계산 언어라고 소개한다.
GNU/Linux와 macOS와 BSD와 Windows에서 돌아가는 자유 소프트웨어이고 GNU 일반 공중
사용 허가서(GPL)를 따른다.
첫 화면은 많은 Matlab 스크립트와 드롭인 호환이라는 점을 앞세우고, 문법이
Matlab과 대체로 호환된다고 적는다.
인터프리터는 GUI 모드나 콘솔로 쓰거나 셸 스크립트의 일부로 호출할 수 있다.

가장 최근 소식은 2026년 6월 1일의 11.3.0 릴리스다.[^octave-release]
11.2.0과 비교해 사소한 변경뿐이고 가장 중요한 수정이 `liboctinterp` 라이브러리의
SOVERSION이라고 하며, 사용자에게 보이는 주요 변경은 GUI의 News 메뉴나 명령줄의
`news`로 볼 수 있다.[^octave-release]
사이트에는 공식 Windows 설치 파일이 있고 macOS는 위키의 설치 안내를 따르라고
한다.

## 구성

### 할 수 있는 일

소개 페이지는 Octave가 선형 및 비선형 문제를 수치로 푸는 명령줄 인터페이스를
주고, 수치 선형 대수와 비선형 방정식의 근 찾기와 함수 적분과 다항식 조작과
상미분 및 미분-대수 방정식 적분 도구를 갖췄다고 한다.[^octave-about]
일괄 처리 언어로도 쓸 수 있고, 사용자 정의 함수나 C++와 C와 Fortran 같은 언어로
쓴 동적 로딩 모듈로 확장한다.[^octave-about]
첫 화면의 예시는 두 가지다.
하나는 벡터와 행렬로 연립 방정식을 푸는 `x = A \ b`이고, 다른 하나는 `sin(x)`의
2D 그래프를 `plot`과 `title`과 `xlabel`로 그리는 것이다.
확장 패키지는 `packages.octave.org`에서 찾는다.
개발 버전은 Mercurial이 있으면 `hg clone https://hg.octave.org/octave`로 받는다.

### 역사

Octave는 1988년 무렵 위스콘신대학교 매디슨의 James B. Rawlings와 텍사스대학교의
John G. Ekerdt가 쓰던 화학 반응기 설계 학부 교재의 동반 소프트웨어로
구상되었다.[^octave-about]
처음에는 아주 특화된 도구를 생각했으나 한계를 보고 더 유연한 도구를 만들기로
했다고 한다.[^octave-about]
당시 Fortran을 쓰라는 의견도 있었지만 학생들이 화학 공학을 배우는 시간보다
Fortran 코드가 왜 실패하는지 알아내는 데 시간을 썼다는 것이 상호작용 환경을 택한
이유다.[^octave-about]
상근 개발은 1992년 봄에 시작되어 첫 알파가 1993년 1월 4일, 1.0이 1994년 2월
17일에 나왔다.[^octave-about]
이름이 음악과 관련 있다고들 생각하지만 저자의 은사인 Octave Levenspiel 교수의
이름이다.[^octave-about]

### 거버넌스

사이트의 거버넌스 페이지는 프로젝트를 John W. Eaton이 1992년에 시작했고 소스
저장소와 그 위의 공동체로 이루어졌다고 설명한다.[^octave-governance]
커밋 권한자는 24명(활동 10명, 휴면 14명)이고, 대부분의 개발 결정은 Eaton이
내리거나 그와 합의한다고 적는다.[^octave-governance]
기여 조건은 기여물을 GPL 3 이상으로 공개하는 것이며, 기여물은 독립적인
작업이거나 GPL로 공개할 수 있는 코드에서 나와야 하고 Matlab이나 다른 비자유
코드에서 나온 것이어서는 안 된다.[^octave-governance]
2023년부터 NumFOCUS를 통해 개인과 기업의 기부를 받고 쓰임새는 핵심 개발자가
정한다.[^octave-governance]
FSF는 인프라를 무료로 제공할 뿐 직접이든 간접이든 자금을 주지 않는다고
밝힌다.[^octave-governance]
Octave Forge는 2000년에 시작해 2018년에 활발한 개발이 멈춘 옛 패키지 모음이고,
새 패키지는 받지 않으며 회원 58명 중 활동 5명이다.[^octave-governance]
공식 관계가 없는 조직들이라고 구분해 두었다.

## 분석

### 정체성은 Matlab과의 호환이다

Octave를 설명하는 첫 문장들이 모두 호환성이다.
HN의 hgsgm은 Octave가 오픈소스 Matlab이므로 Matlab이 필요하면 다른 것은 도움이
되지 않는다고 요약했고,[^hgsgm] Lobste.rs에서 가장 높은 점수(19점)를 받은 댓글도
Matlab과 소스 호환이라는 한 문장이었다.[^sugaryboa]
호환은 법적으로도 규칙이 되어 있다.
기여자는 Matlab 코드를 보고 쓴 코드를 낼 수 없어 구현이 독립 작업이어야 한다는
점을 거버넌스 문서가 명시한다.[^octave-governance]
rhodysurf는 과학자가 Matlab으로 쓴 모델을 시스템에 이식할 때 Octave로 같은
결과가 나오는지 검증하고, Octave가 Matlab 표준 라이브러리 대부분을 다시 구현한
오픈소스라 알고리즘 동작을 배우는 데도 쓴다고 적었다.[^rhodysurf]
nmfisher는 25년 전 타임스탬프가 붙은 Matlab 코드를 최신 Octave에 설치해 돌렸더니
첫 실행부터 문제가 없었다며, 몇 년밖에 안 된 Python 코드의 절반이 고칠 수 없게
깨져 있는 것과 대비했다.[^nmfisher]

### 교육에서 출발한 도구

출발 동기가 화학 공학 학부 교재의 동반 도구였다는 점은 지금의 쓰임에도 남아
있다.
Lobste.rs의 crmsnbleyd는 대학에서 한 과목이 Matlab을 썼을 때 Octave로 무리 없이 해냈다고 적었고,[^crmsnbleyd] glesica는 수치 해석 수업에서 교수가 Octave에서도 모든 것이 돌게 해 두었고 변화가 별로 없었다고 했다.[^glesica]
HN의 timonovici는 학교가 Matlab 라이선스를 주지 않아 교수가 마지못해 Octave를
허락했다고 적었고,[^timonovici] signaru는 비 CS 공학 과목이 네트워크 라이선스를
전제로 짜여 있어 학교 밖에서는 Octave가 Matlab을 사지 않으려는 사람의 가장
저항이 적은 길이라고 했다.[^signaru]
pfortuny는 MathWorks가 캠퍼스 라이선스로 교육 현장을 공략하고, 학과가 한 사람만
Julia 같은 다른 언어로 옮기면 학생들이 혼란스러워 바꾸기 어렵다고
설명했다.[^pfortuny]

### 작은 핵심 인력으로 유지되는 구조

사이트는 커밋 권한자 24명 중 14명이 휴면이고 개발 결정이 사실상 한 사람
중심이라고 스스로 밝힌다.[^octave-governance]
2023년부터 NumFOCUS를 통한 기부 경로가 있지만 Octave Forge는 활발한 개발이
멈췄다.
이 구조는 안정적이고 일관된 방향을 주는 장점과 인력이 한정되는 약점이 함께 있다.
이는 사이트의 수치를 읽은 해석이다.

## 비평

### 따라가는 쪽의 위치

HN의 fluidcruft는 이미지 처리와 통계 용도로 Octave를 많이 썼지만 Octave는 늘
Matlab을 따라잡는 처지이고 Python 라이브러리는 이제 대부분 동등하거나 앞선다고
했다.[^fluidcruft]
markkitti는 Octave가 오픈소스지만 열등한 Matlab 같아서 별로 끌리지 않았고,
NumPy와 Julia는 더해진 가치가 있다고 했다.[^markkitti]
musicale는 오래된 코드를 돌릴 때만 Octave가 유용하고 이제는
Python/NumPy/SciPy/Jupyter로 완전히 옮겼다고 적었다.[^musicale]
첫 화면은 호환의 폭을 많은 스크립트라고 쓰는데, 호환되지 않는 범위가
어디까지인지는 첫 화면이 설명하지 않는다.

### 속도와 호환의 어긋남

Max-Limelihood는 Octave의 문법이 수학 연산에는 보기 좋지만 Python보다도 느리고
R과 비슷하며 Matlab 코드가 늘 기대한 대로 돌지는 않는다고 했다.[^Max-Limelihood]
highfreq는 NumPy보다 행렬 문법은 낫지만 범용 언어로는 특이하고, 생태계가
Python과 비교가 안 되며 큰 데이터의 for 루프는 느리다고 했다.[^highfreq]
이 평가들은 사용자 경험이며 측정치는 없다.

### 툴박스와 Simulink의 빈자리

Matlab 쪽에서는 언어보다 주변 제품이 선택을 좌우한다는 이야기가 이어졌다.
besnn00은 엔지니어 사이에서 Matlab이 Simulink와 툴박스 때문에 지배적이라고
했고,[^besnn00] polalavik은 MathWorks가 국방 산업과 학계를 단단히 쥐고 있으며
모델 기반 설계에서 Simulink의 HDL 코딩 도구가 특히 좋다고 했다.[^polalavik]
ChuckNorris89는 자동차 산업에서 모델링과 하드웨어 인 더 루프 시뮬레이션과 ECU
온라인 보정을 위한 Matlab 주변 도구는 대체 불가능하다고 했다.[^ChuckNorris89]
sco1은 사용료를 내면 기업용 소프트웨어처럼 지원과 좋은 문서를 얻어 질문하면 하루
이틀 안에 사람의 답을 받는다고 했다.[^sco1]
DrNosferatu는 Octave에서는 결국 필요한 라이브러리가 없는 막다른 길에 부딪히게
된다고 했다.[^DrNosferatu]
Octave는 이 간극을 사이트의 패키지 모음으로 메우려 하지만, 모음이 Matlab
툴박스의 폭에 이르는지는 사이트가 말하지 않는다.

### 누가 Octave를 새로 선택하는가

wwfn은 새 프로젝트를 시작할 때 Julia나 Python 대신 Octave를 고르는 사람이 있는지
물었고,[^wwfn] Lobste.rs의 WilhelmVonWeiner도 Julia와 Python/NumPy 대신 Octave를
택할 논거를 구했다.[^WilhelmVonWeiner]
답은 대체로 기존 Matlab 자산과 교육 환경으로 모였다.
이는 Octave가 새 선택지로서의 경쟁력보다 호환과 접근성에 기대고 있다는 뜻이다.

## 인사이트

### 맞는 쓰임

스레드의 증언을 겹쳐 보면 Octave는 세 경우에 가장 잘 맞는다.
첫째는 Matlab으로 쓰인 기존 코드를 읽거나 돌리거나 다른 환경으로 이식하며 결과를
맞춰 보는 경우다.
둘째는 Matlab 라이선스를 쓰지 못하는 학습과 교육 환경이다.
셋째는 일상적인 수치 계산을 스크립트로 돌리는 경우이며, bee_rider는 Octave에서는
실행 권한과 셔뱅 한 줄이면 터미널 스크립트가 된다고 적었다.[^bee_rider]
rightbyte는 비 CS 공학 분야에서는 일상의 수치 계산에서 Octave의 단순함을
Python과 Julia가 따라오지 못한다고 보았다.[^rightbyte]
이는 이 문서가 증언을 모아 도출한 정리이며 사이트가 제안한 것이 아니다.

### 도입 전에 점검할 것

Matlab 스크립트를 옮긴다면 먼저 쓰는 함수와 툴박스의 목록을 만들어 Octave 본체와
패키지에서 같은 이름의 함수가 있는지 찾는 순서가 안전하다.
다음으로 같은 입력을 두 환경에 넣어 결과를 비교하고, 큰 루프가 있다면 실행
시간을 함께 잰다.
Simulink나 하드웨어 연동 툴박스에 의존한다면 Octave로는 대체되지 않는다는 증언이
여럿 있다.

### 도입을 접을 조건

핵심 의존이 Simulink와 기업용 툴박스에 있는 경우, 성능이 병목인 큰 루프 중심의
작업, 새로 생태계를 키워야 하는 신규 프로젝트에는 Python이나 Julia가 낫다는
평가가 많다.
반대로 오래된 Matlab 코드를 보존하고 교육 환경에서 무료로 같은 문법을 쓰는 것이
목표라면 Octave는 지금도 가장 직접적인 선택이다.

---

[^octave-about]: GNU Octave, [About](https://octave.org/about)

[^octave-release]: GNU Octave, [GNU Octave 11.3.0 Released](https://octave.org/news/release/2026/06/01/octave-11.3.0-released.html), 2026-06-01

[^octave-governance]: GNU Octave, [Governance](https://octave.org/governance)

[^hgsgm]: <https://news.ycombinator.com/item?id=34472775>

[^rhodysurf]: <https://news.ycombinator.com/item?id=34467311>

[^nmfisher]: <https://news.ycombinator.com/item?id=34473190>

[^timonovici]: <https://news.ycombinator.com/item?id=34469304>

[^signaru]: <https://news.ycombinator.com/item?id=34467663>

[^pfortuny]: <https://news.ycombinator.com/item?id=34468020>

[^fluidcruft]: <https://news.ycombinator.com/item?id=34467320>

[^markkitti]: <https://news.ycombinator.com/item?id=34472060>

[^musicale]: <https://news.ycombinator.com/item?id=34472744>

[^Max-Limelihood]: <https://news.ycombinator.com/item?id=34471444>

[^highfreq]: <https://news.ycombinator.com/item?id=34470749>

[^besnn00]: <https://news.ycombinator.com/item?id=34467334>

[^polalavik]: <https://news.ycombinator.com/item?id=34467381>

[^ChuckNorris89]: <https://news.ycombinator.com/item?id=34467520>

[^sco1]: <https://news.ycombinator.com/item?id=34467382>

[^DrNosferatu]: <https://news.ycombinator.com/item?id=34476315>

[^wwfn]: <https://news.ycombinator.com/item?id=34467193>

[^bee_rider]: <https://news.ycombinator.com/item?id=34472429>

[^rightbyte]: <https://news.ycombinator.com/item?id=34467417>

[^sugaryboa]: <https://lobste.rs/s/7dbawc/gnu_octave_scientific_programming#c_8mblza>

[^crmsnbleyd]: <https://lobste.rs/s/7dbawc/gnu_octave_scientific_programming#c_ctdtml>

[^glesica]: <https://lobste.rs/s/7dbawc/gnu_octave_scientific_programming#c_tkdmpl>

[^WilhelmVonWeiner]: <https://lobste.rs/s/7dbawc/gnu_octave_scientific_programming#c_yq3kig>
