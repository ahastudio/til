# Nvidia AI 칩의 EUV 생산 능력 비중

원문: [Nvidia’s AI chips are taking up a growing share of the world’s EUV chip-printing capacity](https://epoch.ai/data-insights/nvidia-euv-capacity-share)

HN 토론: <https://news.ycombinator.com/item?id=51073598> (392점, 304개 댓글)

## 요약

Epoch AI의 Luukas Heydemann이 2026년 12월 22일에 낸 추정이다.
Nvidia의 AI 칩이 세계 EUV 노광 능력에서
차지한 비중은 2023년 약 1%에서 2026년 6–9%로 늘었다.

| 연도 | EUV 노광 횟수 | 비고                  |
| ---- | ------------- | --------------------- |
| 2023 | 약 73만       |                       |
| 2025 | 약 740만      |                       |
| 2026 | 약 1,260만    | 일부는 판매 전망 기반 |

증가분의 약 60%는 고대역폭 메모리(HBM)에서 나왔다.
2025년에서 2026년 사이 Nvidia 칩의 노광은 약 72% 늘었고
세계 생산 능력은 24–25% 늘었다.

칩별 노광 추정치에 판매량을 곱하고,
판매 두 분기 전에 노광한다고 가정해 계산한다.

## 분석

AI 칩 공급의 제약이 로직만이 아니라 메모리의 EUV 사용에도 걸린다.
Micron의 HBM은 DUV만 쓰므로 공급사 구성에 따라 필요한 EUV가 크게 달라진다.

## 비평

수율, 공급 비중, EUV 층수는 공개되지 않아 가정이다.
저자도 로직 수율이 가장 큰 불확실성이라고 밝힌다.
2026년 합계의 절반 넘게가 2027년 판매 전망에 의존한다.

분모는 세계의 모든 EUV 장비이므로,
Nvidia가 실제로 접근하는 생산 능력에서의 비중은 더 높다.

## 인사이트

9%라는 값만 보면 여유가 있어 보이지만 madaxe_again은
늘어나는 능력의 15–20%를 가져간다고 셈한다.[^madaxe_again]
공급 제약은 전체 비중보다 증가분의 배분에서 드러난다.

waynecochran은 EUV 장비를 한 회사만 만든다는 점을
취약점으로 꼽는다.[^waynecochran]

---

[^madaxe_again]: <https://news.ycombinator.com/item?id=51074778>

[^waynecochran]: <https://news.ycombinator.com/item?id=51075462>
