# Microsoft 건물 윤곽 데이터셋 2026년 11월판

원문: [Microsoft's 1.4B Buildings](https://tech.marksblogg.com/ms-buildings-2026-11.html)

HN 토론: <https://news.ycombinator.com/item?id=51019777> (168점, 28개 댓글)

GN 토론: <https://news.hada.io/topic?id=39564>

## 요약

데이터 컨설턴트 Mark Litwintschik이 2026년 11월 24일에 쓴 글이다.
Microsoft가 공개하는 건물 윤곽 데이터셋 GlobalMLBuildingFootprints의
11월 12일판을 내려받아 DuckDB로 정리하고, 빈 곳과 오류를 지도에서 살폈다.

이 데이터셋은 위성과 항공 사진에서 머신러닝으로
건물의 윤곽과 높이를 뽑아낸 것이다.
11월판에는 건물 1,397,219,933개가 들어 있다.
글쓴이가 인용한 전 세계 건물 추정치는 27억 5,000만 개이고, OpenStreetMap에는
약 6억 6,000만 개, 여러 자료를 합친 Overture에는 약 25억 개가 있다.

| 항목                | 값                              |
| ------------------- | ------------------------------- |
| 건물 수             | 약 13억 9,700만 개              |
| 높이 값이 있는 건물 | 약 2억 2,500만 개               |
| 신뢰도가 있는 건물  | 약 3억 4,600만 개               |
| 원본                | gzip CSV 30,108개, 약 113GB     |
| 변환한 Parquet      | 16개 파일, 108GB                |
| 라이선스            | CDLA Permissive 2.0[^ms-readme] |

## 한국이 없는 데이터

이 데이터에는 한국과 북한의 건물이 하나도 없다.
중국 본토, 대만, 홍콩, 마카오, 뉴질랜드, 그린란드도 비어 있다.

GeekNews에서 xguru는 같은 질문이 Microsoft의 저장소에 올라온 적이 있다고 전했다.
건물 쪽에는 별다른 답이 없었지만, 도로 탐지 프로젝트의
담당자는 항공 영상 사용 제한 때문에 한국과 중국, 일본,
영국과 스위스의 일부를 처리하지 않는다고 답했다고 한다.[^xguru]
geesecross는 국토지리정보원 자료에 기반한 데이터를 해외로
내보내려면 보안 심사가 필요하다고 설명하고, 민간 위성으로만 만든
데이터라면 해당하지 않을 것으로 안다고 덧붙였다.[^geesecross]

한국을 다루는 지도 서비스라면 이 데이터셋이나 이를 섞은
자료를 쓰기 전에 빈 곳부터 확인해야 한다.

## 내려받아 정리하기

글의 절차는 개인용 컴퓨터 한 대에서 끝난다.
핵심은 작은 CSV 수만 개를 공간 순서로 정렬한 Parquet 몇 개로 바꾸는 것이다.

먼저 목록을 받아 용량을 확인한다.

```bash
mkdir -p ~/ms_buildings_2026 && cd ~/ms_buildings_2026
wget "https://bfppub.blob.core.windows.net/%24web/2026-11-12/dataset-links.csv"

# 지역별 파일 수를 확인한다. 전체를 받기 전에 필요한 지역만 고른다.
duckdb -c "
  SELECT Location, count(*) AS files
  FROM 'dataset-links.csv'
  GROUP BY 1 ORDER BY 2 DESC LIMIT 20;"
```

파일 하나를 받아 변환하는 최소 예시는 다음과 같다.
`Url` 열의 주소를 `part.csv.gz`로 저장했다고 가정한다.

```bash
gunzip -c part.csv.gz > part.csv
duckdb -c "
  INSTALL spatial; LOAD spatial;
  COPY (
    SELECT
      -- 이전 판은 값이 없을 때 -1을 쓰므로 함께 NULL로 바꾼다
      nullif((j->'properties'->>'height')::FLOAT, -1)     AS height,
      nullif((j->'properties'->>'confidence')::FLOAT, -1) AS confidence,
      ST_GeomFromGeoJSON(j->'geometry')                   AS geometry
    -- 한 줄에 GeoJSON 객체 하나씩 들어 있다
    FROM (SELECT json AS j FROM read_ndjson_objects('part.csv'))
  ) TO 'part.parquet' (FORMAT parquet, CODEC zstd);"
```

글쓴이는 여기에 두 단계를 더한다.
건물의 중심점을 Hilbert 곡선 순서로 정렬해 가까운 건물을 파일 안에서도
가깝게 놓고, 건물마다 둘러싼 사각형의 좌표를 따로 저장한다.
이렇게 하면 한 지역만 조회할 때 읽어야 할 범위가 크게 줄어든다.

## 품질에서 볼 점

| 문제                 | 글에 나온 예                                              |
| -------------------- | --------------------------------------------------------- |
| 없는 건물            | 에스토니아의 버려진 활주로와 캘거리의 물 위에 윤곽이 생김 |
| 빠진 건물            | 캘거리 남부의 새 동네, 서로 닮은 주택                     |
| 잘못 나뉘거나 합쳐짐 | 프놈펜의 밀집 건물이 구역 하나만 한 건물로 잡힘           |
| 모양이 거친 윤곽     | 꼭짓점이 10개를 넘는 윤곽이 6,400만 개 이상               |
| 구별하지 못하는 대상 | 지상 주차장과 옆 건물의 지붕                              |

Microsoft가 공개한 평가에서도 경향이 같다.
유럽은 정밀도 94.3%에 재현율 85.9%이고,
아프리카는 정밀도 94.4%에 재현율 70.9%다.[^ms-readme]
있다고 한 건물은 대체로 맞지만,
아프리카에서는 실제 건물 열 채 가운데 세 채쯤을 놓친다.

## 비평

### 줄어든 숫자의 이유

글은 1월판보다 건물이 약 1,263만 개 줄었다고 적으면서 이유는 설명하지 않는다.
Microsoft의 변경 기록에는 11월판에서 10m²보다 작은 건물을 뺐고,
값이 없는 높이와 신뢰도를 -1 대신 `null`로 적기 시작했다고 나온다.[^ms-readme]
줄어든 숫자는 품질 저하보다 기준의 변경으로 읽는 것이 맞다.
두 판을 비교해 건물이 사라졌다고 결론 내리는 분석은 이 기준 때문에 틀릴 수 있다.

### 본문과 표가 다른 신뢰도 수

본문은 신뢰도가 있는 건물을 3억 3,600만 개라고
쓰지만, 바로 아래 조회 결과는 346,084,547개다.
인용할 때는 조회 결과를 쓰는 편이 안전하다.

### 예외 모음과 오류율의 차이

글의 오류 사례는 글쓴이가 아는 도시를 눈으로 훑어 고른 것이다.
어떤 실패가 있는지는 잘 보여 주지만 얼마나 잦은지는 알려 주지 않는다.
Gigachad는 결과가 놀랄 만큼 나쁘고 비뚤어져 있다고 평했다.[^gigachad]
이런 인상과 Microsoft의 평가 수치 사이를 판단하려면,
쓰려는 지역에서 표본을 뽑아 직접 세어 보아야 한다.

## 기억할 원칙

### 빈 곳과 없음의 구별

이 데이터에서 건물이 없는 자리는 두 가지 뜻을 갖는다.
정말 건물이 없거나, 처리하지 않은 지역이거나이다.
인구 추정이나 재난 분석에서 두 경우를 섞으면
한국과 뉴질랜드는 아무도 살지 않는 땅이 된다.
분석을 시작하기 전에 지역별로 자료가 있는지 표시한 지도를 먼저 만들고,
자료가 없는 곳은 0이 아니라 알 수 없음으로 두어야 한다.

---

[^ms-readme]: GitHub, [GlobalMLBuildingFootprints](https://github.com/microsoft/GlobalMLBuildingFootprints), 2026-11-12

[^xguru]: <https://news.hada.io/topic?id=39564#cid72215>

[^geesecross]: <https://news.hada.io/topic?id=39564#cid72217>

[^gigachad]: <https://news.ycombinator.com/item?id=51022063>
