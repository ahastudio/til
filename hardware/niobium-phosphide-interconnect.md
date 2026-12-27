# 인화 니오븀(NbP) 초미세 배선

원문: [Thin NbP wires outperform copper in computer chips](https://www.asminternational.org/thin-nbp-wires-outperform-copper-in-computer-chips/)

HN 토론: <https://news.ycombinator.com/item?id=51055742> (109점, 68개 댓글)

## 요약

ASM International이 2026년 12월 16일에 낸 기사이다.
Stanford 대학의 연구진은 가장 가는 배선에서는 인화 니오븀(NbP)이
구리보다 전기를 잘 통한다는 것을 발견했다.

| 항목 | 내용                                   |
| ---- | -------------------------------------- |
| 시료 | 폭 5–6nm, 두께 약 1.5nm의 나노리본     |
| 성질 | 리본이 가늘어질수록 비저항이 낮아진다  |
| 온도 | 상온에서 나타난다                      |
| 제조 | 업계 표준 공정으로 만들 수 있다고 한다 |
| 용도 | 미래 칩의 배선(interconnect)           |

구리는 관이 빨대처럼 좁아진 것과 같아서 벽면의 영향으로 전류 흐름이 나빠진다.
교신 저자 Eric Pop은 NbP의 벽면이 이 크기에서는
전기적으로 더 미끄럽다고 비유한다.

## 분석

미세 공정에서는 트랜지스터만이 아니라 그것을 잇는 배선도 병목이 된다.
가늘수록 나빠지는 구리와 반대로 움직이는 재료라면, 축소를 이어 갈 후보가 된다.

상온에서 되고 과냉각이 필요 없다는 점은 양산 가능성을 따질 때 중요하다.

## 비평

기사에는 비저항 값이나 구리 대비 차이가 없다.
HN의 tasty_freeze는 얼마나 나은지 알 수 없다고 지적하고, dsolis7은
비교 대상인 구리에 장벽층과 라이너를 포함했는지 묻는다.[^tasty_freeze][^dsolis7]

wolfi1은 이 크기에서 큰 문제인 전자
이동(electromigration)이 어떤지 묻는다.[^wolfi1]
기존 공정에 그대로 넣을 수 있는지도 확인되지 않았다.

## 인사이트

실험실의 리본과 칩의 배선 사이에는 거리가 있다.
재료 발표를 읽을 때는 수치, 비교 조건,
신뢰성 시험 세 가지가 있는지를 먼저 보는 편이 낫다.

재료비는 걸림돌이 아닐 수 있다.
pfdietz는 칩 하나에 드는 니오븀이 몇 mg이라면 값은
0.1센트도 되지 않는다고 셈한다.[^pfdietz]

---

[^tasty_freeze]: <https://news.ycombinator.com/item?id=51056776>

[^dsolis7]: <https://news.ycombinator.com/item?id=51057448>

[^wolfi1]: <https://news.ycombinator.com/item?id=51058730>

[^pfdietz]: <https://news.ycombinator.com/item?id=51056886>
