# DAY06 산점도 스타일과 데이터 전처리

2026년 12월 9일. 설비 센서값은 산점도에서 축·색·크기로 표현하고, 타이타닉과 자동차 연비 데이터는 **열의 의미와 실제 저장값을 확인한 뒤** 결측치와 자료형을 정리했다.

| 실습 노트북 | 복습할 내용 |
| --- | --- |
| [산점도 스타일](ex_scatter_style.ipynb) | 71번 설비의 전압과 진동을 그린 뒤 압력을 색과 점 크기로 표시 |
| [자료형 변환](ex_convert_type.ipynb) | Auto MPG의 마력 열에서 `?`를 찾고, 해당 기록을 제외한 뒤 숫자로 변환 |
| [자료형 변환 2](ex_convert_type2.ipynb) | `to_numeric()`과 범주형 변환. 날짜 변환 예제는 아래의 연식 코드 설명과 함께 읽기 |
| [압력 이상값](ex_outlier.ipynb) | 히스토그램과 상자그림으로 분포를 확인하고, IQR로 범위 밖 값을 찾아 경계값으로 조정 |

## 1. 필요한 행과 열을 골라 산점도 그리기

DAY06 폴더에서 실행한다. `koreanize_matplotlib`는 그래프에 한글을 표시하기 위해 불러온다.

```python
import pandas as pd
import matplotlib.pyplot as plt
import koreanize_matplotlib

teleDF = pd.read_csv("../DATA/CSV/telemetry.csv")
titanicDF = pd.read_csv("../DATA/CSV/titanic_train.csv")
mpgDF = pd.read_csv("../DATA/CSV/auto_mpg.csv")

cond = teleDF["machineID"] == 71
tele71DF = teleDF.loc[cond, ["datetime", "volt", "vibration", "pressure"]].head(2000).copy()
print(tele71DF.shape)
print(tele71DF.head(3))
```

산점도의 **점 하나는 센서 측정 기록 한 건**이다. 아래에서 점의 위치는 전압과 진동값을, 색과 크기는 압력을 나타낸다.

```python
tele71DF.plot(
    kind="scatter", x="volt", y="vibration",
    s=tele71DF["pressure"] / 10 + 3, c="pressure",
    colormap="Reds", alpha=0.5,
    title="71번 설비의 전압과 진동", xlabel="전압", ylabel="진동"
)
plt.show()
```

| 옵션 | 역할 | 예 |
| --- | --- | --- |
| `s` | 점의 크기 | `s=3`은 모든 점에 같은 크기 적용 |
| `alpha` | 점의 불투명도. 0에 가까울수록 투명 | `alpha=0.3`은 점이 많이 겹치는 부분을 살펴볼 때 사용 |
| `c`, `colormap` | 열의 값에 따라 점에 색 적용 | `c="pressure", colormap="coolwarm"` |
| `color` | 모든 점에 같은 색 적용 | `color="red"` |
| `marker`, `edgecolors`, `linewidths` | 점 모양, 테두리 색, 테두리 굵기 | `marker="o", edgecolors="gray", linewidths=0.5` |

색의 값은 그래프 옆 색상 막대로 확인한다. 점이 몰린 영역과 멀리 떨어진 점을 살핀 뒤, 높은 압력의 점이 특정 전압·진동 구간에 모이는지 추가로 확인할 수 있다. 시간에 따른 변화가 궁금하면 시각 열을 날짜·시간으로 변환해 정렬하고 선그래프를 사용한다. 선그래프의 `linestyle`, `linewidth`, `marker`는 [DAY05 학습 노트](../DAY05/STUDY_NOTES.md)에서 복습한다.

## 2. 결측치를 찾고 삭제·대체 기준 정하기

결측치는 측정되거나 입력되지 않은 값이다. 자료형에 따라 `NaN`, `NaT`, `<NA>` 등으로 보일 수 있다. `isna()`가 빈 값을 `True`로 표시하므로 `.sum()`을 이어 쓰면 개수가 나온다.

```python
missingSR = titanicDF.isna().sum()
print(missingSR[missingSR > 0])

ageDF = titanicDF.dropna(subset=["Age"])
completeDF = titanicDF.dropna()
fullColumnsDF = titanicDF.dropna(axis="columns")

print(titanicDF.shape, ageDF.shape, completeDF.shape, fullColumnsDF.shape)
```

| 타이타닉 열 | 빈 값 수 | 확인할 내용 |
| --- | ---: | --- |
| `Age` | 177 | 나이가 기록된 승객은 714명 |
| `Cabin` | 687 | 객실 번호를 분석에 사용할지 먼저 판단 |
| `Embarked` | 2 | 누락된 승선 항구를 어떻게 처리할지 판단 |

`Age`만 검사해서 삭제하면 **891행 → 714행**이다. 모든 열을 검사해 빈 값이 하나라도 있는 행을 삭제하면 **183행**이 남는다. `axis="columns"`로 빈 값이 있는 열을 삭제하면 **891행 9열**이 남는다. 모든 값이 빈 행만 삭제하려면 `dropna(axis="index", how="all")`을 사용한다.

```python
ageSR = titanicDF["Age"]
print(f"평균 {ageSR.mean():.2f}, 중앙값 {ageSR.median():.1f}, 최빈값 {ageSR.mode().iloc[0]:.1f}")

# 원본 나이와 채운 나이를 비교할 수 있도록 복사본에 새 열 추가
filledDF = titanicDF.copy()
filledDF["Age_filled"] = ageSR.fillna(ageSR.median())
print(filledDF[["Age", "Age_filled"]].isna().sum())
```

평균은 **29.70살**, 중앙값은 **28살**, 최빈값은 **24살**이다. 대표값으로 채우면 분석에 쓸 행을 유지할 수 있고, 그 대표값 근처의 관측 빈도는 증가한다. `ffill()`, `bfill()`, `interpolate()`는 순서가 의미 있는 센서 기록에서 검토할 수 있다. 여러 설비의 기록이라면 설비별로 나누고 시간순으로 정렬한 뒤 적용 여부를 판단한다.

## 3. Auto MPG의 숫자와 범주형 다루기

`info()`와 `unique()`로 자료형과 값을 함께 확인한다. Auto MPG는 **398행**이고, `horsepower`에는 누락을 뜻하는 문자 `?`가 **6개** 있다. `isna()`로 세기 전에 이 문자 표기를 확인해야 한다.

```python
hpSR = mpgDF["horsepower"]
print(hpSR.dtype)
print("물음표 개수", hpSR.eq("?").sum())

# 방법 1. 표시를 결측값으로 바꾸고 필요한 열만 기준으로 행을 제외한 뒤 변환
cleanDF = mpgDF.copy()
cleanDF["horsepower"] = hpSR.replace("?", pd.NA)
cleanDF = cleanDF.dropna(subset=["horsepower"]).copy()
cleanDF["horsepower"] = cleanDF["horsepower"].astype(float)
print(cleanDF.shape, cleanDF["horsepower"].dtype)

# 방법 2. 숫자로 변환할 수 없는 값을 결측치로 만들고 개수 확인
numeric_hp = pd.to_numeric(hpSR, errors="coerce")
print("변환 후 결측치", numeric_hp.isna().sum())
```

첫 방법으로 정리하면 **392행**이 남고 마력은 `float`로 계산할 수 있다. 두 번째 방법은 행을 유지한 채 `?`를 결측값으로 바꾼다. `astype()`의 변환 결과를 사용하려면 변수나 열에 대입한다.

### 숫자의 의미에 맞춰 자료형 선택하기

- `origin`의 1·2·3은 출신 구분을 나타내는 코드다. `astype("category")`로 바꾸면 범주형으로 다룰 수 있다.
- `cylinders`의 3·4·5·6·8을 그룹별로 비교할 때도 범주형 열을 만들 수 있다. 실린더 수를 계산에 사용할 때는 숫자 열을 함께 유지한다.
- `model year`의 70~82는 **1970~1982 연식 코드**다. 노트북에서 정수 열을 `pd.to_datetime()`에 바로 넣은 예제는 정수를 기준 시각에서 몇 나노초 지났는지로 해석한다. 예를 들어 71은 `1970-01-01 00:00:00.000000071`로 변환된다. 연식만 분석할 때는 4자리의 정수로 바꾸면 되고, 날짜형이 필요할 때는 연도의 형식을 지정한다.

```python
mpg_types = mpgDF.copy()
mpg_types["origin_category"] = mpg_types["origin"].astype("category")
mpg_types["model_year_full"] = mpg_types["model year"] + 1900
mpg_types["model_year_date"] = pd.to_datetime(
    mpg_types["model_year_full"].astype(str), format="%Y"
)
print(mpg_types[["model year", "model_year_full", "model_year_date"]].head())
```

날짜형의 1월 1일은 연식만 있는 값을 날짜로 표현하기 위한 기본 날짜다.

## 4. 압력 이상값 찾기와 조정

`telemetry_raw.csv`의 압력은 **42,938건**이 기록되어 있고, **292건**이 비어 있다. `describe()`로 확인한 압력의 최솟값은 **57.40**, 최댓값은 **9,999.00**이다. 히스토그램은 값이 어느 구간에 몰리는지 보여주고, 상자그림은 사분위수와 수염 밖의 점을 확인하는 데 쓴다.

```python
rawDF = pd.read_csv("../DATA/CSV/telemetry_raw.csv")
s = rawDF["pressure"]

print(s.describe())
s.plot(kind="hist", bins=50, title="조정 전 압력 분포", xlabel="압력")
plt.show()
s.plot(kind="box", title="조정 전 압력 상자그림", ylabel="압력")
plt.show()
```

IQR은 **3사분위수(Q3)에서 1사분위수(Q1)를 뺀 값**으로, 데이터 가운데 50%의 범위가 얼마나 넓은지 나타낸다. Q1보다 IQR의 1.5배만큼 낮은 값과 Q3보다 1.5배만큼 높은 값을 경계로 두고, 범위를 벗어난 값의 개수를 센다.

```python
q1 = s.quantile(0.25)
q3 = s.quantile(0.75)
iqr = q3 - q1
lower = q1 - 1.5 * iqr
upper = q3 + 1.5 * iqr

is_low = s < lower
is_high = s > upper
outliers = s[is_low | is_high]
print(f"IQR {iqr:.2f}, 기준 범위 {lower:.2f}~{upper:.2f}")
print(f"하한 미만 {is_low.sum()}건, 상한 초과 {is_high.sum()}건, 합계 {len(outliers)}건")

pressure_clipped = s.clip(lower, upper)
print(f"조정 전 {s.min():.2f}~{s.max():.2f}")
print(f"조정 후 {pressure_clipped.min():.2f}~{pressure_clipped.max():.2f}")
print(f"조정 후 결측치 {pressure_clipped.isna().sum()}건")
```

Q1은 **93.44**, Q3은 **107.66**, IQR은 **14.22**였다. 하한 **72.11** 미만은 **116건**, 상한 **128.99** 초과는 **737건**으로 총 **853건**이 이상값 후보였다. `clip()`은 범위 밖 값을 가까운 경계값으로 조정한 Series를 반환하며, 행과 결측치 292건은 그대로 유지한다. IQR은 분포에서 멀리 떨어진 값을 찾는 기준이다. 실제 이상 설비나 센서 오류인지 판단하려면 같은 시각의 다른 센서값이나 설비의 정상 압력 범위와 비교한다.

## 5. 강의자료에서 함께 복습할 내용

| 자료 | 다시 볼 부분 |
| --- | --- |
| `[보충]_데이터_분석_이해_및_전처리.pdf` | 결측치 검사·삭제·대체, 자료형 변환, 중복과 이상값 |
| `DAY05_그래프와_데이터_정리.pdf`, `DAY04_05_그래프와_데이터_정리.pdf` | 질문별 그래프 선택과 해석, 결측치와 형 변환 전후 확인 |
| `DAY04_데이터_추출.pdf` | 조건 필터링, `loc`·`iloc`, 결과 정렬 |
| `[보충]_선그래프_스타일_설정.pdf` | 선 스타일과 굵기, 마커, 범례 |
| `[보충]_산점도_스타일_설정.pdf` | 투명도, 점 크기, 압력에 따른 색 표현 |

중복은 `duplicated().sum()`으로 건수를 보고, 같은 관측으로 판단할 열이 정해지면 `drop_duplicates(subset=[...])`로 정리한다. 전처리 뒤 행 수와 결측치 개수를 다시 출력하면 어떤 데이터가 줄거나 바뀌었는지 설명할 수 있다.
