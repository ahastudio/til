# Linus Tech Tips의 local AI workstation 조립

영상: [My F-You To Sam Altman](https://www.youtube.com/watch?v=vDmjw-c_R2k)

## 요약

Linus Tech Tips가 RTX 5090 두 장을 넣은 local AI workstation을 조립하고
agent까지 띄우는 30분 영상이다.
Linus Sebastian은 처음에 다 local로 옮길 수는 없어도 할 일의
90% 넘게는 구독 없이 자기 장비에서 할 수 있을 것이라고 본다.
반복 비용이 없고, data가 집 network 안에 남고,
internet이 끊겨도 동작하는 것이 이유다.
frontier model이 더 나은 일은 당분간 남는다고도 말한다.

## 구성

| 부품      | 선택                                    | 고른 이유                         |
| --------- | --------------------------------------- | --------------------------------- |
| case      | SilverStone Alta T1                     | 여러 GPU와 radiator 세 곳 지원    |
| CPU       | Intel Xeon w9-3495X(56 core)            | 큰 system memory와 PCIe 5.0 lane  |
| mainboard | ASUS Pro WS W790E-SAGE SE               | 112 lane, slot 확장               |
| GPU       | RTX 5090 두 장                          | 팀에서 덜 아쉬워할 고성능 장비    |
| 저장 장치 | Optane SSD                              | 남아 있던 부품                    |
| 냉각      | 420mm radiator, ZMT soft tube           | GPU 수랭, CPU는 Noctua 공랭       |
| power     | 1650W titanium(12V-2x6 connector 두 개) | 3000W 제품이 120V를 지원하지 않음 |

GPU 하나는 12V-2x6 connector를 XT120으로 고쳤던 개조품이다.
workstation용 CPU는 overclock하지 않아 공랭으로 충분하다고 한다.
RTX 5090은 빠르지만 memory가 크거나 빠른 편이 아니어서,
나중에는 한 장을 빼고 VRAM을 늘린 채굴용 card를 더해 급하지 않은
agent 작업이나 여러 model에 쓰는 방안을 말한다.
Labs 팀의 DGX Spark를 보여 주며 속도보다 묶어 쓸 수 있는
memory 용량이 중요한 경우가 있다고 설명한다.

### 조립에서 생긴 일

- CPU를 socket이 아니라 cooler에 끼운 뒤 함께 장착하는 LGA4677 방식
- mainboard 뒷면 armor와 case의 cable grommet 간섭
- 120V를 받지 않는 3000W power를 다른 제품으로 교체
- mainboard를 달다 후면 fan 선이 IO shield 사이에 낌

## software 설정

LM Studio가 model을 올리고 network로 제공하며,
Hermes가 그 위에서 system prompt와 tool을 붙이는 agent harness 역할을 한다.
처음 써 본 Odysseus에서는 GPU 두 장을 함께 쓰기 어려웠지만,
LM Studio는 기본 설정으로 바로 두 장을 썼다고 말한다.

1. LM Studio에 Qwen 3.8 model을 context 약 108k로 올린다.
2. 추정 VRAM 25~29GB는 한 장에도 들어가지만 두 장에 나뉜다.
3. Hermes를 설치한다(영상 설명의 정정은 공식 website를 권함).
4. 설치 과정에서 Discord 같은 messaging 연결을 고른다.
5. 환경 파일을 조금 고쳐 agent를 동작시킨다.

여러 model을 동시에 돌리려면 model마다 VRAM과 context 몫이 따로 필요하다.

### 써 본 결과

WAN show에서 다룰 속보를 찾게 하자 검색은 하지만
오래 걸리고, AI 소식에 치우친 결과가 나왔다.
RTX 5090에서도 빠르지 않으므로 자는 동안 구현과 test,
수정을 반복시키거나 아침 요약을 예약하는 식의 일이 맞다고 결론짓는다.
`local AI는 미리 시켜 둘 때 가장 좋다`는 말이다.
다음 목표는 Home Assistant와 연결해 집에
다가오는 물체를 알아보고 알림을 보내는 것이다.
비가 올 때 motion sensor가 오작동하는 문제를 날씨 규칙으로 줄이는 방법도 나온다.

## 비평

### 전기 안전

GPU power cable의 sense 선을 jumper로 묶어 600W를 당기라고
알리도록 만든 cable을 쓴다.
power가 실제로 감당할 수 있는지 확인하는 장치를
건너뛰는 방식이라 과열과 화재로 이어질 수 있다.
따라 하지 말고 규격에 맞는 cable을 쓰는 것이 맞다.

### 비용 비교의 빈칸

구독을 없앤다는 장점은 말하지만 장비 값,
전기 요금, 느린 응답으로 드는 시간은 견주지 않는다.
부품 대부분이 회사에 남아 있던 것이라 일반 사용자의 비용과는 거리가 멀다.

### 성능의 근거

처리 속도(token/s)나 작업 성공률 같은
수치 없이 몇 번의 시연으로 쓸모를 판단한다.
agent가 내용을 모르는 설치 명령을 그대로 실행하는 장면도 있어,
설치 script는 실행 전에 읽는 편이 안전하다.
