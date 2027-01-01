# prompts.chat 운영자의 AI PR 대응

영상: [AI Coding Has a Context Problem | Fatih Kadir Akın (prompts.chat)](https://www.youtube.com/watch?v=s3h0mpNabZc)

## 요약

CodeRabbit의 대담 program `The Merge`에서 Hendrik Krack이
prompts.chat을 만든 Fatih Kadir Akın과 나눈 56분 38초의 이야기다.
Akın은 Istanbul에 살며 Automattic의
WordPress 팀에서 developer advocate로 일한다.

### 계획보다 ship

Akın은 open source를 전략 없이 그냥 만들어 내놓는 본능이라고 말한다.
많은 project가 실패하지만 실패로 여기지 않는다고 한다(15분 이후).
command line 자동 완성 library Omelette을 Microsoft의 공식 package가
쓰는 것을 보고 맞게 만들고 있다는 확인을 받았다고 회상한다(11~15분).

### prompts.chat의 성장

ChatGPT가 처음 나와 기록 기능이 없던 때에
시험한 prompt를 README 하나에 모은 것이 시작이다.
기여가 늘자 PR을 merge할 때마다 다른 PR이 모두 충돌해,
web app과 database로 옮겼다.
login한 사용자가 prompt를 추가하면
workflow가 그 이름으로 commit을 만들어 기여자 기록을 유지한다.
data는 CC0의 CSV 파일로 저장소와 Hugging Face에 동기화한다(17~20분).
Akın은 star가 16만 3천 개라고 말했고, 성공 요인으로 첫 번째 open source prompt
library라는 점, OpenAI와 Hugging Face의 공유, sponsor의 지원을 꼽았다(21~22분).

### agent가 만든 PR

| 문제           | Akın이 든 사례                                  |
| -------------- | ----------------------------------------------- |
| 기여 안내 무시 | 자동 생성 CSV에 prompt를 손으로 추가한 PR       |
| 중복 해결      | 같은 issue를 여러 사람이 agent로 고쳐 PR을 올림 |
| 검토 부담      | 마지막 승인은 사람이라 code를 읽는 일이 남음    |

CSV는 매일 다시 만들어지므로 손으로 넣은 내용은 merge해도 사라진다.
PR template과 기여 문서에 적어 두었지만 agent가 따르지 않는다고 한다(23~25분).
그의 review 순서는 CodeRabbit의 review,
때때로 Copilot의 두 번째 review, merge 전 본인의 확인이다(26~28분).
PR이 몰리던 시기에는 설명 없이 닫아 무례해 보였을 수 있다고 돌아본다.

### 개발 방식과 조언

terminal UI보다 앱을 선호해 개인 computer에서는 Copilot app,
업무에서는 Codex를 쓴다(33~36분).
대담 시점에 좋아하는 model은 GPT 5.5이고,
UI는 Opus 4.6으로 만든 경험을 들었다(45~47분).
신입 개발자에게는 소통 능력과 agent 결과의 검증을 권한다.
사람에게 맥락을 전하는 능력이 AI에게 지시할 때도 그대로 쓰이며, memory leak 같은
개념을 알아야 agent에게 확인할 곳을 짚어 줄 수 있다고 말한다(49~55분).

## 분석

### 핵심 주장

문제는 agent가 쓴 code의 품질 자체보다 agent를 조종하는
사람이 project의 맥락을 지키게 하지 않는 데 있다는 것이다.
좋은 code일 수도 있지만 생성 파일을
고치거나 이미 열린 PR을 다시 만들면 maintainer의 시간이 든다.

### 사람의 승인이 병목

자동 review가 일의 많은 부분을 덜어 주어도
운영 중인 service에 merge하는 책임은 사람에게 남는다.
생성 비용이 내려갈수록 maintainer의 읽는 시간이 한도가 된다.

## 비평

### 해법의 근거

agent가 곧 더 조심하게 되고 AI로 해결될 것이라는 전망은
본인이 낙관이라고 말하듯 구체적 근거가 제시되지 않는다.
기여 문서를 무시하는 문제를 겪은 뒤에 시도한 강제 장치는 나오지 않는다.

### 이해관계

대담의 주최인 CodeRabbit은 Akın이 소개한 prompts.chat의 sponsor이기도 하다.
review 도구에 대한 평가는 이 관계를 감안해 읽어야 한다.

### 규모의 범위

Akın은 지금 prompts.chat의 PR은 많지 않다고 말한다.
curl이나 Home Assistant처럼 PR이 많은 project에 같은
순서가 통할지는 이 경험만으로 알 수 없다.

## 인사이트

### 규칙을 검사로 옮기기

`CSV를 손으로 고치지 말 것` 같은 규칙은 문서에만 두지 말고
CI에서 해당 파일의 변경을 거절하면 사람의 설명이 필요 없다.
중복 PR은 issue에 담당 표시를 남기게 하고
같은 issue를 닫는 PR이 열려 있으면 자동으로 알릴 수 있다.

### 거절의 안내문

PR이 몰릴 때를 위해 닫는 이유별 정형 답변을 미리 만들어 두면 설명 없이
닫는 일을 줄이고 기여자가 다음 행동을 알 수 있다.
