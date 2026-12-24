# fastplotlib

원문: [fastplotlib: driving scientific discovery through data visualization](https://medium.com/@caitlin9165/fastplotlib-driving-scientific-discovery-through-data-visualization-418f8bff094c)

HN 토론: <https://news.ycombinator.com/item?id=43334190> (491점, 179개 댓글)

## 요약

2025년 3월 11일 Medium에 Caitlin Lewis가 올린 소개 글이다.
fastplotlib는 wgpu를 바탕으로 한 GPU 가속 Python 과학 시각화 라이브러리이고,
글은 이를 “아주 새로운” 오픈 소스 프로젝트라고 부른다.
과학 시각화의 어려움으로 테라바이트 규모의 고차원 데이터, 계산 병목,
정적 플롯 중심의 도구, 데이터 생성 속도를 못 따라가는 실시간 분석을 든다.

글이 내세우는 주장은 세 가지다.
정적 플롯을 넘어선 상호작용이 데이터 탐색을 바꾼다는 것,
API 설계가 중요하다는 것, 새 하드웨어를 활용해야 한다는 것이다.

### 배열처럼 다루는 API

설계의 전제는 데이터를 배열 이외의 것으로 생각하지 않아도 된다는 점이다.
사인파를 그린 뒤 세 번째 점마다 색을 바꾸는 일이 NumPy의 팬시 인덱싱과 같다.

```python
sine_wave = figure[0, 0].add_line(data=data, thickness=10)
sine_wave.colors[::3] = "red"
```

이벤트도 콜백 함수로 정의한다.
글의 예는 클릭한 위치에서 가장 가까운 원을 찾아 색을 바꾸는 핸들러다.
라이브러리 전용의 복잡한 개념을 배울 필요 없이
함수를 정의할 줄 알면 충분하다고 한다.

### 기술 스택

fastplotlib는 렌더링 엔진 pygfx 위에 만들어졌고, pygfx는 Vulkan(Linux),
Metal(Mac), DX12(Windows)를 겨냥하는 크로스 플랫폼 그래픽스 API wgpu로 움직인다.
글은 pygfx를 쓴 이유가 카메라, 렌더러, 장면 같은 상투적 렌더링 코드를
추상화해 사용자가 데이터에 집중하게 하려는 것이라고 설명한다.
예시로 300만 개 점을 그리면서 확대와 축소,
컬러맵 변경, 개별 점의 색 변경을 하는 화면을 든다.

## 분석

### 층 구분으로 읽기

[Rust GUI 생태계 비교](../rust/gui-ecosystem.md)의 층 구분을 빌리면,
fastplotlib는 wgpu 위에 pygfx(장면 그래프와
렌더러)가 있고 그 위에 플로팅 API가 있는 구조다.
Python 쪽에서도 wgpu가 이식 가능한 그래픽스 기반으로 쓰인다는 점은,
브라우저(Firefox)와 Rust UI(GPUI의
Linux 렌더러)에 이어 쓰임새가 하나 더 있다는 뜻이다.
wgpu 자체는 [wgpu](../rust/wgpu.md)에서 다뤘다.

### 상호작용을 설계의 중심에 둔다

글은 공분산 행렬의 선택한 행으로 복원한 이미지를 옆 화면에 보여 주는 예로,
작은 상호작용이 데이터 이해를 바꾼다고 주장한다.
이 주장은 시각화의 목적을 최종 그림이 아니라 탐색 과정에 둔다.

## 비평

### 근거가 시연 위주다

성능 주장의 근거는 300만 점 예제 하나와 “다른 많은
Python 라이브러리에서는 불가능하다”는 서술이다.
비교 대상, 하드웨어, 프레임레이트 수치가 글에 없다.
HN에서 enriquto는 GPU가 과학의 필수라는 주장이 사실과 다르며,
C나 Fortran에서는 단일 스레드 CPU로도
300만 점을 초당 30프레임 넘게 처리한다고 반박했다.[^enriquto]

### 문제 설정에 대한 이견

sfpotter는 자신의 작업에서 글이 든 네 가지 어려움이 문제인 적이 거의 없었고,
탐색적 분석은 큰 건초 더미에서 바늘의 위치에 대한 직관이 있어야 하는데
많은 플롯을 띄우는 것이 그 직관을 대신하지 못한다고 보았다.[^sfpotter]
vegabook은 문법이 matplotlib 비슷해 2003년으로
돌아가는 것 같다고 했다.[^vegabook]

### 실제 쓰임에서의 물음

crazygringo는 Jupyter 노트북에서 GPU 가속이
클라이언트와 서버 어느 쪽에서 일어나는지를 물었다.
렌더된 이미지를 커널에서 전송하면
클릭 뒤 갱신에 수 초가 걸린 경험이 있기 때문이다.[^crazygringo]
juliusbk는 torch와 jax의 CUDA 배열을 CPU로 옮기지 않고
바로 받는 기능이 있으면 좋겠다고 했다.[^juliusbk]
글은 이 두 물음에 답하지 않고, 앞으로 연재할 글에서 다루겠다고만 한다.
첫 물음의 답은 프로젝트 문서에 있다.
JupyterLab에서는 서버가 그린 그림을 JPEG으로 보내고
마우스와 키보드 입력을 서버로 되돌려 보낸다.[^fpl-faq]

## 인사이트

### 그림을 데이터로 다루는 발상

보통의 플로팅 도구에서는 데이터를 바꾸면 그림을 다시 그리라는 명령을 내린다.
fastplotlib에서는 화면의 색과 위치가 배열이어서
일부를 바꾸면 그 부분이 화면에 반영된다.
이 차이는 속도보다 사용 방식에 더 큰 영향을 준다.
새 그래프를 그릴지 고민하는 대신 화면에 있는
점 몇 개를 바로 바꾸어 볼 수 있기 때문이다.
사용자가 이미 아는 NumPy의 문법을
그대로 쓰게 한 덕분에 배워야 할 개념도 늘지 않는다.
좋은 API는 새 기능에 새 이름을 붙이기보다 사용자가
이미 가진 습관을 새 대상에 통하게 한다.

### 빠르게 그리는 것과 빠르게 반응하는 것

300만 점을 그린다는 수치는 렌더링 속도이고,
연구자가 느끼는 것은 클릭한 뒤 화면이 바뀌기까지의 시간이다.
서버에서 그려 그림을 보내는 방식에서는 두 가지가 다르다.[^fpl-faq]
데이터가 큰 서버에 그대로 머무는 장점이 있는 대신,
반응 속도는 네트워크의 왕복 시간보다 빨라질 수 없다.
그래서 도구를 고를 때는 점의 개수보다 데이터가 어디에 있고
사람이 어디에 앉아 있는지를 먼저 따져야 한다.
같은 컴퓨터라면 데스크톱 창이, 먼 서버라면 네트워크 상태가 체감 성능을 정한다.

### 탐색이 직관을 대신하지 못하는 이유

많은 점을 돌려 보는 일은 우연한 패턴을 만날 기회도 함께 늘린다.
sfpotter의 지적처럼 어디를 볼지에 대한 생각이 없으면
상호작용은 답을 주지 않는다.
상호작용의 진짜 값은 새 사실을 발견하는
데보다 이미 세운 가설이 틀렸음을 빨리 알아차리는 데 있다.
따라서 화면에서 찾은 패턴은 결론이 아니라 질문으로 적어 두고,
보지 않은 데이터로 다시 확인하는 절차가 필요하다.
도구가 빠를수록 이 절차를 건너뛰기 쉬워진다.

---

[^enriquto]: <https://news.ycombinator.com/item?id=43337810>

[^sfpotter]: <https://news.ycombinator.com/item?id=43334657>

[^vegabook]: <https://news.ycombinator.com/item?id=43341275>

[^crazygringo]: <https://news.ycombinator.com/item?id=43336151>

[^juliusbk]: <https://news.ycombinator.com/item?id=43336590>

[^fpl-faq]: fastplotlib Documentation, [FAQ](https://fastplotlib.org/ver/dev/user_guide/faq.html)
