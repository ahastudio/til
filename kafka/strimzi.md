# Strimzi: Kubernetes용 Kafka 운영 도구

<https://strimzi.io/>

<https://github.com/strimzi/strimzi-kafka-operator>

HN 토론: <https://news.ycombinator.com/item?id=17005605> (2점, 0개 댓글)

## 소개

Strimzi는 Apache Kafka 클러스터를 Kubernetes나 OpenShift 위에서
여러 배포 구성으로 돌리게 해 주는 프로젝트다.
홈페이지는 “Kafka on Kubernetes in a few minutes”를 내건다.
GitHub 저장소의 설명은 “Apache Kafka running on Kubernetes”이고,
언어는 Java, 라이선스는 Apache License 2.0이다.
저장소는 2016년 5월 6일에 만들어졌고, 2026년 12월 14일 기준 별 5,997개,
포크 1,587개, 열린 이슈와 pull request 합계 184건이다.
등록된 프로젝트 사이트는 `strimzi.io`이며,
사이트 하단은 저작권을 “Strimzi a Series of LF Projects, LLC”에 둔다.

사이트는 개발과 운영의 경로를 나눠 설명한다.
개발용으로는 Minikube에서 몇 분 안에 클러스터를 세울 수 있다고 한다.
운영용으로는 rack awareness로 브로커를 여러 가용 영역에 퍼뜨리고,
Kubernetes의 taints and tolerations로 Kafka를 전용 노드에서 돌릴 수 있다고 한다.
Kafka를 Kubernetes 밖으로 노출하는 방법은 NodePort, Load balancer,
Ingress, OpenShift Routes이며, 모두 TLS로 보호할 수 있다고 적는다.

### 브로커 너머까지 관리하는 범위

Strimzi의 관리 대상은 브로커에 그치지 않는다.
사이트는 토픽, 사용자, Kafka MirrorMaker,
Kafka Connect도 custom resource로 관리할 수 있다고 말한다.
그래서 익숙한 Kubernetes 절차와 도구로
Kafka 애플리케이션 전체를 다룰 수 있다는 것이 사이트의 설명이다.
배포물은 Kafka 오퍼레이터와 HTTP Bridge 두 가지로 나뉘며,
HTTP Bridge는 HTTP 클라이언트에 RESTful 인터페이스를 제공한다.

## 주요 기능

사이트는 기능을 세 묶음으로 내세운다.

| 묶음                         | 내용                                                                                     |
| ---------------------------- | ---------------------------------------------------------------------------------------- |
| Secure by Default            | TLS, SCRAM-SHA, OAuth 인증과 인증서 자동 관리                                            |
| Simple yet Configurable      | NodePort, Load balancer, Ingress 선택지, 고가용성을 위한 rack awareness, Kafka 전용 노드 |
| Kubernetes-Native Experience | `kubectl`로 Kafka 관리, operator 기반, GitOps로 Kafka 관리                               |

저장소 README는 여기에 몇 가지를 더한다.
컨테이너 이미지는 0.38.0 릴리스부터 `cosign`으로 서명되며,
0.49.0부터는 키 없는(keyless) 서명을 쓴다.
커뮤니티 회의는 4주마다 목요일에 열리고,
시간대가 다른 두 회의가 2주씩 어긋나 번갈아 열린다.
기여할 때는 모든 커밋에 DCO의 `Signed-off-by` 줄이 있어야 한다.
로드맵은 GitHub Project로 관리한다.

## 시작하기

사이트의 Quick Starts는 Minikube, OKD, Kubernetes Kind용이다.
Minikube 기준 흐름은 다음과 같다.[^quickstarts]

```bash
minikube start --memory=4096
kubectl create namespace kafka
kubectl create -f 'https://strimzi.io/install/latest?namespace=kafka' -n kafka
kubectl apply -f https://strimzi.io/examples/latest/kafka/kafka-single-node.yaml -n kafka
kubectl wait kafka/my-cluster --for=condition=Ready --timeout=300s -n kafka
```

설치 파일은 ClusterRole, ClusterRoleBinding, 그리고 `Kafka`,
`KafkaTopic` 같은 custom resource의 스키마를 정의하는 CRD를 포함한다.
설치 URL의 `namespace=kafka` 쿼리는
기본 네임스페이스 `myproject`를 `kafka`로 바꿔 준다.
네임스페이스가 어긋나면 클러스터 오퍼레이터에
필요한 권한이 없어 동작하지 못한다.[^quickstarts]
오퍼레이터가 뜨면 새 custom resource를 지켜보다가 거기에 맞는
Kafka 클러스터, 토픽, 사용자를 만든다.[^quickstarts]

정리할 때는 순서가 있다.
custom resource를 지운 뒤에도
Persistent Volume Claim은 남으므로 따로 지워야 한다.
지우지 않으면 다음에 띄우는 Kafka 클러스터가 이전 클러스터의
볼륨을 쓰려다 실패한다.[^quickstarts]

## 분석

### Kafka를 Kubernetes 리소스로 만든다는 설계

Strimzi의 핵심은 Kafka를 직접 설치하고 설정하는 대신 `Kafka`라는
custom resource를 선언하면 오퍼레이터가 나머지를 맞추는 구조다.
브로커 설정뿐 아니라 토픽과 사용자까지 같은 방식의 리소스가 되므로,
변경 이력이 Git에 남고 GitOps 흐름에 올라탄다.
사이트가 “Use kubectl to manage Kafka”와
“Manage Kafka using GitOps”를 나란히 내세우는 까닭이 이것이다.

이 접근은 Kafka 운영 지식을 매니페스트와 오퍼레이터 코드에 옮겨 담는다.
인증서 갱신, 롤링 업데이트, 노출 방식 선택 같은 반복 작업이
사람의 절차에서 조정 루프로 넘어가는 셈이다.

### 릴리스가 세 가지 버전 축을 함께 끌고 간다

1.3.1 릴리스 노트는 오퍼레이터 이미지와 함께 Apache Kafka 4.2.0,
4.2.1, 4.2.2, 4.3.0, 4.3.1, 4.3.2 이미지를 한꺼번에 싣는다.[^r131]
오퍼레이터 한 버전이 여러 Kafka 버전을 지원한다는 뜻이다.
같은 노트는 이 릴리스가 Kubernetes 1.32 이상만 지원하며
1.30과 1.31은 더 이상 지원하지 않는다고 밝힌다.[^r131]
결국 쓰는 쪽은 오퍼레이터, Kafka,
Kubernetes 세 버전의 조합을 함께 관리해야 한다.

### 1.0 이후의 짧은 릴리스 주기

GitHub 릴리스 목록에 따르면 1.0.0이 2026년 4월 28일,
1.1.0이 6월 27일, 1.2.0이 8월 20일, 1.3.0이 10월 12일,
1.3.1이 11월 4일에 나왔고, 12월에는 1.4.0 릴리스 후보가 올라와 있다.
마이너 릴리스는 8주 안팎의 간격이다.
1.0.0부터는 CRD API로 `v1`만 지원하고 `v1beta2`, `v1beta1`,
`v1alpha1`은 더 이상 지원하지 않는다고 릴리스 노트가 알린다.[^r131]
1.0.0 이상으로 올리기 전에 모든 custom resource를 변환하고
CRD를 올려야 한다는 경고도 함께 있다.

## 비평

### “몇 분”은 단일 노드 개발 환경의 시간이다

홈페이지의 “in a few minutes”는
Quick Starts의 단일 노드 Minikube 클러스터에 해당한다.
운영 구성을 위한 항목(rack awareness, 전용 노드, 외부 노출,
인증)은 같은 페이지에 있지만 이를 갖춘 운영 클러스터를
세우는 데 걸리는 시간이나 절차는 사이트 첫 화면에 나오지 않는다.
개발용 속도와 운영용 준비를 같은 문장 안에서 읽으면 후자의 비용이 가려진다.

### 상태 있는 데이터의 수명은 선언 모델 밖에 있다

Quick Starts의 정리 절차가 이를 드러낸다.
custom resource를 지워도 볼륨은 남고,
남은 볼륨이 다음 클러스터를 실패시킨다.[^quickstarts]
선언적 관리라는 설명에도 불구하고
저장소의 삭제와 재사용은 사람이 따로 챙겨야 하는 지점이다.
홈페이지는 이 경계, 즉 어떤 상태가 오퍼레이터의 수명을 따르고
어떤 상태가 따르지 않는지를 설명하지 않는다.

### 보안 기능의 범위가 목록으로만 제시된다

“Secure by Default”는 TLS, SCRAM-SHA, OAuth, 인증서 자동 관리를 나열한다.
무엇이 기본으로 켜져 있고
무엇이 설정해야 켜지는지는 사이트 첫 화면에서 구분되지 않는다.
기본값이라는 표현의 범위는 문서를 따로 읽어야 알 수 있다.

### 호환성 제약이 빠르게 좁아진다

1.3.1은 Kubernetes 1.32 이상만 지원하고, 1.0.0부터는 `v1` 외의
CRD API 버전을 받지 않으며, PKCS12 형식 인증서는 폐기 예정이고,
Kaniko는 제거되어 Connect 이미지 빌드에 Buildah만 쓴다.[^r131]
오퍼레이터를 늦게 올리는 조직일수록 한 번에 넘어야 할 변경이 쌓인다.
Kubernetes를 보수적으로 운영하는 환경에서는 이 지원 범위가
오퍼레이터 업그레이드를 가로막는 조건이 될 수 있다.

## 인사이트

### 운영의 단위가 브로커에서 매니페스트로 옮겨 간다

Strimzi를 쓰면 Kafka 운영자가 만지는 대상이
서버와 설정 파일에서 custom resource로 바뀐다.
변경 검토가 코드 리뷰로, 되돌리기가 Git 되돌리기로 바뀌는 이점이 있다.
반면 장애 때 읽어야 할 것도 브로커 로그에서
오퍼레이터의 조정 로그와 리소스 상태로 늘어난다.
도입 평가의 기준은 팀이 이 두 층을 모두 읽을 수 있는지다.

### 매니페스트 설치 URL의 `latest`는 재현성을 약하게 만든다

Quick Starts는 `https://strimzi.io/install/latest`로 설치 파일을 받는다.
빠르게 시작하기에는 편하지만, 같은 명령이 시점에 따라 다른 버전을 설치한다.
README는 컨테이너 서명과 검증 명령을 제공하므로,
운영에서는 버전을 고정한 설치 파일과 서명 검증을 함께 쓰는
쪽이 이 프로젝트가 마련한 안전 장치를 살리는 길이다.

### 오퍼레이터 업그레이드는 Kafka 업그레이드와 분리해서 계획해야 한다

한 오퍼레이터 릴리스가 여러 Kafka 이미지를
싣는다는 점은 두 업그레이드를 분리할 수 있다는 뜻이다.
짧은 릴리스 주기와 좁아지는 Kubernetes 지원 범위를 감안하면, 오퍼레이터는 자주
올리고 Kafka 버전은 별도 일정으로 올리는 두 개의 시계를 두는 편이 부담을 줄인다.

---

[^quickstarts]: Strimzi, [Quick Starts](https://strimzi.io/quickstarts/), 2026-12-14

[^r131]: GitHub, [Strimzi 1.3.1](https://github.com/strimzi/strimzi-kafka-operator/releases/tag/1.3.1), 2026-11-04
