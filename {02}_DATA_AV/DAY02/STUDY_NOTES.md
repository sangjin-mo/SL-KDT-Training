# DAY02 · Series, DataFrame, CSV 읽기

12월 2일에는 [DAY01 환경 확인](../DAY01/check.ipynb)에서 PY311과 분석 패키지를 확인했습니다. 12월 3일에는 pandas로 데이터를 만들고 CSV를 읽어 표를 확인했습니다. 강의자료 《데이터 분석 이해와 Pandas 기초》와 《데이터 파일 설명》을 참고했습니다.

## Series와 DataFrame

| 자료구조 | 특징 | 확인한 속성 |
| --- | --- | --- |
| Series | 인덱스가 붙은 1차원 값 | `index`, `values`, `dtype`, `ndim`, `shape` |
| DataFrame | 행과 열 이름이 붙은 2차원 표 | `index`, `columns`, `values`, `dtypes`, `ndim`, `shape` |

`type(s)`는 객체의 타입을, `s.dtype`은 Series에 담긴 값의 자료형을 알려 줍니다. 정수와 실수를 섞으면 실수형으로 추론될 수 있습니다. 숫자 문자열은 `astype()`이나 `pd.to_numeric()`으로 직접 변환할 수 있습니다.

- [Series 속성과 연산](ex_series.ipynb) · [Series 스크립트](ex_series.py)
- [DataFrame 만들기와 속성](ex_dataframe.ipynb) · [열 하나를 Series로 선택하기](ex_series_dataframe.ipynb)

### 실습 ① · 오류 횟수와 나이 평균

오류 횟수 `[3, 0, 1, 4, 2]`를 설비 A~E에 대응시키면 합계는 `10`, 평균은 `2.0`입니다. `err >= 2`로 조건에 맞는 설비를 찾고 그 결과의 `sum()`을 구하면 `3`대입니다. `sum()`은 이 비교 결과에서 `True`를 1로 셉니다.

나이 평균 실습에서는 `pd.DataFrame(data)`의 기본 열 이름이 `0, 1, 2`라서 `people[1].mean()`으로 `43.0`을 구합니다. 열 이름을 `"나이"`로 지정한 표에서는 `people["나이"]`로 선택합니다. 결과를 확인할 때는 `df.values`, 열별 자료형은 `df.dtypes`입니다. [실습 풀이](ex_exam01.ipynb)

## CSV 불러오기와 첫 확인

[CSV 실습](ex_csv01.ipynb)은 `DAY02`를 작업 폴더로 두고 실행합니다. `pd.read_csv("../DATA/CSV/machines.csv")`로 설비 표를 읽으면 `machineID`, `model`, `age` 열이 나옵니다. 예제 `test.csv`에는 열 이름이 없고 공백으로 구분되어 있어 `header=None, sep=" "`를 지정합니다.

1. `head()`와 `tail()`로 앞뒤 행을 봅니다.
2. `shape`와 `columns`로 행·열 수와 이름을 확인합니다.
3. 강의자료에서 이어지는 `info()`와 `describe()`로 결측 여부·자료형과 기초 통계를 확인할 수 있습니다.

| 교안의 데이터 | 한 행의 의미 |
| --- | --- |
| machines | 설비 한 대의 기종과 사용 연수 |
| telemetry | 특정 시각·설비의 센서 측정값 |
| errors / failures / maint | 오류 이벤트, 고장 기록, 정비 이력 |
| bike / milling / power | 자전거 대여·날씨, 가공 조건·고장, 전력 사용 기록 |

이 단계의 분석 질문 예시. **“오류가 2회 이상인 설비는 몇 대인가?”**처럼 무엇을 세고 어떤 조건을 적용할지 먼저 정합니다. 날짜·설비 ID 등 연결 기준이 있는 데이터는 행의 의미를 확인한 뒤 함께 분석할 수 있습니다.

## CSV 요약 통계와 고장·오류 분석

[자동차 연비 실습](ex_csv02.ipynb)에서는 [auto_mpg.csv](../DATA/CSV/auto_mpg.csv)를 읽고 `info()`로 열별 자료형을, `describe()`로 숫자 열의 기초 통계를 확인했습니다. `describe(include="all")`은 문자열 열도 요약하며, 결과를 `to_csv()`로 저장했습니다. `value_counts()`는 연식이나 원산지 코드별 건수를 보여 주고, `unique()`는 값의 종류를 보여 줍니다.

[실습 ②](ex_exam02.ipynb)에서는 [고장 기록](../DATA/CSV/failures.csv)과 [오류 기록](../DATA/CSV/errors.csv)을 따로 집계했습니다. 고장 표는 53행 3열이고 `comp2`와 `comp4`가 각각 14건으로 공동 최다입니다. 오류는 212건·5종류이며 `error1`이 69건으로 가장 많이 기록됐습니다. `pd.to_datetime()`으로 시각을 변환한 뒤 `min()`과 `max()`로 기록 범위를 확인했습니다.
