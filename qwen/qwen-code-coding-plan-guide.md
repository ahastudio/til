# Qwen Code와 Coding Plan 활용 가이드

원문: [Finish Homework, Portfolio, and Open Source Projects in 10 Minutes - Qwen Code + Coding Plan Practice](https://qwenlm.github.io/qwen-code-docs/en/blog/cases/qwencode-coding-plan-guide-build-website/)

원문: [과제·포트폴리오·오픈소스 기여, 10분이면 끝 — Qwen Code + Coding Plan 실전](https://qwenlm.github.io/qwen-code-docs/ko/blog/cases/qwencode-coding-plan-guide-build-website/)

## 소개

이 글은 joeytoday가 2026년 3월 6일에 쓴 Qwen Code 사용기로,
Qwen Code 문서 사이트의 사용 사례 코너에 실려 있다.
대학생이 학기 과제를 하면서 부딪히는 세 가지 일, 곧 포트폴리오 사이트 만들기,
오픈소스 첫 pull request, 시연 영상 제작을 Qwen Code에 맡기는 방법을 보여 준다.
저자는 “AI 프로그래밍”이라는 말이 닳아서 큰 기대 없이 써 봤는데,
시간을 실제로 벌어 주는 도구였다고 적는다.
문서는 2026년 11월 3일에 마지막으로 갱신되었다.

사이트는 같은 글을 영어와 한국어로 싣는다.
두 판은 구성과 명령이 같고, 한국어판은 어조가 존댓말 구어체로 바뀌어 있다.
API Key를 받는 곳이 영어판에서는 BaiLian 콘솔,
한국어판에서는 Model Studio 콘솔로 적혀 있는 점이 눈에 띈다.

## 포트폴리오 사이트를 5분 만에 만들기

이력서 파일을 `@` 명령으로 참조시키고 스킬을 지정해 한 줄로 요청하면
애니메이션이 들어간 개인 사이트가 나온다.

```text
/skills react-native-design build a personal resume website based on @resume-website/resume.md
```

마음에 드는 사이트가 있으면 그대로 따라 만들 수도 있다.
순서는 세 단계다.
`/extensions`로 웹 디자인 플러그인을 설치하고,
원하는 웹 페이지의 스크린샷을 로컬에 저장한 뒤,
레이아웃과 스타일과 컴포넌트를 인식해 실행 가능한 코드로 복원하라고 요청한다.

```text
/skills web-component-design design a web like @website.png
```

저자는 기말 프로젝트 소개 페이지, 취업용 포트폴리오,
동아리 홍보 페이지, 스타트업 랜딩 페이지에 맞는다고
하며, 템플릿을 고치는 것보다 훨씬 빠르다고 말한다.

## 오픈소스 첫 pull request

Issue 링크를 주면 Qwen Code가 문제 설명을 이해하고, 저장소 구조를 탐색하고,
버그 위치를 찾고, 수정 코드를 내고, pull request까지 올린다고 한다.
저자는 처음에는 코드를 직접 검토해 과정을 익힌 뒤 자동화에 맡기라고 권한다.
간단한 버그 수정에서 시작해 복잡한 기능으로
넘어가면 오픈소스 경험이 취업에 도움이 된다는 것이 저자의 조언이다.

## 코드로 시연 영상 만들기

Qwen Code가 React로 영상을 만드는
라이브러리 Remotion을 바탕으로 영상 코드를 생성한다.
제품 소개 영상의 흐름은 Remotion 관련 스킬 설치,
대본과 스토리보드 작성, 영상 코드 생성, 렌더링 출력이다.
Remotion은 React 컴포넌트로 애니메이션, 전환, 자막,
오디오 편집을 다루고 Git으로 버전 관리까지 할 수 있다고 소개된다.
수업 발표 영상, 창업 대회 피칭,
동아리 행사 홍보, 개인 Vlog 자동 생성이 쓰임새로 꼽힌다.

## 시작하기

시작 순서는 다음과 같다.

1. Alibaba Cloud 콘솔에서 API Key를 받는다.
2. 설치 스크립트로 Qwen Code를 내려받고 `qwen`으로 실행한다.
3. `/auth`에서 “Alibaba Cloud Coding Plan”을 고르고 API Key를 붙여 넣는다.
4. `/model`로 모델을 고른다.

```bash
# Linux/macOS
curl -fsSL https://qwen-code-assets.oss-cn-hangzhou.aliyuncs.com/installation/install-qwen.sh | bash
```

Windows용 설치 배치 파일도 같은 위치에 있다.
스킬 marketplace는 VS Code 플러그인 마켓과 비슷하며,
`/extensions`로 설치할 확장을 고른다.
첫 시도는 Hello World 웹 페이지, 이해되지 않는 코드의 설명,
수업 노트 템플릿 같은 작은 일이 좋다고 권한다.

## 대학생에게 추천하는 스킬

| 스킬                      | 용도                           | 맞는 전공                      |
| ------------------------- | ------------------------------ | ------------------------------ |
| `skill-creator`           | 표준에 맞춰 나만의 스킬 만들기 | 전체                           |
| `find-skills`             | 새 스킬 찾아 설치하기          | 전체                           |
| `react-native-design`     | React 웹 페이지 빠르게 생성    | 컴퓨터공학, 디자인, 뉴미디어   |
| `web-component-design`    | 스크린샷으로 웹 페이지 복제    | 전체                           |
| `remotion-best-practices` | 코드로 영상 생성               | 언론, 커뮤니케이션, 컴퓨터공학 |

설치는 `npx skills add <스킬 팩 이름> -g`로 한다.

## 사용 팁

저자가 드는 다섯 가지 팁은 다음과 같다.

- AI에만 맡기지 않고 코드와 과제를 직접 이해한다.
- 남이 만든 좋은 결과의 prompt를 먼저 흉내 내고 차츰 자기 스타일로 바꾼다.
- 스킬 marketplace에서 먼저 검색하고 필요할 때만 새로 만든다.
- 잘 먹힌 prompt를 기록해 재사용한다.
- 만든 작품을 GitHub 같은 곳에 올려 공유한다.

## 비평

### 사례는 시연이고 재현에 필요한 조건은 적혀 있지 않다

글의 사례는 결과 화면을 보여 주는 시연이며,
어떤 모델로 몇 번 시도했고 얼마나 고쳤는지는 나오지 않는다.
“5분”과 “10분”이라는 시간도 프롬프트 한 줄의 실행 시간인지,
결과를 다듬는 시간까지 포함하는지 알 수 없다.
저자 스스로 처음에는 직접 검토하라고 권하는 만큼,
자동화의 한계가 글 안에서 부분적으로 인정된다.

### 오픈소스 자동 제출은 유지보수자에게 부담이 될 수 있다

“사람 손이 하나도 안 간다”는 설명은
pull request를 받는 쪽의 입장을 다루지 않는다.
이슈의 맥락과 프로젝트의 기여 규칙을
이해하지 못한 자동 제출은 검토 비용을 유지보수자에게 넘길 수 있다.
저자의 “처음에는 직접 검토하라”는 단서가 이 점을 일부 완화하지만,
검토 이후의 기준은 제시되지 않는다.
