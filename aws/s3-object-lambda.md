# Amazon S3 Object Lambda

원문: [Introducing Amazon S3 Object Lambda – Use Your Code to Process Data as It Is Being Retrieved from S3 | AWS News Blog](https://aws.amazon.com/blogs/aws/introducing-amazon-s3-object-lambda-use-your-code-to-process-data-as-it-is-being-retrieved-from-s3/)

HN 토론: <https://news.ycombinator.com/item?id=26520021> (170점, 93개 댓글)

HN 토론: <https://news.ycombinator.com/item?id=26504513> (18점, 5개 댓글)

## 요약

AWS의 Chief Evangelist(EMEA) Danilo Poccia가
2021년 3월 18일 AWS News Blog에 올린 출시 글이다.
글은 이후 두 번 고쳐졌다.
2023년 3월 15일에는 S3 Object Lambda를 Amazon CloudFront와
함께 써서 최종 사용자에게 맞춰 콘텐츠를 조정할 수 있다는 문구가,
2024년 8월 13일에는 따라 하기 중 나중에 추가된 Specify
Lambda function version 옵션을 표시하지 말라는 주의가 붙었다.

### 풀려는 문제

Amazon S3에 저장한 데이터는 여러 애플리케이션이 함께 쓰기 쉽지만
애플리케이션마다 요구하는 데이터의 모습이 다르다.
전자상거래 애플리케이션이 만든 데이터에는 분석에서는
가려야 하는 개인 식별 정보(PII)가 들어 있을 수 있다.
같은 데이터를 마케팅에 쓰려면 고객 충성도
데이터베이스의 정보로 보강해야 할 수 있다.
지금까지의 방법은 둘이다.
애플리케이션마다 맞춤 사본을 만들어 저장하고 관리하거나, S3 앞에 요청을
가로채 처리하는 프록시 계층을 인프라로 직접 세우고 운영하는 것이다.
둘 다 복잡성과 비용을 늘려서 S3 팀이 더 나은 해법을 만들기로 했다고 한다.

### S3 Object Lambda

S3 Object Lambda는 S3에서 가져온 데이터를 애플리케이션에
돌려주기 전에 사용자의 코드로 처리하게 하는 기능이다.
기존 애플리케이션과 함께 쓰이고
AWS Lambda 함수가 데이터를 가져오는 도중에 자동으로 변환한다.
함수는 표준 S3 GET 요청과 함께 호출되므로
애플리케이션 코드를 바꿀 필요가 없다고 글은 말한다.
같은 데이터에서 여러 모습을 보여 줄 수 있고
Lambda 함수를 고쳐 언제든 그 모습을 바꿀 수 있다.
글이 드는 사용 사례는 여섯 가지다.

| 사례                        | 내용                                             |
| --------------------------- | ------------------------------------------------ |
| PII 가리기                  | 분석이나 비운영 환경에서 개인 식별 정보를 가린다 |
| 형식 변환                   | XML을 JSON으로 바꾸는 식의 데이터 형식 변환      |
| 데이터 보강                 | 다른 서비스나 데이터베이스의 정보를 더한다       |
| 압축과 해제                 | 내려받는 동안 파일을 압축하거나 푼다             |
| 이미지 크기 조정과 워터마크 | 요청한 사용자 같은 호출자의 세부 정보를 반영한다 |
| 사용자 정의 인가 규칙       | 데이터 접근에 맞춤 규칙을 둔다                   |

시작은 다섯 단계다.
용도에 맞게 데이터를 바꾸는 Lambda 함수를 만들고,
S3 관리 콘솔에서 S3 Object Lambda Access Point를 만들고, 만든 Lambda 함수를
고르고, 원본 객체에 접근하게 해 줄 보조 S3 Access Point를 주고,
애플리케이션 설정을 새 Object Lambda Access Point를 쓰도록 바꾼다.

### Lambda 함수 쓰기

함수가 받는 입력 이벤트는 다섯 부분으로 이루어진다.

| 속성               | 내용                                                                                                                                                                                                              |
| ------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `getObjectContext` | 가장 유용한 속성이다. `inputS3Url`은 보조 Access Point에서 원본 객체를 내려받는 사전 서명 URL(presigned URL)이고, `outputRoute`와 `outputToken`은 변환한 객체를 `WriteGetObjectResponse` API로 돌려보내는 데 쓴다 |
| `configuration`    | Object Lambda Access Point와 보조 Access Point의 ARN, 그리고 Access Point에 설정한 `payload` 문자열이 들어 있다                                                                                                   |
| `userRequest`      | 원래 요청의 URL 경로와 HTTP 헤더다                                                                                                                                                                                |
| `userIdentity`     | 요청한 주체의 세부 정보이며 데이터 접근을 맞추는 데 쓸 수 있다                                                                                                                                                    |
| `protocolVersion`  | 이벤트 형식의 버전이다                                                                                                                                                                                            |

사전 서명 URL 덕분에 함수는 S3 읽기 권한이 없어도 되고
호출마다 처리 중인 객체에만 접근한다.
글의 예시는 Python 3.7 함수로 원본 객체의 모든 글자를 대문자로 바꾸는 것이다.
함수는 `inputS3Url`로 객체를 내려받고, 변환하고,
`WriteGetObjectResponse`로 결과를 돌려보낸다.
변환 부분만 바꾸면 되며, 예를 들어 PII 가리기는
Amazon Comprehend의 `DetectPiiEntities` API로
PII를 찾아 별표나 가려진 개체 유형의 설명으로 바꾸면 된다고 한다.
`WriteGetObjectResponse` 덕에 변환된 객체는 Lambda 함수가
돌려줄 수 있는 응답의 최대 크기보다 훨씬 커도 되고,
큰 객체에는 청크 전송 인코딩으로 스트리밍을 할 수 있다.
함수는 상태 코드와 오류, 선택적으로 객체 메타데이터만 돌려주면 된다.
S3 Object Lambda에 쓰는 Lambda 함수의 최대 실행 시간은 60초이고,
함수에는 `WriteGetObjectResponse`를 호출할 IAM 권한이 필요하다.

### Access Point 만들기와 쓰기

콘솔에서 먼저 버킷에 S3 Access Point를 만들고,
그것을 보조 Access Point로 삼아 Object Lambda Access Point를 만든다.
설정에서는 위에서 만든 Lambda 함수를 고르고 버전 지정 옵션은 표시하지 않는다.
바이트 범위나 부분 번호를 쓰는 요청 지원은 선택 사항이고 기본은 꺼 둔다.
모든 호출에 함께 전달되는 `payload` 문자열을 설정할 수 있어서,
같은 Lambda 함수를 여러 Object Lambda Access Point에 쓰면서
`payload` 값으로 동작을 나눌 수 있다.
일반 Access Point처럼 객체 접근 정책을 둘 수 있고
기본으로 모든 공개 접근을 막는다.

기존 애플리케이션에서 쓰는 방법은 S3 버킷 이름을 Object Lambda Access Point의
ARN으로 바꾸고 AWS SDK가 이 새 ARN 문법을 받게 업데이트하는 것이다.
예시 Python 스크립트는 같은 객체를 버킷에서 직접 한 번,
Object Lambda Access Point에서 한 번 내려받는데 두 호출의 차이는
`Bucket` 매개변수의 값뿐이고, 두 번째는 전체가 대문자로 나온다.

### 더 많은 사용 사례

Object Lambda로 객체를 가져올 때는 같은 이름의 객체가 버킷에 있을 필요가 없다.
함수는 파일 이름이나 HTTP 헤더의 정보로 맞춤 객체를 만들 수 있다.
예를 들어 `sunset_600x400.jpg`를 요청하면
함수가 `sunset.jpg`를 찾아 이름에 적힌 최대 너비와 높이에 맞게 줄일 수 있다.
이때 객체 키가 사전 서명 URL의 키와 다르므로
함수에는 원본 이미지를 읽을 권한이 필요하다.
또 `order.json`이나 `items.csv`를 데이터베이스 내용으로 그때그때 만들어 돌려주고
요청 HTTP 헤더의 메타데이터로 `orderId`를 넘길 수도 있다.

### 제공 범위와 가격

S3 Object Lambda는 아시아 태평양(오사카), AWS GovCloud(US-East와 US-West),
중국(베이징과 닝샤)을 제외한 모든 AWS 리전에서 출시일부터 쓸 수 있다.
AWS Management Console, AWS CLI, AWS SDK로 쓰며, `aws s3 cp` 같은 AWS CLI의
고수준 S3 명령은 Object Lambda Access Point의 객체를 지원하지 않아서
`aws s3api get-object` 같은 저수준 API 명령을 써야 한다.
비용은 데이터 처리에 필요한 AWS Lambda의 컴퓨트와 요청 요금,
S3 Object Lambda가 애플리케이션에 돌려주는 데이터 요금,
그리고 Lambda 함수가 일으키는 S3 요청 요금이다.
글은 동료 Greg Davis가 S3 Object Lambda로
이미지의 썸네일을 돌려주는 전체 구현도 소개한다.

## 분석

### 변환을 쓰는 시점에서 읽는 시점으로 옮긴다

기존 방식은 데이터를 쓸 때 용도별 사본을 미리 만들었다.
Object Lambda는 사본을 만들지 않고 읽을 때마다 변환한다.
저장하는 데이터는 하나이고 보이는 모습은 요청한 Access Point가 정한다.
같은 데이터가 용도에 따라 달라지는 문제를 저장 계층에서 풀려는 시도다.

### 호출자의 신원이 변환의 입력이 된다

이벤트에는 `userIdentity`와 `userRequest`의 헤더가 들어 있다.
함수가 누가 요청했는지에 따라 가리는 정도를
달리하거나 이미지를 다르게 줄일 수 있다.
사용자 정의 인가 규칙과 호출자별 워터마크가 사례로 올라온 이유다.
접근 제어가 허용과 거부를 넘어 보여 주는 내용을 바꾸는 쪽으로 넓어진다.

### 함수의 권한을 좁히는 설계가 들어 있다

원본 객체를 사전 서명 URL로만 내려받게 해서 함수는 S3 읽기 권한이 없어도 된다.
함수는 호출마다 그 요청의 객체에만 접근한다.
함수 하나가 버킷 전체를 읽는 위험을 줄이는 구성이다.
다만 키가 다른 객체를 만드는 경우에는
원본을 읽을 권한이 필요하다고 글이 스스로 밝힌다.

## 비평

### 애플리케이션 코드를 바꿀 필요가 없다는 말이 조건부다

글은 애플리케이션 코드를 바꿀 필요가 없다고 쓰지만,
쓰는 방법에서는 버킷 이름을 Object Lambda Access Point의 ARN으로 바꾸고
SDK를 새 문법을 받게 업데이트하라고 한다.
AWS CLI의 `aws s3 cp` 같은 고수준 명령은 지원하지 않는다.
코드를 거의 바꾸지 않는다는 뜻으로 읽어야 하며,
쓰는 도구에 따라 바꿔야 할 것이 있다.

### 성능과 비용의 수치가 없다

글에는 함수를 거칠 때 GET 지연이 얼마나 늘어나는지,
큰 객체에서 처리량이 어떤지가 없다.
가격은 항목만 나열하고 금액이 없어서 읽을 때마다 함수를 부르는
비용이 사본을 저장하는 비용과 어떻게 비교되는지 알 수 없다.
60초라는 최대 실행 시간은 한계로 적혀 있지만
그 시간 안에 처리할 수 있는 객체 크기에 대한 기준은 없다.
HN의 jakozaur는 계산을 데이터 가까이로 옮기면 효율이 나을 수 있지만 AWS Lambda는
CPU를 많이 쓰는 꾸준한 작업에서는 EC2보다 몇 배 비싸다고 지적했다.[^jakozaur]

### 새로운 점이 무엇인지 글이 답하지 않는다

HN의 blunte는 여러 서비스가 공통 데이터 저장소 앞에서 이미 같은 일을 하고
있다며 Object Lambda가 주는 실제 이점이 무엇인지,
가장 좋은 사용 사례가 무엇인지 물었다.
변환 코드를 데이터 가까이로 옮길 수는 있지만
그 대가는 Lambda의 관리와 복잡성이라는 것이다.[^blunte]
johanneskanybal은 S3 객체 변경에 Lambda를 트리거하는 흔한 흐름과 무엇이 다르냐고
물었고,[^johanneskanybal] 다른 스레드의 jfengel도 Lambda를
만들어 S3에 연결하는 것과 어떻게 다른지 물었다.[^jfengel]
글은 이벤트가 쓰기가 아니라 읽기 시점에 걸린다는 차이를
설명하지만 다른 방식을 쓸 때와의 비교는 하지 않는다.

### 읽을 때마다 함수를 부르는 위험이 다뤄지지 않았다

llarsson은 객체를 GET할 때마다 Lambda를 돌려 변환하는데
청구서가 올 때까지 눈치채지 못하고 이 동작에 의존하는
도구와 절차가 생기면 최적화할 의욕도 사라진다고 썼다.
일반 Lambda로 변환 결과를 저장해 두고
일정 기간 캐시로 쓰는 쪽이 낫다고 했다.[^llarsson]
strogonoff는 함수 안에서 일반 Lambda처럼 다른 S3 객체를
조회하거나 HTTP 요청을 보낼 수 있어 흥미로운 사용 사례와
함께 극단적인 자충수의 가능성도 열린다고 했다.[^strogonoff]
글은 캐싱이나 호출 폭주를 다루지 않는다.

### 큰 객체와 스트리밍에 대한 걱정은 글이 이미 답한다

cyberdummy는 로그 파일을 TSV에서 JSON으로 바꾸고
싶지만 출력을 스트리밍하지 못하면 파일 크기가
Lambda 메모리나 `/tmp` 512MB로 제한될 것이라고 걱정했다.[^cyberdummy]
글은 `WriteGetObjectResponse`가 청크 전송 인코딩으로 스트리밍을 지원해서
변환된 객체가 Lambda 응답의 최대 크기보다 커도 된다고 쓴다.
입력은 사전 서명 URL로 내려받으므로 실제 한계는
함수가 입력을 어떻게 읽느냐에 달려 있다.

## 인사이트

### 사본을 저장하는 비용과 읽을 때 계산하는 비용의 선택이다

Object Lambda는 저장은 하나로 줄이고 계산을 읽기마다 더한다.
llarsson이 말한 대로 저장은 싸고 처리는 비싸므로 읽는
횟수가 많은 데이터에는 결과를 저장해 두는 쪽이 낫다.
읽는 횟수가 적거나 변환 규칙이 자주 바뀌거나
호출자마다 결과가 다른 데이터에는 이 기능이 맞다.
이는 글에 없는 해석이다.

### 데이터의 모습을 접근 지점에서 정하는 방식은 개인정보 관리에도 쓸 수 있다

djhworld는 Athena와 EMR로 질의하는 S3 데이터에서 IP 주소 같은
필드를 필요한 사람에게만 열어야 했는데 IAM 정책은 다소 어설펐다며
이런 기능이 있었다면 그때그때 IP를 가릴 수 있었을지 궁금하다고 했다.
다만 빅데이터 용도에서 성능에 미칠 영향은 걱정된다고 덧붙였다.[^djhworld]
접근 지점별로 가리는 정도를 달리하는 방식이 PII 관리에 맞는
후보라는 것이고, 대량 읽기에서 비용과 지연이 감당되는지가 조건이다.

### 벤더 종속은 기능이 아니라 이동 비용으로 따져야 한다

HN의 Datagenerator는 이 기능이 S3 프로토콜에
독점적인 것을 더한 것이 아니냐고 물었고,[^Datagenerator]
ChicagoDave는 벤더 종속 논쟁이 늘 기술이 아니라 비용의 이야기라고 했다.
AWS가 다른 곳보다 터무니없이 비싸지지 않는 한 한 클라우드에
묶여도 상관없다는 것이다.[^ChicagoDave]
Object Lambda는 변환 로직이 Lambda 함수와 Access Point 설정에
있어 다른 저장소로 옮길 때 변환 코드뿐 아니라 접근 경로도 다시 만들어야 한다.
이는 글에 없는 해석이다.

---

[^jakozaur]: <https://news.ycombinator.com/item?id=26521980>

[^blunte]: <https://news.ycombinator.com/item?id=26521522>

[^johanneskanybal]: <https://news.ycombinator.com/item?id=26523829>

[^jfengel]: <https://news.ycombinator.com/item?id=26505811>

[^llarsson]: <https://news.ycombinator.com/item?id=26506741>

[^strogonoff]: <https://news.ycombinator.com/item?id=26522007>

[^cyberdummy]: <https://news.ycombinator.com/item?id=26521921>

[^djhworld]: <https://news.ycombinator.com/item?id=26521913>

[^Datagenerator]: <https://news.ycombinator.com/item?id=26521686>

[^ChicagoDave]: <https://news.ycombinator.com/item?id=26523706>
