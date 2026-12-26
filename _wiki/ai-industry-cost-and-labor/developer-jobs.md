# 개발자 일자리

[← 생성형 AI가 바꾸는 업종의 비용 구조와 노동](index.md)

소프트웨어 개발은 AI를 가장 빨리 받아들인 직업이라서
다른 업종의 앞날을 짐작하는 근거로 자주 쓰인다.
지금까지의 자료는 대량 대체보다 채용 둔화와 일의 성격 변화를 가리킨다.

## 발표된 이유와 실제 이유

| 회사   | 발표한 내용                                 | 함께 보아야 할 사정                |
| ------ | ------------------------------------------- | ---------------------------------- |
| Block  | AI와 작은 팀이 일하는 방식을 바꿔 절반 감축 | 팬데믹 동안 인원을 세 배 넘게 늘림 |
| Snap   | 새 코드의 65%를 AI가 작성                   | 비용 절감을 요구한 투자자의 압박   |
| Intuit | 3,000명 감원과 AI 회사 계약                 | CEO가 AI와 상관이 없다고 밝힘      |
| Oracle | 인력 약 13% 감소                            | AI 데이터센터에 쓸 자금 확보       |

Block의 메모는 회사가 어려워서가 아니라고
분명히 밝혔지만([Block 감원](../../current-affairs/block-half-layoff.md)),
그 뒤의 분석은 과잉 채용을 되돌린 면을 짚는다.
Oracle의 감원은 일을 AI가 대신해서가 아니라 AI 설비에 돈을 쓰기
위해서라는 점에서 다르다([Oracle 감원](../../current-affairs/oracle-ai-layoffs.md)).
Arvind Narayanan과 Sayash Kapoor는 채용 관리자의 59%가 재정 사정보다 AI를
이유로 드는 편이 잘 받아들여진다고 인정한 조사를 인용한다.
또 다른 조사에서는 AI를 예상하고 크게 감원했다는 기업이
21%였지만, 실제 도입에 따른 대규모 감원은
2%였다([대체되지 않은 이유](../../ai/why-ai-wont-replace-software-engineers.md)).

감원 뒤의 결과도 발표와 달랐다.
미국의 한 조사에서 AI를 이유로 구조조정한 기업의 68.3%가 해고한 직원 일부를
다시 고용했다([해고의 후회](../../business/ai-layoffs-regret.md)).
다만 다시 고용된 자리의 임금과 조건이 전과 같은지는 이 수치에 나오지 않는다.

## AI가 못해도 일자리는 없어질 수 있다

대체 능력만 보면 놓치는 경로가 있다.
마지막으로 남은 엔지니어였던 한 개발자는
AI가 자기 일을 더 잘해서가 아니라 더 싸서 해고되었다고 썼다.
경영진이 회사를 팔 때까지 버틸 수 있다고 판단하는 데는 그것으로 충분했다는
것이다([예산으로 일어나는 해고](../../current-affairs/fable-took-my-jorb.md)).
AI의 실제 성능보다 경영진의 기대와 예산이 먼저 고용을 움직일 수 있다.

## 남은 사람의 일도 바뀐다

GitHub 자료를 쓴 연구에서 에이전트는 코드 줄 수를 여덟 배로 늘렸지만
릴리스는 30% 느는 데 그쳤다.
코드를 쓰는 앞뒤의 일, 곧 무엇을 만들지 정하고
결과를 확인하고 책임지는 일이 그대로이기 때문이다.
Anthropic의 내부 보고서도 사람의 주의가 새 병목이 되었다고
적었다([Anthropic의 고용](../../ai/anthropic-employment.md)).

늘어난 부담은 만족도에도 나타난다.
State of Devs 2026의 응답자 가운데 62%가 경력 중 burnout을
겪었고, 최근 업무 동기가 줄었다는 응답이
66%였다([State of Devs](../../software-engineering/state-of-devs-2026.md)).
AI가 정신 상태에 좋은 영향을 주었다는 문장에는 23%만 동의했다.
스스로 참여한 사람들의 설문이므로 개발자 전체의 비율로 볼 수는 없지만,
burnout 비율은 지난해와 같아서 AI가 유일한 원인이라고 보기도 어렵다.

## 앞으로를 예측하는 말

2013년의 한 논문은 미국 고용의 47%가 자동화되기 쉽다고
계산했지만, 실제로 몇 개가 없어질지는 추정하지 않는다고
밝혔다([고용의 미래](../../ai/future-of-employment.md)).
Sam Altman은 2026년 5월 사무직 일자리가 자신의 예상만큼 줄지 않았다고
말했다([Altman의 발언](../../ai/altman-no-jobs-apocalypse.md)).
기술로 할 수 있는 일의 비율과 실제로 없어지는 일자리의 비율은 늘 달랐다.
반대로 지금까지 줄지 않았다는 사실도 앞으로를 보장하지 않으며,
변화가 먼저 나타나는 곳은 [신입 채용](entry-level-hiring.md)이다.

관련: 코드 생산량을 성과로 읽는 문제는
[병합 수와 생산성 지표](../agent-scale-dev-infra/merge-count-as-metric.md)에서 다룬다.
AI가 쓴 코드의 책임은
[책임은 누구에게 있는가](../ai-era-code-review/accountability.md)와
[리뷰하는 사람](../ai-era-code-review/reviewers.md)에서 다룬다.

## 출처

- [current-affairs/block-half-layoff.md](../../current-affairs/block-half-layoff.md)
- [current-affairs/oracle-ai-layoffs.md](../../current-affairs/oracle-ai-layoffs.md)
- [ai/why-ai-wont-replace-software-engineers.md](../../ai/why-ai-wont-replace-software-engineers.md)
- [business/ai-layoffs-regret.md](../../business/ai-layoffs-regret.md)
- [current-affairs/fable-took-my-jorb.md](../../current-affairs/fable-took-my-jorb.md)
- [ai/anthropic-employment.md](../../ai/anthropic-employment.md)
- [software-engineering/state-of-devs-2026.md](../../software-engineering/state-of-devs-2026.md)
- [ai/future-of-employment.md](../../ai/future-of-employment.md)
- [ai/altman-no-jobs-apocalypse.md](../../ai/altman-no-jobs-apocalypse.md)
