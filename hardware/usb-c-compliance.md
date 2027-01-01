# USB-C 규격 미준수 기기와 adapter

원문: [Down the USB-C Rabbit Hole](https://chuck.is/usb-c/)

HN 토론: <https://news.ycombinator.com/item?id=51121362> (293점, 180개 댓글)

## 충전되지 않는 이유

Chuck Carroll이 산 저가 USB-C 전원 switch는 A-to-C cable로만 켜지고
C-to-C cable로는 켜지지 않았다.
receptacle 옆에 있어야 할 5.1kΩ CC 저항 두 개가 빠졌기 때문이다.
규격을 지키는 USB-C 전원 port는 상대편의 저항을 감지해야 전원을 내보낸다.
USB-A port는 이런 확인 없이 늘 5V를 내므로 A-to-C cable로는 동작한다.

## adapter의 방향 문제

USB-C에는 plug를 꽂는 방향마다 쓰는 고속 USB 3 pin이 따로 있다.
USB-A와 micro-B에는 한 벌뿐이라,
USB-C 암 단자가 달린 수동 adapter는 한쪽 방향에만 배선한다.
방향이 틀리면 USB 2.0 pin으로 내려가 5Gbps 대신 480Mbps가 된다.

저자는 몇 달 동안 adapter를 반대 방향으로 쓰고
있었고, gigabit Ethernet이 약 300Mbps에 묶여 있었다.
방향을 바로잡자 hub가 USB 3 속도로 동작하면서
가까이 있던 2.4GHz 무선 keyboard가 간헐적으로 끊겼다.
USB 3.0의 2.4GHz 간섭은 Intel이 문서화한 현상이라고 한다.

## 규격을 벗어나는 구성

| 구성                          | 글이 설명하는 문제                           |
| ----------------------------- | -------------------------------------------- |
| C 암 단자와 A 수 단자 adapter | A-to-A 연결이 되어 port나 board가 손상 가능  |
| USB-C 분배기                  | 두 기기의 전력 협상이 충돌할 수 있음         |
| 연장 cable과 coupler          | 규격이 금지함                                |
| 1m를 넘는 3.2 Gen 2 cable     | data 속도를 보장할 수 없음(권고)             |
| 다중 port 충전기              | 기기를 더 꽂으면 재협상으로 전원이 잠깐 끊김 |

## 살 때 확인할 점

저자는 규격을 지키지 않는 제품은 반품하고,
Cudy와 Cable Matters의 switch가 C-to-C cable로 동작함을 확인했다고 적었다.
다중 port 충전기의 100W 표시는 port마다 65W일 수 있다.

## 비평

### 용어의 정확성

cyanite는 USB-C에 고속 lane이 네 개 있고 방향과 상관없이 모두 쓸 수 있다며,
pin이 두 벌이라는 설명을 바로잡았다.[^cyanite]
legitster는 겉모양이 같은 cable과 충전기의 능력이
제각각이라 짝을 지어 관리하게 된다고 했다.[^legitster]
규격을 지켜도 사용자가 겉으로 구별하기 어렵다는 문제는 남는다.

### 단속의 부재

zackmorris는 부품 번호로 준수 여부를 찾는 등록부와
기관의 단속이 필요하다고 주장했다.[^zackmorris]
bonehurtjuice는 그런 제품이 어떤 법을 어겼는지 되물었다.[^bonehurtjuice]

## 실용 팁

jwr은 저항이 빠진 기기를 위해 짧은 A-to-C cable을 챙기는 방법을 쓴다.[^jwr]
tburns6는 5.1kΩ pull-down이 든 C-to-C adapter도
PD 충전기에서 5V를 끌어낸다고 알려 주었다.[^tburns6]
randallsquared는 cable 확인용으로 Treedix tester를 쓴다.[^randallsquared]

---

[^cyanite]: <https://news.ycombinator.com/item?id=51122691>

[^legitster]: <https://news.ycombinator.com/item?id=51123753>

[^zackmorris]: <https://news.ycombinator.com/item?id=51122178>

[^bonehurtjuice]: <https://news.ycombinator.com/item?id=51125094>

[^jwr]: <https://news.ycombinator.com/item?id=51122069>

[^tburns6]: <https://news.ycombinator.com/item?id=51122140>

[^randallsquared]: <https://news.ycombinator.com/item?id=51122530>
