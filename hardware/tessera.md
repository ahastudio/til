# Tessera: Home Assistant용 터치 화면

<https://tessera-maxgramser.on-forge.com/>

<https://github.com/MaxGramser/homeassistant_espscreen>

Show HN: [Touch screens for Home Assistant – esphome / lvgl](https://news.ycombinator.com/item?id=51059526)

## 소개

Tessera는 값싼 ESP32 터치 패널을 Home Assistant의
조작판으로 바꾸는 펌웨어와 관리 앱이다.
이전 이름은 ESP Screens이며, ESPHome으로 빌드하고 화면은 LVGL로 그린다.
라이선스는 AGPL-3.0이고 0.4.38까지의 판은 MIT였다.

화면마다 방에 맞는 타일을 끌어다 놓아 구성한다.
조명, 난방, 블라인드, 청소기, 음악, 날씨,
카메라, 경보, 잠금, 에너지 흐름 등을 다룬다.
2.8인치 CYD부터 10.1인치 Guition까지 지원하며, 목록의 여러 기판은 실험 단계이다.

## 설치

1. Home Assistant 앱 저장소에 Tessera 저장소를 추가한다.
2. Tessera Screen Manager를 설치하고 연다.
3. USB로 화면을 연결해 기판을 고르고 펌웨어를 설치한다.
4. 화면이 Wi-Fi에 붙으면 타일을 고르고 Save & send를 누른다.

YAML, MQTT, 토큰을 직접 만질 필요가 없고 이후 갱신은 Wi-Fi로 한다.
ESPHome Device Builder는 선택 사항이다.
Home Assistant Container에는 Docker 설치 방법이 따로 있다.

## 분석

핵심은 펌웨어 빌드를 Home Assistant 안의 앱에 넣은 것이다.
ESPHome을 직접 쓰면 화면마다 YAML을 써야 하는데, 편집기가 그 일을 대신하고
화면별 Override YAML은 빌드 갱신 뒤에도 유지된다.

화면은 값을 받아 그리는 역할이어서
계정이나 외부 서버 없이 집 안 네트워크에서 동작한다.

## 비평

ESPHome 판은 시험한 2026.11.x로 고정되어 더 새로운 판에서는 빌드가 멈춘다.
기판마다 상태가 달라, 사기 전에 정확한 모델 번호와 실험 표시를 확인해야 한다.

저장소 머리글은 유지할 시간이 부족해 자금 지원을 찾는다고 밝힌다.
오래 쓸 벽면 장비라면 이 점을 감안해야 한다.

## 인사이트

HN의 iLoveOncall은 중고 Kindle Fire에 Home Assistant 앱을 띄우는 편이 싸고
쉽다고 말하고, continuational은 Guition 패널이 35달러쯤이라고
답한다.[^iLoveOncall][^continuational]

선택은 값보다 쓰임에 달렸다.
대시보드 전체를 보려면 태블릿이,
방마다 몇 가지를 손에 닿게 두려면 작은 패널이 맞는다.

---

[^iLoveOncall]: <https://news.ycombinator.com/item?id=51060427>

[^continuational]: <https://news.ycombinator.com/item?id=51060485>
